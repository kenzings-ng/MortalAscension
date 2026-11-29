"""Build rounded Wang contours from the B02 fills using B01's quarter-circle geometry."""
from pathlib import Path
import json
import subprocess
import sys
import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parent
EXTRACT=Path.home()/'.codex/skills/generate2dmap/scripts/extract_terrain_tiles.py'
PAIRS=('ash_scorched','ash_lava','basalt_ash','basalt_scorched')
MASKS=[f'{n:04b}' for n in range(16)]
Y,X=np.indices((64,64))+0.5
CORNERS=((0,0),(64,0),(0,64),(64,64))

def distance(bits, port=32):
    if sum(bits)==2 and bits[0]!=bits[3]:
        axis=Y if bits[0]==bits[1] else X
        d=(32-axis)*(1 if bits[0] else -1)
    else:
        isolated=int(sum(bits)!=3)
        radius=np.minimum.reduce([np.hypot(X-x,Y-y) for b,(x,y) in zip(bits,CORNERS) if b==isolated])
        d=(32-radius)*(1 if isolated else -1)
    d=d+2.5*np.sin((X+Y)*2*np.pi/64)+1.25*np.sin((3*X-2*Y)*2*np.pi/64)
    # At a shared port, only its two corner bits may affect its profile.
    # Blend into the interior so the crust and hot lip meet at the same pixel.
    for depth,along,first,last in ((Y,X,bits[0],bits[1]),(64-Y,X,bits[2],bits[3]),
                                    (X,Y,bits[0],bits[2]),(64-X,Y,bits[1],bits[3])):
        if first != last:
            weight=np.clip((7-depth)/5,0,1)
            edge=(along-port)*(1 if last else -1)
            d=d*(1-weight)+edge*weight
    return d

def assemble(tiles,cols):
    out=Image.new('RGB',(64*cols,64*(len(tiles)//cols)))
    for i,tile in enumerate(tiles):
        out.paste(Image.fromarray(tile),(64*(i%cols),64*(i//cols)))
    return out

def build(pair):
    here=ROOT/pair
    here.mkdir(exist_ok=True)
    mats=pair.split('_')
    a,b=[[np.array(Image.open(ROOT.parent/'terrain_base/tiles'/f'{m}-{i}.png').convert('RGB'))
          for i in (1,2,3)] for m in mats]
    tiles=[a[0]]
    for n in range(1,15):
        d=distance(list(map(int,MASKS[n])), 29 if pair.startswith('basalt_') else 32)
        tile=np.where((d>0)[...,None],b[n%3],a[n%3])
        if pair=='ash_lava':
            # The crust carries the generated plate texture into the bank, including across ports.
            crust=np.array([25,22,30],dtype=np.uint8)
            band=(d>0)&(d<=3.2)
            tile[band]=crust
            tile[(d>3.2)&(d<=4.35)]=[251,194,104]
        tiles.append(tile)
    tiles.append(b[0])
    assemble(tiles,4).save(here/'atlas.png')
    assemble(tiles,16).save(here/'extraction-strip.png')
    args=[sys.executable,str(EXTRACT),'--input',str(here/'extraction-strip.png'),'--rows','1',
          '--cols','16','--terrain-row',pair+'=0','--wang',pair+'='+'/'.join(mats)+':'+','.join(MASKS),
          '--resampler','nearest','--edge-policy','seamless','--strict-qc','--tile-size','64',
          '--output-dir',str(here/'tiles')]
    subprocess.run(args,check=True)
    record,=json.loads((here/'tiles/terrain-bundle.json').read_text())['terrains'].values()
    assert record['wang_seams']=={'legal_joins':128,'failed':[]}
    for n,v in enumerate(record['variants']):
        assert v['wang']==list(map(int,MASKS[n]))
        assert np.array_equal(tiles[n],np.array(Image.open(here/'tiles'/v['path']).convert('RGB')))
    vertices=np.ones((9,9),int)
    vertices[2:7,2:7]=0
    vertices[2:4,5:7]=1
    masks=[''.join(map(str,vertices[y:y+2,x:x+2].flat)) for y in range(8) for x in range(8)]
    rng=np.random.default_rng(920)
    fills={0:a,15:b}
    preview=[fills[n][rng.integers(3)] if n in fills else tiles[n] for n in (int(m,2) for m in masks)]
    assemble(preview,8).save(here/'preview-8x8.png')
    (here/'preview-masks.json').write_text(json.dumps([masks[i:i+8] for i in range(0,64,8)],indent=2))

if __name__=='__main__':
    for name in sys.argv[1:] or PAIRS:
        build(name)
