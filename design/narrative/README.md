# Narrative — Thế giới, phe phái, nhân vật

> **Trạng thái**: Có canon từ N3 (2026-11-11): `world/world-bible.md`, `world/tone-guide.md`; N4 (2026-11-29): `world/geography.md`, `factions/*.md` (`beacon-league.md`, `amber-see.md`, `mire-knives.md`, `order-of-the-bare-blade.md`, `mending-choir.md`); và N5 lô 1 (2026-11-29): 6 sheet nhánh Hộ Vệ (Guard Line) trong `characters/` (`vanguard.md`, `templar.md`, `berserker.md`, `swordmaster.md`, `dragon-knight.md`, `void-blade.md`). Các nhánh còn lại của `characters/` (N5 lô 2–3) và `bestiary/`, `npcs/` (N6) chưa có nội dung.
> **Lộ trình**: `production/ROADMAP.md` — Giai đoạn N.
> **Nguồn chuẩn**: `production/DECISIONS.md` thắng mọi file trong thư mục này.

Thư mục này là nguồn duy nhất cho thế giới và nhân vật của game. GDD trong `design/gdd/` chỉ trỏ về đây, không lặp lại nội dung.

## Tiền đề đã chốt

Thế giới fantasy có thật. Hệ Thống (cấp độ, class, kỹ năng) là quy luật của thế giới mà cư dân nhìn thấy (DECISIONS §13, bổ sung 2026-11-11). Thế giới, tông và tên nhóm người chơi: xem `world/` (N3). Địa lý (thế giới, vùng, thành, địa điểm) và 5 phe phái: xem `world/geography.md` và `factions/` (N4). Nhân vật nhánh Hộ Vệ (Guard Line, 6 class): xem `characters/` (N5 lô 1, 2026-11-29); các nhánh còn lại (N5 lô 2–3), boss và NPC (N6): chưa quyết.

## Cấu trúc

| Thư mục | Nội dung | Mẫu | Đầu việc |
|---|---|---|---|
| `world/` | `world-bible.md`, `tone-guide.md`, địa lý | Chuẩn mục bên dưới | N3, N4 |
| `factions/` | Mỗi phe phái một file | `.claude/docs/templates/faction-design.md` | N4 |
| `characters/` | Mỗi class một file `<class>.md` | Bộ mục G3-A bên dưới (1 file/class, 2 phần: Narrative + Art Spec kèm Bản Nam & Bản Nữ) | N5 |
| `bestiary/` | Boss và quái theo vùng | Chuẩn mục bên dưới | N6 |
| `npcs/` | NPC có tên theo từng thành | `.claude/docs/templates/narrative-character-sheet.md` *(mẫu không tồn tại; bộ mục chốt ở N6)* | N6 |

Skill `team-narrative` còn ghi vào `design/narrative/lore/` và `design/narrative/dialogue/`. Hai thư mục đó chưa thuộc đầu việc nào của Giai đoạn N; tạo khi có đầu việc cần. Lore của thế giới trong Giai đoạn N nằm ở `world/`.

## Quy tắc

1. **Không tự đặt tên mới.** Không tên thế giới, vùng, thành, địa điểm, phe phái, NPC, boss hay quái mới nào được ghi vào repo trước khi chủ dự án chọn; phương án chưa được chọn chỉ nằm trên trang xem trước. (DECISIONS §13, bổ sung 2026-11-11.)
2. **Mỗi mục ghi mức canon** ở đầu file. Cả ba mức đều là nội dung chủ dự án đã chọn: `Established` (đã chốt), `Provisional` (đã chọn nhưng còn chờ một đầu việc sau của Giai đoạn N xác nhận), `Under Review` (đã chọn, đang mâu thuẫn với file khác và chờ xử lý).
3. **Tên class, nhánh, bậc, vũ khí** lấy nguyên từ DECISIONS §2 và §7. Không viết tên tiếng Việt khác.
4. **Một nơi, một tên.** Tên cũ bị loại giữ trong `design/registry/entities.yaml` thành mục `status: deprecated` kèm `replaced_by:`, không dùng lại trong văn bản.
5. **Đăng ký** mọi tên xuất hiện ở hơn một file vào section `entities` của `design/registry/entities.yaml`, kèm `kind:` và `canon:`.
6. Các quy tắc còn lại theo `.claude/rules/narrative.md`: luật thế giới ghi rõ, bí ẩn có đáp án, lời thoại tối đa 120 ký tự mỗi dòng.

## Chuẩn mục cho file trong `world/` và `bestiary/`

```markdown
# <Tên>

> **Canon**: Established | Provisional | Under Review
> **Người chơi thấy**: Có | Một phần | Không
> **Nguồn quyết định**: <trang đề xuất / ngày chủ dự án chọn>

## Core Concept
## Rules
## History
## Connections
## Player Relevance
## Contradictions Check
```

## Chuẩn mục cho file trong `characters/` (G3-A — chốt 2026-11-29)

Mỗi class một file `design/narrative/characters/<slug>.md`, gồm 2 phần (Narrative + Art Spec có đủ Bản Nam và Bản Nữ theo G1 và bảng chiều cao G2-A):

```markdown
# <Class> — <Chú thích VN>

> **Canon**: Established | Provisional | Under Review
> **Người chơi thấy**: Có | Một phần | Không
> **Nguồn quyết định**: <ngày & trang đề xuất chủ dự án chọn>

| Trường | Giá trị | (Class, Chú thích VN, GameplayTag, Nhánh/Bậc, Vũ khí §7, Master Rig, Nhóm giáp, Địa điểm mở khóa)

## 1. Core Concept
## 2. Origins & World Ties (History / Rules)
## 3. Voice & Sample Lines (≤ 120 ký tự/dòng)
## 4. Visual Specification (Bản Nam & Bản Nữ)
  ### 4.1 Silhouette & Shape Grammar
  ### 4.2 Proportions, Height, Master Rig & Socket Offsets
  ### 4.3 Bản Nam vs Bản Nữ — Giống & Khác
  ### 4.4 4-Tone Color Palette
  ### 4.5 Class Overlays (Crest & Tabard) vs Reference Armor
  ### 4.6 Weapon Profile (§7)
  ### 4.7 Idle & Combat Stance
  ### 4.8 5-Direction Notes
  ### 4.9 Art Gate & Production Notes
## 5. Connections & Player Relevance
## 6. Contradictions Check
```

## Cổng kiểm tra

`python3 Tools/QA/validate_gdd_consistency.py` quét `design/narrative/**/*.md` với cùng bộ luật như GDD. File có tên kiểu `*-review-YYYY-MM-DD*`, `gate-check-*` hoặc chứa `retrospective` bị coi là hồ sơ lịch sử và không được quét, nên không đặt tên file canon theo các kiểu đó.
