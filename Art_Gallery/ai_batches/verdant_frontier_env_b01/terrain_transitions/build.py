"""Transfer a generated transition band onto Wang contours at native resolution."""
import os
import json
from pathlib import Path
import subprocess
import sys
import numpy as np
from PIL import Image
from scipy.spatial import cKDTree

ROOT = Path(__file__).parent
BASE = ROOT.parent / 'terrain_base/tiles'
EXTRACT = Path(os.environ.get('CODEX_HOME', str(Path.home()/'.codex')))/'skills/generate2dmap/scripts/extract_terrain_tiles.py'
MASKS = [f'{n:04b}' for n in range(16)]
Y, X = np.indices((64, 64)) + 0.5
CORNERS = [(0,0),(64,0),(0,64),(64,64)]

def contour(bits):
    # Positive distance is on material B. Isolated corners are quarter circles.
    if sum(bits) == 2 and bits[0] != bits[3]:
        horizontal = bits[0] == bits[1]
        normal = 1 if bits[0] else -1
        axis, tangent = (Y,X) if horizontal else (X,Y)
        dist = normal*(32-axis)
        angle = (np.pi/2 if horizontal else 0) + (np.pi if normal < 0 else 0)
        angle = angle + (tangent-32)/38 * (-normal if horizontal else normal)
    else:
        singleton = 0 if sum(bits)==3 else 1
        corners = [c for b,c in zip(bits,CORNERS) if b==singleton]
        radii = np.stack([np.hypot(X-i,Y-j) for i,j in corners])
        chosen = np.argmin(radii,axis=0)
        cx,cy = np.asarray(corners)[chosen].transpose(2,0,1)
        dist = (32-radii.min(axis=0))*(1 if singleton else -1)
        angle = np.arctan2(Y-cy,X-cx)+(0 if singleton else np.pi)
    # Periodic, matching tangents on all compatible borders.
    dist += 2.5*np.sin((X+Y)*2*np.pi/64)+1.25*np.sin((X*3-Y*2)*2*np.pi/64)
    return dist,angle

def make_tile(mask, textures, master, radius):
    bits = list(map(int,mask))
    if len(set(bits))==1:
        return textures[bits[0]][0]
    dist, angle = contour(bits)
    variant = int(mask,2)%3
    fill = np.where((dist>0)[...,None],textures[1][variant],textures[0][variant])
    r = radius-dist
    sx = np.clip(np.rint(63.5+r*np.cos(angle)).astype(int),0,127)
    sy = np.clip(np.rint(63.5+r*np.sin(angle)).astype(int),0,127)
    edge = np.minimum.reduce([X,Y,64-X,64-Y])
    # Cut back the sampled band at ports, where both neighbours use the same base pixels.
    width = np.minimum(5.5,np.maximum(0,edge-1.5))
    return np.where((abs(dist)<width)[...,None],master[sy,sx],fill)

def assemble(tiles, cols):
    sheet=Image.new('RGB',(64*cols,64*(len(tiles)//cols)))
    for i,t in enumerate(tiles):
        sheet.paste(Image.fromarray(t),(i%cols*64,i//cols*64))
    return sheet

for pair, radius in [('grass_dirt',38.7),('grass_water',37),('cobble_grass',39.5)]:
    p = ROOT/pair
    mats = pair.split('_')
    textures = [[np.asarray(Image.open(BASE/f'{m}-{i}.png').convert('RGB')) for i in [1,2,3]] for m in mats]
    pal = np.unique(np.array(textures).reshape(-1,3),axis=0)
    master = np.asarray(Image.open(p/'source/generated.png').convert('RGB').resize((128,128),Image.Resampling.NEAREST))
    master = pal[cKDTree(pal).query(master)[1]]
    tiles = [make_tile(m,textures,master,radius) for m in MASKS]
    assemble(tiles,4).save(p/'atlas.png')
    assemble(tiles,16).save(p/'extraction-strip.png')
    cmd=[sys.executable,str(EXTRACT),'--input',str(p/'extraction-strip.png'),'--rows','1','--cols','16','--terrain-row',pair+'=0','--wang',pair+'='+'/'.join(mats)+':'+','.join(MASKS),'--grid-rounding','nearest','--resampler','nearest','--edge-policy','seamless','--strict-qc','--tile-size','64','--output-dir',str(p/'tiles'),'--prompt',str(p/'host-prompt.txt')]
    if not (p/"tiles").exists():
        run=subprocess.run(cmd,capture_output=True)
        (p/'strict-qc.log').write_bytes(run.stdout+run.stderr)
        if run.returncode:
            print(pair,run.stderr.decode()[:800])
            continue
    slug = pair.replace('_', '-')
    published=[np.asarray(Image.open(p/'tiles'/f'{slug}-{n}.png').convert('RGB')) for n in range(1,17)]
    assert np.array_equal(published,tiles)
    y,x=np.indices((9,9))
    if pair=='grass_water':
        vertices=((x-4.1+0.55*np.sin(y))**2/9+(y-4.15)**2/6.5<1)
    elif pair=='grass_dirt':
        vertices=abs(y-4.2-1.6*np.sin((x-1)*.67))<1.25
    else:
        vertices=abs(x-4.1-1.7*np.sin((y-1)*.68))>1.2
    indices=[int(''.join(str(int(b)) for b in vertices[j:j+2,i:i+2].flat),2) for j in range(8) for i in range(8)]
    assemble([published[i] for i in indices],8).save(p/'preview-8x8.png')
    (p/'preview-masks.json').write_text(json.dumps([[MASKS[i] for i in indices[j:j+8]] for j in range(0,64,8)],indent=2))
    print(pair,'ok')
