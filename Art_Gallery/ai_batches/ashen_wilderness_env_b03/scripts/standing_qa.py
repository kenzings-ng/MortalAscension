"""Export the retained studies and draw scene, contrast and footprint evidence."""
import hashlib,json,shutil
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
from terrain import R,HEX,dump
from refine import corrected
from scene import compose,ground
from standing import tiny,rgb

# Selected from the native-size contact sheet. Point lies inside the projected footprint.
anchors=[(57,191),(82,75),(130,153),(75,177),(54,21),(46,70),(30,29),(47,34),
         (49,67),(32,26),(52,63),(42,88),(16,43),(29,23),(32,26),(29,26),
         (28,36),(80,105),(68,64),(49,72),(47,86),(37,100),(113,92),(16,91)]
pivots=['root flare']*4+['centre of basal contact']*6+['root flare']*2+['blade crown']*2+['centre of footprint']*6+['centre between feet','stake footprint','wheel and chassis contact','post foot']
choices=['High fork leaves the long stem visible.','Lower crown keeps the surviving lateral branch clear.',
         'The leaning silhouette opens space beneath the crook.','The open fork separates the two trunks.',
         'A long horizontal cap distinguishes the low slab.','The steep tip reads above the heel.',
         'The cleft separates both knuckles.','A long leading point gives the shale a direction.',
         'The broken shelf interrupts the block profile.','Staggered chips form a low fan.',
         'An open rim gives the hollow stump its identity.','The split spine rises above the roots.',
         'The seed head rises above the short blades.','The wide crown reads as a splayed tuft.',
         'The crossed splinters enclose a small gap.','Overlap keeps the broken masonry in one cluster.',
         'The open end of the hoop clears the timber.','Descending courses expose the broken end.',
         'The low diagonal separates the fallen drum from standing masonry.','The offering slab overhangs its support.',
         'Open space separates the feet beneath the bowl.','Unequal stake heights break the fence line.',
         'The forked shafts extend clear of the wheel.','The head projects clear of the post.']

def load(path):return json.loads(path.read_text(encoding='utf-8-sig'))
def rel(path):return path.relative_to(R).as_posix()
def rgba_over(im,bg):
    canvas=Image.new('RGB',im.size,bg);canvas.paste(im,(0,0),im);return canvas

def build():
    rows=[]
    master_dir=R/'sources/masters'; master=load(master_dir/'manifest.json')['assets']
    for item in master:
        n=item['name'];path=R/'export/standing'/(n+'.png')
        assert path.read_bytes()==(master_dir/path.name).read_bytes()
        rows.append(dict(name=n,anchor_px=item['anchor_px'],pivot=item['pivot'],master=True,file=rel(path),reference=n))
    for i,b in enumerate(load(R/'sources/briefs.json')):
        n=b['name'];base=R/'process'/n; path=R/'export/standing'/(n+'.png')
        chosen=b['study'];files=[base/'studies'/f'{j}.png' for j in (1,2,3)]
        assert len(set(Image.open(f).tobytes() for f in files))==3
        (base/'choice.txt').write_text(f'Study {chosen}. {choices[i]}\n',encoding='utf8')
        shutil.copyfile(files[chosen-1],base/'selected-silhouette.png')
        for j,f in enumerate(files,1):
            if j!=chosen:assert f.read_bytes()==(R/'Rejected'/n/f'study-{j}.png').read_bytes()
        orig=Image.open(base/'cluster-pass.png');q=corrected(n,orig)
        if q is not orig:shutil.copyfile(base/'cluster-pass.png',R/'Rejected'/n/'before-contour-review.png')
        q.save(path)
        rows.append(dict(name=n,anchor_px=anchors[i],pivot=pivots[i],master=False,study=chosen,choice=choices[i],reference=b['ref'],file=rel(path)))
    for r in rows:
        n=r['name'];p=R/r['file'];im=Image.open(p)
        assert im.mode=='RGBA' and set(np.unique(np.asarray(im.getchannel('A'))))=={0,255}
        b=im.getbbox();assert b[0]>0 and b[1]>0 and b[2]<im.width and b[3]<im.height
        arr=np.asarray(im);vis=arr[:,:,3]>0
        cols=['#%02X%02X%02X'%tuple(c) for c in np.unique(arr[:,:,:3][vis],axis=0)]
        assert set(cols)<=set(HEX)
        assert not {'#CE5D3E','#FFC45C'}.intersection(cols) or 'BRAZIER' in n
        idx=np.full(vis.shape,255,'uint8')
        for k,col in enumerate(rgb):idx[vis&(arr[:,:,:3]==col).all(2)]=k
        x,y=r['anchor_px'];assert b[0]<=x<b[2] and b[1]<=y<b[3]
        r.update(tier=n[-1],size=im.size,bbox=b,colours=cols,colour_count=len(cols),tiny_clusters=tiny(idx),
                 sha256=hashlib.sha256(p.read_bytes()).hexdigest())
        d=R/'qa/standing'/n;d.mkdir(parents=True,exist_ok=True)
        black=Image.new('RGBA',im.size);black.putalpha(im.getchannel('A'));black.save(d/'black.png')
        im.resize((max(1,im.width//2),max(1,im.height//2)),Image.Resampling.NEAREST).save(d/'thumbnail.png')
        pivot=rgba_over(im,'#9e9994');dr=ImageDraw.Draw(pivot)
        dr.line((x-3,y,x+3,y),fill='#58edce');dr.line((x,y-3,x,y+3),fill='#58edce');pivot.save(d/'anchor.png')
    ground();compose(rows)
    scene_tests(rows)
    dump(R/'export/standing/manifest.json',dict(ppu=1,anchor_origin='Top-left, zero-based pixels; +y down.',assets=rows))
    return rows
def scene_tests(rows):
    groundim=Image.open(R/'qa/scene-ground.png')
    for i,r in enumerate(rows):
        png=groundim.crop((0,140,412,400)).convert('RGBA')
        companions=[rows[1],rows[2],rows[3]]
        companions=[a if a!=r else rows[0] for a in companions]
        items=zip(companions+[r],[(50,90),(360,111),(313,232),(187,215)])
        for a,(x,y) in sorted(items,key=lambda t:t[1][1]):
            ax,ay=a['anchor_px']
            png.alpha_composite(Image.open(R/a['file']),(x-ax,y-ay))
        png.convert('RGB').save(R/'qa/standing'/r['name']/'scene.png')

if __name__=='__main__':build()
