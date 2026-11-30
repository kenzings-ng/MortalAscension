"""Native-pixel molten currents. The outer sample is shared by adjoining 64 px tiles."""
from functools import lru_cache
import math
import cv2
import numpy as np

TAU = 2 * math.pi
Y, X = np.mgrid[:64, :64].astype(float)
PALETTE = ['#6E2A1E', '#CE5D3E', '#E8823A', '#FFC45C', '#FFE6A0',
           '#46434D', '#5B5761', '#6A6470', '#33313A', '#24232A', '#17171C']
RGB = np.array([tuple(bytes.fromhex(s[1:])) for s in PALETTE], np.uint8)


def ease(z):
    z = np.clip(z, 0, 1)
    return z*z*(3-2*z)


def clean(a, editable=None):
    """Merge tiny enclosed islands into their most frequent neighbour."""
    a = a.copy()
    for _ in range(4):
        changed = False
        for k in np.unique(a):
            n, labels, stats, _ = cv2.connectedComponentsWithStats((a == k).astype('uint8'), connectivity=8)
            for i in np.flatnonzero(stats[1:, 4] <= 2) + 1:
                x, y, w, h, _ = stats[i]
                sy = slice(max(0,y-1), y+h+1)
                sx = slice(max(0,x-1), x+w+1)
                mask = labels[sy,sx] == i
                if editable is not None and not editable[sy,sx][mask].all():
                    continue
                block = a[sy,sx]
                around = block[cv2.dilate(mask.astype('uint8'),np.ones((3,3),np.uint8)).astype(bool) & ~mask]
                if editable is not None:
                    around = around[(around >= 1) & (around <= 4)]
                if len(around):
                    block[mask] = np.bincount(around).argmax()
                    changed = True
        if not changed:
            break
    return a


def water(x,y,phase,rng,main):
    """Roll a sheet of liquid around a handful of broad convection cells."""
    h,w = x.shape
    u,v = x.copy(), y.copy()
    for j in range(max(2,round(h*w/2200))):
        cx,cy = rng.uniform(0,w),rng.uniform(0,h)
        radius = rng.uniform(14,32)
        dx,dy = x-cx,y-cy
        turn = rng.choice([-1,1])*rng.uniform(1.4,2.9)*np.exp(-(dx*dx+dy*dy)/(radius**2))
        u += (np.cos(turn)-1)*dx-np.sin(turn)*dy
        v += np.sin(turn)*dx+(np.cos(turn)-1)*dy
    offset = rng.uniform(0,TAU,4)
    across = v-.60*u+6.4*np.sin(u/17+v/27+offset[0])+3*np.sin(u/8.4+offset[1])
    across += 1.6*np.sin((x+.64*y)/5.6-phase+offset[2])
    rhythm = across/4.8 + offset[3]
    breadth = .50+.35*np.cos(u/18-v/25+offset[0])
    energy = .73*np.sin(rhythm)+.28*np.sin(.53*rhythm+u/37)+.25*np.cos(u/23+v/31)
    # Short, tapering ridges ride on the hot side of a broader fold.
    ridge = np.cos(2.1*rhythm-.27*np.sin(u/14))
    energy += .30*ease((ridge-.48)/.40)*ease((np.cos(u/12+offset[1])+.45)/.9)
    # The longer assemblies carry one wide S-shaped stream with broken pale crests.
    if main:
        lane = h*(.22+.54*x/max(1,w-1)) + h*.12*np.sin(x/w*TAU+offset[0])
        lane += 3*np.sin(x/19+offset[1])+1.6*np.sin((x+y)/8-phase)
        ribbon = np.exp(-((y-lane)/(9+4*np.cos(x/25+offset[0])))**2)
        energy += 1.20*ribbon
    return energy, breadth


def outside(x,y,phase):
    # A quieter common field turns smoothly onto the next piece of ground.
    p,q = x*TAU/63,y*TAU/63
    a = q-p+.78*np.sin(p)+.55*np.sin(q+p+.1)
    wav = np.sin(2*p+2*q-phase+.4*np.sin(a))
    return .52*np.sin(a+.53*np.cos(q)-.26*wav)+.27*np.cos(2*a+.95)+.11*wav


