# Ashen Wilderness B02 · v2

[Compare v1 (left) and v2 (right)](compare-v1-v2.png) · [Scene](scene/scene-preview.png) · [Prop checkerboard](alpha-check.png) · [5×5 terrain samples](terrain_base/preview-5x5.png)

All four source sheets were redrawn with Codex built-in image_gen. The rejected v1 batch was moved into [v1/](v1/), including hidden working files and logs. All 213 file hashes matched before and after the move.

## Published assets

| Output | Contents |
|---|---|
| [Base terrain](terrain_base/tiles/terrain-bundle.json) | 12 opaque 64×64 tiles, three variants each, five colours per tile. [Atlas](terrain_base/atlas.png), [seam metrics](terrain_base/seams.json), [palette and provenance](terrain_base/provenance.json). |
| [ash_scorched](terrain_transitions/ash_scorched/tiles/terrain-bundle.json) | 16 opaque 64×64 Wang tiles. [Atlas](terrain_transitions/ash_scorched/atlas.png), [8×8 preview](terrain_transitions/ash_scorched/preview-8x8.png), [corner masks](terrain_transitions/ash_scorched/preview-masks.json). |
| [ash_lava](terrain_transitions/ash_lava/tiles/terrain-bundle.json) | 16 opaque 64×64 Wang tiles. [Atlas](terrain_transitions/ash_lava/atlas.png), [8×8 preview](terrain_transitions/ash_lava/preview-8x8.png), [corner masks](terrain_transitions/ash_lava/preview-masks.json). |
| [basalt_ash](terrain_transitions/basalt_ash/tiles/terrain-bundle.json) | 16 opaque 64×64 Wang tiles. [Atlas](terrain_transitions/basalt_ash/atlas.png), [8×8 preview](terrain_transitions/basalt_ash/preview-8x8.png), [corner masks](terrain_transitions/basalt_ash/preview-masks.json). |
| [basalt_scorched](terrain_transitions/basalt_scorched/tiles/terrain-bundle.json) | 16 opaque 64×64 Wang tiles. [Atlas](terrain_transitions/basalt_scorched/atlas.png), [8×8 preview](terrain_transitions/basalt_scorched/preview-8x8.png), [corner masks](terrain_transitions/basalt_scorched/preview-masks.json). |
| [Large props](props_large/pack/prop-pack.json) | 4 sprites, each with anchor and footprint. [Finished sheet](props_large/sheet.png). |
| [Small props](props_small/pack/prop-pack.json) | 12 sprites, each with anchor and footprint. [Finished sheet](props_small/sheet.png). |
| [Roadside props](props_roadside/pack/prop-pack.json) | 8 sprites, each with anchor and footprint. [Finished sheet](props_roadside/sheet.png). |

[Scene corner grid and tile variants](scene/layout.json) · [Y-sorted prop placements](scene/placements.json) · [Prompts](prompts/) · [Run logs](logs/) · [Rejected v2 processing attempts](attempts/) · [Machine-readable QA](qa.json) · [Pixel counts](pixel-counts.tsv)

## Review measurements

Mean linear-sRGB relative luminance across all 12,288 pixels per material was **0.22404 for ash** and **0.04700 for basalt**. The road is **79.02% darker**. Values are normalized to 0–1, with linear RGB weights 0.2126, 0.7152 and 0.0722.

All 512 legal Wang joins passed strict seam QC at the original 1.25 threshold. All eight endpoint tiles match base variant 1 pixel for pixel. The 14 mixed ash/lava masks use a 3.2-pixel nominal charcoal band and a 1.15-pixel bright inner line. Rasterization varies with the contour angle. The other five lava colours include the ember highlight.

The 14×10 corner grid contains zero three-material cells. All three lava variants occur in its seven full lava cells, with no identical horizontal or vertical neighbours. The 5×5 base preview also avoids identical edge neighbours. The 8×8 transition previews mix base variants using a fixed random seed. Three authored variants still have recognizable motifs over large areas.

The scene draws all 24 props in ground-anchor order. The pine and branching dead tree were moved onto ash to show their silhouettes. The third large prop retains the asset ID `petrified-tree` for compatibility. Its v2 sprite depicts carbonized wood. Footprints are extractor suggestions and have not been playtested.

Every prop has both transparent and opaque pixels, exclusively binary alpha, and zero opaque magenta pixels.

