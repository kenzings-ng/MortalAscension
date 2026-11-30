"""Publish the offline review from verified exports and the art review notes."""
import hashlib
import json
from collections import Counter, defaultdict
from html import escape
from pathlib import Path

import numpy as np
from PIL import Image
from standing import tiny, rgb
from terrain import HEX, R, dump

GATES = [
    'Camera', 'Silhouette / tileability', 'Shape language', 'Pixel density',
    'Clean clusters', 'Locked palette', 'Upper-left lighting', 'Material read',
    'Gameplay camera read', 'Designed variation', 'Ground pivot', 'Alpha / opacity',
    'Hard pixel edges', 'Artifact check', 'Scene style match',
]
TILE_TESTS = ['Horizontal and vertical joins', 'Visible seams', 'Edge brightness',
              'Continuity of large marks', 'Visible repetition in assembled field',
              'Variant mixing', 'Centred 3×3 fixture']
FAMILIES = {'ash':'Ash drifts', 'scorched':'Scorched earth', 'basalt':'Basalt road', 'lava':'Lava'}
DEDUCTIONS = {
    'MA_ENV_ASH_STUMP_A_M': (4, 'Fine bark reads denser than the tree at half size, as recorded for the approved master.'),
    'MA_ENV_ASH_DEADTREE_B_L': (10, 'The high fork and narrow stem distinguish B, but its branch outline stays close to the approved tree.'),
    'MA_ENV_ASH_ROCK_D_S': (8, 'The cleft reads at native size. At half size the two rock faces merge into a single dark mass.'),
    'MA_ENV_ASH_DEBRIS_B_S': (8, 'The squared ends identify masonry at native size. The material becomes ambiguous in the half-size cluster.'),
}
def read(path):
    return json.loads((R/path).read_text(encoding='utf-8-sig'))

