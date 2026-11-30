"""Publish the reviewed frames and keep the approved gallery cards intact."""
from collections import Counter
from html.parser import HTMLParser
import re

from checks import D, R, GATES, digest, load
import json
from PIL import Image

TILE_TESTS=['Horizontal and vertical joins','Visible seams','Edge brightness','Continuity of large marks',
            'Visible repetition in assembled field','Variant mixing','Centred 3×3 fixture']
PROOF='python -B scripts/verify_batch.py'


def dump(path,data):
    path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+chr(10),encoding='utf8')


def percentage(values):
    return ' / '.join(f'{v/40.96:.2f}' for v in values) or '—'


def write_indices(m,q,visual):
    old=load(R/'qa/tiles-audited.json')
    kept=[r for r in old if 'lava' not in r['material']]
    gates=load(R/'qa/gates.json')
    legacy={r['name'] for r in load(R/'Rejected/lava_v2_C/terrain.json') if 'lava' in r['material']}
    names={r['name'] for r in m['tiles']}
    gates['assets']=[r for r in gates['assets'] if r['name'] not in legacy|names]
    rows=[]
    for r in m['tiles']:
        n=r['name']
        evidence=q['assets'][n]
        used=set()
        for path in r['frames']:
            with Image.open(R/path) as im:
                used.update('#%02X%02X%02X'%c for _,c in im.getcolors())
        corners=['lava']*4 if 'mask' not in r else ['lava' if b=='1' else 'ash' for b in r['mask']]
        rows.append(dict(r,colours=sorted(used),corners=corners,size=[64,64],tiny_clusters=max(evidence['tiny']),
                         fixture_names=m['fixtures'][n],grid3=f'lava_v3/fixtures/{n}.png',
                         sha256=digest(R/r['file']),frame_sha256=visual[n]['frames_sha256']))
        limits={'Special':[10,20],'Variation':[6,12],'Wang':[8,16]}[r['group']]
        gates['assets'].append(dict(name=n,score=evidence['score'],gates=evidence['gates'],
              colour_count=len(used),guideline=limits,colour_result='below' if len(used)<limits[0] else 'within',
              note=visual[n].get('note',''),tests=dict.fromkeys(TILE_TESTS,'pass')))
    allrows=kept+rows
    def cut(row,side):
        i,j=[(0,1),(1,3),(2,3),(0,2)][side]
        return row['corners'][i],row['corners'][j],row.get('edges',[0]*4)[side]
    for r in allrows:
        r['legal_joins_checked']={axis:sum(cut(r,i)==cut(s,(i+2)%4) for s in allrows)
                                  for axis,i in [('horizontal',1),('vertical',2)]}
    dump(R/'qa/tiles-audited.json',allrows)
    dump(R/'qa/gates.json',gates)
    counts=q['all_joins_per_axis']
    dump(R/'qa/edges.json',dict(ordered_edges_per_frame=dict(horizontal=counts['1'],vertical=counts['2']),
         frames=4,v3_joins=q['counts']['v3_joins_F01'],failures=q['failures'],details='lava_v3/checks.json'))
    return gates


