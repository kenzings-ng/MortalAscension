"""Native indexed surfaces. Lava edge profiles are ordered north, east, south, west."""
import math
import random
import cv2
import numpy as np
from PIL import Image, ImageDraw

Y, X = np.mgrid[:64, :64] / 63
T = math.tau
M = np.minimum.reduce([X, Y, 1-X, 1-Y])
I = np.clip(M * 13, 0, 1)
I = I*I*(3-2*I)

def profiles(k):
    return tuple(int(c) for c in f'{k%16:04b}')

def lattice(k, density, seed, edges=(0,0,0,0)):
    """Shared samples and tangents on each edge, independent interior control points."""
    rng=np.random.default_rng(seed+103*k)
    n=density
    knots=rng.uniform(-1,1,(n+1,n+1))
    for side,profile in enumerate(edges):
        stream=np.random.default_rng(seed+851*(side%2)+1321*profile)
        a=stream.uniform(-1,1,n+1)
        a[0]=a[-1]=np.random.default_rng(seed+703).uniform(-.9,.9)
        if side==0: knots[0,:]=a
        if side==1: knots[:,-1]=a
        if side==2: knots[-1,:]=a
        if side==3: knots[:,0]=a
    def weights(val):
        t=np.clip(val*n,0,n)
        i=np.minimum(t.astype(int),n-1)
        f=t-i
        return i, f*(.62+.38*f*(3-2*f))
    # Periodic shear bends the grid without moving a sample off its physical edge.
    xx=X+.038*np.sin(np.pi*X)*np.sin(T*(X+Y+.32))
    yy=Y+.049*np.sin(np.pi*Y)*np.cos(T*(X-Y+.1))
    ix,u=weights(xx); iy,v=weights(yy)
    return (1-v)*((1-u)*knots[iy,ix]+u*knots[iy,ix+1])+v*((1-u)*knots[iy+1,ix]+u*knots[iy+1,ix+1])

def noise(x,y,seed):
    """Continuous, oblique value noise sampled at arbitrary material-space coordinates."""
    i=np.floor(x).astype(int); j=np.floor(y).astype(int)
    def hashed(u,v):
        h=(u*1597334677+v*3812015801+seed*2798796415)&0xffffffff
        with np.errstate(over='ignore'):
            h=((h^(h>>16))*2246822519)&0xffffffff
        return ((h^(h>>13))&65535)/32767.5-1
    u=x-i;v=y-j
    u=u*u*(3-2*u);v=v*v*(3-2*v)
    return ((1-u)*hashed(i,j)+u*hashed(i+1,j))*(1-v)+((1-u)*hashed(i,j+1)+u*hashed(i+1,j+1))*v

def quilt(k,ed,fn,corner):
    # Join continuous height fields before indexing the palette. The join uses the
    # same cut and tangent on both sides, then yields to a unique interior sample.
    xx=X*63; yy=Y*63
    def blend(t):
        t=np.clip(t,0,1)
        return t*t*(3-2*t)
    px=random.Random(871+k*51).randrange(200,8000)
    py=random.Random(971+k*29).randrange(200,8000)
    result=fn(xx+px,yy+py)
    sides=[(yy,xx+336+ed[0]*341,yy+973),(63-xx,xx-63+684,yy+159+ed[1]*741),
           (63-yy,xx+336+ed[2]*341,yy-63+973),(xx,xx+684,yy+159+ed[3]*741)]
    for dist,sx,sy in sides:
        # Near a corner all profiles converge to the same quiet patch.
        along=np.minimum(xx,63-xx) if dist is yy or np.array_equal(dist,63-yy) else np.minimum(yy,63-yy)
        chord=fn(sx,sy)
        cw=blend(along/7)
        band=corner*(1-cw)+chord*cw
        w=(1-blend(dist/8))*blend(along/8)
        result=result*(1-w)+band*w
    # Set the corner neighbourhood only; the two edge fades meet here.
    nearest=np.minimum.reduce((np.hypot(xx,yy),np.hypot(63-xx,yy),np.hypot(xx,63-yy),np.hypot(63-xx,63-yy)))
    cw=blend(nearest/9)
    result=result*cw+corner*(1-cw)
    for dist,sx,sy in sides:
        mask=dist==0
        along=np.minimum(xx,63-xx) if np.array_equal(dist,yy) or np.array_equal(dist,63-yy) else np.minimum(yy,63-yy)
        w=blend(along/8)
        band=fn(sx,sy)*w+corner*(1-w)
        result=np.where(mask,band,result)
    return result

def lava_field(x,y):
    a=x+.32*y+5*noise(x/21,y/25,51)
    b=y-.43*x+6*noise(x/31,y/27,79)
    f=noise(a/33,b/18,17)+.32*noise(a/15,b/11,87)+.12*noise(a/6,b/6,619)
    rough=noise(x/23,y/19,971)+.25*noise(x/9,y/8,88)
    return np.stack([f,rough])

