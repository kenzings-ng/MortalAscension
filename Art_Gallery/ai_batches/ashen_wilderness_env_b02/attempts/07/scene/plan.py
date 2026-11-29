"""Audit the four-material layout before rendering. Origin is the upper-left corner."""
import json
import random
from pathlib import Path

PAIRS = ('ash_scorched', 'ash_lava', 'basalt_ash', 'basalt_scorched')

def material(x, y):
    road = (7, 7, 7, 8, 8, 8, 7, 7, 6, 6, 6)[y]
    if road <= x <= road + 1:
        return 'basalt'
    if x > road + 1:
        if y in (5, 6) and x >= road + 2:
            return 'basalt'
        return 'scorched' if x < 13 or y in (4, 5, 6, 7) else 'ash'
    if ((x-3.1)/2.05)**2 + ((y-4.4)/2.3)**2 < 1:
        return 'lava'
    return 'ash'

def build():
    grid = [[material(x,y) for x in range(15)] for y in range(11)]
    cells, invalid = [], []
    rng=random.Random(6217)
    bags={}
    for y in range(10):
        for x in range(14):
            corners = grid[y][x:x+2] + grid[y+1][x:x+2]
            kinds = set(corners)
            record = dict(x=x, y=y, corners=corners)
            if len(kinds) == 1:
                bag=bags.setdefault(corners[0],[])
                if not bag:
                    bag.extend(rng.sample([1,2,3],3))
                record.update(base=corners[0], variant=bag.pop())
            else:
                pair = next((p for p in PAIRS if set(p.split('_'))==kinds), None)
                if pair is None:
                    invalid.append(record)
                else:
                    record.update(pair=pair, wang=[pair.split('_').index(c) for c in corners])
            cells.append(record)
    return dict(tile_px=64, size_tiles=[14,10], origin='upper-left', camera=dict(pitch=-45,yaw=45),
                render_order='terrain then ascending prop anchor y', corner_grid=grid,
                cells=cells, unsupported_cells=invalid)

if __name__ == '__main__':
    out = build()
    Path(__file__).with_name('layout.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(cells=len(out['cells']),unsupported_cells=out['unsupported_cells'],
                          pair_counts={p:sum(c.get('pair')==p for c in out['cells']) for p in PAIRS})))
    raise SystemExit(bool(out['unsupported_cells']))
