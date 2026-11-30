"""Build native 64 px terrain, using identical boundary samples for legal joins."""
from pathlib import Path
import json,math,random,itertools
import numpy as np, cv2
from PIL import Image,ImageColor,ImageDraw
R=Path(__file__).resolve().parents[1]
pal=json.loads((R/'sources/masters/palette-ash.json').read_text(encoding='utf-8-sig'))
HEX=sum(pal['core_subset'].values(),[])+['#FFC45C']
RGB=np.array([ImageColor.getrgb(c) for c in HEX],np.uint8)
N=64
y,x=np.mgrid[:64,:64]/63.
tau=2*np.pi
inter=np.minimum(1.,np.minimum.reduce([x,1-x,y,1-y])*6)
inter=inter*inter*(3-2*inter)
mats=['ash','scorched','basalt','lava']
names=dict(ash='ASHGROUND',scorched='SCORCHEDEARTH',basalt='BASALTROAD',lava='LAVA')
pairs=[('ash','scorched'),('ash','lava'),('basalt','ash'),('basalt','scorched')]
def field(seed,modes):
    rng=random.Random(seed); z=np.zeros_like(x)
    for u,v,am in modes:
        z+=am*np.sin(tau*(u*x+v*y+rng.random()))
    return z
large=[(1,1,.43),(1,-1,.31),(2,1,.23),(1,2,.29),(3,-2,.12),(3,3,.06)]
fine=[(2,3,.45),(3,-2,.28),(4,1,.24),(1,4,.26),(5,-3,.18)]
def variable(seed,k,modes):
    return field(seed,modes)*(1-inter)+field(seed+k*51,modes)*inter
import cooled_lava
from surfaces import powder,melt,paving,soil,profiles,grain_edges
def labels(mat,k):
    if mat=='ash': return powder(k)
    return paving(k) if mat=='basalt' else soil(k)
def smooth(a,wrap=False):
    # Work on the 63-period torus so boundary cleanup never breaks shared edges.
    a=a.copy()
    for _ in range(3):
        changed=0
        for c in np.unique(a):
            cnt,cc,st,_=cv2.connectedComponentsWithStats((a==c).astype('uint8'),8)
            for j in np.flatnonzero(st[1:,4]<3)+1:
                xx,yy,w,h,area=st[j]
                if xx==0 or yy==0 or xx+w==64 or yy+h==64:continue
                yy0=max(0,yy-1);xx0=max(0,xx-1);sub=a[yy0:yy+h+1,xx0:xx+w+1]
                mask=(cc[yy0:yy+h+1,xx0:xx+w+1]==j).astype('uint8')
                around=sub[(cv2.dilate(mask,np.ones((3,3),np.uint8))>mask)&(sub!=c)]
                if len(around):sub[mask!=0]=np.bincount(around).argmax();changed+=1
        if not changed:break
    return a
def clean_border(a):
    # A one-pixel run repeated by the neighbouring tile may still be a
    # disconnected two-pixel island. Treat identical edge profiles identically.
    a=a.copy()
    for line in (a[0],a[-1],a[:,0],a[:,-1]):
        for i in range(1,len(line)-1):
            if line[i] in (line[i-1],line[i+1]):continue
            before=i-1
            while before>0 and line[before-1]==line[i-1]:before-=1
            after=i+1
            while after<len(line)-1 and line[after+1]==line[i+1]:after+=1
            line[i]=line[i-1] if i-before>=after-i else line[i+1]
    return smooth(a)

