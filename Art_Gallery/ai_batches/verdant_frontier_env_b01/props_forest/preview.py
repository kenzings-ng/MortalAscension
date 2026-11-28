from pathlib import Path
import json
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parent
art=root.parent
scene=Image.new('RGBA',(768,512))
yy,xx=np.indices((544,768))
checker=np.where((xx//12+yy//12)%2,153,109).astype('uint8')
check=Image.fromarray(checker).convert('RGBA')
items={}
qa={}
def verify(p):
 arr=np.array(Image.open(p))
 a=arr[:,:,3]
 stats={'transparent_px':int((a==0).sum()),'opaque_magenta_px':int(((a==255)&(arr[:,:,:3]==[255,0,255]).all(2)).sum())}
 assert stats['transparent_px']>0 and stats['opaque_magenta_px']==0 and set(np.unique(a))=={0,255}
 qa[str(p.relative_to(root))]=stats
for k in ['large','small']:
 d=root/k
 verify(d/'sheet.png')
 sheet=Image.open(d/'sheet.png')
 check.alpha_composite(sheet,(0,0) if k=='large' else (192,256))
 for item in json.loads((d/'pack/prop-pack.json').read_text())['accepted']:
  p=d/'pack'/item['image']
  verify(p)
  im=Image.open(p)
  assert np.array_equal(np.asarray(im),np.asarray(sheet.crop(item['cell_box'])))
  items[item['label']]=(im,item['anchor_px'])
check.convert('RGB').save(root/'alpha-check.png')
# Wang corner bits read NW, NE, SW, SE.
road=[5,5,4,4,3,3,4,5,5]
lake={2:range(8,10),3:range(7,11),4:range(7,11),5:range(8,11)}
def mat(x,y):
 if x in lake.get(y,[]): return 'water'
 if x==road[y]: return 'dirt'
 if x in (1,2) and y==1: return 'cobble'
 return 'grass'
for y in range(8):
 for x in range(12):
  corners=[mat(x+dx,y+dy) for dx,dy in [(0,0),(1,0),(0,1),(1,1)]]
  if len(set(corners))==1:
   p=art/'terrain_base/tiles'/f'{corners[0]}-{1+(x*7+y*5+x*y)%3}.png'
  else:
   pair,second=next((pair,s) for m,pair,s in [('water','grass_water_v2','water'),('dirt','grass_dirt','dirt'),('cobble','cobble_grass','grass')] if m in corners)
   idx=1+int(''.join(str(int(c==second)) for c in corners),2)
   p=art/'terrain_transitions'/pair/'tiles'/f'{pair.replace("_v2","").replace("_","-")}-{idx}.png'
  scene.paste(Image.open(p),(x*64,y*64))
places=[
 ('old-oak',88,209),('dark-pine',722,248),('dead-tree',403,111),('weeping-willow',669,443),('dark-pine',47,481),('old-oak',174,540),
 ('round-bush',119,248),('thorn-bush',55,310),('fern',165,177),('glow-mushrooms',106,213),('stump',354,352),('mossy-log',227,123),('mossy-boulder',405,444),('small-stones',380,474),('tall-reeds',437,208),('short-reeds',463,301),('wildflowers',216,411),('tall-grass',674,119),
 ('fern',618,482),('tall-reeds',610,352),('short-reeds',524,351),('round-bush',745,417),('small-stones',406,154),('wildflowers',123,317),('fern',692,268),('glow-mushrooms',160,494),('tall-grass',354,84)]
for n,x,y in sorted(places,key=lambda row:row[2]):
 im,(ax,ay)=items[n]
 scene.alpha_composite(im,(x-ax,y-ay))
scene.convert('RGB').save(root/'scene-preview.png')
(root/'alpha-qa.json').write_text(json.dumps(qa,indent=2)+'\n')
print({k:v for k,v in qa.items() if 'sheet' in k})
