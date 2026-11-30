# Ashen Wilderness — 5 mẫu chuẩn (master style samples)

> **Trạng thái**: Chủ dự án duyệt ngày 2026-11-29 (trả lời "Duyệt 5 mẫu" sau khi xem trang duyệt). Đây là mẫu chuẩn cho sản xuất asset Ashen Wilderness theo `design/art/pixel-art-asset-standard.md`.
> **Nguồn gốc**: sinh bằng image generation của Codex CLI, làm sạch bằng script (gộp đốm màu 1–2 pixel, alpha nhị phân, ép về bảng màu lõi), chấm theo checklist 15 mục. Lượt đầu cả 5 mẫu trượt kiểm tra cluster và đã được sửa. Chi tiết ở `THIRD_PARTY_ASSETS.md` §5.5.

| Asset | Tier | Canvas | Số màu | Tự chấm | Pivot (`anchor_px`) |
|---|---|---:|---:|---:|---|
| `MA_ENV_ASH_DEADTREE_A_L` | L | 199 × 228 | 11 | 14/15 | (67, 191) — giữa gốc |
| `MA_ENV_ASH_ROCK_A_M` | M | 120 × 85 | 7 | 14/15 | (57, 69) — giữa đáy tiếp xúc |
| `MA_ENV_ASH_DEADGRASS_A_S` | S | 63 × 53 | 9 | 14/15 | (15, 43) — gốc cụm cỏ |
| `MA_ENV_ASH_STUMP_A_M` | M | 105 × 112 | 12 | 13/15 | (51, 88) — giữa thân ở gốc |
| `MA_PROP_ASH_RUINPILLAR_A_L` | L | 99 × 216 | 8 | 14/15 | (49, 177) — tâm đế |

- `manifest.json`: kích thước, màu dùng, pivot, bbox của từng asset.
- `palette-ash.json`: bảng màu Ashen đã chốt (tập con của bảng lõi + `#FFC45C` vàng ember cho điểm nóng dung nham và than hồng).
- `scene-test.png`: 5 mẫu đặt chung trên nền xám trung tính và nền tối.

**Chưa kiểm** (ghi khi duyệt): lượt chỉnh tay trong Aseprite qua MCP (extension mất kết nối lúc chạy) và kiểm tra trong UE5.8 ở khoảng cách camera gameplay.
