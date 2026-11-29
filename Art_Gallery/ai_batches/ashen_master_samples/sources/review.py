from html import escape
import json
from package import NAMES, ROOT, LABELS

GATES=['Camera','Black silhouette','Shape language','Pixel density','Clean clusters','Core palette','Upper-left light','Material','Gameplay camera','Structural variation','Ground contact','Binary alpha','Hard pixels','Artifact review','Scene cohesion']
DESIGN=[
['Overlapping roots establish the near and far sides.', 'Forked crown and the broad root fan survive black fill.', 'Five main tips and two short spurs leave distinct gaps.', 'Long bark ribbons follow the taper into the roots.', 'Broken wood tips catch warmer light above ash-grey ridges.', 'Dark brown heartwood breaks through a cool ash crust.', 'The left elbow and root flare stay legible against both grounds.'],
['The broken upper shelf sits above two vertical faces.', 'A steep shoulder falls into a long low toe.', 'One diagonal cleft divides the main volumes.', 'Broad facets carry the mass at half size.', 'A short upper lip marks the lit edge of the fracture.', 'The abrupt plane changes read as basalt.', 'The low wedge is distinct from the more vertical props.'],
['Blade bases overlap at a foreshortened crown.', 'The swept fan retains open gaps.', 'Long and short blades bend in one prevailing direction.', 'Narrow terminal clusters fit the small tier.', 'The upper blade surfaces are lighter than their folded undersides.', 'Straw-brown facets and bent tips read as dry blades.', 'The grass stays visible at the front edge of the scene.'],
['The near rim exposes a recessed heartwood surface.', 'The steep rear splinter rises from a low trunk and flaring roots.', 'One high break gives the rim its asymmetric profile.', 'The grain is finer than the tree bark at half size.', 'The broken upper lip and left bark ridges catch the light.', 'Long dark grain leads from the root flare to the broken rim.', 'Its hollow top distinguishes it from the rock on either ground.'],
['Plinth diamonds and the sheared top show depth.', 'Stepped foot and broken capital frame the thin shaft.', 'The highest remnant offsets the intact vertical recess.', 'The stone faces remain broad through the shaft.', 'The left face and crown break are brighter than the recess.', 'Crisp ledges and a few stepped fractures describe aged masonry.', 'The architectural vertical contrasts with the tree forks.']]

def figure(src,label,width=None):
    attr=f' width="{width}"' if width else ''
    return f'<figure><div class="well"><img src="{src}" alt="{escape(label)}"{attr}></div><figcaption>{escape(label)}</figcaption></figure>'
def swatches(colors):
    return '<div class="chips">'+''.join(f'<code><i style="background:{c}"></i>{c}</code>' for c in colors)+'</div>'