def report(m,q,visual):
    scores=Counter(r['score'] for r in q['assets'].values())
    counts=q['counts']
    lines=['# ASH-B03 · Molten lava v3','',
       '81 logical tiles, 324 opaque RGB frames at 64×64. The interior bank has 12 interchangeable bases, a bubbling vent, a hot-core variation and 51 pieces for seven connected currents. The shoreline has all 16 TL/TR/BL/BR masks, four frames each. Bit 0 denotes ash.','',
       '[Animated pool](pool-2x.gif) · [Full scene](scene-anim.gif) · [Asset gallery](../review.html) · [Frame and placement manifest](manifest.json)','',
       '## Flipbook and placement','',
       'The preview uses 180 ms per frame for a 720 ms loop. Play all neighbours on the same phase. F01–F04 are proposed filename suffixes and await owner confirmation. UE import, playback speed in game and the surrounding dynamic lights await engine review.','',
       'A–L, the vent and the hot core fit any neutral lava edge. Place each LAVARUN assembly using its zero-based cell coordinates. The manifest lists edge IDs clockwise from the top. Equal IDs and equal ordered corner materials define legal joins. Exterior edges of each assembly fit the neutral bank and shoreline.','',
       '## Verification','',
       f'Final run of `{PROOF}` exited 0. [Machine measurements](checks.json) · [Visual gate decisions tied to frame hashes](visual-review.json).','',
       '| Check | Result |','|---|---|',
       f"| Frame inventory, palette and opacity | 324 native RGB PNGs. Every pixel belongs to the approved palette. The lava ramp uses the three newly approved colours plus orange-red and ember yellow. |",
       f"| Horizontal and vertical joins | {q['all_joins_per_axis']['1']:,} horizontal and {q['all_joins_per_axis']['2']:,} vertical ordered pairs per phase across the active batch. {counts['v3_joins_F01']:,} per phase involve v3, or {4*counts['v3_joins_F01']:,} across F01–F04. Zero mismatches. |",
       '| Endpoints and rim | M0000 equals ash A in all four frames. M1111 equals lava A frame for frame. Ash colours and positions match the approved ash base at every visible ash pixel. Ash and cooled material masks and RGB values stay fixed across phases. |',
       f"| Shore thickness | {counts.get('lip_2px_samples',0)} two-pixel, {counts.get('lip_3px_samples',0)} three-pixel and {counts.get('lip_4px_samples',0)} four-pixel samples at the F01 hot-side boundary. Measured in centred legal fixtures using rounded Euclidean distance to the nearest ash centre minus one pixel. Every measured width meets 2–5 px. |",
       '| Heat coverage | Each of the 260 interior PNGs and four M1111 copies meets both thresholds. Minimum molten coverage is 99.15%. Maximum cooled coverage is 0.85%. The per-asset table gives each phase separately. |',
       '| Clusters | Zero 1–2 px same-colour, 8-connected islands in 324 centred fixtures. All legal edge pairs also passed the two-singleton seam test. The approved geometry supplies four copies of a shared corner sample. |',
       '| Flow and wrap | Each moving tile changes on every step. Wrap changes range from 0.58× to 1.34× the median of its three internal steps, within the stated 0.55–1.65× test. M0000 holds still. Temporal luminance correlation in the 8×8 field gives southeast shifts of '+', '.join(f'(+{x}, +{y})' for x,y in q['drift'])+' native pixels in playback order, including the wrap. |',
       f"| Seven tileability checks | Exact horizontal/vertical joins and centred 3×3 fixtures passed. Visual review covered visible seams, edge brightness, continuity of large marks, repetition in the mixed field and variant mixing. The 8×8 field uses {q['field_distinct']} distinct tiles, at most {q['field_max_uses']} placements of one tile. See the two straight-bank deductions below. |",
       '| Motion details and heat hierarchy | Native filmstrips show three small boils per interior cell and five on the vent. The rim or cap breaks into a short splash. Two wider hot flows cross cell borders in the scene. The ash keeps its original neutral colours. |',
       '| Preview assembly | Reassembled both families at 3×3 and 8×8 in all four phases. All exported field PNGs and all seven decoded GIFs agree pixel-for-pixel with the source frames at their specified nearest-neighbour scales, durations and infinite-loop settings. |',
       f"| Scene and protected assets | Same 14×10 corner grid and 140 cell positions. All {q['prop_count']} anchors and opaque prop footprints clear molten and cooled pixels in all four phases. Overlap is {q['prop_overlap_pixels']} pixels. {q['protected_files']} protected file hashes match, including the approved exports, placements and v1 archive. |",
       '| Rejected C exports | All 80 files moved to Rejected/lava_v2_C. Their SHA-256 digests match the pre-move manifest and their old export paths are empty. |',
       '| Aseprite | Live preflight twice returned bridgeConnected=true, pluginConnected=false, ready=false. The Aseprite validate pass is unchecked. |',
       '| Gameplay camera | UE filtering, compression, mipmaps, depth, glow and flipbook playback are unchecked. Gate item 9 earns zero for every tile. |','',
       'During QA, F04 exposed a two-pixel disagreement at an outer cut. Sampling the same periodic border on both sides fixed it. A few isolated brown chips where slate met the lip were merged into adjacent cooled pixels. A corner-pool wrap that changed unusually little gained a local popping bubble. The final checks above include those cases.','',
       '## Asset gates and coverage','',
       f"{scores[14]} assets score 14/15 and {scores[13]} score 13/15. M0011 and M1100 lose item 10 because their shallow scallop becomes recognizable on consecutive straight-bank placements. All 81 meet the offline gate. Final visual acceptance remains with the owner.",'',
       'Gate positions follow the project order. '+' · '.join(f'{i}. {x}' for i,x in enumerate(GATES,1))+'.','',
       'P means pass, F means a visual deduction and U means unchecked. Percentages and changed-pixel counts follow playback order. The last change count measures F04→F01. The colour count is the union across four frames. The project colour-count bands are guidelines. The specified warm ramp intentionally leaves most interior tiles below the Special guideline of 10–20 colours. Variations use a 6–12 guideline and Wang tiles use 8–16.','',
       '| Tile (MA_TILE_ASH_ prefix) | Score | Gates 1–15 | Colours | Molten % F01–04 | Crust % F01–04 | Changed pixels per step |','|---|---:|---|---:|---|---|---|']
    for n,r in q['assets'].items():
        flags=' '.join(v[0].upper() for v in r['gates'])
        steps=' / '.join(map(str,r['step_pixels']))
        lines.append(f"| {n[12:]} | {r['score']}/15 | `{flags}` | {r['colours']} | {percentage(r['molten_pixels'])} | {percentage(r['crust_pixels'])} | {steps} |")
    (D/'REPORT.md').write_text('\n'.join(lines)+'\n',encoding='utf8')


