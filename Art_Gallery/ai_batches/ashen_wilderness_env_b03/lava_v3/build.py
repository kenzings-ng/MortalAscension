"""Build the flipbooks and their native-resolution review fixtures."""
import json
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from material import RGB, banks, rim

D=Path(__file__).resolve().parent
R=D.parent
PREFIX='MA_TILE_ASH_'
ASH=PREFIX+'ASHGROUND_A'
LAND=R/'Rejected/lava_v2_C'
NEAREST=Image.Resampling.NEAREST
PATCHES=[(2,2,239),(3,2,326),(4,3,491),(2,1,573),(3,4,828),(3,3,872),(2,3,190)]
DURATION=180


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def dump(path,obj):
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf8')


def emit(records,name,group,frames,**meta):
    folder=D/'tiles'/group
    folder.mkdir(parents=True,exist_ok=True)
    paths=[]
    for t,a in enumerate(frames,1):
        path=folder/f'{PREFIX}{name}_F{t:02d}.png'
        Image.fromarray(RGB[a]).save(path)
        paths.append(path.relative_to(R).as_posix())
    row=dict(name=PREFIX+name,file=paths[0],frames=paths,group=group.split('/')[0],
             material='ash_lava' if 'mask' in meta else 'lava',anchor_px=[32,32],
             edges=[0]*4)
    row.update(meta)
    records.append(row)


def tiles():
    records=[]
    for k in range(12):
        emit(records,'LAVA_'+chr(65+k),'Special',banks(1,1,110+k*19,'base'))
    for key,kind,seed in [('LAVAVENT_A','vent',749),('LAVACORE_A','core',725)]:
        emit(records,key,'Variation',banks(1,1,seed,kind))
    for index,(w,h,seed) in enumerate(PATCHES):
        frames=banks(w,h,seed,'run' if index<4 else 'base')
        for j in range(h):
            for i in range(w):
                def port(x,y,axis):
                    return 10+50*index+2*(y*w+x)+axis
                edges=[port(i,j-1,1) if j else 0,port(i,j,0) if i<w-1 else 0,
                       port(i,j,1) if j<h-1 else 0, port(i-1,j,0) if i else 0]
                name='LAVARUN'+chr(65+index)+'_'+chr(65+j*w+i)
                emit(records,name,'Special',[f[63*j:63*j+64,63*i:63*i+64] for f in frames],
                     edges=edges,assembly=chr(65+index),cell=[i,j])
    ash=np.array(Image.open(R/f'export/tiles/Base/{ASH}.png'))
    indices=np.zeros((64,64),np.uint8)
    for k,c in enumerate(RGB):
        indices[(ash==c).all(2)]=k
    assert np.array_equal(ash,RGB[indices])
    for m in range(16):
        mask=f'{m:04b}'
        emit(records,'ASHLAVA_M'+mask,'Wang/ash_lava',[rim(mask,indices,f) for f in range(4)],
             mask=mask,material_a='ash',material_b='lava')
    return records


def flatgrid(w,h,records,seed):
    rng=random.Random(seed)
    names=[r['name'] for r in records if 'mask' not in r and 'assembly' not in r]
    result=[]
    for i in range(w*h):
        near={result[j] for j in range(max(0,i-3),i)}
        if i>=w:
            near.update(result[max(0,i-w-1):i-w+2])
        result.append(rng.choice([n for n in names if n not in near]))
    return result


def stamp(grid,w,records,assembly,x,y):
    for r in records:
        if r.get('assembly')==assembly:
            i,j=r['cell']
            grid[(y+j)*w+x+i]=r['name']