def melt(k):
    from lava_patches import patch
    first,w,h,ix,iy=patch(k)
    xx=(ix+X)*63;yy=(iy+Y)*63
    source=[98,89,84,104,87,83][first] if 0<=first<6 else first
    origin=np.random.default_rng(2004+source*771).integers(500,8500,size=2)
    flow,relief=lava_field(xx+origin[0],yy+origin[1])
    # A continuous native-pixel field spans all tiles within this patch. Only the
    # outside shoreline uses the common cross-section, with room for its tangent.
    d=np.minimum.reduce([xx,yy,w*63-xx,h*63-yy])
    blend_width=13 if k>=1000 else 11
    t=np.clip(d/blend_width,0,1);t=t*t*(3-2*t)
    ox=T*X;oy=T*Y
    coast=.65*np.sin(ox+oy+.81+.36*np.sin(oy-.2))+.16*np.sin(2*ox-oy+.36)+.10
    scute=.55*np.sin(ox-2*oy+.65)+.21*np.cos(2*ox+oy)
    flow=t*flow+(1-t)*coast
    relief=t*relief+(1-t)*scute
    gap=np.abs(flow-.04)-(.108+.066*relief)
    a=np.full(X.shape,2,'uint8')
    a[(flow>.46)&(relief>-.28)]=3
    a[(flow<-.32)&(relief<-.22)]=1
    a[gap<.113]=1
    a[gap<.065]=9
    a[gap<.036]=10
    a[gap<.015]=11
    a[(gap<0)&(relief>-.54)]=14
    a[(gap<-.119)&(relief>.54)&(flow>.02)&(flow<.05)]=15
    return a

def powder(k):
    def shelves(x,y):
        air=noise(x/43,y/29,111)
        def bed(dx,dy):
            return noise((x+dx+.28*y)/18,(y+dy+7*air)/5.1,177)+.24*noise((x+dx)/9,(y+dy)/4,299)
        return np.stack((bed(0,0),bed(.8,1.1)-bed(-.8,-1.1)))
    mound,slope=quilt(k,(0,)*4,shelves,np.zeros((2,1,1)))
    a=np.full(X.shape,4,'uint8')
    a[(mound>.17)&(slope>.18+.10*(1-I))]=5
    a[(mound>.19)&(slope<-.20-.11*(1-I))]=3
    im=Image.fromarray(a); d=ImageDraw.Draw(im)
    rng=random.Random(341+37*k)
    for j in range(rng.randrange(2,5)):
        x,y=rng.randrange(6,56),rng.randrange(5,58);w=rng.choice((2,3,4))
        d.line((x,y,x+w,y),fill=3)
        if j%2==0:d.line((x+1,y-1,x+w,y-1),fill=3)
    return np.asarray(im)

def corners_for(k):
    return [int(a) for a in f'{max(0,k-5):04b}']

def grain_edges(k):
    a,b,c,d=corners_for(k)
    return [2*a+b,2*b+d,2*c+d,2*a+c]

def soil(k):
    # Broken, open shrinkage cracks disappear under soot and loose topsoil.
    burnt,dry,branch=[lattice(k,scale,seed,grain_edges(k)) for scale,seed in [(3,311),(4,39),(5,279)]]
    burn=burnt+.26*branch
    a=np.full(X.shape,9,'uint8')
    a[(burn>.06)&(dry>-.38)]=10
    a[(burn<-.50)&(branch<.26)]=2
    a[(burn<-.68)&(branch<.05)]=1
    # The shared lattice used to trace a near-vertical crack, especially U over U.
    # Keep the underlying soot and clay. Short exposed fractures end under soil.
    im=Image.fromarray(a)
    draw=ImageDraw.Draw(im)
    rng=random.Random(7619+47*k)
    for _ in range(rng.randint(2,4)):
        x0,y0=rng.randrange(9,35),rng.randrange(9,53)
        d=rng.choice((-1,1))
        points=[(x0,y0),(x0+4,y0+d),(x0+7,y0+4*d),
                (x0+12,y0+5*d),(x0+rng.randrange(15,22),y0+7*d)]
        draw.line(points,fill=9 if a[y0,x0]==10 else 1)
    return np.array(im)

def paving(k):
    # Staggered courses meander independently of the tile rows. A dark joint
    # and a broken upper-left lip give each broad stone its own face.
    tl,tr,bl,br=corners_for(k)
    phase=((1-X)*tl+X*tr)*(1-Y)+((1-X)*bl+X*br)*Y
    u=X+.13*phase
    v=Y+.042*phase
    face=np.sin(T*(u+v)+.7)+.45*np.cos(T*(u-2*v))
    worn=(1-I)*face+I*noise(X*3+k*3.2,Y*3-k*4.1,13)
    h=4*v+u+.29+.048*np.sin(T*u)+.045*np.sin(T*(u+v))+.065*I*np.sin(T*X+k)
    row=np.floor(h).astype(int)
    width=2.5*u+.50*(row%2)+.065*np.sin(T*v)+.06*np.cos(T*(u-v))+.19*I*np.cos(T*Y+k)
    dx=width%1;dy=h%1
    bevel=np.minimum(dx,1-dx)*29+np.minimum(dy,1-dy)*16
    a=np.full(X.shape,2,'uint8')
    a[(worn>.34)&(dy<.80)]=3
    a[((dy<.21)|(dx<.10))&(worn>-.55)]=3
    a[(dy<.16)&(worn>.35)]=4
    a[(dy>.80)&(worn<-.23)]=1
    a[(dy<.07)|(dx<.045)|(bevel<2.9)]=1
    return a