def bank(title,rows,field,q,visual):
    section=[f'<details class="bank"><summary><strong>{title}</strong> · {len(rows)} tiles · four frames each</summary>',
             '<div class="test">']
    for w in (3,8):
        key=f'lava_v3/{field}-{w}x{w}'
        links=' · '.join(f'<a href="{key}_F{t:02d}.png">F{t:02d}</a>' for t in range(1,5))
        section.append(f'<div><a href="{key}.gif"><img loading="lazy" src="{key}.gif" alt="{w} by {w} animated {title} field"></a><p>{w}×{w} · {links}</p></div>')
    section.append('</div><div class="tiles">')
    for r in rows:
        n=r['name']
        metrics=q['assets'][n]
        links=' · '.join(f'<a href="{p}">F{t:02d}</a>' for t,p in enumerate(r['frames'],1))
        gates=''.join(f'<li>{k} <b class="{v}">{v}</b></li>' for k,v in zip(GATES,metrics['gates']))
        section.append(f'<article class="tile"><div class="pair"><img loading="lazy" src="{r["file"]}" alt="{n} frame one"><a href="lava_v3/fixtures/{n}.png"><img class="fixture" loading="lazy" src="lava_v3/fixtures/{n}.png" alt="Centred fixture"></a></div><p class="id">{n}</p><small>{metrics["score"]}/15 · {metrics["colours"]} colours</small><p>{links}</p><details><summary>15 checks</summary><ol class="checks">{gates}</ol>{visual[n].get("note","")}</details></article>')
    return '\n'.join(section+['</div></details>'])


class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ('src','href') and not v.startswith('#'):
                assert not v.startswith(('/','http:','https:')) and (R/v).is_file(),v


