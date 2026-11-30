# ASH-B03 · Production review of lava C and scorched earth

The owner selected **C — Cooled field with fissures and vents** on 2026-11-29. The 14 × 10 pool now uses the exported tiles. Two round vents interrupt a dark crust field with lit folds and short glowing fissures. The bank runs from ash through grey and charcoal crust to a narrow, broken orange line.

[Review](../review.html) · [Production pool](production-pool-2x.png) · [Approved C study](C/pool-2x.png) · [Terrain overview](../qa/terrain-overview.png)

## Exports and colour counts

194 opaque terrain tiles comprise 60 Base, 12 Variation, 58 Special and 64 Wang exports. The batch also contains 29 standing sprites, including five approved masters.

| Material | Group | PNGs | Distinct colours per PNG |
|---|---|---:|---:|
| Ash drifts | Base | 18 | 3–3 |
| Ash drifts | Variation | 3 | 3–4 |
| Scorched earth | Base | 21 | 4–4 |
| Scorched earth | Variation | 3 | 4–4 |
| Basalt road | Base | 21 | 4–4 |
| Lava | Special | 58 | 6–9 |
| Lava | Variation | 6 | 8–9 |
| Ash drifts / Scorched earth | Wang | 16 | 3–7 |
| Ash drifts / Lava | Wang | 16 | 3–9 |
| Basalt road / Ash drifts | Wang | 16 | 3–5 |
| Basalt road / Scorched earth | Wang | 16 | 4–6 |

The 58 lava Special tiles include 33 single-tile designs and 25 pieces from four connected crust patches. The six lava Variation tiles comprise four vent positions and two fissure clusters. Compatible edges use the north, east, south, west IDs in the manifest. The 16 ash/lava masks use TL, TR, BL, BR, with zero indicating ash. Both pure masks are exact pixel copies of their A bases.

Base A follows the approved C tile with 10 of 4,096 pixels adjusted by the shared edge and cluster cleanup. The 8 × 8 lava fixture uses 55 different exports across 64 cells, with a maximum of 2 uses per tile. Its five vent centres occupy five different rows, columns and local offsets. Coordinates in native pixels are [[224.4, 41.8], [12.7, 78.6], [409.2, 214.0], [109.0, 335.5], [340.8, 430.9]].

The field uses 2,428 orange pixels and 78 ember-yellow pixels out of 262,144. Every yellow cluster sits inside a vent with an eight-neighbour orange surround. The two scene vent centres are [[544.4, 105.8], [665.2, 214.0]].

[8 × 8 field](../qa/tests/lava-8x8.png) · [Shoreline masks](../qa/tests/ash_lava-8x8.png) · [Exact counts and changed IDs](production-checks.json)

## Scorched stripe

The supplied workspace contained a repair in the soil painter. It replaces the long shared crack contour with short, oblique fractures that terminate inside the tile. This run rebuilt the same fixture arrangements and checked them against the archived pre-repair exports. The fourth tile column contains G, M, U, U, U in its first five rows.

Against the archive, all 21 scorched bases A–U changed, together with SCORCHEDEARTHFISSURE_A, SCORCHEDEARTHCINDERS_A and SCORCHEDEARTHDRYPATCH_A. Both scorched transition sets changed at M0001–M1111. Their M0000 endpoints still match the original ash and basalt bases. This accounts for 54 changed exports.

