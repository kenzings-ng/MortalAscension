# Berserker — Cuồng Chiến Sĩ

> **Canon**: `Established` cho danh mục class, vũ khí (§7 — chỉ Đại Đao `Weapon.2H.Heavy`, C7-A), địa điểm mở khóa `Redcleft` (N4), giới tính Nam & Nữ (G1), chiều cao/socket dáng khom G2-A, khối hình ảnh & màu B2-A, cách ly màu đỏ PK (C6-A); `Provisional` cho phần diễn giải lore đề xuất (B1-A); `Under Review` cho các chỗ code/script/test còn lệch (mục 6).
> **Người chơi thấy**: Có (kỳ ngộ `Redcleft`, ngoại hình paperdoll, thoại mẫu sau khi qua localization; không thấy bảng kỹ thuật socket/code và Contradictions Check).
> **Nguồn quyết định**: Chủ dự án chọn trong phiên Claude Code, 2026-11-29; trang đề xuất N5 lô 1 (vòng sửa 2).

| Trường | Giá trị |
| :--- | :--- |
| **Class (Canon)** | `Berserker` |
| **Chú thích VN** | Cuồng Chiến Sĩ (`DECISIONS.md:29`) |
| **GameplayTag** | `Class.Line.Guard.Berserker` |
| **Nhánh / Bậc** | Guard Line (Nhánh Hộ Vệ) — Bậc T2 (Trung cấp) |
| **Vũ khí (§7)** | Vũ khí 2 tay hạng nặng (`Weapon.2H.Heavy` — **chỉ Đại Đao**, `DECISIONS.md:120`, C7-A) |
| **Master Rig** | Rig 1: Heavy Tank |
| **Nhóm giáp** | Hạng Nặng (`Heavy Plate`, `itemization.md:235`) |
| **Địa điểm mở khóa** | `Rare Promotion Scroll` (`advanced-classes.md:17`) hoặc sống sót qua đấu trường quái tinh anh cấp 20+ tại **Redcleft** (`geography.md:36-38`) |

---

## 1. Core Concept

`Berserker` là mặt đối lập liều mạng của `Templar` trong cùng nhánh Hộ Vệ: vứt bỏ khiên để dồn toàn bộ trọng lượng cơ thể vào nhát bổ Đại Đao hai tay có *Super Armor* không bị ngắt chiêu — máu càng thấp đánh càng nhanh và nặng (`advanced-classes.md:60`, `game-concept.md:118`).

- **Chủ đề Dark Fantasy**: Hung dữ, thực chiến, nuốt cơn đau để trụ vững giữa bầy quái vùng 2, nhưng **không điên loạn vô nghĩa** — vẫn giữ phẩm giá cứng cỏi của người sống sót ngoài tường thành (`tone-guide.md:10`).
- **Lộ trình nhánh**: Thăng chức từ `Vanguard` (T1) và là một trong hai đường dẫn lên `Dragon Knight` (T3) (`DECISIONS.md:28-30`, `advanced-classes.md:34-41`).

---

## 2. Origins & World Ties (History / Rules)

- **Gốc gác trong Kelmarn (B1-A — `Provisional`)**: Những chiến binh nhận ra tấm khiên không cứu nổi họ trước bầy tinh anh ở **Ashen Wilderness** đã ném khiên xuống và cầm lấy khối thép nặng nhất có thể vung bằng hai tay. Tại **Redcleft**, hơi nóng từ mảnh thần chôn sâu dưới khe dung nham đốt bừng tia lửa trong người họ — dạy họ cách nuốt cơn đau để giữ thân đứng vững giữa mưa đòn (*Super Armor*).
- **Địa điểm mở khóa (canon N4)**: **Redcleft** (*Hẻm Núi Máu*, `geography.md:36-38`, `skill-progression-system.md:190`) — khe núi dung nham không dân thường ở `Ashen Wilderness` nơi quái tinh anh cấp 20+ tụ tập tranh giành.
- **Quan hệ phe phái (`Provisional`)**:
  - Độc lập, không phe phái nào nắm giữ `Berserker`.
  - Thường làm lính đánh thuê dọn quái cho thương nhân vùng 2.
  - `The Beacon League`: Coi là khó kiểm soát nhưng hữu dụng ngoài tường thành.
  - `The Amber See`: Không màng lễ nghi giáo hội.
  - `The Mire Knives`: Ghét lối đánh lén từ sau lưng.