def variations(mat,k):
    a=Image.fromarray(labels(mat,k+2));d=ImageDraw.Draw(a)
    pts=[(13,25),(22,29),(27,27),(34,33),(45,34),(50,39)]
    if mat=='ash' and k==0:
        d.line([(16,34),(23,33),(27,30),(33,30)],fill=3,width=1)
        d.line([(35,29),(39,26),(44,26)],fill=3,width=2)
        d.line([(22,36),(27,33),(31,33)],fill=5,width=1)
    elif k==0:
        for shift,ink in [(1,4 if mat=='ash' else 10),(0,2 if mat=='ash' else 1)]:
            d.line([(xx,yy+shift) for xx,yy in pts],fill=ink,width=1)
        d.line([(34,33),(33,38),(37,43)],fill=2 if mat=='ash' else 1,width=1)
    elif k==1:
        for xx,yy,w in [(22,31,7),(32,34,4),(39,29,5),(18,38,4)]:
            d.polygon([(xx,yy),(xx+w-2,yy-2),(xx+w,yy),(xx+2,yy+2)],fill=2 if mat=='ash' else 1)
            d.line([(xx+1,yy),(xx+w-2,yy-1)],fill=3 if mat=='ash' else 2)
    else:
        d.polygon([(13,36),(25,29),(35,30),(46,24),(50,27),(42,33),(27,35),(20,39)],fill=5 if mat=='ash' else 10)
    return np.array(a)
def boundary(bits,style=0):
    tl,tr,bl,br=map(int,bits)
    # Signed distance from a marching-squares contour keeps the kerb and
    # cooled rim a fixed pixel width even at a diagonal saddle.
    # A periodic warp moves both the cut and its tangent on shared edges.
    u=x+.045*np.sin(np.pi*x)**2*np.cos(tau*y+.54)
    v=y+.047*np.sin(np.pi*y)**2*np.cos(tau*x-1.15)
    count=tl+tr+bl+br
    bend=0
    if style:
        # Independent shoreline erosion, sharing position and tangent at the cut.
        bend=.12*np.sin(np.pi*x)**2*np.sin(np.pi*y)**2*(np.sin(tau*(.6*x+.4*y)+style*2.8+int(bits,2)))
    if count==2 and tl==tr:
        return (v if bl else 1-v)+bend
    if count==2 and tl==bl:
        return (u if tr else 1-u)+bend
    core=0 if count==3 else 1
    corners=[(0,0,tl),(1,0,tr),(0,1,bl),(1,1,br)]
    distance=np.minimum.reduce([np.hypot(u-i,v-j) for i,j,b in corners if b==core])
    z=1-distance if core else distance
    # Local erosion vanishes at all edges, so adjacent motifs stay compatible.
    return z+bend+.04*np.sin(np.pi*x)**2*np.sin(np.pi*y)**2*np.sin(tau*(1.4*x+.8*y)+int(bits,2))