# All four poses are drawn as connected clusters, lit from the upper left.
BUBBLES = [
    ['.33.', '3443', '3221', '.11.'],
    ['.444.', '43224', '41123', '32113', '.333.'],
    ['.444.', '43334', '32223', '.333.'],
    ['443..', '33...', '...33', '..333'],
]


def paint_bubble(a,x,y,phase,wake=False):
    # A broken crescent and trailing lip mark the surface displaced by a boil.
    if wake:
        shape = [(-1,1),(-2,2),(-2,3),(-1,4),(0,5),(1,5),(2,6),(3,6)]
        for dx,dy in shape:
            a[y+dy,x+dx]=1
        for dx,dy in [(3,7),(4,7),(5,7),(6,6),(7,6)]:
            a[y+dy,x+dx]=3
    stamp = BUBBLES[phase % 4]
    for dy,line in enumerate(stamp):
        for dx,p in enumerate(line):
            if p != '.':
                a[y+dy,x+dx] = int(p)


def bank(w,h,seed,frame,kind):
    rng = np.random.default_rng(seed)
    y,x = np.mgrid[:63*h+1,:63*w+1].astype(float)
    phase = TAU*(frame % 4)/4
    d = np.minimum.reduce([x,y,63*w-x,63*h-y])
    weight = ease((d-1)/11)
    heat,width = water(x,y,phase,rng,kind in ('run','core'))
    heat = heat*weight + outside(x,y,phase)*(1-weight)
    a = np.full(x.shape,2,'uint8')
    a[heat < -.45] = 1
    a[heat > .48] = 3
    a[heat > .91+.11*width*weight] = 4

    still,_=water(x,y,0,np.random.default_rng(seed),kind in ('run','core'))
    still=still*weight+outside(x,y,0)*(1-weight)
    skins=np.zeros(a.shape,bool)
    for j in range(h):
        for i in range(w):
            # Thin cooling skins taper at both ends and only cover orange-red troughs.
            cx,cy = 63*i+rng.uniform(12,51),63*j+rng.uniform(12,51)
            u=x-cx
            v=y-cy-.31*u-.041*u*u
            skin = (abs(u)<8) & (abs(v)<1.6*(1-(u/8)**2)) & (still<-.42)
            skins |= skin
            placed=[]
            for b in range(5 if kind=='vent' else 3):
                for _ in range(60):
                    bx,by = rng.integers(6,53,2)
                    if all((bx-i)**2+(by-j)**2>=100 for i,j in placed):
                        break
                placed.append((bx,by))
                skins[63*j+by-1:63*j+by+9,63*i+bx-3:63*i+bx+9]=False
                paint_bubble(a,63*i+bx,63*j+by,frame+b+seed,b==0 or kind=='vent')
    a[skins]=0
    # Clean the common cut on both sides of the sample, even at an outer
    # edge. Cropping before cleanup can otherwise trim a crest on only one side.
    a = clean(a)
    shared = outside(x % 63,y % 63,phase)
    edge = np.where(shared<-.45,1,np.where(shared>.48,3,2))
    a[d==0] = edge[d==0]
    return a


def shore(mask):
    """Signed shore distance and a variable-width lip in native pixels."""
    a,b,c,d = map(int,mask)
    u,v=X/63,Y/63
    p,q=TAU*u,TAU*v
    U=u+np.sin(np.pi*u)**2*(.12*np.sin(q+.7)+.044*np.sin(2*q-1.2))
    V=v+np.sin(np.pi*v)**2*(.073*np.cos(p-1.4)+.022*np.cos(2*p+.4))
    if a==b and c==d:
        distance=(.60*V+.40*v-.5)*(1 if c else -1)
    elif a==c and b==d:
        distance=(.72*U+.28*u-.5)*(1 if b else -1)
    else:
        sign=int(a+b+c+d<=2)
        radius=np.minimum.reduce([np.hypot(U-i,V-j) for i,j,z in
                                 [(0,0,a),(1,0,b),(0,1,c),(1,1,d)] if z==sign])
        distance=(.5-radius)*(1 if sign else -1)
    distance*=63
    # A mixed cut inherits its profile solely from its two endpoint materials.
    for away,along,lo,hi in [(Y,X,a,b),(63-Y,X,c,d),(X,Y,a,c),(63-X,Y,b,d)]:
        t=ease((away-3)/10)
        edge=(along-31.5)*(hi-lo) if lo!=hi else (29 if lo else -29)
        distance=t*distance+(1-t)*edge
    lip=3.55+1.13*np.sin(p+q+.7)+.35*np.cos(3*p-2*q)
    return distance, lip


