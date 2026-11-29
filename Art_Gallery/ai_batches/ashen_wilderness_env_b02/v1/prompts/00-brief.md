# Task for Codex: AI environment batch "Ashen Wilderness B02" (64×64 pixel-art tiles + props)

Work ONLY inside `$HOME/MortalAscension/art_ashen_b02/` (create it). Read-only references: `$HOME/MortalAscension/art_new/` (the approved B01 workspace) and `/mnt/d/Projects/MortalAscension/Art_Gallery/ai_batches/verdant_frontier_env_b01/` (the committed B01 batch: prompts, scripts, recovered commands, QA). Do NOT write anywhere else (no `Content/`, no `art_new/`, no git commands, no commits).

Use the installed skills: `$generate2dmap` (terrain tiles, Wang sets, prop packs — read its references, e.g. map-strategies.md and prop-pack-contract.md), `$generate2dmedia` (image routing via your built-in image_gen), `$generate2dsprite` if needed. Python: `$HOME/agent-sprite-forge/.venv/bin/python`.

## Project context
- Dark medieval fantasy pixel-art ARPG, 2.5D isometric camera (pitch −45°, yaw 45°), lighting from upper-left. Tone: "u tối có phẩm giá" (dark but dignified); no gore, no sci-fi, no text.
- Region 2 "Ashen Wilderness" (levels 16–30): "rừng rậm tro tàn, đầm lầy độc tố, hẻm núi dung nham" — ash-choked forest, toxic marsh, lava gorges. Art bible lists the transition family "Tro tàn – Nham thạch" (ash – lava).
- B02 must match B01 exactly in technique, so the two regions sit in one game: same tile size, palette discipline (5 hue-shifted values per material, cool violet darks, warmer yellowish lights), pixel cluster density, upper-left lighting, no pillow shading, no gradients. Use B01 tiles (`art_new/terrain_base/tiles/*.png`, transition atlases, `art_new/props_forest/`) as STYLE references only — do not copy designs.

## Specification (from `design/art/pixel-asset-specifications.md` §0.1 and DECISIONS §13)
- Tiles 64×64 px, opaque, seamless; Wang corner transitions: 16 tiles per material pair, corner order [TL, TR, BL, BR], 0 = material_a, 1 = material_b; tile 0000 / 1111 must be pixel-identical to the corresponding base tile variant 1.
- Props: binary alpha (0 or 255), NO opaque `#FF00FF` (or any key colour) left, ≤ 32 colours per sprite, `anchor_px` (ground contact) + footprint recorded per prop-pack contract.
- File/label names must never end in `_1001`…`_1999` (UDIM pattern).

## Deliverables (mirror the B01 layout and recipes)
1. **Base tiles** `terrain_base/`: one atlas → 12 tiles, 3 variants each of 4 materials, mapped to B01's roles:
   - `ash` (grey ash ground cover with sparse dead grass, ember specks) — role of B01 grass
   - `scorched` (cracked charred earth, soot, small cinders) — role of B01 dirt
   - `lava` (molten lava with darker cooling crust plates, readable flow; animated-looking is NOT required) — role of B01 water
   - `basalt` (worn dark basalt flagstones of an old road, ash in the cracks) — role of B01 cobble
   Follow `terrain_base/prompt.txt` + `make_atlas.recovered.txt` from B01 for the recipe; edge-to-edge seamless; run the seam QA and keep `seams.json`, `provenance.json`, `preview-5x5.png`.
2. **Wang transition sets** `terrain_transitions/`: four sets of 16 tiles, assembled by script from the base tiles like B01 (`terrain_transitions/build.py`, `cobble_dirt/build_cobble_dirt.recovered.txt`): `ash_scorched` (A=ash, B=scorched), `ash_lava` (A=ash, B=lava; lava edge with a rim of cooled dark crust), `basalt_ash` (A=basalt, B=ash), `basalt_scorched` (A=basalt, B=scorched). Natural, rounded, non-straight boundaries. Each set: `tiles/terrain-bundle.json` with a `wang` field per tile (same format as B01), `atlas.png`, `preview-8x8.png` (shows convex and concave corners and straight edges), strict QC with `wang_seams` passing. If a check FAILS, fix or regenerate; never report pass on a FAIL.
3. **Props** (prop packs via `extract_prop_pack.py`, B01 recipe `props_forest/`):
   - `props_large/`: 4 cells 192×256 — charred dead oak with broken crown; burnt pine snag; ash-grey petrified tree; tall cracked basalt spire with faint ember glow in a fissure.
   - `props_small/`: 12 cells 96×96 — burnt thorn bramble; ash mound; cluster of black obsidian shards; ember-glowing cracked rock; charred fallen log; burnt stump; sulfur vent with yellow crust (no smoke cloud beyond the cell); clump of dead grey grass; pale toxic marsh mushrooms; toxic marsh reeds; broken stone pillar stub; scattered cinder stones.
   - `props_roadside/`: 8 cells 96×96 (or taller cells if needed, keep consistent) — iron brazier with embers; broken wooden palisade section; charred cart wreck; weathered stone waymarker (no letters); collapsed tent frame; pile of mining ore rocks with pick; rusted iron lantern on a post; small stack of scorched supply crates.
   Key colour background → real alpha; check every final PNG has alpha 0 pixels and zero opaque key-colour pixels; record `anchor_px` and footprint.
4. **QA and preview**:
   - `scene/scene-preview.png`: a 14×10 tile scene built ONLY from the B02 base + Wang tiles (ash field, a scorched patch, a lava pool rimmed by crust, a basalt road crossing ash and scorched ground) with props placed by `anchor_px`, drawn in order of anchor y; compute masks from a corner grid (like B01 `bridge_road/compose_v2.py`), never hand-pick masks; report any cell that would need 3 materials and fix the corner grid.
   - `alpha-check.png` (all props on a grey checkerboard), `pixel-counts.tsv` (per sprite: colours, transparent px, opaque key-colour px), and `qa.json`.
   - Keep every prompt, route plan, raw generated image, attempt and WARN/FAIL log verbatim (as B01 did) so the batch is reproducible; store prompts in `prompts/`.

## Report at the end
Paths of all outputs, counts (base 12, Wang 64, props 24), every WARN/FAIL verbatim and how it was resolved, the colour counts, and anything you were unsure about. Do not claim success for a check that failed.
