"""Quantize original colour plates and simplify native-scale clusters, retaining all stages."""
from studies import R,specs,name
import cv2,json,shutil
import numpy as np
from PIL import Image,ImageColor
palette=json.loads((R/'sources/masters/palette-ash.json').read_text(encoding='utf-8-sig'))
hexes=sum(palette['core_subset'].values(),[])+['#FFC45C']
rgb=np.array([ImageColor.getrgb(c) for c in hexes],dtype=np.int32)
def cc(mask):
    return cv2.connectedComponentsWithStats(mask.astype('uint8'),connectivity=8)
def tiny(labels):
    return sum(int((cc(labels==c)[2][1:,4]<=2).sum()) for c in np.unique(labels) if c!=255)
def merge(labels):
    out=labels.copy()
    for _ in range(8):
        changes=0
        for c in np.unique(out):
            if c==255:continue
            n,lab,st,_=cc(out==c)
            for j in np.flatnonzero(st[1:,4]<=2)+1:
                x,y,w,h,_=st[j];sl=np.s_[max(0,y-1):y+h+1,max(0,x-1):x+w+1]
                region=out[sl];mask=(lab[sl]==j).astype('uint8')
                near=region[(cv2.dilate(mask,np.ones((3,3),np.uint8))>mask)&(region!=c)&(region!=255)]
                if len(near):
                    region[mask!=0]=np.bincount(near).argmax();changes+=1
        if not changes:break
    return out
def rgba(a):
    b=np.zeros((*a.shape,4),'uint8');visible=a!=255;b[visible,:3]=rgb[a[visible]];b[visible,3]=255
    return Image.fromarray(b)
def build(i):
    n=name(i);src=R/'sources'/(n+'.png');f=R/'process'/n
    if not src.exists():return
    im=Image.open(src).convert('RGBA');mask=np.asarray(im.getchannel('A'))>=148
    if mask.all():raise ValueError(f'{n} has a solid background')
    num,lab,st,_=cc(mask);largest=st[1:,4].max()
    kept=np.flatnonzero(st[:,4]>max(30,largest*(.012 if 14<=i<=16 else .025)));kept=kept[kept!=0]
    mask=np.isin(lab,kept);im.putalpha(Image.fromarray(np.where(mask,np.asarray(im.getchannel('A')),0).astype('uint8')))
    im=im.crop(im.getbbox());z=specs[i][2];w,h=[max(1,round(q*z/max(im.size))) for q in im.size]
    im=im.resize((w,h),Image.Resampling.BOX)
    pad=.07 if n[-1]=='L' else .115 if n[-1]=='S' else .09
    pw=max(3,round(w*pad/(1-2*pad)));ph=max(3,round(h*pad/(1-2*pad)))
    temp=Image.new('RGBA',(w+pw*2,h+ph*2));temp.paste(im,(pw,ph));arr=np.array(temp)
    if i<4 or i in (10,11):allowed=[0,1,2,3,4,5,6,7,9,10,11,12]
    elif 4<=i<10 or i in (15,17,18,19):allowed=[0,1,2,3,4,5,6,7]+([8] if i in (17,18,19) else [])
    elif i in (12,13):allowed=[2,4,5,9,10,11,12,13]
    elif i==20:allowed=[0,1,2,3,4,5,6,9,10,14,15]
    elif i in (14,16):allowed=[0,1,2,3,5,9,10,11]
    else:allowed=[0,1,2,3,4,5,6,9,10,11,12,13]
    colors=rgb[allowed];values=arr[:,:,:3].astype('int32')
    a=np.array(allowed,dtype='uint8')[np.argmin(((values[:,:,None,:]-colors)**2*np.array([2,3,2])).sum(3),2)]
    a[arr[:,:,3]<143]=255
    rgba(a).save(f/'colour-block.png');before=tiny(a)
    _,lab,st,_=cc(a!=255)
    for j in range(1,len(st)):
        if st[j,4]<=(2 if i in (14,15,16) else 6):a[lab==j]=255
    # Majority repair only interior mottling. Keep the contours of every blade and notch.
    old=a.copy()
    for c in np.unique(old):
        if c==255:continue
        votes=cv2.filter2D((old==c).astype('uint8'),-1,np.ones((3,3),np.uint8))
        a[(votes>=6)&(old!=255)]=c
    a=merge(a);final=rgba(a);final.save(f/'cluster-pass.png')
    if before:shutil.copyfile(f/'colour-block.png',R/'Rejected'/n/'pre-cleanup.png')
    (f/'cleanup.json').write_text(json.dumps(dict(size=final.size,bbox=final.getbbox(),small_clusters_before=before,small_clusters_after=tiny(a))))
if __name__=='__main__':
    for i in range(len(specs)):
        if not (R/'process'/name(i)/'cluster-pass.png').exists():build(i)

