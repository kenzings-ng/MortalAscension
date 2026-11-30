"""Rebuild the affected scorched exports and the original saved fixture layouts."""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import terrain
import tile_audit
import verify_batch


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8-sig"))


def refresh():
    records = read("qa/terrain.json")
    by_name = {r["name"]: r for r in records}
    with TemporaryDirectory(dir=Path(__file__).parent) as scratch:
        terrain.R = Path(scratch)
        (terrain.R / 'qa/tests').mkdir(parents=True)
        try:
            terrain.run()
            for r in records:
                if 'scorched' in r['material']:
                    path = ROOT / r['file']
                    path.write_bytes((terrain.R / r['file']).read_bytes())
        finally:
            terrain.R = ROOT
    for fixture in (ROOT / 'qa/tests').glob('*scorched*.json'):
        names = read(fixture)['tiles']
        size = int(len(names) ** .5)
        im = Image.new('RGB', (size*64, size*64))
        for i,name in enumerate(names):
            im.paste(Image.open(ROOT / by_name[name]['file']), (i%size*64, i//size*64))
        im.save(fixture.with_suffix('.png'))
    # Preserve every material choice, corner mask and foot contact of the owner-reviewed scene.
    ground = Image.open(ROOT / 'qa/scene-ground.png').convert('RGB')
    for c in read('qa/layout.json')['cells']:
        if 'scorched' in c['corners']:
            ground.paste(Image.open(ROOT / by_name[c['tile']]['file']), (c['x']*64,c['y']*64))
    ground.save(ROOT / 'qa/scene-ground.png')
    canvas = ground.convert('RGBA')
    for p in read('qa/placements.json'):
        canvas.alpha_composite(Image.open(ROOT / p['file']).convert('RGBA'),p['paste'])
    canvas.convert('RGB').save(ROOT / 'qa/scene.png')
    tile_audit.audit()
    verify_batch.inspect()
    verify_batch.sheet()

if __name__ == '__main__':
    refresh()

