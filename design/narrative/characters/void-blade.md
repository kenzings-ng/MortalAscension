# Void Blade — Hư Không Kiếm

> **Canon**: `Established` cho danh mục class, lộ trình khóa cứng `Swordmaster (T2) → Void Blade (T3)` (§2), vũ khí (§7 — `Weapon.1H.Blade`), giới tính Nam & Nữ (G1), chiều cao/socket G2-A, khối hình ảnh & bảng màu VB2-A (bỏ sừng, dùng nửa mặt nạ rạn tím), đổi tên kỹ năng **Rift Sever** (*Vết Cắt Rãnh Vực*, VB3-A), nhóm giáp Hạng Vừa `Medium Leather` (C10-A), cách ly màu đỏ PK (C6-A); `Provisional` cho phần diễn giải lore đề xuất (VB1-A, nối mạch `S1-A`, tên/vị trí *Lãnh Chúa Khe Nứt Hư Không* chờ N6); `Under Review` cho các chỗ code/script/test/GDD ngoài phạm vi còn lệch (mục 6).
> **Người chơi thấy**: Có (kỳ ngộ T3, ngoại hình paperdoll, kỹ năng *Rift Sever*, thoại mẫu sau khi qua localization; không thấy bảng kỹ thuật socket/code và Contradictions Check).
> **Nguồn quyết định**: Chủ dự án chọn trong phiên Claude Code, 2026-11-29; trang đề xuất N5 lô 1 (vòng sửa 2).

| Trường | Giá trị |
| :--- | :--- |
| **Class (Canon)** | `Void Blade` |
| **Chú thích VN** | Hư Không Kiếm (`DECISIONS.md:30`) |
| **GameplayTag** | `Class.Line.Guard.VoidBlade` |
| **Nhánh / Bậc** | Guard Line (Nhánh Hộ Vệ) — Bậc T3 (Cao cấp) |
| **Vũ khí (§7)** | Kiếm đơn Hư Không (`Weapon.1H.Blade`, `DECISIONS.md:123`) |
| **Master Rig** | Rig 2: Agility (`character-visual-system.md:142`) |
| **Nhóm giáp** | Hạng Vừa (`Medium Leather`, C10-A, `itemization.md:236`) |
| **Địa điểm mở khóa** | Thăng chức khóa cứng từ `Swordmaster` (T2) bằng `Epic Promotion Scroll` (`advanced-classes.md:18`) + đánh bại *Lãnh Chúa Khe Nứt Hư Không* (`game-concept.md:131`, `skill-progression-system.md:196` — tên & vị trí cụ thể thuộc N6) |

---

## 1. Core Concept

`Void Blade` là ngã rẽ cấm kỵ ở đỉnh nhánh Kiếm: tốc độ cắt xé cực hạn, cú lướt hóa dịch chuyển tức thời, tàn ảnh Hư Không và kỹ năng đặc trưng **Rift Sever** (*Vết Cắt Rãnh Vực*, VB3-A) xé vết rách Hư Không khép lại nổ trễ sau 1 giây (`advanced-classes.md:63`, `game-concept.md:131`).

- **Luật thế giới bắt buộc (`world-bible.md:35-36`, `tone-guide.md:34,46`)**: **Hư Không không phải vũ trụ hay khoảng trống sci-fi** — nó là **một cơn đói** mọc ra nơi thần tính rút đi, mạnh nhất ở `Forbidden Sanctum` và các rãnh vực. **Quặng Hư Không** (`blacksmithing-system.md:64,78`) là thần tính bị Hư Không ăn qua rồi đông lại: cứng nhất, rèn được, nhưng mang theo cơn đói.
- **Đổi tên kỹ năng tránh trùng IP (VB3-A)**: Đổi tên kỹ năng cũ đã loại *"Judgement Cut"* (`tone-guide.md:47`) thành **`Rift Sever`** (*Vết Cắt Rãnh Vực*): *"Nhát kiếm xé một vết rách Hư Không mỏng trên không trung; sau 1 giây, cơn đói khép vết rách lại và gây sát thương bùng nổ."*

---

## 2. Origins & World Ties (History / Rules)