def image(a):return Image.fromarray(RGB[a])
def dump(path,data):path.write_text(json.dumps(data,indent=2),encoding='utf8')
def letter(k):
    return (chr(64+k//26) if k>=26 else '')+chr(65+k%26)

def lava_deck(signatures,rng,width):
    # Match the four physical cuts, then favour interiors absent from nearby cells.
    out=[]
    for i,sig in enumerate(signatures):
        options=[int(sig,2)+16*j for j in range(3)]
        rng.shuffle(options)
        def frequency(candidate):
            return sum(8 if abs(i%width-j%width)<=2 and (i-j)//width<=2 else 1 for j,z in enumerate(out) if z==candidate)
        out.append(min(options,key=frequency))
    return out

def grain_grid(w,h,rng,active=None,centre=None):
    active=set((i,j) for i in range(w) for j in range(h)) if active is None else active
    corners={(i,j):rng.randrange(2) for j in range(h+1) for i in range(w+1)
             if all((i-u,j-v) in active for u in (0,1) for v in (0,1))}
    if centre:
        i,j,bits=centre
        for (u,v),bit in zip([(0,0),(1,0),(0,1),(1,1)],bits):corners[i+u,j+v]=bit
    return [int(''.join(str(corners.get((i+u,j+v),0)) for u,v in [(0,0),(1,0),(0,1),(1,1)]),2)
            for j in range(h) for i in range(w)]

def lava_grid(w,h,rng,active=None,centre=None):
    # Lock interfaces with transition tiles to the neutral edge signature.
    active=set((i,j) for i in range(w) for j in range(h)) if active is None else active
    horizontal={(i,j):rng.randrange(2) for i,j in sorted(active) if (i,j-1) in active}
    vertical={(i,j):rng.randrange(2) for i,j in sorted(active) if (i-1,j) in active}
    if centre:
        i,j,edge=centre
        horizontal[i,j],vertical[i+1,j],horizontal[i,j+1],vertical[i,j]=edge
    return [''.join(str(a) for a in (horizontal.get((i,j),0),vertical.get((i+1,j),0),horizontal.get((i,j+1),0),vertical.get((i,j),0))) for j in range(h) for i in range(w)]
def choose_masks(codes,bank,width,rng):
    # Pick a compatible interior furthest from its last nearby use.
    used={}
    picked=[]
    for j,bits in enumerate(codes):
        x,y=j%width,j//width
        options=bank[bits].copy()
        rng.shuffle(options)
        def separation(item):
            return min((abs(x-u)+abs(y-v) for u,v in used.get(item[1]['name'],[])),default=10000)
        item=bank[bits][0] if bank[bits][0][1]["name"] not in used else max(options,key=separation)
        used.setdefault(item[1]['name'],[]).append((x,y))
        picked.append(item)
    return picked

def wang_fixture(sz,rng):
    # Cover all topologies at 8x8 while discouraging runs of identical motifs.
    # This only selects a corner layout. All pixels come from the exported set.
    best=None
    for _ in range(2400 if sz==8 else 180):
        g=np.array([[rng.randrange(2) for _ in range(sz+1)] for _ in range(sz+1)])
        codes=g[:-1,:-1]*8+g[:-1,1:]*4+g[1:,:-1]*2+g[1:,1:]
        if sz==8 and len(np.unique(codes))<16:continue
        cost=0
        for dx,dy,weight in [(1,0,5),(0,1,5),(1,1,2),(1,-1,2),(2,0,1),(0,2,1)]:
            left=codes[max(0,-dy):min(sz,sz-dy),:sz-dx]
            right=codes[max(0,dy):min(sz,sz+dy),dx:]
            cost+=weight*np.count_nonzero(left==right)
        if best is None or cost<best[0]:
            best=(cost,g.tolist(),[f'{c:04b}' for c in codes.flat])
    return best[1:]

def run():
    records=[]; bases={};sets={}; rng=random.Random(303)
    def add(mat,group,suffix,a,**meta):
        a[:]=clean_border(a)
        title='MA_TILE_ASH_'+suffix
        folder=R/'export/tiles'/group
        if group=='Wang':folder=folder/mat
        folder.mkdir(parents=True,exist_ok=True)
        path=folder/(title+'.png');image(a).save(path)
        rec=dict(name=title,file=path.relative_to(R).as_posix(),material=mat,group=group,anchor_px=[32,32],**meta)
        records.append(rec);return rec
    for mat in mats:
        row=[]
        if mat=='lava':
            for group,stem,code,seed,vent,detail in cooled_lava.specs():
                a=cooled_lava.surface(code,seed,vent)
                row.append((a,add(mat,group,stem,a,edges=cooled_lava.edge_ids(code),
                                  detail=detail,rock_code=code)))
            for index,(a,meta) in enumerate(cooled_lava.connected_tiles(),33):
                row.append((a,add(mat,'Special','LAVA_'+letter(index),a,**meta)))
            bases[mat]=row
            continue
        for k in range(21 if mat in ('basalt','scorched') else 18):
            a=smooth(labels(mat,k))
            if not k:edge=a.copy()
            # Keep the exact same one-pixel signal for every compatible side.
            if mat=='ash':
                a[:,0]=edge[:,0];a[:,-1]=edge[:,0];a[0]=edge[0];a[-1]=edge[0]
            row.append((a,add(mat,'Special' if mat=='lava' else 'Base',names[mat]+'_'+letter(k),a,edges=grain_edges(k) if mat in ('basalt','scorched') else (0,0,0,0))))
        if mat in ('ash','scorched'):
            for k,detail in enumerate(['FISSURE','CINDERS','DRYPATCH']):
                a=smooth(variations(mat,k));a[:,0]=edge[:,0];a[:,-1]=edge[:,0];a[0]=edge[0];a[-1]=edge[0]
                row.append((a,add(mat,'Variation',names[mat]+detail+'_A',a,detail=detail)))
        bases[mat]=row
    for m,n in pairs:
        key=m+'_'+n;sets[key]={}
        for bits in map(''.join,itertools.product('01',repeat=4)):
            a=bases[m][0][0];b=bases[n][0][0]
            if len(set(bits))==1:c=(a if bits[0]=='0' else b).copy()
            else:
                index=int(bits,2)
                a=bases[m][(index*3+1)%6][0]
                b=clean_border(cooled_lava.surface(0,[0,225,245,201,226,241,207,248,245,225,248,213,802,225,245,0][index])) if n=='lava' else bases[n][(index*5+1)%6][0]
                if n=='lava':
                    c,_=cooled_lava.shore(bits,a,b)
                else:
                    z=boundary(bits)
                    c=np.where(z>.5,b,a)
                if m=='basalt':
                    # Worn kerbstones follow the road boundary, with cross joints.
                    joint=np.sin(tau*(2*x+2*y)+.8)
                    c[(z>.385)&(z<.535)]=1
                    c[(z>.40)&(z<.505)&(joint>-.93)]=3
                    c[(z>.455)&(z<.50)&(joint>.12)]=4
                c=smooth(c.astype('uint8'))
            stem=key.replace('_','').upper()
            rec=add(key,'Wang',stem+'_M'+bits,c,mask=bits,material_a=m,material_b=n,shore_style=0)
            sets[key][bits]=[(c,rec)]
    for key in [*mats,*sets]:
        for sz in (3,8):
            # Preserve the reviewed corner grids and the exact scorched regression layout.
            fixture=R/f'qa/tests/{key}-{sz}x{sz}.json'
            previous=json.loads(fixture.read_text()) if fixture.exists() else None
            dest=Image.new('RGB',(sz*64,sz*64))
            if key in sets:
                # Larger stress grid includes every mask.
                if previous:
                    corners=previous['corner_grid']
                    cells=[''.join(str(corners[y+j][x+i]) for i,j in cooled_lava.ORDER)
                           for y in range(sz) for x in range(sz)]
                else:
                    corners,cells=wang_fixture(sz,rng)
                rows=choose_masks(cells,sets[key],sz,rng)
            else:
                if key=='lava':
                    bank={r['name']:(a,r) for a,r in bases[key]}
                    planned=cooled_lava.fixture([r for _,r in bases[key]],sz,random.Random(812+sz))
                    rows=[bank[r['name']] for r in planned]
                elif previous:
                    bank={r['name']:(a,r) for a,r in bases[key]}
                    rows=[bank[n] for n in previous['tiles']]
                elif key in ('scorched','basalt'):
                    phase=grain_grid(sz,sz,rng)
                    rows=[bases[key][c+5 if c else rng.choice(list(range(6))+([21,22,23] if key=='scorched' else []))] for c in phase]
                else:
                    deck=bases[key]
                    base=deck[:18]
                    rows=[]
                    while len(rows)<sz*sz:
                        batch=base.copy();rng.shuffle(batch);rows.extend(batch)
                    rows=rows[:sz*sz]
                    for j in range(3,len(rows),9):rows[j]=deck[18+(j//9)%3]
            for j,(a,_) in enumerate(rows):dest.paste(image(a),(j%sz*64,j//sz*64))
            dest.save(R/f'qa/tests/{key}-{sz}x{sz}.png')
            dump(R/f'qa/tests/{key}-{sz}x{sz}.json',dict(tiles=[r['name'] for a,r in rows],corner_grid=corners if key in sets else None))
    dump(R/'qa/terrain.json',records)
if __name__=='__main__':run()

