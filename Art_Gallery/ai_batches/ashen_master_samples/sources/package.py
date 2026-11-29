import json
import shutil
from pathlib import Path
from PIL import Image
from cleanup import components, HEX
from silhouettes import NAMES, ROOT

LABELS=['Dead tree','Basalt rock','Dead grass','Burnt stump','Ruin pillar']
ANCHORS=[(67,191),(57,69),(15,43),(51,88),(49,177)]
PIVOTS=['Centre of the root flare','Middle of the basal contact','Common blade crown','Centre of the trunk at its roots','Centre of the lowest plinth footprint']
def write(path, data):
    path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
def half(im):
    return im.resize(tuple((n+1)//2 for n in im.size),Image.Resampling.NEAREST)
def package():
    out=ROOT/'export'; out.mkdir(exist_ok=True)
    entries=[]; sprites=[]
    for i,n in enumerate(NAMES):
        f=ROOT/n; target=out/(n+'.png')
        shutil.copyfile(f/'cluster-pass.png',target)
        im=Image.open(target); sprites.append(im)
        rgba=target.read_bytes()[24:26]
        assert rgba==bytes([8,6]) and im.mode=='RGBA'
        assert set(im.getchannel('A').getdata())=={0,255}
        used={'%02X%02X%02X'%p[:3] for p in im.getdata() if p[3]}
        colours=['#'+h for h in HEX if h in used]
        assert len(used)==len(colours) and 5<=len(used)<=12
        assert len(list(components(im,False)))==1
        assert min(map(len,components(im,True)))>=3
        assert im.getpixel(ANCHORS[i])[3]==255
        bbox=im.getbbox()
        entries.append(dict(name=n,tier=n[-1],size=list(im.size),colours_used=colours,anchor_px=ANCHORS[i],pivot=PIVOTS[i],opaque_bbox_ltrb=bbox))
        black=Image.new('RGBA',im.size); black.putalpha(im.getchannel('A'))
        black.save(f/'tests'/'black.png')
        im.save(f/'tests'/'gameplay-proxy.png'); half(im).save(f/'tests'/'half.png')
    write(out/'manifest.json',dict(ppu=1.0,anchor_origin='Top-left; x right, y down. Coordinates are zero-based pixels.',status='Offline review exports; live Aseprite and UE5.8 checks pending.',assets=entries))
    canvas=Image.new('RGB',(884,252))
    for side,bg in enumerate(['#888888','#27272d']):
        panel=Image.new('RGBA',(442,252),bg)
        positions=[(98,197),(279,209),(176,222),(217,173),(355,183)]
        for i in sorted(range(5),key=lambda j:positions[j][1]):
            x,y=positions[i]; ax,ay=ANCHORS[i]; panel.alpha_composite(sprites[i],(x-ax,y-ay))
        canvas.paste(panel,(442*side,0))
    canvas.save(ROOT/'scene-test.png')
    folder=ROOT/'palette'; folder.mkdir(exist_ok=True)
    proposal=dict(status='Proposed for owner review',families={'Charcoal and ash':['#'+h for h in HEX[:8]],'Fracture light':['#B0A6A0'],'Dead organics':['#'+h for h in HEX[10:15]]},reserved_accent=['#CE5D3E'],rationale='A shared charcoal ramp ties root shadows to basalt. Cool greys describe the ash crust. Muted earth hues separate exposed fibres and dried blades from stone. The pale stone value is reserved for a broken lip. Ember orange is reserved for a future local heat source. All five samples are unlit.')
    write(folder/'ash-proposal.json',proposal)
    return entries,proposal
if __name__=='__main__': package()