| Prop | Opaque colours | Transparent pixels |
|---|---:|---:|
| [broken-oak](props_large/pack/broken-oak/prop.png) | 26 | 36617 |
| [pine-snag](props_large/pack/pine-snag/prop.png) | 22 | 42474 |
| [petrified-tree](props_large/pack/petrified-tree/prop.png) | 23 | 40699 |
| [basalt-spire](props_large/pack/basalt-spire/prop.png) | 25 | 32374 |
| [thorn-bramble](props_small/pack/thorn-bramble/prop.png) | 27 | 7478 |
| [ash-mound](props_small/pack/ash-mound/prop.png) | 27 | 7895 |
| [obsidian-shards](props_small/pack/obsidian-shards/prop.png) | 27 | 7699 |
| [ember-rock](props_small/pack/ember-rock/prop.png) | 29 | 7086 |
| [fallen-log](props_small/pack/fallen-log/prop.png) | 27 | 7348 |
| [burnt-stump](props_small/pack/burnt-stump/prop.png) | 26 | 7196 |
| [sulfur-vent](props_small/pack/sulfur-vent/prop.png) | 30 | 7080 |
| [dead-grass](props_small/pack/dead-grass/prop.png) | 29 | 8390 |
| [marsh-mushrooms](props_small/pack/marsh-mushrooms/prop.png) | 28 | 7865 |
| [marsh-reeds](props_small/pack/marsh-reeds/prop.png) | 24 | 7574 |
| [pillar-stub](props_small/pack/pillar-stub/prop.png) | 30 | 7145 |
| [cinder-stones](props_small/pack/cinder-stones/prop.png) | 29 | 7818 |
| [iron-brazier](props_roadside/pack/iron-brazier/prop.png) | 28 | 6767 |
| [palisade](props_roadside/pack/palisade/prop.png) | 25 | 6154 |
| [cart-wreck](props_roadside/pack/cart-wreck/prop.png) | 25 | 6181 |
| [waymarker](props_roadside/pack/waymarker/prop.png) | 25 | 6776 |
| [tent-frame](props_roadside/pack/tent-frame/prop.png) | 25 | 6943 |
| [mining-ore](props_roadside/pack/mining-ore/prop.png) | 29 | 6708 |
| [lantern-post](props_roadside/pack/lantern-post/prop.png) | 24 | 7064 |
| [supply-crates](props_roadside/pack/supply-crates/prop.png) | 26 | 5696 |

## Source originals

- [terrain_base original](terrain_base/source/generated.png) · [route plan](terrain_base/route-plan.json) · [provenance](terrain_base/source/provenance.json) · `$CODEX_HOME/generated_images/01a224a1-a91e-70e2-9ac0-6dc9ebebb7bb/exec-06e70863-ca3b-4b14-9c5d-688293221453.png`
- [props_large original](props_large/source/generated.png) · [route plan](props_large/route-plan.json) · [provenance](props_large/source/provenance.json) · `$CODEX_HOME/generated_images/01a224a1-a91e-70e2-9ac0-6dc9ebebb7bb/exec-d2ee42ed-05cb-4f03-85ab-e71cdbe0be5e.png`
- [props_small original](props_small/source/generated.png) · [route plan](props_small/route-plan.json) · [provenance](props_small/source/provenance.json) · `$CODEX_HOME/generated_images/01a224a1-a91e-70e2-9ac0-6dc9ebebb7bb/exec-21e3ce3c-dd7b-4175-b4ac-de24f2ac0cb4.png`
- [props_roadside original](props_roadside/source/generated.png) · [route plan](props_roadside/route-plan.json) · [provenance](props_roadside/source/provenance.json) · `$CODEX_HOME/generated_images/01a224a1-a91e-70e2-9ac0-6dc9ebebb7bb/exec-72bb68b3-4cad-4b81-8a4a-316656fdbda4.png`

## Earlier QA results

The first two lava-bank builds failed. The second aligned the contour at shared ports. Selecting a different continuous strip of the generated lava for the shared tile edges resolved the remaining failures. The first replacement strip also failed the base wrap check. Ash smoothing introduced seams against scorched earth, so the final recipe retained the box-filtered powder texture. Shifting the basalt/ash port to pixel 29 and keeping the basalt/scorched port at pixel 32 resolved the road joins. Two verification runs exposed the same four-colour third ash tile. Selecting rare ember highlights within each variant restored the fifth value. The final base and all four Wang sets were rebuilt and rechecked together.

[logs/base-03.txt](logs/base-03.txt)

```text
error: Terrain atlas QC failed:
- lava-3 has a seam (ratio 1.35 > 1.25) where its top/bottom edges wrap.
```

[logs/wang-01.txt](logs/wang-01.txt)

```text
error: Terrain atlas QC failed:
- Wang join ash-lava-12 below ash-lava-3 has a seam (ratio 1.58 > 1.25).
- Wang join ash-lava-12 below ash-lava-7 has a seam (ratio 1.29 > 1.25).
- Wang join ash-lava-12 below ash-lava-11 has a seam (ratio 1.49 > 1.25).
- Wang join ash-lava-12 below ash-lava-15 has a seam (ratio 1.28 > 1.25).
```

[logs/wang-02.txt](logs/wang-02.txt)

```text
error: Terrain atlas QC failed:
- Wang join ash-lava-12 below ash-lava-3 has a seam (ratio 1.58 > 1.25).
- Wang join ash-lava-12 below ash-lava-7 has a seam (ratio 1.29 > 1.25).
```

