"""Render the audited layout from published manifests and count final sprite pixels."""
from pathlib import Path
import json
import csv
import numpy as np
from PIL import Image
from build_props import PACKS
ROOT=Path(__file__).resolve().parent
def read(path):
    return json.loads(path.read_text())
def rgba(path):
    return Image.open(path).convert('RGBA')

def run():
    layout=read(ROOT/'scene/layout.json')
    assert not layout['unsupported_cells']
    scene=Image.new('RGBA',(896,640))
    for cell in layout['cells']:
        if 'pair' in cell:
            folder=ROOT/'terrain_transitions'/cell['pair']/'tiles'
            group,=read(folder/'terrain-bundle.json')['terrains'].values()
            variant,=[v for v in group['variants'] if v['wang']==cell['wang']]
            path=folder/variant['path']
        else:
            path=ROOT/'terrain_base/tiles'/f"{cell['base']}-{cell['variant']}.png"
        tile=rgba(path)
        assert tile.size==(64,64) and tile.getchannel('A').getextrema()==(255,255)
        scene.paste(tile,(64*cell['x'],64*cell['y']))
    y,x=np.indices((256+5*96,4*192))
    grey=np.uint8(120+((x//8+y//8)%2)*45)
    checker=Image.fromarray(grey).convert('RGBA')
    positions={'large':[(97,218),(371,254),(95,621),(265,610)],
               'small':[(48,350),(335,177),(530,175),(688,361),(170,556),(107,439),
                        (377,328),(196,141),(375,418),(56,382),(573,388),(649,556)],
               'roadside':[(586,260),(829,320),(781,442),(460,384),(602,125),(687,459),(390,571),(840,569)]}
    records=[]
    placements=[]
    for kind,labels in PACKS.items():
        folder=ROOT/('props_'+kind)/'pack'
        props=read(folder/'prop-pack.json')['accepted']
        assert [p['label'] for p in props]==labels.split()
        for i,p in enumerate(props):
            path=folder/p['image']
            im=rgba(path)
            xy=positions[kind][i]
            a=np.array(im)
            mask=a[:,:,3]==255
            colors=len(np.unique(a[mask,:3],axis=0))
            key=int(np.count_nonzero(mask & (a[:,:,:3]==[255,0,255]).all(2)))
            assert set(np.unique(a[:,:,3]))=={0,255} and colors<=32 and key==0
            assert p['footprint'] and len(p['anchor_px'])==2
            records.append([str(path.relative_to(ROOT)),colors,int((~mask).sum()),key])
            checker.alpha_composite(im,(192*(i%4)+(192-im.width)//2,
                (0 if kind=='large' else 256 if kind=='small' else 544)+im.height*(i//4)))
            placements.append(dict(label=p['label'],image=str(path.relative_to(ROOT)),anchor_px=p['anchor_px'],at=xy))
    placements.sort(key=lambda p:(p['at'][1],p['at'][0],p['label']))
    for p in placements:
        xy=tuple(a-b for a,b in zip(p['at'],p['anchor_px']))
        scene.alpha_composite(rgba(ROOT/p['image']),xy)
    scene.convert('RGB').save(ROOT/'scene/scene-preview.png')
    previous=Image.open(ROOT/'v1/scene/scene-preview.png').convert('RGB')
    assert previous.size==scene.size
    compare=Image.new('RGB',(scene.width*2,scene.height))
    compare.paste(previous,(0,0))
    compare.paste(scene,(scene.width,0))
    compare.save(ROOT/'compare-v1-v2.png')
    checker.convert('RGB').save(ROOT/'alpha-check.png')
    (ROOT/'scene/placements.json').write_text(json.dumps(placements,indent=2))
    with (ROOT/'pixel-counts.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t')
        writer.writerow(['sprite','opaque_colours','transparent_px','opaque_key_colour_px'])
        writer.writerows(records)
    return records

if __name__=='__main__':
    run()