- **Gốc gác & cái giá của Hư Không (VB1-A — `Provisional`, nối mạch `S1-A`)**: Đi hết đường thép phàm trần của `Swordmaster`, một số `Ascendant` bước vào rãnh vực Hư Không đối mặt *Lãnh Chúa Khe Nứt Hư Không* và cầm lên thanh kiếm rèn từ **Quặng Hư Không** (`world-bible.md:36`). Mỗi nhát chém mở ra một vết đói nhỏ xé rách thực tại quanh mục tiêu; cái giá phải trả (`tone-guide.md:16`) là chính cơn đói ấy liên tục gặm vào tia lửa trên cánh tay cầm kiếm. Đây cũng là ngã rẽ cấm kỵ từng khiến `Order of the Bare Blade` rạn nứt thuở xưa (`swordmaster.md`, `factions/order-of-the-bare-blade.md:35,69`).
- **Quan hệ phe phái (`Provisional`)**:
  - `The Amber See`: E ngại `Void Blade` như kẻ đã chạm vào ô uế.
  - `The Beacon League`: Theo dõi sát sao.
  - `The Mending Choir`: Căm ghét vì lưỡi kiếm Hư Không có thể cắt thẳng vào mảnh thần.
  - Chợ Đen: Giao dịch lạnh lùng khi cần nguyên liệu vùng 3 (`Forbidden Sanctum`).
- **Lộ trình & quy tắc thế giới**: Lộ trình chốt cứng `Swordmaster (T2) → Void Blade (T3)` (`DECISIONS.md:31`); đổi class thực hiện tại Tòa Thành (`world-bible.md:31`).

---

## 3. Voice & Sample Lines

- **Giọng điệu**: Khô, lạnh, đứt đoạn gọn gàng — như người đang kìm một thứ đói khát ngay trong lòng bàn tay (`tone-guide.md:10,16`).
- **Câu thoại mẫu** *(≤ 120 ký tự/dòng cho localization)*:
  1. `"Lưỡi kiếm này không cắt bằng thép. Nó để cơn đói ăn qua chỗ ta vừa đi."` *(70 ký tự)*
  2. `"Chạm vào Quặng Hư Không một lần, tay ngươi không bao giờ ấm lại nữa."` *(68 ký tự)*

---

## 4. Visual Specification (Bản Nam & Bản Nữ)

### 4.1 Silhouette & Shape Grammar
- **Khối hình học**: Đường zigzag bất ổn (*Fractured Zigzag*, `character-visual-system.md:87`) — thân nghiêng lệch như tàn ảnh, một tay giấu sau lưng, một tay cầm kiếm mảnh dốc ngược.
- **Điểm nhận diện 16×16 / 32×32**: Tà áo choàng rách răng cưa bay ngược chiều gió + lưỡi kiếm mảnh dốc ngược + nửa mặt nạ rạn ánh tím `#A855F7` (không có sừng).

### 4.2 Proportions, Height, Master Rig & Socket Offsets (G2-A)
- **Kiểu thân**: Kiểu Nhanh nhẹn (*Lean / Agile*), **Rig 2: Agility**, tỷ lệ **3.2–3.5 đầu**, canvas `128×128`, PPU `1.0`, khóa cứng chung eo `Y=80` và pivot `(64, 114)` (`pixel-asset-specifications.md` §0).

| Giới tính | Chiều cao | Chiều rộng vai | Đỉnh đầu | `Socket_HelmCrest` (32×32) | `Socket_Tabard` (48×64) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Bản Nam** | **75 px** | **21 px** | `Y=40` | `(64, 40)` | `(64, 60)` |
| **Bản Nữ** | **73 px** | **19 px** | `Y=42` | `(64, 42)` | `(64, 60)` |

### 4.3 Bản Nam vs Bản Nữ — Giống & Khác (G1 + G2-A)

| Tiêu chí | Giống nhau (Shared) | Bản Nam | Bản Nữ |
| :--- | :--- | :--- | :--- |
| **Chiều cao & Mốc đầu** | Dáng nghiêng zigzag lệch trục `X` nhẹ, chung eo `Y=80`, pivot `(64, 114)` | 75 px, đỉnh `Y=40`, Crest `(64, 40)` | 73 px, đỉnh `Y=42`, Crest `(64, 42)` |
| **Vai & Thân giáp** | Giáp nhẹ Obsidian ôm thân kín đáo, không cầu vai cồng kềnh | Vai 21 px, cổ áo dựng cao góc cạnh, tà áo choàng rách bản rộng hơn ở lưng | Vai 19 px, dáng mảnh sắc như mũi dao cắt gió, giáp ngực da-thép vát chéo bất đối xứng gọn eo |
| **Tóc & Crest** | Nửa mặt nạ / vòng trán thép đen rạn nứt tỏa ánh tím `#A855F7` (**bỏ hoàn toàn sừng**) | Tóc ngắn tối rối nhẹ | Tóc dài tối màu cắt xéo bay ngược gió hòa cùng vạt áo choàng răng cưa |
| **Tabard & Vũ khí** | Áo choàng rách răng cưa loang viền `#6A1B9A` bay ngược gió + kiếm đơn mảnh `Weapon.1H.Blade` dốc ngược | Vạt răng cưa dài bản rộng | Vạt răng cưa mảnh sắc, nhịp bay thoáng hơn |

