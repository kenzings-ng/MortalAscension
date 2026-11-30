"""Map native terrain from a shared corner lattice, then composite sorted foot contacts."""
import json,random
import cooled_lava
from collections import defaultdict
from pathlib import Path
from PIL import Image
from terrain import R,mats,pairs,dump,lava_grid,lava_deck,grain_grid
def ground():
    data=json.loads((R/'qa/terrain.json').read_text());banks=defaultdict(list);wang={}
    for r in data:
        if 'mask' in r:wang.setdefault((r['material'],r['mask']),[]).append(r)
        else:banks[r['material']].append(r)
    # The road crosses both sides of the map. A complete row of ash separates its north bank from the pool.
    road=[7,7,7,7,6,6,6,6,6,6,6,6,6,5,5]
    pool={1:range(8,11),2:range(7,13),3:range(7,12),4:range(9,12)}
    corners=[]
    for y in range(11):
        row=[]
        for x in range(15):
            t='ash'
            if x in pool.get(y,[]):t='lava'
            if road[x]<=y<=road[x]+1:t='basalt'
            if road[x]+1<y<=([11,11,11,11,11,11,10,10,10,9,9,8,8,8,8][x]):t='scorched'
            row.append(t)
        corners.append(row)
    rng=random.Random(3303);canvas=Image.new('RGB',(896,640));cells=[];shore_history=defaultdict(list)
    pure_lava={(x,y) for y in range(10) for x in range(14) if all(corners[y+v][x+u]=='lava' for v in (0,1) for u in (0,1))}
    reviewed=R/'qa/layout.json'
    previous={(c['x'],c['y']):c['tile'] for c in json.loads(reviewed.read_text())['cells']} if reviewed.exists() else {}
    by_name={r['name']:r for r in data}
    vents=[r for r in banks['lava'] if 'LAVAVENT' in r['name']]
    heat=cooled_lava.select(banks['lava'],14,10,random.Random(4401),pure_lava,
                            vents=[((8,1),vents[0]),((10,3),vents[1])])
    grain={}
    for mat in ('scorched','basalt'):
        active={(x,y) for y in range(10) for x in range(14) if all(corners[y+v][x+u]==mat for u in (0,1) for v in (0,1))}
        grain[mat]=grain_grid(14,10,rng,active)
    for y in range(10):
        for x in range(14):
            cs=[corners[y+v][x+u] for u,v in [(0,0),(1,0),(0,1),(1,1)]]
            materials=set(cs);assert len(materials)<=2,(x,y,cs)
            if len(materials)==1:
                choices=banks[cs[0]]
                if rng.random()>.14:choices=[r for r in choices if r['group']!='Variation']
                if cs[0]=='lava': rec=heat[x,y]
                elif cs[0] in grain:
                    code=grain[cs[0]][y*14+x]
                    rec=choices[code+5] if code else rng.choice([r for r in choices if not any(r.get('edges',[]))])
                else: rec=rng.choice(choices)
            else:
                a,b=next(p for p in pairs if set(p)==materials)
                bits=''.join(str(int(v==b)) for v in cs)
                options=wang[(a+'_'+b,bits)].copy()
                # Keep the terrain RNG stable for placement outside the shoreline.
                random.Random(983+y*14+x).shuffle(options)
                rec=max(options,key=lambda r:min((abs(x-u)+abs(y-v) for u,v in shore_history[r['name']]),default=10000))
                shore_history[rec['name']].append((x,y))
            if 'lava' not in cs and (x,y) in previous:
                rec=by_name[previous[x,y]]
            tile=Image.open(R/rec['file']);canvas.paste(tile,(x*64,y*64))
            cells.append(dict(x=x,y=y,corners=cs,mask=rec.get('mask'),tile=rec['name']))
    canvas.save(R/'qa/scene-ground.png')
    dump(R/'qa/layout.json',dict(size_tiles=[14,10],tile_px=64,order=['TL','TR','BL','BR'],corner_grid=corners,cells=cells))
    return canvas
def compose(props):
    locations={'DEADTREE_A_L':(119,224),'DEADTREE_B_L':(88,456),'DEADTREE_C_L':(359,350),
    'DEADTREE_D_L':(843,486),'DEADTREE_E_L':(132,589),'ROCK_A_M':(466,375),'ROCK_B_M':(671,348),
    'ROCK_D_S':(802,291),'ROCK_F_M':(171,293),'ROCK_G_S':(516,328),
    'STUMP_B_M':(790,607),'DEADGRASS_B_S':(289,252),'DEADGRASS_C_S':(420,563),
    'DEBRIS_A_S':(226,563),'DEBRIS_B_S':(331,137),'DEBRIS_C_S':(430,497),
    'BROKENWALL_A_L':(303,122),'FALLENCOLUMN_A_M':(325,193),'ALTARSTONE_A_M':(58,88),
    'BRAZIER_A_M':(592,385),'PALISADE_A_M':(689,532),'CARTWRECK_A_L':(561,595),'WAYMARKER_A_M':(189,416)}
    canvas=Image.open(R/'qa/scene-ground.png').convert('RGBA')
    placements=[]
    for r in props:
        key=r['name'].split('_ASH_')[1]
        if key not in locations:continue
        x,y=locations[key];ax,ay=r['anchor_px'];placements.append(dict(name=r['name'],file=r['file'],anchor_px=[ax,ay],at=[x,y],paste=[x-ax,y-ay]))
    placements.sort(key=lambda p:(p['at'][1],p['at'][0]))
    for p in placements:canvas.alpha_composite(Image.open(R/p['file']).convert('RGBA'),p['paste'])
    canvas.convert('RGB').save(R/'qa/scene.png');dump(R/'qa/placements.json',placements)
if __name__=='__main__':
    ground()
    compose(json.loads((R/'export/standing/manifest.json').read_text())['assets'])


