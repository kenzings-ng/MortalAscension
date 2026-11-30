"""Production style C. Edge IDs encode the two rock motifs along a physical cut."""
from collections import defaultdict
from functools import lru_cache
import json
import cv2
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lava_v2'))
from wang import tile, ease, X, Y, TAU

# The neutral cut follows the approved C master. Vents are authored at distinct
# local offsets and selected separately from the general crust bank.
VENTS = [(13,15,8.8,6.2,-.19), (34,42,13,8,-.20), (27,23,16,10,.12),
         (46,16,9,6,.18), (22,47,10,7,-.26)]
ORDER = [(0,0),(1,0),(0,1),(1,1)]

@lru_cache(None)
def edge_rock(code):
    keys=[57 if int(bit) else 0 for bit in f'{code:04b}']
    return tile('C',keys,None,[None]*4)

def quilt_edge(reference,interior):
    # Choose a continuous handoff through matching stone colours on each side.
    # Only palette indices are copied. Widths are in native pixels.
    cost=(reference!=interior).astype(float)*12
    cost+=5*(np.isin(reference,[11,14])!=np.isin(interior,[11,14]))
    sides=[]
    for turn in range(4):
        error=np.rot90(cost,turn)[2:13].T.copy()
        error+=.15*np.abs(np.arange(11)-4)
        parent=np.zeros_like(error,dtype=int)
        length=error.shape[0]
        for i in range(1,length):
            prev=np.pad(error[i-1],1,constant_values=1e6)
            paths=np.stack([prev[:11]+.3,prev[1:12],prev[2:]+.3])
            parent[i]=np.argmin(paths,axis=0)-1
            error[i]+=paths.min(axis=0)
        line=np.zeros(length,dtype=int)
        line[-1]=error[-1].argmin()
        for i in range(length-1,0,-1):
            line[i-1]=line[i]+parent[i,line[i]]
        distances=np.arange(np.rot90(cost,turn).shape[0])[:,None]
        sides.append(np.rot90(distances<=line+2,-turn))
    return np.where(np.logical_or.reduce(sides),reference,interior)

def surface(code, seed, vent=None):
    if seed is None:
        return tile('C',[0]*4,None,[vent,None,None,None])
    rng=np.random.default_rng(seed)
    keys=rng.integers(1,113,size=4)
    raw=tile('C',keys,None,[None]*4)
    rock=quilt_edge(edge_rock(code),raw)
    if vent:
        hot=tile('C',keys,None,[vent,None,None,None])
        rock=np.where(hot!=raw,hot,rock)
        # Copy the complete depression, including crown pixels that already
        # had its colour in the donor, while preserving the compatible cut.
        cx,cy,rx,ry,slant=vent
        u=X-cx
        v=Y-cy-slant*u
        disk=np.hypot(u/rx,v/ry)<1.48
        rock[disk]=hot[disk]
        core=rock==15
        halo=cv2.dilate(core.astype('uint8'),np.ones((3,3),np.uint8)).astype(bool)
        rock[halo&~core]=14
    return rock

# The broad field also ships in connected pieces. All outside cuts are neutral,
# so solitary ground, vents and any shoreline can surround each assembly.
PATCHES=[(3,3,391),(2,3,731),(3,2,155),(2,2,904)]

def connected_tiles():
    for patch,(w,h,seed) in enumerate(PATCHES):
        keys=np.random.default_rng(seed).integers(1,113,(h+1,w+1))
        field=np.zeros((63*h+1,63*w+1),np.uint8)
        for y in range(h):
            for x in range(w):
                vertices=[keys[y+j,x+i] for i,j in ORDER]
                field[y*63:y*63+64,x*63:x*63+64]=tile('C',vertices,None,[None]*4)
        yy,xx=np.indices(field.shape)
        apron=edge_rock(0)[yy%63,xx%63]
        field=quilt_edge(apron,field)
        for y in range(h):
            for x in range(w):
                def cut(i,j,axis):
                    return 10+patch*32+2*(j*w+i)+axis
                edges=[cut(x,y-1,1) if y else 0,cut(x,y,0) if x+1<w else 0,
                       cut(x,y,1) if y+1<h else 0,cut(x-1,y,0) if x else 0]
                info=dict(detail='crust',edges=edges,patch=patch,cell=[x,y])
                yield field[y*63:y*63+64,x*63:x*63+64].copy(),info

