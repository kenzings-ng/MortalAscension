# ASH-B03 · Ashen Wilderness

## Approved inventory

The owner approved the non-lava art on 2026-11-29 (“những cái khác ổn”) and molten lava v3 with the _F01–_F04 names on 2026-11-30 (“Duyệt cả hai”). The final delivery contains 114 static tiles, 324 PNG frames for 81 lava tiles, and 29 standing sprites. The gallery shows the final delivery. The original report below records the earlier lava C review. The [v3 report](lava_v3/REPORT.md) supersedes its lava counts and scores.

The source batch keeps `Rejected/` outside this repository. The original run logs are in `D:/Projects/art_ashen_b03/codex_run*.log`. The archived generation scripts refer to that working directory's historical inputs. The staged art can be reproduced from the approved exports in this gallery.

## Offline review (historical)

4 scored 13/15. 219 scored 14/15. No offline score is below 13/15.

[Review gallery](review.html) · [Final scene](qa/scene.png) · [Machine-readable gates](qa/gates.json)

## Batch and verification

- 194 opaque terrain tiles comprise 60 Base, 12 Variation, 58 Special and 64 Wang exports. The batch also contains 29 standing sprites, including five approved masters.
- The owner selected C on 2026-11-29. The pool has dark folded crust, intermittent glowing fissures, a grey shelf, a thin line of heat at the inner bank and two vents.
- The 8 x 8 lava field uses 55 distinct exports. Five vents occupy different tile rows, columns and local offsets. The four connected crust patches use the edge IDs listed in the tile manifest.
- The archived stripe is visible where scorched U repeats in the fourth tile column. In the same 11-pixel-wide strip, the longest run of rows containing crack ink fell from 50 to 8.
- Compared 3,746 horizontal and 3,746 vertical ordered legal joins. Every edge matched, and all eight pure Wang endpoints equal the corresponding A tiles.
- Reassembled 194 centred fixtures, all 16 material and transition grids, and 140 scene cells. Each 8 x 8 Wang grid contains all 16 masks. All 23 prop anchors and visible footprints clear the lava and rim.
- The final cluster audit found zero one- or two-pixel colour islands in the centred tiles. The offline standing checks also passed opacity, palette, source hashes, tiny clusters, silhouettes, thumbnails and master identity.

Earlier terrain overview (external rejection archive) / [Revised terrain overview](qa/terrain-overview.png) / [Lava stress test](qa/tests/lava-8x8.png) / [Shoreline stress test](qa/tests/ash_lava-8x8.png)

## Unchecked and qualified results

- UE5.8 gameplay camera, import filtering, compression, mipmaps and in-engine depth sorting are unchecked for the full batch. Item 9 earns zero on every row. Native and half-size previews provide offline evidence.
- Aseprite 1.3.16.1-dev and extension 0.8.4 connected in live preflight. Opening the first exported PNG required tool approval, which this session disables. Validate then returned invalid_args because no sprite was open. The new tiles have no Aseprite validation result. The earlier standing-sprite MCP pass also remains unchecked.
- 173 exports fall below their colour-count guideline and 1 exceed it. The score uses locked palette membership. Counts and guideline exceptions appear on each row.

## Asset scores

The 15 positions below follow the official gate order. P = pass, F = fail, U = unchecked. Each P earns one point. Tile item 2 uses the seven tileability criteria. The gallery gives each criterion separately. Standing item 9 remains open after the three offline silhouette tests.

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

| Asset | Score | Items 1–15 | Colours vs guideline | Deduction beyond item 9 |
|---|---:|---|---|---|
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
