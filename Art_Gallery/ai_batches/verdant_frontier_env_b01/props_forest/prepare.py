from pathlib import Path
import json, hashlib
import numpy as np
from PIL import Image
from scipy.spatial import cKDTree
root=Path(__file__).resolve().parent
base=root.parent/'terrain_base/tiles'
def save(path,obj): path.write_text(json.dumps(obj,indent=2)+'\n')
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
colors=np.unique(np.concatenate([np.asarray(Image.open(p).convert('RGB')).reshape(-1,3) for p in base.glob('*.png')]),axis=0)
ramps=['211e29 383b2a 535a2c 818542 b4ad62','241d2c 45303a 68493d 9b704b d6a563','282334 4c4556 726d78 999481 c4ba9f','32353d 526f77 82a5a6 b6dad0 e3ede1','4e442c 857741 b5a15d d8c184 f4e1aa']
target=np.array([list(bytes.fromhex(c)) for ramp in ramps for c in ramp.split()])
palette=colors[cKDTree(colors).query(target)[1]]
save(root/'palette.json',palette.tolist())
tree=cKDTree(palette)
for kind,names,limits in [
 ('large',['old-oak','dark-pine','dead-tree','weeping-willow'],[(180,221),(159,240),(165,217),(176,217)]),
 ('small',['round-bush','thorn-bush','fern','glow-mushrooms','stump','mossy-log','mossy-boulder','small-stones','tall-reeds','short-reeds','wildflowers','tall-grass'],[(69,59),(73,61),(64,52),(39,39),(60,53),(84,63),(80,68),(48,35),(66,83),(44,40),(45,43),(53,58)])]:
 d=root/kind
 src=d/'source.png'
 raw=Image.open(src).convert('RGB')
 w,h=raw.size
 rows=1 if kind=='large' else 3
 cw,ch=(192,256) if rows==1 else (96,96)
 sheet=Image.new('RGBA',(4*cw,rows*ch))
 boxes=[]
 for i,name in enumerate(names):
  x,y=i%4,i//4
  edges=[0,605,1071,1603,w] if rows==1 else [round(j*w/4) for j in range(5)]
  arr=np.array(raw.crop((edges[x],round(y*h/rows),edges[x+1],round((y+1)*h/rows)))).astype(int)
  r,g,b=arr.transpose(2,0,1)
  keep=~((r-g>23)&(b-g>23)&(r+b-2*g>90))
  sprite=Image.fromarray(np.dstack((arr,255*keep)).astype('uint8'))
  sprite=sprite.crop(sprite.getbbox())
  factor=min(a/b for a,b in zip(limits[i],sprite.size))
  sprite=sprite.resize(tuple(round(a*factor) for a in sprite.size),Image.Resampling.NEAREST)
  arr=np.array(sprite)
  rgb=arr[:,:,:3].astype(float)
  # The generated foliage leans amber. Rotate yellow-green samples toward the approved grass ramp.
  r,g,b=rgb.transpose(2,0,1)
  leaf=(g>0.69*r)&(b<0.66*g)
  rgb[leaf]*=[.77,.91,.93]
  arr[:,:,:3]=palette[tree.query(rgb)[1]]
  arr[arr[:,:,3]==0]=0
  sw,sh=sprite.size
  left=(cw-sw)//2
  top=(ch-sh)//2 if rows==3 else ch-10-sh
  sheet.paste(Image.fromarray(arr),(x*cw+left,y*ch+top))
  item={'id':name,'box':[x*cw,y*ch,(x+1)*cw,(y+1)*ch]}
  if name=='mossy-log':
   item.update(anchor_px=[left+round(.49*sw),top+round(.68*sh)],footprint={'shape':'ellipse','width':sw*.7,'depth':sh*.35,'offset':[0,-4],'basis':'prop_px'})
  boxes.append(item)
 sheet.save(d/'sheet.png')
 save(d/'boxes.json',{'items':boxes})
 save(d/'route.json',{'art_source':'host_image','route':'Codex image_gen','route_plan':'route-plan.json','model_returned':None,'estimateUsd':0,'source_sha256':digest(src),'source_size':raw.size,'prompt':'prompt.txt','references':['terrain_base/tiles/grass-1.png','terrain_base/tiles/dirt-1.png','terrain_transitions/grass_water_v2/preview-8x8.png','env_props_test/source.png']})
