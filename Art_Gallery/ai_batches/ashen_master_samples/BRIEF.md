# Task for Codex: 5 master style samples — Ashen Wilderness (Mortal Ascension)

Work ONLY in this folder `./` (create subfolders as needed). Read-only references: `<repo>/design\art\pixel-art-asset-standard.md` (THE official standard — read it fully and follow it exactly), `<repo>/.proposals\chatgpt-standard-source.md` (source + owner choices; now kept in the repo as `production/plans/art-standard-source-2026-11-29.md`), `<repo>/design\narrative\world\tone-guide.md` and `world-bible.md` (tone; no gore, no sci-fi, no text). No git commands. Your built-in image_gen may write its own cache; copy every original you use into `sources/`.

Tools: your built-in image generation; Python 3 (Windows `python`, stdlib + Pillow if available — check `python -c "import PIL"`; if missing, write pure-stdlib PNG code or ask in the report, do not pip install); the Aseprite MCP server `aseprite-ai-artist` (Aseprite is open; use it to inspect and hand-edit pixels: palette, recolor, validate, draw_batch). Prefer "generate, don't hand-place": write small programs for cleanup and use Aseprite for the final cluster pass and checks.

## The 5 samples (Ashen Wilderness, `MA_` naming, biome code `ASH`)
1. Dead tree — `MA_ENV_ASH_DEADTREE_A_L` (L tier 128–256 px): charred/burnt, 3–5 main branches with clear direction, 2 secondary, big leaning base, a few broken tips; NOT 30 random twigs.
2. Rock — `MA_ENV_ASH_ROCK_A_M` (M tier 64–128): basalt/volcanic, large angular planes, few selective cracks, short sharp highlights, no noise.
3. Grass clump — `MA_ENV_ASH_DEADGRASS_A_S` (S tier 32–64): dead grass, sparse blades, clear growth direction, muted palette, not a noise cluster.
4. Stump — `MA_ENV_ASH_STUMP_A_M` (M tier): burnt stump, wood grain along the trunk, broken silhouette.
5. Ruin prop — `MA_PROP_ASH_RUINPILLAR_A_L` (L tier): broken ancient stone pillar; may carry a FEW faint god-script marks (accent only, no readable letters).

## Process (the standard's workflow — keep all intermediate files)
1. Silhouette pass: for each sample make 3–5 silhouette candidates (black on transparent), pick the best with a one-line reason; save candidates and choice in `<sample>/silhouettes/`.
2. Color block pass with the 20-colour core palette ONLY (hex list in the standard); 5–12 main colours per asset; propose an Ashen biome subset (which core colours, plus at most a few accents) in `palette/ash-proposal.json` and the reasoning — the owner will lock biome hex after reviewing.
3. Pixel cluster pass: clean edges, clusters, highlights; remove noise/orphan pixels; upper-left light; no baked cast shadow or glow; camera 3/4 isometric overhead for these standing assets.
4. Export: PNG RGBA 8-bit, true alpha (0/255), no checkerboard, padding per the standard, `anchor_px` ground pivot per the standard's pivot table, written to `export/<name>.png` and `export/manifest.json` (name, tier, size, colours used, anchor_px).
5. Tests per asset: black silhouette test image, thumbnail test (gameplay size and 50%), and one scene test `scene-test.png` with all 5 placed together on a plain mid-grey AND on a dark background.
6. Self-review: score each asset on the standard's 15-item quality gate (≥13/15 to pass, hard-reject items listed); be strict and honest; if an asset fails, iterate (max 3 rounds) and keep the rejected rounds in `<sample>/rejected/`.
7. `review.html`: one self-contained page (relative image paths, pixelated rendering, light and dark backgrounds) showing for each asset: chosen silhouette + candidates, final sprite at 1×, 4× and gameplay size, black test, palette used, checklist score with notes; plus the scene test and the palette proposal.

Report at the end: paths, per-asset scores, every check that failed and how it was fixed, what Aseprite MCP calls were used, and anything you were unsure about. Never report a failed check as passed.
