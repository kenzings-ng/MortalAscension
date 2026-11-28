"""Render the 16 × 10 crossing from a shared TL TR BL BR corner grid."""
import json
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
ART = ROOT.parent
W, H, TILE = 16, 10, 64
SETS = ('grass_dirt', 'grass_water_v2', 'cobble_grass')
def read(path):
    return json.loads(path.read_text())

def load_atlases():
    atlases = {}
    for name in SETS:
        folder = ART/'terrain_transitions'/name/'tiles'
        terrain, = read(folder/'terrain-bundle.json')['terrains'].values()
        variants = {tuple(v['wang']): Image.open(folder/v['path']).convert('RGB')
                    for v in terrain['variants']}
        assert len(variants) == 16
        atlases[name] = terrain['materials'], variants
    return atlases

def material(x,y):
    if x in (8,9):
        return 'water'
    if y == 6 and (x <= 6 or x >= 11):
        return 'dirt'
    if x == 3 and y < 6:
        return 'cobble' if y < 5 else 'dirt'
    return 'grass'

def lookup(atlases, name, corners):
    materials, tiles = atlases[name]
    mask = tuple(materials.index(c) for c in corners)
    return tiles[mask], ''.join(map(str,mask))

def terrain():
    grid = [[material(x,y) for x in range(W+1)] for y in range(H+1)]
    atlases = load_atlases()
    canvas = Image.new('RGB',(W*TILE,H*TILE))
    records = []
    for y in range(H):
        for x in range(W):
            corners = grid[y][x:x+2] + grid[y+1][x:x+2]
            kinds = set(corners)
            record = dict(x=x,y=y,corners=corners,layers=[])
            if {'dirt','cobble'} <= kinds:
                # A straight branch changes paving halfway down this cell.
                # Both source tiles have the same road shape along the cut.
                assert 'water' not in kinds and 'dirt' not in corners[:2] and 'cobble' not in corners[2:]
                slices = [('cobble_grass','cobble',0,32),('grass_dirt','dirt',32,64)]
            else:
                name = 'grass_water_v2' if 'water' in kinds else 'cobble_grass' if 'cobble' in kinds else 'grass_dirt'
                assert kinds <= set(atlases[name][0]), (x,y,corners)
                slices = [(name,None,0,64)]
            for name, paving, top, bottom in slices:
                projected = [paving if paving and c in ('dirt','cobble') else c for c in corners]
                img,mask = lookup(atlases,name,projected)
                canvas.paste(img.crop((0,top,TILE,bottom)),(x*TILE,y*TILE+top))
                record['layers'].append(dict(atlas=name,mask=mask,rows=[top,bottom]))
            records.append(record)
    return canvas,grid,records

def compose():
    scene,grid,records = terrain()
    assets = read(ROOT/'assets.json')['items']
    library = {k:(ROOT/v['image'],v['anchor_px']) for k,v in assets.items()}
    for pack in ('small','large'):
        folder=ART/'props_forest'/pack/'pack'
        for v in read(folder/'prop-pack.json')['accepted']:
            library[v['label']] = folder/v['image'],v['anchor_px']
    placements = [(f'wood-h-{name}',448+64*i,416) for i,name in enumerate(('left','middle','middle','right'))]
    placements += [
        ('old-oak',96,246),('dark-pine',875,247),('dead-tree',366,595),
        ('tall-reeds',471,193),('short-reeds',612,304),('short-reeds',472,513),('tall-reeds',610,591),
        ('signpost',240,337),('milestone',84,441),('iron-lantern',398,344),
        ('fence-horizontal',795,329),('fence-post',854,329),('fence-vertical',933,524),
        ('broken-cart',802,496),('firewood',874,504)]
    ordered=[]
    for key,x,y in sorted(placements,key=lambda p:p[2]):
        path,(ax,ay)=library[key]
        obj=Image.open(path).convert('RGBA')
        left,top=x-ax,y-ay
        a,b,c,d=obj.getbbox()
        assert 0<=left+a<left+c<=scene.width and 0<=top+b<top+d<=scene.height, key
        scene.paste(obj,(left,top),obj)
        ordered.append(dict(prop=key,anchor_world_px=[x,y]))
    out=ROOT/'scene'
    scene.save(out/'scene-preview.png')
    draw=ImageDraw.Draw(scene)
    for rec in records:
        for layer in rec['layers']:
            x,y=rec['x']*64+2,rec['y']*64+layer['rows'][0]+2
            prefix={'grass_water_v2':'W','grass_dirt':'D','cobble_grass':'C'}[layer['atlas']]
            draw.rectangle((x,y,x+36,y+13), fill='#1c1920')
            draw.text((x+2,y),prefix+layer['mask'],fill='white')
    scene.save(out/'scene-masks.png')
    (out/'layout.json').write_text(json.dumps(dict(grid=grid,tiles=records,placements=ordered),indent=2)+'\n')

if __name__=='__main__':
    compose()