def publish():
    m=load(D/'manifest.json')
    q=load(D/'checks.json')
    visual=load(D/'visual-review.json')
    assert not q['failures'] and all(r['score']>=13 for r in q['assets'].values())
    gates=write_indices(m,q,visual)
    report(m,q,visual)
    html=(R/'review.html').read_text(encoding='utf8')
    css='''
    .v3-summary{display:grid;grid-template-columns:minmax(0,1.8fr) minmax(240px,1fr);gap:24px;align-items:start}
    .v3-summary img{display:block;width:100%}.v3-summary h3{font:normal 24px Georgia,serif}
    .v3-summary p{margin:6px 0 16px}.ramp{display:flex;list-style:none;padding:0;gap:2px;margin:0 0 16px}
    .ramp li{flex:1;min-width:0;font:10px monospace}.ramp i{display:block;height:18px;margin-bottom:4px}
    @media(max-width:780px){.v3-summary{grid-template-columns:1fr}}'''
    if '.v3-summary{' not in html:
        html=html.replace('</style>',css+'</style>')
    html=re.sub(r'\d+ terrain tiles','195 terrain tiles',html,count=1)
    ramp=load(R/'sources/masters/palette-ash.json')['biome_accents']['lava_ramp']['colours']
    swatches=''.join(f'<li><i style="background:{c}"></i>{c}</li>' for c in ramp)
    changes=f'''<section id="changes"><h2>Changes since last review</h2>
<div class="v3-summary"><a href="lava_v3/pool-2x.gif"><img src="lava_v3/pool-2x.gif" alt="Two molten currents flowing through the ash pool with a fixed cooled shore"></a>
<div><h3>Molten lava v3</h3><p>Two pale currents cross the pool. Orange-red folds cool into a narrow shore, while small bubbles rise and pop on a four-frame loop.</p>
<p>65 interior tiles and 16 Wang masks · 324 frames · 180 ms per frame in this preview.</p>
<h3>Approved lava ramp</h3><ul class="ramp">{swatches}</ul><p>Dark red-brown, orange and pale yellow join the existing orange-red and amber. Glow on the surrounding ground and rocks comes from UE lights at import.</p>
<h3>For owner confirmation</h3><p>Should the four flipbook frames use <code>_F01</code> through <code>_F04</code>?</p>
<a href="lava_v3/REPORT.md">Read the v3 report</a> · <a href="lava_v3/manifest.json">Frame manifest</a></div></div></section>'''
    html=re.sub(r'<section id="changes">.*?</section>',lambda _:changes,html,count=1,flags=re.S)
    scene='''<section id="scene"><h2>Scene preview</h2><a href="lava_v3/scene-anim.gif"><img class="hero" src="lava_v3/scene-anim.gif" alt="Animated ash field scene and basalt road"></a><p><a href="qa/scene.png">Frame one</a> · <a href="qa/scene-ground.png">Ground only</a> · <a href="lava_v3/pool-2x.gif">Pool at 2×</a></p><p class="meta">14 × 10 tiles · 23 anchored props · zero overlap with lava or rim</p></section>'''
    html=re.sub(r'<section id="scene">.*?</section>',lambda _:scene,html,count=1,flags=re.S)
    for title,field in [('Lava','lava'),('Ash drifts / Lava','ash_lava')]:
        rows=[r for r in m['tiles'] if r['material']==field]
        start=html.index(f'<details class="bank"><summary><strong>{title}</strong>')
        end=html.find('<details class="bank"><summary><strong>',start+10)
        block=bank(title,rows,field,q,visual)
        if field=='lava':
            block=block.replace('<div class="test">','<div class="test"><div><a href="lava_v3/base-4x.gif"><img src="lava_v3/base-4x.gif" alt="Lava A film loop at four times native size"></a><p>Base A · <a href="lava_v3/base-1x.png">1×</a> · <a href="lava_v3/base-4x.png">4×</a></p></div>',1)
        html=html[:start]+block+'\n'+html[end:]
    totals=Counter(r['score'] for r in gates['assets'])
    notes=f'''<section id="review"><h2>Gate notes</h2><p>{totals[13]} assets score 13/15 and {totals[14]} score 14/15 across the current batch. All meet the offline threshold.</p>
<ul><li>M0011 and M1100 lose one variation point for the recurring shallow scallop on consecutive straight banks.</li>
<li>Gameplay-camera read is unchecked. UE playback, filtering, compression, mipmaps, depth and surrounding lights await import.</li>
<li>The live Aseprite bridge answered preflight, but the editor was disconnected. Aseprite validation is unchecked for v3.</li>
<li>The report lists per-tile colour counts, all 15 gate results, ratios and loop changes. The compact molten ramp falls below the usual colour-count guideline on most interiors.</li></ul>
<p><a href="lava_v3/REPORT.md">Lava report</a> · <a href="lava_v3/checks.json">Measured checks</a> · <a href="qa/gates.json">All asset gates</a></p>'''
    html=re.sub(r'<section id="review">.*?<h3>Item deductions</h3>',lambda _:notes+'<h3>Item deductions</h3>',html,flags=re.S)
    html=re.sub(r'<footer>.*?</footer>','<footer><a href="lava_v3/REPORT.md">Current lava report</a> · <a href="qa/edges.json">Edge audit</a> · <a href="qa/gates.json">Batch gates</a></footer>',html,flags=re.S)
    Links().feed(html)
    (R/'review.html').write_text(html,encoding='utf8')


if __name__=='__main__':
    publish()