In x 240–250 and y 0–330 inclusive, crack ink (#24232A) occurred in 220 rows before the repair and 8 afterward. The longest run of affected rows fell from 50 to 8. The old stripe consisted of aligned, interrupted strokes. Both versions have zero literal crack-ink crossings at the five exact horizontal joins in that strip.

[Before crop](stripe-before.png) · [After crop](stripe-after.png) · [Original snapshot](before-scorched.zip) · [Rebuilt stress field](../qa/tests/scorched-8x8.png)

## Checks and results

| Check | Result |
|---|---|
| Archive and scope | Verified SHA-256 for all 104 moved v1 PNGs, comprising 60 Special tiles, 16 masks and 28 alternate shores. The export tree matches the active manifest. The 58 terrain PNGs outside the lava and scorched families match the earlier batch hashes. |
| Terrain build | Generated all current 64 × 64 opaque RGB tiles. Read back every PNG, checked its dimensions, palette and centre anchor, and recorded its SHA-256. |
| Wang and edge audit | Compared 3,746 horizontal and 3,746 vertical ordered legal joins. Every edge matched, and all eight pure Wang endpoints equal the corresponding A tiles. All four corners were checked against their material or connected-patch neighbours. |
| Fixture reconstruction | All 194 centred 3 × 3 fixtures matched their exports. Both the 3 × 3 and 8 × 8 fixtures for all eight families reassembled pixel-for-pixel. All four 8 × 8 Wang tests cover every mask. |
| Pixel cleanup and heat | Zero one- or two-pixel colour islands in the centre tiles with legal neighbours. Checked every yellow-containing terrain file and both fissure variations. The exported art uses direct native-pixel palette colours. |
| Scene and placement | Compared the full corner grid, cell masks, dry-cell choices and all 23 placements with their baselines. No cell has more than two materials. Reassembled every ground cell and composited sprites by anchor Y to reproduce the scene exactly. |
| Prop clearance | Checked all anchors and every visible sprite pixel against 78,116 pixels of lava and cooled rim. Overlap was zero. The mask includes the designed bank and any additional ash pixels changed by cleanup. |
| Stripe regression | Rebuilt and inspected scorched, ash/scorched and basalt/scorched at both sizes. Measured the original bounds and inspected the paired crops above. |
| Visual tileability | Inspected native fields, pool and overview for visible seams, edge brightness, continuity of rock and fracture marks, repeated motifs and variant mixing. Mechanical checks covered horizontal/vertical edge equality and centred 3 × 3 placement. Family-level visual judgements apply to the supplied layouts. |
| Standing assets | Rechecked 29 exports against their recorded hashes, binary alpha, palette, tiny clusters, half-size thumbnails and black silhouettes. Verified the five approved samples and the stored studies, selections and rejected alternatives for the 24 variations. |
| Offline publication | Regenerated the fixture sheets, terrain overview, per-asset 15-item results and relative-path review. Checked each local image, link and section target in the HTML. |

The production commands are `python scripts/terrain.py`, `python scripts/scene.py`, `python scripts/verify_batch.py` and `python scripts/publish_review.py`. The verifier runs the exhaustive tile audit itself. The PNG tile fixtures use the names and corner layouts in their adjacent JSON files.

### Failed checks and fixes

- The first archive precondition saw the PowerShell JSON array as one object and stopped before moving files. Enumerating its records gave the expected 104. The archived hashes were subsequently verified.
- The initial edge audit found 19 ordered mismatches at the left edge of LAVAVENT_B. Moving its wide vent inward eliminated the differences.
- The first assembled crust field repeated a bright corner motif. The final bank uses independent interiors, four connected crust patches, and separately placed vents. Two initial fissure donors yielded zero orange pixels after cleanup. Both were replaced and their visible fissures were checked.
- The first stripe regression assumed the old crack crossed an exact seam pixel. The original crop disproved that assumption. The regression now measures aligned rows and checks the actual joins separately.
- The first eight-neighbour vent check found one brown diagonal neighbour on LAVAVENT_D. The orange surround was corrected and the full audit reran successfully.

### Unchecked

- UE5.8 gameplay camera, import filtering, compression, mipmaps and in-engine depth sorting are unchecked for the full batch. Item 9 earns zero on every row. Native and half-size previews provide offline evidence.
- Aseprite 1.3.16.1-dev and extension 0.8.4 connected in live preflight. Opening the first exported PNG required tool approval, which this session disables. Validate then returned invalid_args because no sprite was open. The new tiles have no Aseprite validation result. The earlier standing-sprite MCP pass also remains unchecked.
- The new production composition has an offline art assessment. Final owner acceptance of the exported set is pending. The selected C study remains available for comparison.

## Per-asset gate

219 assets score 14/15 and 4 score 13/15. All 194 terrain tiles score 14/15. No asset scores below 13. The counts below use the existing batch guideline ranges. A colour-count exception is reported separately from locked-palette membership.

173 exports fall below their colour-count guideline and 1 exceed it. The score uses locked palette membership. Counts and guideline exceptions appear on each row.

P earns one point, F is a failed item and U is unchecked. The 15 positions below follow this order. Tile item 2 uses the seven tileability checks.

1. Camera
2. Silhouette / tileability
3. Shape language
4. Pixel density
5. Clean clusters
6. Locked palette
7. Upper-left lighting
8. Material read
9. Gameplay camera read
10. Designed variation
11. Ground pivot
12. Alpha / opacity
13. Hard pixel edges
14. Artifact check
15. Scene style match

| Asset | Score | Items 1–15 | Colours and guideline | Note |
|---|---:|---|---|---|
| MA_TILE_ASH_ASHGROUND_A | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_B | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_C | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_D | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_E | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_F | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_G | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_H | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_I | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_J | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_K | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_L | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_M | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_N | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_O | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_P | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_Q | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUND_R | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUNDFISSURE_A | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUNDCINDERS_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_ASHGROUNDDRYPATCH_A | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_B | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_C | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_D | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_E | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_F | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_G | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_H | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_I | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_J | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_K | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_L | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_M | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_N | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_O | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_P | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_Q | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_R | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_S | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_T | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTH_U | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTHFISSURE_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTHCINDERS_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_SCORCHEDEARTHDRYPATCH_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_B | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_C | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_D | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_E | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_F | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_G | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_H | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_I | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_J | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_K | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_L | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_M | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_N | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_O | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_P | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_Q | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_R | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_S | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_T | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_BASALTROAD_U | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 6–12 |  |
| MA_TILE_ASH_LAVA_A | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_B | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_C | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_D | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_E | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_F | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_G | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_H | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_I | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_J | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_K | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_L | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_M | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_N | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_O | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_P | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_Q | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_R | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_S | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_T | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_U | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_V | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_W | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_X | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_Y | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_Z | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AA | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AB | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AC | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AD | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AE | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AF | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AG | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVAVENT_A | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 6–12 |  |
| MA_TILE_ASH_LAVAVENT_B | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 6–12 |  |
| MA_TILE_ASH_LAVAVENT_C | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 6–12 |  |
| MA_TILE_ASH_LAVAVENT_D | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 6–12 |  |
| MA_TILE_ASH_LAVAFISSURES_A | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 6–12 |  |
| MA_TILE_ASH_LAVAFISSURES_B | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 6–12 |  |
| MA_TILE_ASH_LAVA_AH | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AI | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AJ | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AK | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AL | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AM | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AN | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AO | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AP | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AQ | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AR | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AS | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AT | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AU | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AV | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AW | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AX | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AY | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_AZ | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_BA | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_BB | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_BC | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_BD | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_BE | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_LAVA_BF | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · below 10–20 |  |
| MA_TILE_ASH_ASHSCORCHED_M0000 | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M0001 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M0010 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M0011 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M0100 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M0101 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M0110 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M0111 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M1000 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M1001 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M1010 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M1011 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M1100 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M1101 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M1110 | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · below 8–16 |  |
| MA_TILE_ASH_ASHSCORCHED_M1111 | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M0000 | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M0001 | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M0010 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M0011 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M0100 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M0101 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M0110 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M0111 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M1000 | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M1001 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M1010 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M1011 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M1100 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M1101 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M1110 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_ASHLAVA_M1111 | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · within 8–16 |  |
| MA_TILE_ASH_BASALTASH_M0000 | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M0001 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M0010 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M0011 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M0100 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M0101 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M0110 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M0111 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M1000 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M1001 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M1010 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M1011 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M1100 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M1101 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M1110 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTASH_M1111 | 14/15 | `P P P P P P P P U P P P P P P` | 3 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M0000 | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M0001 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M0010 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M0011 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M0100 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M0101 | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M0110 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M0111 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M1000 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M1001 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M1010 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M1011 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M1100 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M1101 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M1110 | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · below 8–16 |  |
| MA_TILE_ASH_BASALTSCORCHED_M1111 | 14/15 | `P P P P P P P P U P P P P P P` | 4 colours · below 8–16 |  |
| MA_ENV_ASH_DEADTREE_A_L | 14/15 | `P P P P P P P P U P P P P P P` | 11 colours · within 8–16 |  |
| MA_ENV_ASH_ROCK_A_M | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · within 5–12 |  |
| MA_ENV_ASH_DEADGRASS_A_S | 14/15 | `P P P P P P P P U P P P P P P` | 9 colours · above 4–8 |  |
| MA_ENV_ASH_STUMP_A_M | 13/15 | `P P P F P P P P U P P P P P P` | 12 colours · within 5–12 | Fine bark reads denser than the tree at half size, as recorded for the approved master. |
| MA_PROP_ASH_RUINPILLAR_A_L | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 8–16 |  |
| MA_ENV_ASH_DEADTREE_B_L | 13/15 | `P P P P P P P P U F P P P P P` | 11 colours · within 8–16 | The high fork and narrow stem distinguish B, but its branch outline stays close to the approved tree. |
| MA_ENV_ASH_DEADTREE_C_L | 14/15 | `P P P P P P P P U P P P P P P` | 12 colours · within 8–16 |  |
| MA_ENV_ASH_DEADTREE_D_L | 14/15 | `P P P P P P P P U P P P P P P` | 11 colours · within 8–16 |  |
| MA_ENV_ASH_DEADTREE_E_L | 14/15 | `P P P P P P P P U P P P P P P` | 11 colours · within 8–16 |  |
| MA_ENV_ASH_ROCK_B_M | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · within 5–12 |  |
| MA_ENV_ASH_ROCK_C_M | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 5–12 |  |
| MA_ENV_ASH_ROCK_D_S | 13/15 | `P P P P P P P F U P P P P P P` | 6 colours · within 4–8 | The cleft reads at native size. At half size the two rock faces merge into a single dark mass. |
| MA_ENV_ASH_ROCK_E_M | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 5–12 |  |
| MA_ENV_ASH_ROCK_F_M | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · within 5–12 |  |
| MA_ENV_ASH_ROCK_G_S | 14/15 | `P P P P P P P P U P P P P P P` | 5 colours · within 4–8 |  |
| MA_ENV_ASH_STUMP_B_M | 14/15 | `P P P P P P P P U P P P P P P` | 11 colours · within 5–12 |  |
| MA_ENV_ASH_STUMP_C_M | 14/15 | `P P P P P P P P U P P P P P P` | 11 colours · within 5–12 |  |
| MA_ENV_ASH_DEADGRASS_B_S | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · within 4–8 |  |
| MA_ENV_ASH_DEADGRASS_C_S | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 4–8 |  |
| MA_ENV_ASH_DEBRIS_A_S | 14/15 | `P P P P P P P P U P P P P P P` | 6 colours · within 4–8 |  |
| MA_ENV_ASH_DEBRIS_B_S | 13/15 | `P P P P P P P F U P P P P P P` | 6 colours · within 4–8 | The squared ends identify masonry at native size. The material becomes ambiguous in the half-size cluster. |
| MA_ENV_ASH_DEBRIS_C_S | 14/15 | `P P P P P P P P U P P P P P P` | 7 colours · within 4–8 |  |
| MA_PROP_ASH_BROKENWALL_A_L | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 8–16 |  |
| MA_PROP_ASH_FALLENCOLUMN_A_M | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 5–12 |  |
| MA_PROP_ASH_ALTARSTONE_A_M | 14/15 | `P P P P P P P P U P P P P P P` | 8 colours · within 5–12 |  |
| MA_PROP_ASH_BRAZIER_A_M | 14/15 | `P P P P P P P P U P P P P P P` | 10 colours · within 5–12 |  |
| MA_PROP_ASH_PALISADE_A_M | 14/15 | `P P P P P P P P U P P P P P P` | 12 colours · within 5–12 |  |
| MA_PROP_ASH_CARTWRECK_A_L | 14/15 | `P P P P P P P P U P P P P P P` | 11 colours · within 8–16 |  |
| MA_PROP_ASH_WAYMARKER_A_M | 14/15 | `P P P P P P P P U P P P P P P` | 11 colours · within 5–12 |  |