### 4.4 4-Tone Color Palette (*"Nửa Mặt Nạ Rạn Tím & Áo Choàng Rách Răng Cưa"*, VB2-A)
- **Giáp nhẹ & vải Obsidian / Charcoal**: `#373F4D` · `#2C3038` · `#191D24` · `#121316` (`art-bible.md:79-80`, `vanguard-mood-board.md:86-87`).
- **Điểm phát quang Hư Không (*Void Purple*)**: `#6A1B9A` (`art-bible.md:95`) · `#E9D5FF` · `#A855F7` · `#181124` *(lấy từ bảng palette-swap nguyên tố vũ khí Hư Không `pixel-asset-specifications.md:283`, mở rộng dùng cho khe rạn Crest & viền vải Tabard — chủ dự án chọn 2026-11-29 (N5 lô 1))*.
- **Thép lưỡi kiếm tối sắc**: `#E0E6ED` (viền mảnh) · `#7A889B` (`vanguard-mood-board.md:84-85`).
- **Ràng buộc cách ly & tiết chế màu**:
  - Tiết chế diện tích `#E9D5FF`/`#A855F7` thành nét rạn mảnh trên mặt nạ và mép loang viền tà áo để không lẫn với cột sáng đồ rơi **`Epic`** (`#A855F7` tại `itemization.md:608`).
  - Tuân thủ `C6-A`: cấm `#9E1A1A`, `#EB3C3C`, `#B41E1E`.

### 4.5 Class Overlays (Crest & Tabard) vs Reference Armor (`DECISIONS.md:271`, C10-A)
- **Lớp bất biến của Void Blade**:
  - **Crest (`32×32`)**: Nửa mặt nạ / vòng trán thép đen rạn nứt tỏa ánh tím mảnh `#A855F7` (**bỏ hoàn toàn sừng** để tránh trùng silhouette với `Berserker` và `Dragon Knight`, sửa hướng `VoidHorns` của script proxy `build_class_idle_crest_tabard.py:102`), đặt theo metadata giới tính Nam `(64, 40)` / Nữ `(64, 42)`.
  - **Tabard (`48×64` tại `(64, 60)`)**: Tà áo choàng rách răng cưa dài bay ngược chiều gió (`character-visual-system.md:87`), loang viền `#6A1B9A`.
  - **Vũ khí & thế đứng**: Kiếm đơn mảnh `Weapon.1H.Blade` cầm dốc ngược, tay còn lại giấu sau lưng.
- **Bộ giáp tham chiếu** *(thuộc nhóm chung **Hạng Vừa `Medium Leather`** theo `C10-A`, `itemization.md:236`)*: Giáp da-thép tối gọn ôm thân, không cầu vai cồng kềnh.

### 4.6 Weapon Profile (§7)
- **MainHand**: Kiếm đơn Hư Không (`Weapon.1H.Blade`, `DECISIONS.md:123`), lưỡi dài mảnh như đường chỉ rèn từ Quặng Hư Không, cầm dốc ngược chìa ra ngoài biên thân.
- **OffHand**: Bỏ trống (tay còn lại giấu sau lưng giữ thế).

### 4.7 Idle & Combat Stance
- **Line of Action**: Dáng zigzag nghiêng lệch trục `X` nhẹ như tàn ảnh, trọng tâm sẵn sàng dịch chuyển tức thời (`character-visual-system.md:87`).
- **VFX (Niagara 2D — `tone-guide.md:34,46`)**: Vệt chém tím than kèm tàn tro Hư Không (`character-visual-system.md:198`); vết rách mảnh của **`Rift Sever`** giữ trên không trung 1 giây rồi co rút khép lại gây nổ. **Tuyệt đối không** dùng hiệu ứng ngôi sao, thiên hà hay plasma.

### 4.8 5-Direction Notes (`DECISIONS.md:171-173`)
- `S (0°)`: Nổi bật dáng nghiêng lệch không đối xứng, lưỡi kiếm mảnh dốc ngược và vạt áo rách xòe lệch một bên.
- `SE (45°)` *(góc chủ đạo)*: Thấy rõ một tay giấu sau lưng, kiếm dốc ngược chìa ngoài thân và viền răng cưa áo choàng bay ngược chiều bước.
- `E (90°)`: Profile xé răng cưa cực mạnh (Bản Nữ kết hợp lọn tóc dài cắt xéo bay ngược gió).
- `NE (135°)` & `N (180°)`: Khoe trọn tấm áo choàng xé rách viền tím than và bàn tay giấu sau lưng.
- *Các hướng phía Tây (`SW / W / NW`)*: Lật ngang runtime; chấp nhận tay kiếm và hướng xé tà áo đổi bên theo `DECISIONS.md:173`.

