"""Finish the generated 3x4 source with the B01 shared-rim and row palette recipe."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import numpy as np
from PIL import Image, ImageColor, ImageFilter

ROOT = Path(__file__).resolve().parent
EXTRACT = Path.home()/'.codex/skills/generate2dmap/scripts/extract_terrain_tiles.py'
RAMPS = dict(ash='413944 706875 8d8590 a49c99 c88459',
             scorched='211b2a 382b32 513b39 6f5142 a17c58',
             lava='211b26 4e2830 a6442c e47530 fbc268',
             basalt='1c1922 332c31 493e40 60504c 7a6860')

def build():
    source = ROOT/'source/generated.png'
    image = Image.open(source).convert('RGB')
    atlas = Image.new('RGB',(768,1024))
    y,x = np.indices((256,256))
    blend = np.clip((np.minimum.reduce([x,y,255-x,255-y])-11)/24,0,1)
    for i,(name,ramp) in enumerate(RAMPS.items()):
        row = image.crop((0,round(i*image.height/4),image.width,round((i+1)*image.height/4)))
        row = np.asarray(row.resize((192,64),Image.Resampling.BOX).resize((768,256),Image.Resampling.NEAREST)) @ [.299,.587,.114]
        offset_y,offset_x=(204,96) if name=='lava' else (128,128)
        periodic = row[(y+offset_y)%256,256+(x+offset_x)%256]
        thresholds = np.percentile(row,[18,50,78,95])
        if name == 'ash':
            thresholds = np.percentile(row,[4,38,82,99.6])
        palette = np.array([ImageColor.getrgb('#'+v) for v in ramp.split()],np.uint8)
        for j in range(3):
            values = row[:,256*j:256*(j+1)]*blend + periodic*(1-blend)
            levels=np.digitize(values,thresholds)
            if name=='ash':
                interior=blend==1
                warm_peaks=np.percentile(values[interior],99.85)
                levels[interior & (values>=warm_peaks)]=4
            atlas.paste(Image.fromarray(palette[levels]),(256*j,256*i))
    atlas.save(ROOT/'atlas.png')
    command = [sys.executable,str(EXTRACT),'--input',str(ROOT/'atlas.png'),'--rows','4','--cols','3',
               '--tile-size','64','--resampler','nearest','--edge-policy','seamless','--strict-qc',
               '--output-dir',str(ROOT/'tiles'),'--prompt',str(ROOT/'prompt.txt')]
    for i,name in enumerate(RAMPS):
        command += ['--terrain-row',f'{name}={i}']
    subprocess.run(command,check=True)
    bundle = json.loads((ROOT/'tiles/terrain-bundle.json').read_text())
    preview = Image.new('RGB',(640,640))
    rng = np.random.default_rng(723)
    seams = {}
    for i,name in enumerate(RAMPS):
        tiles = [Image.open(ROOT/'tiles'/f'{name}-{n}.png').convert('RGB') for n in (1,2,3)]
        a = np.array(tiles[0])
        for tile in tiles:
            b = np.array(tile)
            assert all(np.array_equal(left,right) for left,right in
                       ((a[:2],b[:2]),(a[-2:],b[-2:]),(a[:,:2],b[:,:2]),(a[:,-2:],b[:,-2:])))
        picks=[]
        for j in range(25):
            neighbours=([picks[j-1]] if j%5 else [])+([picks[j-5]] if j>=5 else [])
            k=int(rng.choice([v for v in range(3) if v not in neighbours]))
            picks.append(k)
            preview.paste(tiles[k],(320*(i%2)+64*(j%5),320*(i//2)+64*(j//5)))
        seams[name] = bundle['terrains'][name]['cross_variant_seams']
    preview.save(ROOT/'preview-5x5.png')
    (ROOT/'seams.json').write_text(json.dumps(seams,indent=2))
    (ROOT/'provenance.json').write_text(json.dumps(dict(art_source='host_image',tool='Codex image_gen',
        model=None,estimateUsd=None,palette=RAMPS,source_sha256=hashlib.sha256(source.read_bytes()).hexdigest()),indent=2))

if __name__=='__main__':
    build()
