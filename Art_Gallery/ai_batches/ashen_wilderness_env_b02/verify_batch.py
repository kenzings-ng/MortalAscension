"""Audit final PNGs against their manifests, raw source hashes, and shared corner grid."""
import hashlib
import json
import re
import numpy as np
from terrain_transitions.build import distance
from pathlib import Path

from PIL import Image
from qa_scene import run
from build_props import PACKS
from terrain_transitions.build import PAIRS

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text())


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pixels(path):
    return Image.open(ROOT / path).convert('RGBA')


def audit():
    records = run()
    counts = dict(base=0, wang=0, props=len(records))
    manifests = {}
    colours = {}
    joins = {}
    sources = {}
    for kind in ['terrain_base', *['props_' + pack for pack in PACKS]]:
        original = read(f'{kind}/source/provenance.json')
        assert digest(original['copy']) == original['sha256']
        assert original['source'].startswith('$CODEX_HOME/generated_images/')
        sources[kind] = original
    for group in ['terrain_base', *['terrain_transitions/' + pair for pair in PAIRS]]:
        folder = Path(group) / 'tiles'
        manifest = folder / 'terrain-bundle.json'
        doc = read(manifest)
        assert doc['qc']['passed'] and doc['qa']['status'] == 'pass'
        manifests[str(manifest)] = doc['qa']['checks']
        for name, terrain in doc['terrains'].items():
            variants = terrain['variants']
            for item in variants:
                path = folder / item['path']
                im = pixels(path)
                assert im.size == (64, 64) and im.getchannel('A').getextrema() == (255, 255)
                colours[str(path)] = len(im.getcolors(4096))
            if group == 'terrain_base':
                counts['base'] += len(variants)
                assert len(variants) == 3
                assert all(colours[str(folder / v['path'])] == 5 for v in variants)
                assert not terrain['cross_variant_seams']['not_continuous']
            else:
                counts['wang'] += len(variants)
                assert [v['wang'] for v in variants] == [
                    list(map(int, format(n, '04b'))) for n in range(16)]
                for index, mat in zip([0, 15], group.split('/')[-1].split('_')):
                    assert pixels(folder / variants[index]['path']).tobytes() == pixels(
                        f'terrain_base/tiles/{mat}-1.png').tobytes()
                joins[group] = terrain['wang_seams']
                assert joins[group] == dict(legal_joins=128, failed=[])
    for pack in PACKS:
        folder = Path('props_' + pack) / 'pack'
        manifest = folder / 'prop-pack.json'
        doc = read(manifest)
        assert doc['qa']['status'] == 'pass' and not doc['rejected']
        manifests[str(manifest)] = doc['qa']['checks']
        for item in doc['accepted']:
            path = folder / item['image']
            assert digest(path) == item['sha256']
            assert pixels(path).size == ((192,256) if pack == 'large' else (96,96))
    assert counts == dict(base=12, wang=64, props=24)
    layout = read('scene/layout.json')
    assert not layout['unsupported_cells']
    grid = layout['corner_grid']
    assert {(c['x'], c['y']) for c in layout['cells']} == {(x,y) for x in range(14) for y in range(10)}
    for cell in layout['cells']:
        x,y = cell['x'],cell['y']
        corners = grid[y][x:x+2] + grid[y+1][x:x+2]
        assert corners == cell['corners']
        if 'pair' in cell:
            assert [cell['pair'].split('_')[bit] for bit in cell['wang']] == corners
        else:
            assert corners == [cell['base']] * 4
    assert not any(re.search(r'_1[0-9]{3}$', p.stem) for p in ROOT.rglob('*'))
    mean_y={}
    for name in ('ash','basalt'):
        rgb=np.asarray([np.asarray(pixels(f'terrain_base/tiles/{name}-{i}.png'))[:,:,:3] for i in (1,2,3)])/255.
        linear=np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4)
        mean_y[name]=float((linear @ [.2126,.7152,.0722]).mean())
    reduction=1-mean_y['basalt']/mean_y['ash']
    assert reduction>=.20
    lava={(c['x'],c['y']):c['variant'] for c in layout['cells'] if c.get('base')=='lava'}
    assert set(lava.values())=={1,2,3}
    assert all(v!=lava.get((x+1,y)) and v!=lava.get((x,y+1)) for (x,y),v in lava.items())
    for n in range(1,15):
        d=distance(list(map(int,f'{n:04b}')))
        im=np.asarray(pixels(f'terrain_transitions/ash_lava/tiles/ash-lava-{n+1}.png'))[:,:,:3]
        assert (im[(d>0)&(d<=3.2)]==[25,22,30]).all()
        assert (im[(d>3.2)&(d<=4.35)]==[251,194,104]).all()
    compare=pixels('compare-v1-v2.png')
    for i,path in enumerate(['v1/scene/scene-preview.png','scene/scene-preview.png']):
        assert compare.crop((896*i,0,896*(i+1),640)).tobytes()==pixels(path).tobytes()
    history={str(f.relative_to(ROOT)):[line for line in f.read_text().splitlines()
             if line.startswith(('error:', '- '))] for f in sorted((ROOT/'logs').glob('*.txt')) if 'QC failed' in f.read_text()}
    for f in sorted((ROOT/'logs').glob('verification*.txt')):
        if 'AssertionError' in f.read_text():
            history[str(f.relative_to(ROOT))]=f.read_text().splitlines()
    result = dict(status='pass',generated=counts,source_originals=sources,
                  manifest_checks=manifests,wang_seams=joins,endpoint_matches=8,
                  terrain_colours=colours,prop_pixel_counts='pixel-counts.tsv',
                  prop_alpha='binary; each sprite contains transparency; zero opaque key pixels',
                  scene=dict(size_tiles=[14,10],cells=140,unsupported_cells=[],placements=len(records)),
                  visual_review=['terrain previews','all props on checkerboard','composed scene'],
                  limitations=['Gameplay collision for the suggested footprints has not been playtested.'],
                  history=history,linear_srgb_mean_luminance=mean_y,basalt_darker_fraction=reduction,
                  lava_scene_variants=list(lava.values()),lava_rim_masks_verified=14)
    (ROOT / 'qa.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(counts))


if __name__ == '__main__':
    audit()
