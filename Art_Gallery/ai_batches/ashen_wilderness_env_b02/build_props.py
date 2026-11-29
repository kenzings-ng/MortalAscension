"""Key the original B02 sheet and map its pixels to a common palette before Forge extraction."""
from pathlib import Path
import json
import subprocess
import sys
import numpy as np
from PIL import Image, ImageColor
from scipy.spatial import cKDTree
ROOT=Path(__file__).resolve().parent
EXTRACT=Path.home()/'.codex/skills/generate2dmap/scripts/extract_prop_pack.py'
PACKS={
    'large':'broken-oak pine-snag petrified-tree basalt-spire',
    'small':'thorn-bramble ash-mound obsidian-shards ember-rock fallen-log burnt-stump sulfur-vent dead-grass marsh-mushrooms marsh-reeds pillar-stub cinder-stones',
    'roadside':'iron-brazier palisade cart-wreck waymarker tent-frame mining-ore lantern-post supply-crates'}
RAMPS=['0f0d16 201d27 39333b 5b5559 928a82',
       '17131b 2a2228 453637 685049 998477',
       '181523 332f40 605d70 85838d b8b9ad',
       '39252d 703931 ab522e de8038 f2c16b',
       '383541 55533e 777748 a4a354 ccc47a',
       '34313c 53544e 7e8074 abb09b d3d2b3']

def build(kind):
    here=ROOT/('props_'+kind)
    labels=PACKS[kind].split()
    rows=len(labels)//4
    w,h=(192,256) if kind=='large' else (96,96)
    raw=Image.open(here/'source/generated.png').convert('RGB')
    # Classify key before reduction to avoid interpolating magenta into an edge.
    rgb=np.array(raw).astype(int)
    r,g,b=rgb.transpose(2,0,1)
    key=(r-g>38)&(b-g>38)&(r>100)&(b>100)
    opaque=Image.fromarray(np.uint8(~key)*255)
    source=raw.convert('RGBA')
    source.putalpha(opaque)
    palette=np.array([ImageColor.getrgb('#'+s) for ramp in RAMPS for s in ramp.split()],np.uint8)
    tree=cKDTree(palette)
    sheet=Image.new('RGBA',(4*w,rows*h))
    boxes=[]
    for i,label in enumerate(labels):
        x,y=i%4,i//4
        source_box=(round(raw.width*x/4),round(raw.height*y/rows),
                    round(raw.width*(x+1)/4),round(raw.height*(y+1)/rows))
        if kind == 'large':
            # Measured empty columns between the four source silhouettes.
            cuts = [0, 595, 1030, 1680, raw.width]
            obj = source.crop((cuts[x], 0, cuts[x+1], raw.height))
            obj = obj.crop(obj.getbbox())
            scale = min((w-8)/obj.width, (h-12)/obj.height)
            obj = obj.resize((round(obj.width*scale), round(obj.height*scale)), Image.Resampling.NEAREST)
            part = Image.new('RGBA', (w,h))
            part.paste(obj, ((w-obj.width)//2,h-6-obj.height))
        else:
            part=source.crop(source_box).resize((w,h),Image.Resampling.NEAREST)
        pixels=np.array(part)
        mask=pixels[:,:,3]==255
        assert mask.any() and not mask.all(),label
        colors = pixels[mask,:3].astype(float)
        woody = label in {'broken-oak','pine-snag','petrified-tree','thorn-bramble',
                          'fallen-log','burnt-stump','palisade','cart-wreck','waymarker',
                          'tent-frame','lantern-post','supply-crates'}
        if woody:
            # Desaturate timber and lower midtones while keeping hot cracks.
            red,green,blue = colors.T
            soot = ~((red > 125) & (red > green * 1.55) & (green > blue * 1.3))
            value = colors[soot] @ [.25,.65,.10]
            colors[soot] = .24*colors[soot] + .60*value[:,None]
        pixels[mask,:3]=palette[tree.query(colors)[1]]
        pixels[~mask]=0
        sheet.paste(Image.fromarray(pixels),(w*x,h*y))
        boxes.append(dict(id=label,box=[w*x,h*y,w*(x+1),h*(y+1)]))
    (here/'boxes.json').write_text(json.dumps(dict(items=boxes),indent=2))
    (here/'palette.json').write_text(json.dumps(RAMPS,indent=2))
    sheet.save(here/'sheet.png')
    subprocess.run([sys.executable,str(EXTRACT),'--input',str(here/'sheet.png'),'--boxes-file',
        str(here/'boxes.json'),'--keep-canvas','--component-mode','all','--art-source','host_image',
        '--min-component-area','1',
        '--background-mode','native_alpha','--anchor-mode','stance','--suggest-footprint','ellipse',
        '--reject-edge-touch','--output-dir',str(here/'pack')],check=True)

if __name__=='__main__':
    for kind in sys.argv[1:] or PACKS:
        build(kind)
