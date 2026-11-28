"""Finish extracted native-alpha art at runtime scale."""
from pathlib import Path
import json
import numpy as np
from PIL import Image
from scipy.spatial import cKDTree

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT.parent
refs = [ART/'terrain_base/tiles/cobble-1.png', ART/'props_forest/small/pack/mossy-log/prop.png']
samples = [np.array(Image.open(p).convert('RGBA')).reshape(-1,4) for p in refs]
palette = np.unique(np.concatenate([s[s[:,3]==255,:3] for s in samples]),axis=0)
tree = cKDTree(palette)
items = {}
def original(name):
    return Image.open(ROOT/'source/extracted'/name/'prop.png').convert('RGBA')
def finish(im, size):
    rgba = np.array(im.resize(size,Image.Resampling.BOX))
    solid = rgba[:,:,3]>=128
    rgba[solid,:3] = palette[tree.query(rgba[solid,:3])[1]]
    rgba[solid,3] = 255
    rgba[~solid] = 0
    return Image.fromarray(rgba)
def save(name, im, folder, anchor, footprint, seams=None):
    path = folder+'/'+name+'.png'
    im.save(ROOT/path)
    item = dict(image=path,anchor_px=list(anchor),footprint=footprint,size=im.size)
    if seams: item['seam_edges']=seams
    items[name]=item
def foot(w,h,offset,shape='rect'):
    return dict(shape=shape,width=w,depth=h,offset=offset,basis='prop_px')
# Work along X for both orientations, transposing the vertical source back after cutting.
for axis,source,cuts,bands,names in [
    ('h','horizontal',[(8,78),(78,179),(279,353)],[(0,35,0,32),(35,72,32,96),(72,139,96,128)],['left','middle','right']),
    ('v','vertical',[(7,61),(61,154),(249,326)],[(0,33,0,32),(33,80,32,96),(80,112,96,128)],['top','middle','bottom'])
]:
    sheet=original('timber-'+source)
    if axis=='v': sheet=sheet.transpose(Image.Transpose.TRANSPOSE)
    tiles=[]
    for start,end in cuts:
        tile=Image.new('RGBA',(64,128))
        for a,b,c,d in bands:
            tile.paste(finish(sheet.crop((start,a,end,b)),(64,d-c)),(0,c))
        # Extend the first/last deck boards to the bank landing.
        if axis=='h' and len(tiles) in (0,2):
            a=np.array(tile)
            for row in a[32:96]:
                cols=np.flatnonzero(row[:,3])
                if len(tiles)==0:
                    row[:cols[0]]=row[cols[0]+2]
                else:
                    row[cols[-1]+1:]=row[cols[-1]-2]
            tile=Image.fromarray(a)
        tiles.append(tile)
    edge=tiles[1].crop((0,0,1,128))
    for tile in tiles[:2]: tile.paste(edge,(63,0))
    tiles[2].paste(edge,(0,0))
    keys=['wood-'+axis+'-'+name for name in names]
    neg,pos=('west','east') if axis=='h' else ('north','south')
    for i,(tile,key) in enumerate(zip(tiles,keys)):
        if axis=='v': tile=tile.transpose(Image.Transpose.TRANSPOSE)
        seams={}
        if i>0: seams[neg]=[k+'.'+pos for k in keys[:2]]
        if i<2: seams[pos]=[k+'.'+neg for k in keys[1:]]
        anchor=(32,96) if axis=='h' else (64,64)
        save(key,tile,'bridges',anchor,foot(64,64,[0,-32]),seams)
stone=original('stone-arch')
out=Image.new('RGBA',(256,192))
out.paste(finish(stone.crop(stone.getbbox()),(252,136)),(2,25))
save('stone-arch',out,'bridges',(128,109),foot(252,64,[0,-32]))
for name,maxsize,fw,fh in [
    ('milestone',46,26,15),('signpost',68,12,9),('iron-lantern',90,15,10),
    ('fence-horizontal',90,83,10),('fence-vertical',80,10,62),('fence-post',44,12,9),
    ('broken-cart',86,59,32),('firewood',62,50,22)
]:
    im=original(name)
    solid=im.getchannel('A').point(lambda a:255 if a>=128 else 0).getbbox()
    im=im.crop(solid)
    size=tuple(round(n*maxsize/max(im.size)) for n in im.size)
    obj=finish(im,size)
    out=Image.new('RGBA',(96,96))
    x,y=((96-v)//2 for v in size)
    out.paste(obj,(x,y))
    ax=48 if name!='iron-lantern' else x+round(size[0]*.23)
    save(name,out,'roadside',(ax,y+size[1]),foot(fw,fh,[0,-fh/2]))
(ROOT/'assets.json').write_text(json.dumps(dict(art_source='host_image',route='Codex image_gen',footprint_origin='center relative to anchor_px',items=items),indent=2)+'\n')