def mosaic(names,w,images,t):
    result=Image.new('RGB',(w*64,len(names)//w*64))
    for j,name in enumerate(names):
        result.paste(images[name][t],(64*(j%w),64*(j//w)))
    return result


def scale(im,factor):
    return im.resize((im.width*factor,im.height*factor),NEAREST)


def gif(path,frames,zoom=1):
    ims=[scale(im,zoom) if zoom!=1 else im for im in frames]
    ims[0].save(path,save_all=True,append_images=ims[1:],duration=DURATION,loop=0,
                optimize=False,disposal=1)


def build():
    records=tiles()
    approved=[r for r in load(LAND/'terrain.json') if 'lava' not in r['material']]
    dump(R/'qa/terrain.json',approved+records)
    images={r['name']:[Image.open(R/p).convert('RGB') for p in r['frames']] for r in records}
    images.update({r['name']:[Image.open(R/r['file']).convert('RGB')]*4 for r in approved})
    plans={}
    for w in [3,8]:
        field=flatgrid(w,w,records,201+w)
        stamp(field,w,records,'A' if w==3 else 'C',0,0)
        if w==8:
            stamp(field,w,records,'B',3,5)
            stamp(field,w,records,'E',5,0)
            stamp(field,w,records,'F',0,4)
            stamp(field,w,records,'G',6,5)
            stamp(field,w,records,'A',3,3)
        plans[f'lava-{w}x{w}']=field
        cfg=load(R/f'qa/tests/ash_lava-{w}x{w}.json')
        plans[f'ash_lava-{w}x{w}']=cfg['tiles']
    for key,names in plans.items():
        w=int(len(names)**.5)
        panels=[mosaic(names,w,images,t) for t in range(4)]
        for f,im in enumerate(panels,1):
            im.save(D/f'{key}_F{f:02d}.png')
        panels[0].save(R/f'qa/tests/{key}.png')
        if key.startswith('lava'):
            dump(R/f'qa/tests/{key}.json',dict(tiles=names,corner_grid=None))
        gif(D/(key+'.gif'),panels,2)

    base=images[PREFIX+'LAVA_A']
    base[0].save(D/'base-1x.png')
    scale(base[0],4).save(D/'base-4x.png')
    gif(D/'base-4x.gif',base,4)
    layout=load(LAND/'layout.json')
    sceneplan=[c['tile'] for c in layout['cells']]
    stamp(sceneplan,14,records,'A',8,1)
    stamp(sceneplan,14,records,'D',9,3)
    for x,y,name in [(7,2,'LAVAVENT_A'),(10,2,'LAVACORE_A')]:
        sceneplan[y*14+x]=PREFIX+name
    for c,n in zip(layout['cells'],sceneplan):
        c['tile']=n
    dump(R/'qa/layout.json',layout)
    scenes=[]
    for t in range(4):
        ground=mosaic(sceneplan,14,images,t)
        if t==0:
            ground.save(R/'qa/scene-ground.png')
        canvas=ground.convert('RGBA')
        for p in load(R/'qa/placements.json'):
            canvas.alpha_composite(Image.open(R/p['file']).convert('RGBA'),p['paste'])
        scenes.append(canvas.convert('RGB'))
    scenes[0].save(R/'qa/scene.png')
    gif(D/'scene-anim.gif',scenes)
    scale(scenes[0].crop((384,0,832,320)),2).save(D/'pool-2x.png')
    gif(D/'pool-2x.gif',[im.crop((384,0,832,320)) for im in scenes],2)
    overview=Image.new('RGB',(1024,554),'#24232a')
    draw=ImageDraw.Draw(overview)
    for j,key in enumerate(('ash','scorched','basalt','lava','ash_scorched','ash_lava','basalt_ash','basalt_scorched')):
        x,y=j%4*256,j//4*277
        overview.paste(Image.open(R/f'qa/tests/{key}-8x8.png').resize((256,256),NEAREST),(x,y))
        draw.text((x+5,y+258),key.replace('_',' / ').upper(),fill='#d4c7bc')
    overview.save(R/'qa/terrain-overview.png')

    fixtures={}
    (D/'fixtures').mkdir(exist_ok=True)
    for r in records:
        n=r['name']
        grid=flatgrid(3,3,records,13+len(fixtures))
        if 'mask' in r:
            rng=random.Random(992+int(r['mask'],2))
            corners=[[rng.randrange(2) for _ in range(4)] for j in range(4)]
            for v,bit in enumerate(r['mask']):
                corners[1+v//2][1+v%2]=int(bit)
            grid=[PREFIX+'ASHLAVA_M'+''.join(str(corners[j+b][i+a]) for b in (0,1) for a in (0,1))
                  for j in range(3) for i in range(3)]
        elif 'assembly' in r:
            cx,cy=r['cell']
            for other in records:
                if other.get('assembly')!=r['assembly']:
                    continue
                i,j=other['cell']
                i,j=i-cx+1,j-cy+1
                if 0<=i<3 and 0<=j<3:
                    grid[j*3+i]=other['name']
        grid[4]=n
        fixtures[n]=grid
        mosaic(grid,3,images,0).save(D/'fixtures'/(n+'.png'))
    for family,start in enumerate(range(0,len(records),27),1):
        contact=Image.new('RGB',(3*270,9*85),'#24232a')
        draw=ImageDraw.Draw(contact)
        for j,r in enumerate(records[start:start+27]):
            x,y=j%3*270,j//3*85
            for t,img in enumerate(images[r['name']]):
                contact.paste(img,(x+65*t,y))
            draw.text((x,y+65),r['name'][len(PREFIX):],fill='#d4c7bc')
        contact.save(D/f'filmstrips-{family}.png')
    dump(D/'manifest.json',dict(frame_ms=DURATION,tiles=records,fields=plans,fixtures=fixtures))


if __name__=='__main__':
    build()