---

## 3. Voice & Sample Lines

- **Giọng điệu**: Khàn, gắt, ngắn gọn, mang khí chất người quen đối mặt cái chết mỗi ngày — rắn rỏi và giữ phẩm giá (`tone-guide.md:10`).
- **Câu thoại mẫu** *(≤ 120 ký tự/dòng cho localization)*:
  1. `"Khiên chỉ làm chậm nhát chém. Muốn sống ở Redcleft thì đánh mạnh hơn nỗi đau."` *(77 ký tự)*
  2. `"Máu chảy nhiều nhất là lúc lưỡi đao này nặng tay nhất. Tiến lên."` *(64 ký tự)*

---

## 4. Visual Specification (Bản Nam & Bản Nữ)

### 4.1 Silhouette & Shape Grammar
- **Khối hình học**: Tam giác phình ngang (*Bulky Wedge*, `character-visual-system.md:80`) — lưng gù 25° về trước, đầu rụt giữa hai vai cuồn cuộn.
- **Điểm nhận diện 16×16 / 32×32**: Phiến Đại Đao vác chéo vai nhô ra ngoài thân **18 px** + cặp sừng thú thô ráp chĩa ngang hai bên đầu + cầu vai bất đối xứng.

### 4.2 Proportions, Height, Master Rig & Socket Offsets (G2-A)
- **Kiểu thân**: Kiểu Nặng (*Heavy / Broad*), **Rig 1: Heavy Tank**, tỷ lệ **3.2–3.5 đầu**, canvas `128×128`, PPU `1.0`, khóa cứng chung eo `Y=80` và pivot `(64, 114)` (`pixel-asset-specifications.md` §0).
- **Quy ước đo chiều cao dáng khom**: Chiều cao `75 px` (Nam) / `73 px` (Nữ) đo trực tiếp theo đỉnh đầu ở dáng Idle khom lưng 25°, cột sống gập và đầu hơi chúi trước `X+2`.

| Giới tính | Chiều cao (dáng khom 25°) | Chiều rộng vai | Đỉnh đầu / mũ | `Socket_HelmCrest` (32×32) | `Socket_Tabard` (48×64) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Bản Nam** | **75 px** | **28 px** | `Y=40` | `(64, 40)` | `(64, 60)` |
| **Bản Nữ** | **73 px** | **25 px** | `Y=42` | `(64, 42)` | `(64, 60)` |

### 4.3 Bản Nam vs Bản Nữ — Giống & Khác (G1 + G2-A)

| Tiêu chí | Giống nhau (Shared) | Bản Nam | Bản Nữ |
| :--- | :--- | :--- | :--- |
| **Chiều cao & Mốc đầu** | Khom 25° sẵn sàng lao bổ, đầu hơi chúi `X+2`, chung eo `Y=80`, pivot `(64, 114)` | 75 px, đỉnh `Y=40`, Crest `(64, 40)` | 73 px, đỉnh `Y=42`, Crest `(64, 42)` |
| **Vai & Thân giáp** | Cầu vai trái đóng đinh tán to bản bất đối xứng (vai phải gọn vác đao), giáp thực chiến kín đáo | Vai 28 px dày cuồn cuộn, đai bụng bản rộng | Vai 25 px săn chắc hạng nặng, giáp ngực da-thép ôm sát hơn với đai chéo xích sắt tạo dáng hình nêm sắc nét |
| **Đầu & Tóc** | Cặp sừng thú xương cũ chĩa ngang (Crest), mũ sắt thô hở cằm hoặc nửa mũ | Tóc bờm ngắn rối sau gáy | Tóc buộc cao rối hoặc tết dày rủ lệch sau lưng tăng chuyển động phụ khi vung đao |
| **Tabard & Vũ khí** | Lớp phủ da thú sờn rách buộc xích sắt + Đại Đao `Weapon.2H.Heavy` vác chéo vai nhô 18 px | Tấm da thú rộng bản ngang vai | Dải da thú cắt vát sắc gọn theo eo |