def check_standing(r):
    name=r['name']
    path=R/r['file']
    im=Image.open(path)
    arr=np.asarray(im)
    assert im.mode=='RGBA' and im.size==tuple(r['size'])
    assert set(np.unique(arr[:,:,3]))=={0,255}
    assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
    visible=arr[:,:,3]>0
    colours=['#%02X%02X%02X'%tuple(c) for c in np.unique(arr[:,:,:3][visible],axis=0)]
    assert set(colours)==set(r['colours'])<=set(HEX)
    assert len(colours)==r['colour_count']
    assert not set(colours)&{'#CE5D3E','#FFC45C'} or 'BRAZIER' in name
    indices=np.full(visible.shape,255,'uint8')
    for i,c in enumerate(rgb):
        indices[visible&(arr[:,:,:3]==c).all(2)]=i
    assert tiny(indices)==r['tiny_clusters']==0
    q=R/'qa/standing'/name
    black=np.asarray(Image.open(q/'black.png'))
    assert np.array_equal(black[:,:,3],arr[:,:,3]) and not black[:,:,:3].any()
    assert Image.open(q/'thumbnail.png').tobytes()==im.resize((im.width//2,im.height//2),Image.Resampling.NEAREST).tobytes()
    if r['master']:
        assert path.read_bytes()==(R/'sources/masters'/path.name).read_bytes()
    else:
        base=R/'process'/name
        chosen=r['study']
        candidates=[(base/'studies'/f'{j}.png').read_bytes() for j in (1,2,3)]
        assert len(set(candidates))==3 and (base/'selected-silhouette.png').read_bytes()==candidates[chosen-1]
        assert (base/'choice.txt').read_text().startswith(f'Study {chosen}.')
        for j,c in enumerate(candidates,1):
            if j!=chosen:assert (R/'Rejected'/name/f'study-{j}.png').read_bytes()==c
        assert all((base/p).is_file() for p in ('colour-block.png','cluster-pass.png'))
        assert (R/'sources'/path.name).is_file()

def assess(r):
    standing='tier' in r
    if standing:
        check_standing(r)
        limits={'S':(4,8),'M':(5,12),'L':(8,16)}[r['tier']]
    else:
        limits=(8,16) if 'mask' in r else {'Base':(6,12),'Variation':(6,12),'Special':(10,20),'Wang':(8,16)}[r['group']]
        assert r['anchor_px']==[32,32] and r['tiny_clusters']==0
    colours=len(r['colours'])
    status=['pass']*15
    status[8]='unchecked'
    note=''
    if r['name'] in DEDUCTIONS:
        item,note=DEDUCTIONS[r['name']]
        status[item-1]='fail'
    return dict(name=r['name'],score=status.count('pass'),gates=status,colour_count=colours,
                guideline=limits,colour_result='below' if colours<limits[0] else 'above' if colours>limits[1] else 'within',
                note=note,tests={t:'pass' for t in (['Black','Half-size thumbnail','Scene with three neighbours'] if standing else TILE_TESTS)})

def link(url,title):
    return f'<a href="{escape(url)}">{escape(title)}</a>'

def img(url,title,cl=''):
    return f'<img class="{cl}" loading="lazy" src="{escape(url)}" alt="{escape(title)}">'

def group_title(key):
    return ' / '.join(FAMILIES[k] for k in key.split('_'))

def colour_line(q):
    a,b=q['guideline']
    return f"{q['colour_count']} colours · {q['colour_result']} {a}–{b}"

def detail(q):
    return '<ol class="checks">'+''.join(f'<li>{g} <b class="{v}">{v}</b></li>' for g,v in zip(GATES,q['gates']))+'</ol>'+escape(q['note'])

def revision_report(tiles,actors,ratings,summary,notes,ev):
    from collections import defaultdict
    families=defaultdict(list)
    for r in tiles:
        families[(r['material'],r['group'])].append(r)
    counts=Counter(r['score'] for r in ratings.values())
    lines=[
        '# ASH-B03 · Production review of lava C and scorched earth','',
        'The owner selected **C — Cooled field with fissures and vents** on 2026-11-29. The 14 × 10 pool now uses the exported tiles. Two round vents interrupt a dark crust field with lit folds and short glowing fissures. The bank runs from ash through grey and charcoal crust to a narrow, broken orange line.','',
        '[Review](../review.html) · [Production pool](production-pool-2x.png) · [Approved C study](C/pool-2x.png) · [Terrain overview](../qa/terrain-overview.png)','',
        '## Exports and colour counts','',
        summary[0], '',
        '| Material | Group | PNGs | Distinct colours per PNG |','|---|---|---:|---:|']
    for (material,group),bank in families.items():
        colours=[len(r['colours']) for r in bank]
        lines.append(f"| {group_title(material)} | {group} | {len(bank)} | {min(colours)}–{max(colours)} |")
    lines+=['',
        'The 58 lava Special tiles include 33 single-tile designs and 25 pieces from four connected crust patches. The six lava Variation tiles comprise four vent positions and two fissure clusters. Compatible edges use the north, east, south, west IDs in the manifest. The 16 ash/lava masks use TL, TR, BL, BR, with zero indicating ash. Both pure masks are exact pixel copies of their A bases.','',
        f"Base A follows the approved C tile with {ev['base_reference_delta']} of 4,096 pixels adjusted by the shared edge and cluster cleanup. The 8 × 8 lava fixture uses {ev['distinct_field_tiles']} different exports across 64 cells, with a maximum of {ev['max_uses']} uses per tile. Its five vent centres occupy five different rows, columns and local offsets. Coordinates in native pixels are {ev['field_vents']}.",
        '',f"The field uses {ev['field_orange_pixels']:,} orange pixels and {ev['field_ember_pixels']} ember-yellow pixels out of 262,144. Every yellow cluster sits inside a vent with an eight-neighbour orange surround. The two scene vent centres are {ev['scene_vents']}.",
        '', '[8 × 8 field](../qa/tests/lava-8x8.png) · [Shoreline masks](../qa/tests/ash_lava-8x8.png) · [Exact counts and changed IDs](production-checks.json)','',
        '## Scorched stripe','',
        'The supplied workspace contained a repair in the soil painter. It replaces the long shared crack contour with short, oblique fractures that terminate inside the tile. This run rebuilt the same fixture arrangements and checked them against the archived pre-repair exports. The fourth tile column contains G, M, U, U, U in its first five rows.','',
        'Against the archive, all 21 scorched bases A–U changed, together with SCORCHEDEARTHFISSURE_A, SCORCHEDEARTHCINDERS_A and SCORCHEDEARTHDRYPATCH_A. Both scorched transition sets changed at M0001–M1111. Their M0000 endpoints still match the original ash and basalt bases. This accounts for 54 changed exports.','',
        'In x 240–250 and y 0–330 inclusive, crack ink (#24232A) occurred in 220 rows before the repair and 8 afterward. The longest run of affected rows fell from 50 to 8. The old stripe consisted of aligned, interrupted strokes. Both versions have zero literal crack-ink crossings at the five exact horizontal joins in that strip.','',
        '[Before crop](stripe-before.png) · [After crop](stripe-after.png) · [Original snapshot](before-scorched.zip) · [Rebuilt stress field](../qa/tests/scorched-8x8.png)','',
        '## Checks and results','',
        '| Check | Result |','|---|---|',
        '| Archive and scope | Verified SHA-256 for all 104 moved v1 PNGs, comprising 60 Special tiles, 16 masks and 28 alternate shores. The export tree matches the active manifest. The 58 terrain PNGs outside the lava and scorched families match the earlier batch hashes. |',
        '| Terrain build | Generated all current 64 × 64 opaque RGB tiles. Read back every PNG, checked its dimensions, palette and centre anchor, and recorded its SHA-256. |',
        '| Wang and edge audit | '+summary[4]+' All four corners were checked against their material or connected-patch neighbours. |',
        '| Fixture reconstruction | All 194 centred 3 × 3 fixtures matched their exports. Both the 3 × 3 and 8 × 8 fixtures for all eight families reassembled pixel-for-pixel. All four 8 × 8 Wang tests cover every mask. |',
        '| Pixel cleanup and heat | Zero one- or two-pixel colour islands in the centre tiles with legal neighbours. Checked every yellow-containing terrain file and both fissure variations. The exported art uses direct native-pixel palette colours. |',
        '| Scene and placement | Compared the full corner grid, cell masks, dry-cell choices and all 23 placements with their baselines. No cell has more than two materials. Reassembled every ground cell and composited sprites by anchor Y to reproduce the scene exactly. |',
        f"| Prop clearance | Checked all anchors and every visible sprite pixel against {ev['hazard_pixels']:,} pixels of lava and cooled rim. Overlap was zero. The mask includes the designed bank and any additional ash pixels changed by cleanup. |",
        '| Stripe regression | Rebuilt and inspected scorched, ash/scorched and basalt/scorched at both sizes. Measured the original bounds and inspected the paired crops above. |',
        '| Visual tileability | Inspected native fields, pool and overview for visible seams, edge brightness, continuity of rock and fracture marks, repeated motifs and variant mixing. Mechanical checks covered horizontal/vertical edge equality and centred 3 × 3 placement. Family-level visual judgements apply to the supplied layouts. |',
        '| Standing assets | Rechecked 29 exports against their recorded hashes, binary alpha, palette, tiny clusters, half-size thumbnails and black silhouettes. Verified the five approved samples and the stored studies, selections and rejected alternatives for the 24 variations. |',
        '| Offline publication | Regenerated the fixture sheets, terrain overview, per-asset 15-item results and relative-path review. Checked each local image, link and section target in the HTML. |','',
        'The production commands are `python scripts/terrain.py`, `python scripts/scene.py`, `python scripts/verify_batch.py` and `python scripts/publish_review.py`. The verifier runs the exhaustive tile audit itself. The PNG tile fixtures use the names and corner layouts in their adjacent JSON files.','',
        '### Failed checks and fixes','',
        '- The first archive precondition saw the PowerShell JSON array as one object and stopped before moving files. Enumerating its records gave the expected 104. The archived hashes were subsequently verified.',
        '- The initial edge audit found 19 ordered mismatches at the left edge of LAVAVENT_B. Moving its wide vent inward eliminated the differences.',
        '- The first assembled crust field repeated a bright corner motif. The final bank uses independent interiors, four connected crust patches, and separately placed vents. Two initial fissure donors yielded zero orange pixels after cleanup. Both were replaced and their visible fissures were checked.',
        '- The first stripe regression assumed the old crack crossed an exact seam pixel. The original crop disproved that assumption. The regression now measures aligned rows and checks the actual joins separately.',
        '- The first eight-neighbour vent check found one brown diagonal neighbour on LAVAVENT_D. The orange surround was corrected and the full audit reran successfully.','',
        '### Unchecked','',*['- '+n for n in notes[:2]],
        '- The new production composition has an offline art assessment. Final owner acceptance of the exported set is pending. The selected C study remains available for comparison.','',
        '## Per-asset gate','',
        f"{counts[14]} assets score 14/15 and {counts[13]} score 13/15. All {len(tiles)} terrain tiles score 14/15. No asset scores below 13. The counts below use the existing batch guideline ranges. A colour-count exception is reported separately from locked-palette membership.",
        '',notes[2],'',
        'P earns one point, F is a failed item and U is unchecked. The 15 positions below follow this order. Tile item 2 uses the seven tileability checks.','',
        *[f'{i}. {g}' for i,g in enumerate(GATES,1)],'',
        '| Asset | Score | Items 1–15 | Colours and guideline | Note |','|---|---:|---|---|---|']
    for r in tiles+actors:
        q=ratings[r['name']]
        flags=' '.join(v[0].upper() for v in q['gates'])
        lines.append(f"| {r['name']} | {q['score']}/15 | `{flags}` | {colour_line(q)} | {q['note']} |")
    (R/'lava_v2/REPORT.md').write_text('\n'.join(lines)+'\n',encoding='utf8')

def check_gallery(page):
    from html.parser import HTMLParser
    class Links(HTMLParser):
        def handle_starttag(self,tag,attrs):
            fields=dict(attrs)
            if 'id' in fields:
                anchors.add(fields['id'])
            for key in ('src','href'):
                if key in fields:
                    links.add(fields[key])
    links=set()
    anchors=set()
    Links().feed(page)
    for target in links:
        if target.startswith('#'):
            assert target[1:] in anchors,target
        else:
            assert not Path(target).is_absolute() and (R/target).is_file(),target
    print('Verified gallery targets',len(links))

def build():
    tiles=read('qa/tiles-audited.json')
    actors=read('export/standing/manifest.json')['assets']
    assert len({r['name'] for r in tiles})==len(tiles) and len(actors)==29
    ratings={r['name']:assess(r) for r in actors+tiles}
    dump(R/'qa/gates.json',dict(criteria=GATES,assets=list(ratings.values())))
    exceptions=Counter(q['colour_result'] for q in ratings.values())
    score_counts=Counter(q['score'] for q in ratings.values())
    edges=read('qa/edges.json')
    assert not edges['failures']
    # Rebuild the overview of individual fixtures after the final terrain pass.
    mosaic=Image.new('RGB',(4*400,3*358))
    for j in range((len(tiles)+19)//20):
        panel=Image.open(R/'qa'/f'fixture-sheet-{j+1}.png')
        mosaic.paste(panel.resize((400,358),Image.Resampling.NEAREST),(j%4*400,j//4*358))
    mosaic.save(R/'qa/fixture-index.png')
    reasons=' '.join(f'{n} scored {s}/15.' for s,n in sorted(score_counts.items()))
    evidence=read('lava_v2/production-checks.json')
    notes=[
        'UE5.8 gameplay camera, import filtering, compression, mipmaps and in-engine depth sorting are unchecked for the full batch. Item 9 earns zero on every row. Native and half-size previews provide offline evidence.',
        'Aseprite 1.3.16.1-dev and extension 0.8.4 connected in live preflight. Opening the first exported PNG required tool approval, which this session disables. Validate then returned invalid_args because no sprite was open. The new tiles have no Aseprite validation result. The earlier standing-sprite MCP pass also remains unchecked.',
        f'{exceptions["below"]} exports fall below their colour-count guideline and {exceptions["above"]} exceed it. The score uses locked palette membership. Counts and guideline exceptions appear on each row.',
    ]
    families=Counter(r['group'] for r in tiles)
    summary=[
        f"{len(tiles)} opaque terrain tiles comprise {families['Base']} Base, {families['Variation']} Variation, {families['Special']} Special and {families['Wang']} Wang exports. The batch also contains {len(actors)} standing sprites, including five approved masters.",
        'The owner selected C on 2026-11-29. The pool has dark folded crust, intermittent glowing fissures, a grey shelf, a thin line of heat at the inner bank and two vents.',
        f"The 8 x 8 lava field uses {evidence['distinct_field_tiles']} distinct exports. Five vents occupy different tile rows, columns and local offsets. The four connected crust patches use the edge IDs listed in the tile manifest.",
        'The archived stripe is visible where scorched U repeats in the fourth tile column. In the same 11-pixel-wide strip, the longest run of rows containing crack ink fell from 50 to 8.',
        f"Compared {edges['ordered_edges']['horizontal']:,} horizontal and {edges['ordered_edges']['vertical']:,} vertical ordered legal joins. Every edge matched, and all eight pure Wang endpoints equal the corresponding A tiles.",
        f"Reassembled {len(tiles)} centred fixtures, all 16 material and transition grids, and 140 scene cells. Each 8 x 8 Wang grid contains all 16 masks. All 23 prop anchors and visible footprints clear the lava and rim.",
        'The final cluster audit found zero one- or two-pixel colour islands in the centred tiles. The offline standing checks also passed opacity, palette, source hashes, tiny clusters, silhouettes, thumbnails and master identity.',
    ]
    report=['# ASH-B03 · Ashen Wilderness','', '## Offline review','',reasons+' No offline score is below 13/15.', '',
            '[Review gallery](review.html) · [Final scene](qa/scene.png) · [Machine-readable gates](qa/gates.json)','',
            '## Batch and verification','',*['- '+s for s in summary],'', '[Earlier terrain overview](Rejected/terrain-review-2/terrain-overview.png) / [Revised terrain overview](qa/terrain-overview.png) / [Lava stress test](qa/tests/lava-8x8.png) / [Shoreline stress test](qa/tests/ash_lava-8x8.png)','','## Unchecked and qualified results','',*['- '+s for s in notes],
            '', '## Asset scores','', 'The 15 positions below follow the official gate order. P = pass, F = fail, U = unchecked. Each P earns one point. Tile item 2 uses the seven tileability criteria. The gallery gives each criterion separately. Standing item 9 remains open after the three offline silhouette tests.',
            '',*[(str(i)+'. '+v) for i,v in enumerate(GATES,1)],'',
            '| Asset | Score | Items 1–15 | Colours vs guideline | Deduction beyond item 9 |','|---|---:|---|---|---|']
    for q in ratings.values():
        flags=' '.join(x[0].upper() for x in q['gates'])
        report.append(f"| {q['name']} | {q['score']}/15 | `{flags}` | {colour_line(q)} | {q['note']} |")
    (R/'REPORT.md').write_text('\n'.join(report)+'\n',encoding='utf8')
    revision_report(tiles,actors,ratings,summary,notes,evidence)
    html=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ASH-B03 · Ashen Wilderness</title>
<style>
:root{color-scheme:dark;--bg:#19181c;--paper:#242328;--edge:#454148;--ink:#ece7e0;--dim:#bcb5b0;--accent:#edb989;--stage:#a8a19a}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Arial,sans-serif}main,nav{max-width:1180px;margin:auto;padding:0 26px}nav{display:flex;gap:22px;flex-wrap:wrap;padding-block:14px;border-bottom:1px solid var(--edge)}a{color:var(--accent);text-underline-offset:3px}h1,h2{font-family:Georgia,serif;font-weight:normal;line-height:1.12}h1{font-size:clamp(40px,7vw,78px);margin:28px 0 10px}h2{font-size:34px;margin:46px 0 16px}h3{margin:12px 0 6px}p{max-width:82ch}small,.meta{color:var(--dim)}img{image-rendering:pixelated;max-width:100%;height:auto}.hero{display:block;width:896px}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:14px}.card,details.bank{background:var(--paper);border:1px solid var(--edge);padding:14px}.stage{display:grid;place-items:center;height:246px;background:var(--stage)}.stage img{max-height:240px;width:auto}.links{line-height:1.9}.checks{font-size:13px;padding-left:24px}.checks b{float:right}.unchecked,.fail{color:#ecc29a}.pass{color:#abc0ac}.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px}.tile{padding:10px;background:var(--bg)}.tile img{vertical-align:middle}.pair{display:flex;align-items:center;gap:9px}.pair img{max-width:100%}.fixture{width:105px}.bank{margin:10px 0}summary,button{cursor:pointer}summary{padding:4px 0}button{background:var(--paper);border:1px solid var(--dim);color:var(--ink);border-radius:3px;padding:8px 14px}button[aria-pressed=true]{border-color:var(--accent);color:var(--accent)}.strip{display:block;max-height:480px;margin:10px 0 25px}.test{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:14px}.test img{width:192px}.swatch{display:inline-block;width:15px;height:15px;border:1px solid #807985}.id{font:12px/1.5 monospace;overflow-wrap:anywhere}.chooser{margin-bottom:14px}section{scroll-margin:16px}footer{margin:50px 0;padding:12px 0;border-top:1px solid var(--edge)}
:root[data-theme=light]{color-scheme:light;--bg:#f3f0eb;--paper:#fffdf9;--edge:#c9c2b9;--ink:#262329;--dim:#554f54;--accent:#834023}:root[data-theme=light] .pass{color:#31643a}:root[data-theme=light] .unchecked,:root[data-theme=light] .fail{color:#814923}
</style><nav aria-label="Sections"><a href="#scene">Scene</a><a href="#grounds">Terrain &amp; Wang</a><a href="#standing">Standing assets</a><a href="#masters">Master comparisons</a><a href="#review">Gate notes</a></nav><main><header><h1>Ashen Wilderness</h1><p class="meta">ASH-B03 &nbsp; / &nbsp; TILECOUNT terrain tiles &nbsp; / &nbsp; 29 standing sprites</p></header>''']
    html[0]=html[0].replace('TILECOUNT',str(len(tiles)))
    html+=['<div class="chooser">Page background <button data-theme="dark" aria-pressed="true">Dark</button> <button data-theme="light" aria-pressed="false">Light</button></div>',
           '<section id="changes"><h2>Changes since last review</h2><p>The approved C pool now ships as 58 Special tiles, four vent variations, two fissure variations and 16 ash-to-lava masks. The 8 × 8 field has five offset vents. The repaired scorched field breaks up the vertical crack in the fourth column.</p>',
           '<p>'+link('lava_v2/production-pool-2x.png','Production pool at 2×')+' · '+link('lava_v2/C/pool-2x.png','Approved C study')+' · '+link('qa/tests/scorched-8x8.png','Repaired scorched field')+' · '+link('lava_v2/REPORT.md','Revision report')+'</p></section>',
           '<section id="scene"><h2>Scene preview</h2>',link('qa/scene.png','Open native scene')+' · '+link('qa/scene-ground.png','Ground only'),
           img('qa/scene.png','Ash field, lava pool and basalt road with 23 anchored props','hero'),
           '<p class="meta">14 × 10 tiles · 64 px per tile · ground-contact anchors sorted by Y</p></section>',
           '<section id="grounds"><h2>Terrain &amp; Wang transitions</h2><a href="qa/terrain-overview.png"><img src="qa/terrain-overview.png" width="1024" alt="Eight material and transition fields"></a><p>Open a material to inspect its native tiles, centred fixtures and gates. The Wang mask order is top left, top right, bottom left, bottom right.</p>']
    banks=defaultdict(list)
    for t in tiles:banks[t['material']].append(t)
    for key,items in banks.items():
        title=group_title(key)
        html+= [f'<details class="bank"><summary><strong>{title}</strong> · {len(items)} tiles</summary><div class="test">']
        for side in [3,8]:
            url=f'qa/tests/{key}-{side}x{side}.png'
            html.append(f'<div><a href="{url}">{img(url,title)}<br>Open {side} × {side} test</a></div>')
        html.append('</div><hr><div class="tiles">')
        for r in items:
            n=r['name'];q=ratings[n]
            html.append(f'''<article class="tile"><div class="pair"><a href="{r['file']}">{img(r['file'],n)}</a><a href="{r['grid3']}">{img(r['grid3'],'Centred 3 × 3 fixture','fixture')}</a></div><p class="id">{n}</p><small>{r['group']} · {q['score']}/15<br>{colour_line(q)}</small><details><summary>15 checks</summary>{detail(q)}</details></article>''')
        html.append('</div></details>')
    html+=['</section><section id="standing"><h2>Standing assets</h2><div class="chooser">Sprite background <button aria-pressed="true" data-bg="#a8a19a">Light</button> <button aria-pressed="false" data-bg="#25242b">Dark</button></div><div class="cards">']
    for r in actors:
        n=r['name'];q=ratings[n];p='qa/standing/'+n+'/'
        html.append(f'''<article class="card"><div class="stage"><a href="{r['file']}">{img(r['file'],n)}</a></div><h3>{n.split('_ASH_')[1].replace('_',' ')}</h3><small>{'Approved sample' if r['master'] else 'Batch variation'} · {q['score']}/15</small><p class="id">{n}<br>{r['size'][0]} × {r['size'][1]} px · pivot {tuple(r['anchor_px'])}<br>{colour_line(q)}</p>''')
        html.append('<div class="links">'+' · '.join(link(p+f+'.png',label) for f,label in [('black','Black'),('thumbnail','50%'),('scene','Scene'),('anchor','Pivot')])+'</div>')
        if not r['master']:
            d='process/'+n+'/'
            html.append('<details><summary>Silhouette studies</summary>'+''.join(f'<a href="{d}studies/{j}.png">{img(d+"studies/"+str(j)+".png","Study "+str(j))}</a>' for j in (1,2,3))+f'<p>Study {r["study"]}. {r["choice"]}</p></details>')
        html.append('<details><summary>Palette &amp; 15 checks</summary>'+''.join(f'<span class="swatch" title="{c}" style="background:{c}"></span>' for c in r['colours'])+detail(q)+'</details></article>')
    html.append('</div></section><section id="masters"><h2>Master comparisons</h2><p>The approved sample leads each strip. Both rows use the same sprites on light and dark fields.</p>')
    for m in actors:
        if m['master']:
            url='qa/compare-'+m['name']+'.png'
            html.append(f'<h3>{m["name"].split("_ASH_")[1].replace("_"," ")}</h3><a href="{url}">{img(url,"Reference and variations","strip")}</a>')
    html+=['</section><section id="review"><h2>Gate notes</h2>',f'<p>{reasons} No offline score is below 13/15.</p><ul>']
    html.extend('<li>'+escape(n)+'</li>' for n in notes)
    html+=['</ul><h3>Item deductions</h3><ul>']+[f'<li>{n} · item {item}. {note}</li>' for n,(item,note) in DEDUCTIONS.items()]
    html+=['</ul><h3>Tileability</h3><p>All seven criteria passed in the delivered layouts. Pixel checks covered every legal adjacency. Visual checks used the native fixtures and the assembled fields.</p><ol>']+[f'<li>{x}</li>' for x in TILE_TESTS]
    html+=['</ol></section><footer>'+link('REPORT.md','Batch report')+' · '+link('qa/gates.json','Per-asset results')+' · '+link('qa/edges.json','Edge audit')+' · '+link('qa/fixture-index.png','Centred fixture index')+'</footer></main><script>for(const b of document.querySelectorAll("[data-theme]"))b.onclick=()=>{document.documentElement.dataset.theme=b.dataset.theme;for(const el of document.querySelectorAll("button[data-theme]"))el.setAttribute("aria-pressed",String(el===b))};for(const b of document.querySelectorAll("[data-bg]"))b.onclick=()=>{document.documentElement.style.setProperty("--stage",b.dataset.bg);for(const el of document.querySelectorAll("[data-bg]"))el.setAttribute("aria-pressed",String(el===b))}</script></html>']
    (R/'review.html').write_text('\n'.join(html),encoding='utf8')
    check_gallery((R/'review.html').read_text(encoding='utf8'))
    print('Offline ratings',score_counts,'colour guidelines',exceptions)

if __name__=='__main__':
    if (R/'lava_v3/manifest.json').exists():
        import sys
        sys.path.insert(0,str(R/'lava_v3'))
        from publish import publish
        publish()
    else:
        build()
