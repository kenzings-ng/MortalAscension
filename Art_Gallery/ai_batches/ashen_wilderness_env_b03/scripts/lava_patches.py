"""Reusable connected lava patches. Every entry exports as an ordinary 64 px Special."""
import random
PATCHES=[(6,4,4), (22,3,3), (31,3,2), (37,2,2), (41,2,2), (45,3,1),
         (48,1,3), (51,3,3)]
COUNT=60
def patch(k):
    for first,w,h in PATCHES:
        if first<=k<first+w*h:
            j=k-first
            return first,w,h,j%w,j//w
    return k,1,1,0,0

def edges(k):
    first,w,h,x,y=patch(k)
    # Common shore-facing cuts use zero. Internal cuts identify actual neighbours.
    def cut(row,col,axis):
        return 20+2*(first+row*w+col)+axis
    return [cut(y-1,x,1) if y else 0,cut(y,x,0) if x<w-1 else 0,
            cut(y,x,1) if y<h-1 else 0,cut(y,x-1,0) if x else 0]

def fill(w,h,rng,active=None):
    free={(x,y) for y in range(h) for x in range(w)} if active is None else set(active)
    cells=[0]*(w*h)
    # Use distinct patches before reusing a prominent channel shape.
    options=PATCHES.copy()
    rng.shuffle(options);options.sort(key=lambda p:-p[1]*p[2])
    for first,pw,ph in options:
        origins=[(x,y) for x,y in sorted(free)
                 if all((x+i,y+j) in free for j in range(ph) for i in range(pw))]
        if not origins:continue
        x,y=rng.choice(origins)
        for j in range(ph):
            for i in range(pw):
                cells[(y+j)*w+x+i]=first+j*pw+i;free.remove((x+i,y+j))
    for x,y in sorted(free,key=lambda q:(q[1],q[0])):
        near={cells[j*w+i] for j in range(max(0,y-2),y+1) for i in range(max(0,x-2),min(w,x+3))
              if (j,i)<(y,x) and (active is None or (i,j) in active)}
        candidates=[k for k in range(6) if k not in near]
        cells[y*w+x]=rng.choice(candidates or list(range(6)))
    return cells

def fixture(k,rng):
    first,w,h,x,y=patch(k)
    # Reserve the entire selected patch; draw surrounding neighbours with the
    # production placement rule, then crop the requested centred 3x3.
    extent=11;left=5-x;top=5-y
    assert left>=0 and top>=0 and left+w<=extent and top+h<=extent
    active={(i,j) for j in range(extent) for i in range(extent)
            if not (left<=i<left+w and top<=j<top+h)}
    grid=fill(extent,extent,rng,active)
    for j in range(h):
        for i in range(w): grid[(top+j)*extent+left+i]=first+j*w+i
    return [grid[j*extent+i] for j in range(4,7) for i in range(4,7)]