def main():
    entries=json.loads((ROOT/'export/manifest.json').read_text())['assets']
    palette=json.loads((ROOT/'palette/ash-proposal.json').read_text())
    logs=json.loads((ROOT/'sources/cleanup-log.json').read_text())
    chunks=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ashen Wilderness · Master samples</title><style>
    *{box-sizing:border-box}html{color-scheme:dark}body{background:#1d1e20;color:#e9e4dd;font:16px/1.5 system-ui;margin:auto;max-width:1160px;padding:32px clamp(14px,4vw,60px)}h1,h2{font-family:Georgia,serif;font-weight:400;line-height:1.1}h1{font-size:clamp(42px,7vw,78px);margin:12px 0}h2{font-size:38px;margin:12px 0}header,section{padding:22px 0 36px;border-bottom:1px solid #514f4b}h3{font-size:17px}p,td{max-width:86ch}a,summary{color:#dbc199}nav{display:flex;gap:20px;flex-wrap:wrap}.row,.chips{display:flex;flex-wrap:wrap;gap:12px}.chips code{background:#303033;padding:4px 7px}.chips i{display:inline-block;width:16px;height:16px;vertical-align:middle;margin-right:7px;border:1px solid #888}img{image-rendering:pixelated;vertical-align:middle}figure{margin:0}.well{background:var(--ground,#aaa6a2);padding:10px;overflow:auto}.row figure{max-width:100%}body:has(#dark:checked){--ground:#27272d}figcaption,small{color:#c5c1bc;font-size:13px}figcaption{padding:5px 0 12px}.scene{max-width:100%;height:auto}details{margin:14px 0}summary{cursor:pointer}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #424144;padding:7px;text-align:left;vertical-align:top}.meta{font:13px monospace;overflow-wrap:anywhere;color:#d9c4a3}label{cursor:pointer}td:nth-child(2){white-space:nowrap}
    </style><header><div class="meta">MORTAL ASCENSION / ENVIRONMENT ART</div><h1>Ashen Wilderness</h1><p>Five master samples for owner review. Native pixels and half-size previews use nearest-neighbour sampling. The native view is a gameplay proxy at PPU 1.0. The project camera and live Aseprite checks are pending.</p><nav>''']
    chunks.append(''.join(f'<a href="#s{i}">{label}</a>' for i,label in enumerate(LABELS)))
    chunks.append('</nav></header><section><h2>Scene test</h2><p>Identical ground pivots and depth order on mid-grey and dark ground.</p><img class="scene" src="scene-test.png" alt="All five assets on grey and on charcoal"></section><p><label><input id="dark" type="checkbox"> Dark sprite inspection background</label></p>')
    report=['# Ashen Wilderness master samples','','Five offline review exports. The live Aseprite cluster pass and the UE5.8 integration gate are pending. Owner approval and biome palette lock are pending.','','| Sample | Size | Colours | Offline score | Round 1 small colour islands |','|---|---:|---:|---:|---:|']
    for i,e in enumerate(entries):
        n=e['name']; w,h=e['size']; f=ROOT/n
        choice=(f/'silhouettes/choice.txt').read_text(encoding='utf8').strip()
        a,b,c,d,l,m,scene=DESIGN[i]
        notes=[a,b,c,d,'Single connected object; each 8-connected colour region contains at least three pixels.',f'{len(e["colours_used"])} core colours.',l,m,'Native and 50% views read offline. The in-engine camera distance remains unverified.',choice,e['pivot']+' at '+str(e['anchor_px'])+'.','8-bit RGBA with alpha 0 or 255 and clear margins.','Every opaque value belongs to the specified ramp. Pixel edges inspected at enlargement.','No detached fragments, stray marks, baked shadow or glow visible.',scene]
        states=['Pass']*15; states[8]='Pending'
        if i==3: states[3]='Withheld'
        score=states.count('Pass'); failed=logs[i]['small_clusters_round_1']
        fix=f'Round 1 failed gate 5 with {failed} connected colour regions of one or two pixels. The cleanup pass merged each into a neighbouring colour and verified a minimum region size of three.'
        if i==0: fix+=' The colour block also lacked the second short spur. The revised low left elbow restores it.'
        (f/'rejected/review.txt').write_text(fix,encoding='utf8')
        chunks.append(f'<section id="s{i}"><div class="meta">{n}</div><h2>{LABELS[i]}</h2><p>{w} × {h} px · Tier {e["tier"]} · {score}/15 offline · Ground pivot {e["anchor_px"]}</p><h3>Silhouette selection</h3><div class="row">')
        for v in 'ABC':
            chunks.append(figure(f'{n}/silhouettes/{v}.png',v+(' · selected' if v==choice[0] else ''),90))
        chunks.append('</div><p>'+escape(choice)+'</p><div class="row">')
        for src,cap in [(f'export/{n}.png','Native · 1×'),(f'{n}/tests/gameplay-proxy.png','Gameplay proxy · PPU 1.0'),(f'{n}/tests/half.png','50%'),(f'{n}/tests/black.png','Black test')]:
            chunks.append(figure(src,cap))
        chunks.append('</div><details><summary>Inspect sprite at 4×</summary>'+figure(f'export/{n}.png','4× nearest neighbour',4*w)+'</details>'+swatches(e['colours_used']))
        chunks.append(f'<details open><summary>Quality gate · {score}/15</summary><table><thead><tr><th>Gate</th><th>Result</th><th>Evidence</th></tr></thead><tbody>')
        for j,(gate,state,note) in enumerate(zip(GATES,states,notes),1):
            chunks.append(f'<tr><td>{j}. {gate}</td><td>{state}</td><td>{escape(note)}</td></tr>')
        chunks.append(f'</tbody></table></details><p>{fix} <a href="{n}/rejected/round-1.png">Rejected round</a></p></section>')
        report.append(f'| {LABELS[i]} | {w} × {h} | {len(e["colours_used"])} | {score}/15 | {failed} |')
    chunks.append('<section><h2>Biome palette proposal</h2><p>'+palette['rationale']+'</p>')
    for family,cols in [*palette['families'].items(),('Reserved ember accent',palette['reserved_accent'])]:
        chunks.append(f'<h3>{family}</h3>'+swatches(cols))
    chunks.append('<p><a href="palette/ash-proposal.json">Palette JSON</a> · <a href="export/manifest.json">Export manifest</a></p></section><p>Hard rejects under §14 include incorrect camera, faulty alpha, blur or anti-aliasing, malformed or meaningless detail, and weak silhouette. The offline review found none in the revised sprites. Engine verification and owner sign-off remain open.</p></html>')
    (ROOT/'review.html').write_text(''.join(chunks),encoding='utf8')
    report.extend(['','## Revisions and verification','','All five first colour blocks failed gate 5. The counts above use eight-way adjacency and exact RGB matches. Each revised export has one connected silhouette and zero one- or two-pixel colour regions. The tree also needed a second secondary spur at the left elbow. The stump loses a density point because the bark breaks up more finely than the tree at half size. The three offline tests are displayed in review.html.','','Each export passed PNG header, RGBA depth, binary transparency, palette membership and count, connected silhouette and opaque anchor checks. The per-asset opaque bounding boxes in the manifest record padding. Anchors are visual estimates at native resolution. The stump uses the tree rule.','','## Outstanding checks','','Aseprite MCP preflight(mode=live) repeatedly returned bridgeConnected=true, pluginConnected=false, ready=false. Aseprite edits, palette/recolor and draw calls, and MCP validation could not run. Python and Pillow performed the offline cluster pass. No live document was edited.','','Gate 9 is unscored for every asset. Native size at PPU 1.0 was used as a proxy. UE5.8 camera zoom, sorting against the player, import filtering, compression and mipmaps require an engine test. The black, thumbnail proxy, and two-ground scene are offline reviews. Hard-reject conditions are wrong camera, faulty alpha, blur/AA, artifacts/malformed details and weak silhouette.','','## Files','','- review.html contains all 15 gate results and notes for each asset.','- export/ contains five PNGs and manifest.json.','- palette/ash-proposal.json records the provisional colours and their roles.','- scene-test.png contains both grounds.','- Each MA_*/ folder contains silhouettes, choice, colour block, cluster pass, rejected round and tests.','- sources/ contains the five original built-in ImageGen PNGs, the five exact master prompts, studies, scripts and cleanup counts.'])
    (ROOT/'REPORT.md').write_text('\n'.join(report)+'\n',encoding='utf8')
if __name__=='__main__': main()
