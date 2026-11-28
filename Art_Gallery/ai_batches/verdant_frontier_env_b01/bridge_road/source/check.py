from pathlib import Path
import json
import numpy as np
from PIL import Image, ImageDraw
R=Path(__file__).resolve().parents[1]
assets=json.loads((R/'assets.json').read_text())['items']
def get(k):
    return Image.open(R/assets[k]['image']).convert('RGBA')
def board(size):
    yy,xx=np.indices(size[::-1])
    gray=np.where(((yy//8+xx//8)%2)==0,118,154).astype('uint8')
    return Image.fromarray(gray).convert('RGB')
review=board((4*264,4*210))
draw=ImageDraw.Draw(review)
for i,k in enumerate(assets):
    im=get(k)
    x,y=i%4*264,i//4*210
    review.paste(im,(x+(264-im.width)//2,y+(192-im.height)//2),im)
    draw.text((x+6,y+192),k,fill='white',stroke_width=1,stroke_fill='black')
review.save(R/'alpha-check.png')
out=board((464,608))
for axis,names in [('h',['left','middle','right']),('v',['top','middle','bottom'])]:
    seq=[names[0]]+[names[1]]*5+[names[2]]
    prev=None
    for i,n in enumerate(seq):
        im=get('wood-'+axis+'-'+n)
        arr=np.asarray(im)
        if axis=='v':arr=arr.transpose(1,0,2)
        if prev is not None: assert np.array_equal(prev,arr[:,0])
        prev=arr[:,-1]
        xy=(8+64*i,8) if axis=='h' else (168,152+64*i)
        out.paste(im,xy,im)
out.resize((out.width*4,out.height*4),Image.Resampling.NEAREST).save(R/'bridges/bridge-seam-check.png')
rows=['path\ttransparent\tsemitransparent\topaque_magenta']
for p in sorted(R.rglob('*.png')):
    rgba=np.asarray(Image.open(p).convert('RGBA'))
    alpha=rgba[:,:,3]
    counts=[int((alpha==0).sum()),int(((alpha>0)&(alpha<255)).sum()),int(((alpha==255)&(rgba[:,:,0]==255)&(rgba[:,:,1]==0)&(rgba[:,:,2]==255)).sum())]
    if str(p.relative_to(R)) in {v['image'] for v in assets.values()}:
        assert counts[0]>0 and counts[1:]==[0,0],p
    rows.append('\t'.join([str(p.relative_to(R)),*map(str,counts)]))
(R/'pixel-counts.tsv').write_text('\n'.join(rows)+'\n')