### 4.9 Art Gate & Production Notes
- **Lưu ý xếp lớp `HelmCrest` đè `Helmet` (`PACharacterVisualIdentityTests.cpp:17`)**: Vì `HelmCrest` có sort priority `36 > 35` của `Helmet`, khi người chơi đội mũ `Greathelm` kín (`itemization.md:235`), nửa mặt nạ / vòng trán rạn tím sẽ vẽ đè lên mặt trước mũ sắt — cần thiết kế bố cục vùng trán/mắt gọn sắc để bám gọn mặt mũ không gây cấn lớp.
- Thay thế hoàn toàn asset proxy có sừng `Crest_VoidBlade_VoidHorns` (`Scripts/build_class_idle_crest_tabard.py:102`) bằng nửa mặt nạ rạn tím ở Phase 4.

---

## 5. Connections & Player Relevance

- **Tài liệu liên kết**: `production/DECISIONS.md` (§2, §7, §13), `design/art/pixel-asset-specifications.md` (§0), `design/gdd/advanced-classes.md` (`:63`), `design/gdd/game-concept.md` (`:131`), `design/gdd/character-visual-system.md` (`:87,142,198`), `design/gdd/itemization.md` (`:236`), `design/gdd/blacksmithing-system.md` (`:64,78`), `design/narrative/world/world-bible.md` (`:35-36`), `design/narrative/world/tone-guide.md` (`:34,46-47`), `design/narrative/factions/order-of-the-bare-blade.md`, `design/narrative/characters/swordmaster.md`.
- **Người chơi thấy trong game**: Đích đến T3 của lộ trình `Swordmaster → Void Blade`; trải nghiệm lưỡi kiếm Quặng Hư Không, dịch chuyển tức thời và chiêu nổ trễ 1 giây **Rift Sever** (*Vết Cắt Rãnh Vực*); câu chuyện hậu quả về cơn đói Hư Không gắn với sự rạn nứt của Kiếm Tông.

---

## 6. Contradictions Check

Mọi mục dưới đây mang mức **`Under Review`** cho đầu việc code / art / GDD-sync / N6 riêng:

| # | Chủ đề | Nguồn lệch (`file:dòng`) | Hướng xử lý |
| :---: | :--- | :--- | :--- |
| 1 | **Proxy script dùng `VoidHorns` có sừng** | `Scripts/build_class_idle_crest_tabard.py:102` (`Crest_VoidBlade_VoidHorns`) | Phase 4 (VB2-A): thay bằng nửa mặt nạ / vòng trán rạn tím `#A855F7`, bỏ sừng hoàn toàn. |
| 2 | **Socket mào cố định `(64, 40)`** | `Source/ProjectAscendant/Private/Character/PACharacterVisualIdentityTests.cpp:36`; `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:101` | Đầu việc code riêng (G2-A): hỗ trợ metadata offset theo giới (Nam `(64, 40)` / Nữ `(64, 42)`) và cập nhật test AC-1. |
| 3 | **Trùng cơ chế giữa *Hư Không Trảm (Void Slash)* và `Rift Sever` trong Starter Kit** | `design/gdd/skill-progression-system.md:47,49` (Starter Kit ghi Active 1 *Hư Không Trảm (Void Slash)* — *"Cắt không gian để lại vết nứt nổ sau 1s"*, **cùng cơ chế nổ trễ 1 giây** với **`Rift Sever`** [`VB3-A`], và Passive *Vết Cắt Thứ Nguyên* còn dùng từ không-thời gian) | **`Under Review` — chờ chủ dự án quyết** (KHÔNG tự sửa GDD ở N5): quyết định hợp nhất/đổi *Hư Không Trảm (Void Slash)* thành **`Rift Sever`** hay tách thành hai kỹ năng khác cơ chế, đồng thời rà lại từ ngữ *"cắt không gian"* / *Vết Cắt Thứ Nguyên* cho khớp luật Hư Không là cơn đói. *(Cờ cũ tại `tone-guide.md:47` đã được cập nhật xong ở vòng sửa 1.)* |
| 4 | **Tên & vị trí *Lãnh Chúa Khe Nứt Hư Không*** | `design/gdd/game-concept.md:131`; `design/gdd/skill-progression-system.md:196` | **N6**: chốt tên canon tiếng Anh và vị trí cụ thể của boss T3. |
| 5 | **Thiếu trường giới tính (G1)** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h`; `Services/Backend/db.py:95-106`; `Services/Backend/service.py:116-160` | Đầu việc code/backend riêng: bổ sung trường giới tính cho nhân vật. |