[logs/wang-04.txt](logs/wang-04.txt)

```text
error: Terrain atlas QC failed:
- Wang join ash-scorched-9 below ash-scorched-3 has a seam (ratio 1.44 > 1.25).
- Wang join ash-scorched-10 below ash-scorched-3 has a seam (ratio 1.41 > 1.25).
- Wang join ash-scorched-11 below ash-scorched-3 has a seam (ratio 1.47 > 1.25).
- Wang join ash-scorched-12 below ash-scorched-3 has a seam (ratio 1.44 > 1.25).
- Wang join ash-scorched-9 below ash-scorched-7 has a seam (ratio 1.44 > 1.25).
- Wang join ash-scorched-10 below ash-scorched-7 has a seam (ratio 1.41 > 1.25).
- Wang join ash-scorched-11 below ash-scorched-7 has a seam (ratio 1.47 > 1.25).
- Wang join ash-scorched-12 below ash-scorched-7 has a seam (ratio 1.44 > 1.25).
- Wang join ash-scorched-9 below ash-scorched-11 has a seam (ratio 1.44 > 1.25).
- Wang join ash-scorched-10 below ash-scorched-11 has a seam (ratio 1.41 > 1.25).
- Wang join ash-scorched-11 below ash-scorched-11 has a seam (ratio 1.47 > 1.25).
- Wang join ash-scorched-12 below ash-scorched-11 has a seam (ratio 1.44 > 1.25).
- Wang join ash-scorched-9 below ash-scorched-15 has a seam (ratio 1.44 > 1.25).
- Wang join ash-scorched-10 below ash-scorched-15 has a seam (ratio 1.41 > 1.25).
- Wang join ash-scorched-11 below ash-scorched-15 has a seam (ratio 1.47 > 1.25).
- Wang join ash-scorched-12 below ash-scorched-15 has a seam (ratio 1.44 > 1.25).
```

[logs/wang-05.txt](logs/wang-05.txt)

```text
error: Terrain atlas QC failed:
- Wang join basalt-ash-9 right of basalt-ash-5 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-10 right of basalt-ash-5 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-13 right of basalt-ash-5 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-9 right of basalt-ash-7 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-10 right of basalt-ash-7 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-13 right of basalt-ash-7 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-9 right of basalt-ash-13 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-10 right of basalt-ash-13 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-13 right of basalt-ash-13 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-9 right of basalt-ash-15 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-10 right of basalt-ash-15 has a seam (ratio 1.25 > 1.25).
- Wang join basalt-ash-13 right of basalt-ash-15 has a seam (ratio 1.25 > 1.25).
```

[logs/wang-06.txt](logs/wang-06.txt)

```text
error: Terrain atlas QC failed:
- Wang join basalt-scorched-10 below basalt-scorched-3 has a seam (ratio 1.29 > 1.25).
- Wang join basalt-scorched-11 below basalt-scorched-3 has a seam (ratio 1.27 > 1.25).
- Wang join basalt-scorched-10 below basalt-scorched-7 has a seam (ratio 1.29 > 1.25).
- Wang join basalt-scorched-11 below basalt-scorched-7 has a seam (ratio 1.27 > 1.25).
- Wang join basalt-scorched-10 below basalt-scorched-11 has a seam (ratio 1.29 > 1.25).
- Wang join basalt-scorched-11 below basalt-scorched-11 has a seam (ratio 1.27 > 1.25).
- Wang join basalt-scorched-10 below basalt-scorched-15 has a seam (ratio 1.29 > 1.25).
- Wang join basalt-scorched-11 below basalt-scorched-15 has a seam (ratio 1.27 > 1.25).
```

[logs/verification-final.txt](logs/verification-final.txt)

```text
Traceback (most recent call last):
  File "$HOME/MortalAscension/art_ashen_b02/verify_batch.py", line 126, in <module>
    audit()
    ~~~~~^^
  File "$HOME/MortalAscension/art_ashen_b02/verify_batch.py", line 57, in audit
    assert all(colours[str(folder / v['path'])] == 5 for v in variants)
           ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```

[logs/verification.txt](logs/verification.txt)

```text
Traceback (most recent call last):
  File "$HOME/MortalAscension/art_ashen_b02/verify_batch.py", line 126, in <module>
    audit()
    ~~~~~^^
  File "$HOME/MortalAscension/art_ashen_b02/verify_batch.py", line 57, in audit
    assert all(colours[str(folder / v['path'])] == 5 for v in variants)
           ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```

### Archived v1 warning

```text
props dropped more than 1% of their cell's visible pixels (see dropped_components and dropped_area): {'dead-grass': 0.025}
```

Retained components down to one pixel and reran extraction and pixel checks.

[Original v1 warning log](v1/logs/small-01.log) · [Archived v1 QA](v1/qa.json) · [Final v2 verification log](logs/audit-final.txt)