@lru_cache(None)
def banks(w,h,seed,kind):
    return tuple(bank(w,h,seed,f,kind) for f in range(4))


def rim(mask,ash,frame):
    if mask=='0000':
        return ash
    if mask=='1111':
        return banks(1,1,110,'base')[frame]
    dist,lip=shore(mask)
    ash_side=dist<0
    for colour in np.unique(ash):
        _,labels,stats,_=cv2.connectedComponentsWithStats(((ash==colour)&ash_side).astype('uint8'),connectivity=8)
        for i in np.flatnonzero(stats[1:,4]<=2)+1:
            ash_side[labels==i]=False
    # Width is measured in actual raster pixels, independent of the warped contour.
    dist=cv2.distanceTransform((~ash_side).astype('uint8'),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
    liquid=dist>np.clip(lip+.25,2.9,4.9)
    # Use a different eddy turning under each shore while keeping neutral cuts.
    seed={'0011':802,'1100':806}.get(mask,380+int(mask,2))
    body=banks(1,1,seed,'base')[frame]
    body=np.maximum(body,1)
    p,q=TAU*X/63,TAU*Y/63
    # The immediate bank sinks into slower, cooler liquid. Warm lobes
    # emerge between sheltered coves, instead of ending at a cut-out edge.
    coast=2.8+1.6*np.sin(p+q-.6)+1.3*np.cos(2*p-q+.8)
    depth=dist-lip
    body=np.where((depth<coast+8) & (body==4),3,body)
    body=np.where((depth<coast+4) & (body==3),2,body)
    body=np.where(depth<coast,1,body)
    if mask.count('1')==1:
        corner=mask.index('1')
        bx=48 if corner%2 else 10
        by=49 if corner//2 else 9
        paint_bubble(body,bx,by,frame+corner,True)
    a=np.where(ash_side,ash,np.where(liquid,body,0)).astype('uint8')
    # Cool slate chips stay within the outer part of the existing lip.
    p,q=TAU*X/63,TAU*Y/63
    chips=(~ash_side) & (dist<1.7+.45*np.sin(p-2*q)) & (np.cos(2*p+q)+np.sin(p-3*q)>.37)
    a[chips]=8
    # Clipping an ash fleck against the bank can leave a detached tip.
    # Absorb just that ash tip into the cooled lip, identically in all poses.
    for colour in np.unique(ash):
        n,l,s,_=cv2.connectedComponentsWithStats((a==colour).astype('uint8'),connectivity=8)
        for i in np.flatnonzero(s[1:,4]<=2)+1:
            a[l==i]=0
    a = clean(a,liquid & (X>0) & (X<63) & (Y>0) & (Y<63))
    n,l,s,_=cv2.connectedComponentsWithStats((a==8).astype('uint8'),connectivity=8)
    for i in np.flatnonzero(s[1:,4]<=2)+1:
        a[l==i]=0
    n,l,s,_=cv2.connectedComponentsWithStats((a==0).astype('uint8'),connectivity=8)
    for i in np.flatnonzero(s[1:,4]<=2)+1:
        island=l==i
        touching=cv2.dilate(island.astype('uint8'),np.ones((3,3),np.uint8)).astype(bool)
        if np.any(a[touching]==8):
            a[island]=8
        else:
            a[island]=ash[island]
    return a