### 4.4 4-Tone Color Palette (*"Da Thú Hẻm Núi & Xích Sắt"*, B2-A)
- **Thép đen xước nặng**: `#7A889B` · `#373F4D` · `#191D24` (`vanguard-mood-board.md:85-87`, giảm specular bóng bẩy để thô ráp hơn `Vanguard`).
- **Da thú & đai buộc**: `#826343` · `#6C503A` *(mượn bảng lõi `pixel-art-asset-standard.md:63`, chủ dự án chọn 2026-11-29 (N5 lô 1))* · `#543422` · `#301C12` *(pixel thật đã duyệt trên `Art_Gallery/vanguard_design_sheet_5dir.png`)*.
- **Sừng thú xương cũ**: `#E8ECEB` (`art-bible.md:84`) · `#B0A6A0` · `#6A6470` *(mượn bảng lõi `pixel-art-asset-standard.md:62`, chủ dự án chọn 2026-11-29 (N5 lô 1))* · `#2C3038` (`art-bible.md:80`).
- **Dải vải buộc rách đỏ gỉ trầm (*C6-A*)**: `#762C32` · `#4C2429` *(mượn bảng lõi `pixel-art-asset-standard.md:64`, chủ dự án chọn 2026-11-29 (N5 lô 1))*. **Cấm tuyệt đối** `#9E1A1A`, `#EB3C3C`, `#B41E1E`.

### 4.5 Class Overlays (Crest & Tabard) vs Reference Armor (`DECISIONS.md:271`)
- **Lớp bất biến của Berserker**:
  - **Crest (`32×32`)**: Cặp sừng thú thô ráp chĩa ngang (`character-visual-system.md:234`), đặt theo metadata giới tính Nam `(64, 40)` / Nữ `(64, 42)`.
  - **Tabard (`48×64` tại `(64, 60)`)**: Lớp phủ da thú sờn rách buộc xích sắt ngang ngực/hông.
  - **Vũ khí & thế đứng**: Đại Đao `Weapon.2H.Heavy` vác chéo vai nhô ngoài biên thân 18 px, tư thế lưng gù 25°.
- **Bộ giáp tham chiếu** *(thuộc nhóm chung `Heavy Plate` ở `itemization.md:235`)*: Cầu vai trái đóng đinh tán to bản bất đối xứng (vai phải gọn để vác đao), mũ sắt thô hở cằm hoặc nửa mũ lộ tóc/bờm xõa sau gáy (`character-visual-system.md:80`).

### 4.6 Weapon Profile (§7 & C7-A)
- **MainHand (2 tay khóa cứng `bIsTwoHanded = true`, không khiên)**: **Chỉ Đại Đao** (`Weapon.2H.Heavy`, `DECISIONS.md:120`, C7-A — bỏ ghi chú *"Đại Rìu"* ở `advanced-classes.md:60`).
- **Góc cầm**: Vác chéo ngang vai phải khi Idle, mũi/bản đao vươn ra ngoài silhouette 18 px; quét rộng 160° tầm 300 cm có Hyper-Armor khi chiến đấu (`itemization.md:200`).

### 4.7 Idle & Combat Stance
- **Line of Action**: Lưng còng gù về phía trước 25°, đầu rụt giữa hai vai cuồn cuộn, tư thế dã thú săn mồi sẵn sàng lao bổ (`character-visual-system.md:80`).
- **VFX (Niagara 2D)**: Chưa đặc tả VFX chi tiết ngoài ràng buộc `C6-A` (không dùng màu đỏ `#9E1A1A`/`#EB3C3C`/`#B41E1E` để tránh lẫn PK/Telegraph; chi tiết hiệu ứng chiến đấu & *Super Armor* chờ Phase 4).

