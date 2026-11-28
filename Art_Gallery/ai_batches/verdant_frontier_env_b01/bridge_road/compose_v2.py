"""Render the 16 × 10 crossing from a shared TL TR BL BR corner grid."""
import json
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
ART = ROOT.parent
W, H, TILE = 16, 10, 64
SETS = ('grass_dirt', 'grass_water_v2', 'cobble_grass', 'cobble_dirt')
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
    # A one-vertex dirt shoulder keeps the paving and grass apart at the junction.
    if 2 <= x <= 4 and y < 6:
        return 'cobble' if x == 3 and y < 5 else 'dirt'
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
            if len(kinds) > 2:
                raise ValueError(f"Tile ({x}, {y}) has {len(kinds)} materials in TL TR BL BR: {corners}. Add a buffer vertex to the corner grid.")
            name = next((key for key, (materials, _) in atlases.items()
                         if kinds.issubset(materials)), None)
            if name is None:
                raise ValueError(f"Tile ({x}, {y}) has no Wang atlas for {corners}.")
            img, mask = lookup(atlases, name, corners)
            canvas.paste(img, (x*TILE, y*TILE))
            records.append(dict(x=x, y=y, corners=corners, atlas=name, mask=mask))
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
    out=ROOT/'scene_v2'
    out.mkdir(exist_ok=True)
    scene.save(out/'scene-preview.png')
    # Compare identical world coordinates around the sign and the T intersection.
    box = (96, 224, 320, 432)
    before = Image.open(ROOT/'scene/scene-preview.png').convert('RGB').crop(box)
    after = scene.crop(box)
    comparison = Image.new('RGB', (2*before.width, before.height))
    comparison.paste(before)
    comparison.paste(after, (before.width, 0))
    comparison.resize((comparison.width*3, comparison.height*3),
                      Image.Resampling.NEAREST).save(out/'junction-compare.png')

    draw = ImageDraw.Draw(scene)
    for rec in records:
        x, y = rec['x']*TILE + 2, rec['y']*TILE + 2
        pair = rec['atlas'].removesuffix('_v2').replace('_', '/')
        label = pair + '\n' + rec['mask']
        bounds = draw.multiline_textbbox((x+1,y),label,spacing=1)
        draw.rectangle((x,y,bounds[2]+1,bounds[3]+1),fill='#1c1920')
        draw.multiline_text((x+1,y),label,fill='white',spacing=1)
    scene.save(out/'scene-masks.png')
    (out/'layout.json').write_text(json.dumps(dict(grid=grid,tiles=records,placements=ordered),indent=2)+'\n')

if __name__=='__main__':
    compose()
