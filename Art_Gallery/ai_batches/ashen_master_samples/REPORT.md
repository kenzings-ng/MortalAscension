The five Ashen Wilderness sprites are ready for **offline art review**. The [review page](./review.html) shows all 15 silhouette candidates, the selected designs, native and 4× sprites, thumbnail tests, and per-asset gate notes.

| Sample | Canvas | Core colours | Offline score |
|---|---:|---:|---:|
| Dead tree | 199 × 228 | 11 | 14/15 |
| Basalt rock | 120 × 85 | 7 | 14/15 |
| Dead grass | 63 × 53 | 9 | 14/15 |
| Burnt stump | 105 × 112 | 12 | 13/15 |
| Ruin pillar | 99 × 216 | 8 | 14/15 |

All five first colour blocks failed the cluster check. I preserved those rounds, merged the one- and two-pixel colour islands, and restored the tree’s missing second spur. Each revised export has binary alpha, one connected silhouette, and no colour region smaller than three pixels. The stump lost one density point because its bark reads finer than the tree’s at 50%. [Full report](./REPORT.md)

**Two checks remain open.** Aseprite MCP’s `preflight(mode="live")` repeatedly found the bridge running and the extension disconnected. That was the only MCP call used. The live hand-edit and Aseprite validation still require the extension to reconnect. Gameplay readability also remains unscored for all five assets. I checked native size at PPU 1.0 and 50% offline, but the UE5.8 camera distance and sorting remain unverified.

[PNG exports](./export/) · [Manifest and ground pivots](./export/manifest.json) · [Two-background scene test](./scene-test.png) · [Proposed biome palette](./palette/ash-proposal.json) · [ImageGen originals and prompts](./sources/)