### 4.8 5-Direction Notes (`DECISIONS.md:171-173`)
- `S (0°)`: Thấy rõ cặp sừng xương chĩa ngang hai bên đầu và thân Đại Đao khổng lồ nghiêng chéo sau vai.
- `SE (45°)` *(góc chủ đạo)*: Nổi bật khối lưng gù 25°, cầu vai trái to bản và lưỡi Đại Đao vươn xa 18 px sau vai.
- `E (90°)`: Profile thể hiện rõ góc gập cột sống, sừng ngang và bờm tóc/tết tóc sau gáy.
- `NE (135°)` & `N (180°)`: Khoe trọn bản rộng Đại Đao gác ngang lưng và tấm da thú buộc xích sắt.
- *Các hướng phía Tây (`SW / W / NW`)*: Lật ngang runtime; chấp nhận bên vác đao và cầu vai bất đối xứng đổi bên theo `DECISIONS.md:173`.

### 4.9 Art Gate & Production Notes
- Sừng thú chĩa ngang (xương sáng `#E8ECEB`/`#B0A6A0`) phải tách biệt rõ ở 16×16 và 32×32 so với cặp sừng thép vuốt ngược về sau của `Dragon Knight`.
- Khi sản xuất Phase 4, thay thế màu đỏ tươi `(160, 40, 20)` của script proxy `Scripts/build_class_idle_crest_tabard.py:69` bằng sắc đỏ gỉ trầm `#762C32`/`#4C2429`.

---

## 5. Connections & Player Relevance

- **Tài liệu liên kết**: `production/DECISIONS.md` (§2, §7, §13), `design/art/pixel-asset-specifications.md` (§0), `design/gdd/advanced-classes.md`, `design/gdd/game-concept.md`, `design/gdd/character-visual-system.md`, `design/gdd/itemization.md`, `design/gdd/skill-progression-system.md` (`:190`), `design/narrative/world/geography.md` (`:36-38`).
- **Người chơi thấy trong game**: Đấu trường tinh anh cấp 20+ tại **Redcleft**; dáng gù 25° vác Đại Đao + sừng ngang + da thú buộc xích rất dễ nhận diện trong hỗn chiến mở; cảm giác liều mạng đổi máu lấy sát thương *Super Armor*.

---

## 6. Contradictions Check

Mọi mục dưới đây mang mức **`Under Review`** cho đầu việc code / art / story riêng:

| # | Chủ đề | Nguồn lệch (`file:dòng`) | Hướng xử lý |
| :---: | :--- | :--- | :--- |
| 1 | **Comment C++ họ vũ khí 2H Heavy** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:64` (còn liệt kê thêm class khác ngoài Berserker ở `Heavy_2H`) | Đầu việc code riêng (C7-A): sửa comment chỉ giữ `Berserker` đúng `DECISIONS.md:120,219`. |
| 2 | **Socket mào cố định `(64, 40)`** | `Source/ProjectAscendant/Private/Character/PACharacterVisualIdentityTests.cpp:36`; `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:101` | Đầu việc code riêng (G2-A): hỗ trợ metadata offset theo giới (Nam `(64, 40)` / Nữ `(64, 42)`) và cập nhật test AC-1. |
| 3 | **Màu proxy script lệch chuẩn C6-A** | `Scripts/build_class_idle_crest_tabard.py:69` (`accent` đỏ `(160, 40, 20)`) | Phase 4: chuyển sang đỏ gỉ trầm `#762C32`/`#4C2429` theo `B2-A` & `C6-A`. |
| 4 | **Thiếu trường giới tính (G1)** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h`; `Services/Backend/db.py:95-106`; `Services/Backend/service.py:116-160` | Đầu việc code/backend riêng: bổ sung trường giới tính cho nhân vật. |
