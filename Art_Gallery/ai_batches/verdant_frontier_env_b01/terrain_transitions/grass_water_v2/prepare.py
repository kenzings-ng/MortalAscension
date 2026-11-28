from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, gaussian_filter1d
from scipy.spatial import cKDTree

base = Path('../../terrain_base/tiles')
def rgb(path):
    return np.array(Image.open(path).convert('RGB'))
grass, water, dirt = [rgb(base / (name+'-1.png')) for name in ('grass','water','dirt')]
palette = np.unique(np.concatenate([grass,water,dirt]).reshape(-1,3),axis=0)
lookup = cKDTree(palette)
# Extract a continuous bank from the generated south-facing shore. Find the
# interface by scanning inland from deep water; suppress individual foam flecks.
sample = rgb('source.png')[5:310,946:1248].astype(float)
blue = gaussian_filter((sample[:,:,2] > sample[:,:,1]+3).astype(float),5)
line = sample.shape[0]-1-np.argmax(blue[::-1]<.4,axis=0)
line = gaussian_filter1d(line.astype(float),5)
y,x = np.mgrid[:64,:64]+0.5
def tile(index):
    bits = [int(s) for s in f'{index:04b}']
    n = sum(bits)
    if n in (0,4):
        return [grass,water][int(n==4)]
    if index in (3,5,10,12):
        horizontal = index in (3,12)
        along = x if horizontal else y
        dist = ((y if horizontal else x)-32)*(1 if index in (3,5) else -1)
    else:
        island = int(n!=3)
        fields, phases = [], []
        for k,b in enumerate(bits):
            if b!=island:
                continue
            dx = 64-x if k%2 else x
            dy = 64-y if k//2 else y
            fields.append(32-np.hypot(dx,dy))
            phases.append(np.arctan2(dy,dx)*128/np.pi)
        nearest=np.argmax(fields,axis=0)
        dist=np.max(fields,axis=0)*(1 if island else -1)
        along=np.take_along_axis(np.stack(phases),nearest[None],axis=0)[0]
    t=along/64
    dist=dist+3.4*np.sin(2*np.pi*t)**2*np.cos(np.pi*t)+1.2*np.sin(4*np.pi*t)**2
    # Ping-pong through source columns to keep the end samples identical.
    col=np.rint(18+263*(1-np.cos(2*np.pi*t))/2).astype(int)
    row=np.clip(np.rint(line[col]+dist*3.3).astype(int),0,len(sample)-1)
    ink=sample[row,col]
    # Include shallow-water highlights using only the project's palette.
    gain=np.maximum(0,1-abs(dist-2)/4)*11
    ink=ink+gain[:,:,None]
    ink=palette[lookup.query(ink)[1]]
    result=np.where((dist>0)[:,:,None],water,grass)
    use=(dist>=-10)&(dist<=5)
    result[use]=ink[use]
    return result
tiles=[tile(i) for i in range(16)]
Image.fromarray(np.concatenate(tiles,axis=1)).save('extraction-strip.png')
Image.fromarray(np.concatenate([np.concatenate(tiles[i:i+4],axis=1) for i in range(0,16,4)])).save('atlas.png')