def specs():
    yield 'Special','LAVA_A',0,None,VENTS[0],'vent'
    for i in range(32):
        yield 'Special','LAVA_'+letters(i+1),i if i<16 else 0,3101+419*i,None,'crust'
    for i,vent in enumerate(VENTS[1:]):
        yield 'Variation','LAVAVENT_'+letters(i),0,730+i,vent,'vent'
    for i,seed in enumerate([225,245]):
        yield 'Variation','LAVAFISSURES_'+letters(i),0,seed,None,'fissures'

def letters(i):
    return (chr(64+i//26) if i>=26 else '')+chr(65+i%26)

def edge_ids(code):
    a,b,c,d=map(int,f'{code:04b}')
    return [2*a+b,2*b+d,2*c+d,2*a+c]

@lru_cache(None)
def source_contours():
    # Recover the owner's shoreline from its continuous 14 x 10 corner field.
    # A canonical mask uses the median of its occurrences in that composition.
    from build import coast_field
    layout=json.loads((Path(__file__).resolve().parents[1]/'Rejected/lava_v1/layout.json').read_text())
    field=coast_field(layout)[0]
    samples=defaultdict(list)
    for cell in layout['cells']:
        if cell['mask'] and 'lava' in cell['corners']:
            x,y=cell['x']*63,cell['y']*63
            samples[cell['mask']].append(field[y:y+64,x:x+64])
    return samples

@lru_cache(None)
def geography(mask):
    a,b,c,d=map(int,mask)
    u,v=X/63,Y/63
    # Oblique erosion bends the shore, including the straight-through masks.
    # Its displacement and its first derivative agree across compatible cuts.
    U=u+.095*np.sin(np.pi*u)**2*np.sin(TAU*v+.54)+.033*np.sin(np.pi*u)**2*np.cos(2*TAU*v-1.1)
    V=v+.085*np.sin(np.pi*v)**2*np.cos(TAU*u-1.15)+.033*np.sin(np.pi*v)**2*np.cos(2*TAU*u+.48)
    if a==b and c==d:
        dist=(V-.5)*(1 if c else -1)
    elif a==c and b==d:
        dist=(U-.5)*(1 if b else -1)
    else:
        core=int(a+b+c+d<=2)
        radius=np.minimum.reduce([np.hypot(U-i,V-j) for (i,j),z in zip(ORDER,[a,b,c,d]) if z==core])
        dist=(.5-radius)*(1 if core else -1)
    dist=dist*63
    if mask in source_contours():
        aligned=[]
        for source in source_contours()[mask]:
            xx=X.copy()
            yy=Y.copy()
            for side,lo,hi in [(0,a,b),(1,c,d),(2,a,c),(3,b,d)]:
                if lo==hi:
                    continue
                line=[source[0],source[-1],source[:,0],source[:,-1]][side]
                # Align its physical cut with the other exports of this mask.
                at=float(np.argmin(np.abs(line)))
                weight=[1-v,v,1-u,u][side]
                if side<2:
                    xx+=(at-31.5)*np.sin(np.pi*u)*weight
                else:
                    yy+=(at-31.5)*np.sin(np.pi*v)*weight
            aligned.append(cv2.remap(source,xx.astype('float32'),yy.astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))
        dist=np.median(aligned,axis=0)
    for away,axis,lo,hi in [(Y,X,a,b),(63-Y,X,c,d),(X,Y,a,c),(63-X,Y,b,d)]:
        if lo!=hi:
            weight=ease(away/12)
            dist=weight*dist+(1-weight)*(axis-31.5)*(hi-lo)
        else:
            # A pure side presents only its corresponding ground material.
            weight=ease(away/10)
            dist=weight*dist+(1-weight)*(26 if lo else -26)
    # Wrapped facets taper the edge in and out. Keep all sampling at native resolution.
    p,q=TAU*u,TAU*v
    strata=np.sin(p+.72*np.sin(q))+np.cos(q+p)+.35*np.sin(2*p-2*q)
    ledge=5.4+2.2*np.sin(p+q)+1.3*np.cos(2*p-q)+2.9*np.maximum(0,-strata)
    toe=1.5+1.1*np.cos(p-q)+1.8*np.maximum(0,strata-.35)
    dy,dx=np.gradient(dist)
    light=(.55*dx+.85*dy)/np.maximum(.001,np.hypot(dx,dy))
    # Derive the light at a cut solely from its endpoint labels and orientation.
    for away,normal,lo,hi in [(Y,.55,a,b),(63-Y,.55,c,d),(X,.85,a,c),(63-X,.85,b,d)]:
        if lo!=hi:
            w=ease(away/5)
            light=light*w+(1-w)*normal*(hi-lo)
    return dist,ledge,toe,strata,light

def shore(mask,ash,lava):
    d,ledge,toe,s,light=geography(mask)
    stone=lava.copy()
    stone[d<toe+2.6]=11
    exposure=s+.85*ease(np.minimum.reduce([X,Y,63-X,63-Y])/13)
    stone[(d<toe+1.7)&(exposure>-.48)]=14
    stone[d<toe]=1
    stone[(d<toe-.9)&(s>.52)]=2
    stone[d<-ledge*.26]=2
    stone[(d<-ledge*.35)&((light>.15)|(s>.5))]=3
    stone[(d<-ledge*.66)&(light>.52)&(s>.03)]=4
    stone[(d<-ledge*.83)&(light>.68)&(s>.9)]=5
    stone[(d<toe-.35)&(d>toe-3.4)&(s>1.04)]=3
    stone[(d<-ledge*.45)&(s<-.49)&(light>.1)]=4
    stone[(d<-ledge*.76)&(s<-.76)&(light>.33)]=5
    painted=d>=-ledge-1.7
    return np.where(painted,stone,ash),painted

def select(bank,w,h,rng,active=None,centre=None,vents=()):
    active={(x,y) for y in range(h) for x in range(w)} if active is None else active
    keys={(x,y):rng.randrange(2) for y in range(h+1) for x in range(w+1)
          if all((x-i,y-j) in active for i,j in ORDER)}
    forced=dict(vents)
    if centre:
        forced[(1,1)]=centre
    for (x,y),rec in forced.items():
        for (i,j),bit in zip(ORDER,f"{rec['rock_code']:04b}"):
            keys[x+i,y+j]=int(bit)
    history=defaultdict(list)
    choices={}
    singles=[r for r in bank if 'rock_code' in r]
    for x,y in sorted(active,key=lambda p:(p[1],p[0])):
        code=sum(keys.get((x+i,y+j),0)<<shift for (i,j),shift in zip(ORDER,[3,2,1,0]))
        pool=[r for r in singles if r['rock_code']==code and r['detail']!='vent']
        rng.shuffle(pool)
        rec=forced.get((x,y)) or max(pool,key=lambda r:min((abs(x-u)+abs(y-v) for u,v in history[r['name']]),default=10000))
        history[rec['name']].append((x,y))
        choices[x,y]=rec
    return choices

def fixture(bank,n,rng):
    vents=[r for r in bank if r['detail']=='vent']
    sites=[(1,1)] if n==3 else [(0,1),(3,0),(6,3),(1,5),(5,6)]
    forced=dict(zip(sites,vents))
    if n==8:
        free={(x,y) for y in range(n) for x in range(n)}-set(sites)
        for patch,(w,h,_) in enumerate(PATCHES):
            origins=[(x,y) for x,y in sorted(free)
                     if all((x+i,y+j) in free for i in range(w) for j in range(h))]
            if not origins:
                continue
            x,y=rng.choice(origins)
            for r in bank:
                if r.get('patch')==patch:
                    i,j=r['cell']
                    forced[x+i,y+j]=r
                    free.remove((x+i,y+j))
        chosen=select(bank,n,n,rng,active=free)
        chosen.update(forced)
    else:
        chosen=select(bank,n,n,rng,vents=forced.items())
    return [chosen[x,y] for y in range(n) for x in range(n)]

def centred(bank,rec,rng):
    if 'patch' not in rec:
        return select(bank,3,3,rng,centre=rec)
    cx,cy=rec['cell']
    field={(1+r['cell'][0]-cx,1+r['cell'][1]-cy):r for r in bank if r.get('patch')==rec['patch']}
    free={(x,y) for y in range(3) for x in range(3)}-field.keys()
    field.update(select(bank,3,3,rng,active=free))
    return field
