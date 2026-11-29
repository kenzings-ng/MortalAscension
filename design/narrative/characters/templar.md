# Templar — Thánh Hiệp Sĩ

> **Canon**: `Established` cho danh mục class, vũ khí (§7), tín ngưỡng `The Amber See`, địa điểm mở khóa `Tomb of Saint Osvan` (N4), giới tính Nam & Nữ (G1), chiều cao/socket G2-A, bảng màu & khối hình ảnh TP2-A, cách ly màu đỏ PK (C6-A); `Provisional` cho phần diễn giải lore đề xuất (TP1-A) và ranh giới lịch sử Saint Osvan (N4/N6); `Under Review` cho các chỗ code/script/test còn lệch (mục 6).
> **Người chơi thấy**: Có (kỳ ngộ thăng chức, ngoại hình paperdoll, thoại mẫu sau khi qua localization; không thấy bảng kỹ thuật socket/code và Contradictions Check).
> **Nguồn quyết định**: Chủ dự án chọn trong phiên Claude Code, 2026-11-29; trang đề xuất N5 lô 1 (vòng sửa 2).

| Trường | Giá trị |
| :--- | :--- |
| **Class (Canon)** | `Templar` |
| **Chú thích VN** | Thánh Hiệp Sĩ (`DECISIONS.md:29`) |
| **GameplayTag** | `Class.Line.Guard.Templar` |
| **Nhánh / Bậc** | Guard Line (Nhánh Hộ Vệ) — Bậc T2 (Trung cấp) |
| **Vũ khí (§7)** | Đại Thuẫn / Khiên Tháp (`Item.Shield.Tower`) + Chùy 1 tay (`Weapon.1H.Mace`) |
| **Master Rig** | Rig 1: Heavy Tank |
| **Nhóm giáp** | Hạng Nặng (`Heavy Plate`, `itemization.md:235`) |
| **Địa điểm mở khóa** | `Rare Promotion Scroll` (`advanced-classes.md:17`) hoặc kỳ ngộ thanh tẩy **Tomb of Saint Osvan** (`geography.md:39-41`) |

---

## 1. Core Concept

`Templar` là pháo đài sống thuần túy nhất của nhánh Hộ Vệ: dựng Đại Thuẫn tháp che kín từ cằm xuống đất, thu hút hận thù (`Taunt`), dựng khiên thánh hóa và tích tụ ánh sáng mảnh thần để phản sát thương (`advanced-classes.md:59`, `game-concept.md:119`).

- **Bản sắc giữa hai trục (TP1-A — `Provisional` cho phần diễn giải vai trò bảo hộ trong `The Amber See`)**: Thuộc Guard Line nhưng mang tín ngưỡng chính thống của **`The Amber See`** (`world-bible.md:65`, `factions/amber-see.md:11,15`). Khác với `Inquisitor` (nhánh Faith — nặng trừng phạt dị giáo), `Templar` đặt trọng tâm vào **che chở và tử thủ** — giữ ngọn lửa còn sót của ba Tòa Thành thay vì cố dựng lại thần.
- **Lộ trình nhánh**: Thăng chức từ `Vanguard` (T1) và là một trong hai đường dẫn lên `Dragon Knight` (T3) (`DECISIONS.md:28-30`, `advanced-classes.md:34-41`).

---

## 2. Origins & World Ties (History / Rules)

- **Gốc gác & lời thề (TP1-A — `Provisional`)**: Các `Templar` là cánh vũ trang bảo vệ tín đồ và điện thờ của `The Amber See`. Họ không chiến đấu để dựng lại vị thần đã chết — trái lại, họ coi ngài như người tử đạo đã hy sinh để giữ ánh sáng cho ba Tòa Thành (`world-bible.md:65`), nên coi hành vi phá niêm phong và ô uế **Tomb of Saint Osvan** của `The Mending Choir` là tội báng bổ không thể dung thứ.
- **Địa điểm mở khóa (canon N4)**: Thanh tẩy **Tomb of Saint Osvan** (`geography.md:39-41`) — lăng mộ vị hiệp sĩ giữ khiên lịch sử của `The Amber See` bị `The Mending Choir` chiếm giữ (`world-bible.md:66`, `factions/mending-choir.md:22`). *(Saint Osvan chỉ là nhân vật lịch sử đã chết trong lore nền, không phải NPC sống hay boss — giữ ranh giới N6 theo `geography.md:41`.)*
- **Quan hệ phe phái (`Provisional`)**:
  - `The Amber See`: Trung thành, đóng vai trò lực lượng hộ vệ điện thờ và tín đồ.
  - `The Beacon League`: Hợp tác giữ trật tự nhưng không nhận lệnh trực tiếp từ Hội Đồng Liên Minh.
  - `The Mending Choir`: Tử thù.
  - Chợ Đen: Khinh ghét dịch vụ cạo dấu Karma bằng mảnh thần lậu (`world-bible.md:50`).

---

## 3. Voice & Sample Lines

- **Giọng điệu**: Trang nghiêm, bền bỉ, không cuồng tín mù quáng — nặng tinh thần che chở hơn trừng phạt (`tone-guide.md:10`).
- **Câu thoại mẫu** *(≤ 120 ký tự/dòng cho localization)*:
  1. `"Ánh lửa trong thành là di chúc cuối của ngài. Ta giữ nó, không dựng nó lại."` *(75 ký tự)*
  2. `"Đứng sau tấm thuẫn này. Dị giáo muốn chạm tới dân thường phải bước qua ta."` *(74 ký tự)*

---

## 4. Visual Specification (Bản Nam & Bản Nữ)

### 4.1 Silhouette & Shape Grammar
- **Khối hình học**: Tòa tháp Gothic (*Gothic Spire*, `character-visual-system.md:81`) đứng thẳng 90° uy nghiêm.
- **Điểm nhận diện 16×16 / 32×32**: Cạnh dựng thẳng tuyệt đối của Đại Thuẫn tháp từ cằm xuống sát đất + chóp mũ nhọn và đôi cánh thép nhỏ vát lên hai bên thái dương.

### 4.2 Proportions, Height, Master Rig & Socket Offsets (G2-A)
- **Kiểu thân**: Kiểu Nặng (*Heavy / Broad*), **Rig 1: Heavy Tank**, tỷ lệ **3.2–3.5 đầu**, canvas `128×128`, PPU `1.0`, khóa cứng chung eo `Y=80` và pivot `(64, 114)` (`pixel-asset-specifications.md` §0).
- **Bảng thông số theo giới tính (G1 + G2-A)**:

| Giới tính | Chiều cao | Chiều rộng vai | Đỉnh mũ | Đường mắt / vành mũ | `Socket_HelmCrest` (32×32) | `Socket_Tabard` (48×64) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản Nam** | **79 px** | **26 px** | `Y=36` | `Y=41` | `(64, 36)` | `(64, 60)` |
| **Bản Nữ** | **77 px** | **23 px** | `Y=38` | `Y=43` | `(64, 38)` | `(64, 60)` |

### 4.3 Bản Nam vs Bản Nữ — Giống & Khác (G1 + G2-A)

| Tiêu chí | Giống nhau (Shared) | Bản Nam | Bản Nữ |
| :--- | :--- | :--- | :--- |
| **Chiều cao & Mốc đầu** | Dáng đứng thẳng 90° cao vươn nhất nhì game, chung eo `Y=80`, pivot `(64, 114)` | 79 px, đỉnh `Y=36`, mắt `Y=41`, Crest `(64, 36)` | 77 px, đỉnh `Y=38`, mắt `Y=43`, Crest `(64, 38)` |
| **Vai & Eo** | Giáp kín thực chiến, dáng tháp Gothic thẳng đứng | Vai 26 px vuông vức, giáp vai khối tháp dày | Vai 23 px thanh gọn hơn, giáp ngực liền khối vát eo nhẹ uy nghi, vạt tabard dưới eo xẻ gọn ôm hông |
| **Mũ & Crest** | Đôi cánh thép nhỏ hai bên thái dương (`CVS:235`), mũ tham chiếu chóp nhọn Gothic | Chóp mũ tham chiếu rộng bản | Chóp mũ thu gọn thanh hơn *(cánh thép dùng chung kích thước dịch socket lên `(64, 38)` hoặc mảnh hơn 1 px nếu tách Crest theo giới)* |
| **Vũ khí & Tabard** | Đại Thuẫn tháp `Item.Shield.Tower` + Chùy 1 tay `Weapon.1H.Mace` + tabard Trắng Xương viền hổ phách dài quá gối | Khối tay và cầu vai dày rộng | Cẳng tay và găng thép ôm gọn hơn |

### 4.4 4-Tone Color Palette (*"Tháp Thép Ánh Hổ Phách"*, TP2-A)
- **Thép đen (*Blackened Iron*, đã duyệt — `vanguard-mood-board.md:83-87`)**: `#E0E6ED` (Specular) · `#7A889B` (Midtone) · `#373F4D` (Shadow) · `#191D24` (Deep).
- **Vàng Hổ Phách (*Amber Gold*, viền thánh tích & rãnh khiên)**: `#FFF2A8` (`pixel-asset-specifications.md:210`) · `#E6A122` (`art-bible.md:82`) · `#B88A30` · `#734E1A` (`vanguard_phase2_design_sheet_review.html:182-187`).
- **Tabard Trắng Xương (*Sacred Bone White*)**: `#FFFFFF` *(lấy từ palette-swap nguyên tố vũ khí Thánh Quang `pixel-asset-specifications.md:284`, mở rộng làm specular vải — chủ dự án chọn 2026-11-29 (N5 lô 1))* · `#E8ECEB` (`art-bible.md:84`) · `#7A889B` · `#373F4D`.
- **Ràng buộc tương phản & cách ly màu**:
  - Giữ bóng đổ xám lạnh `#7A889B`/`#373F4D` đủ sâu trên vải Trắng Xương để không quá chói trong `Ashen Wilderness`.
  - `#E6A122` trùng màu ngữ nghĩa của **đồ rơi `Legendary` / Hào quang Tòa Thành / Boss Stagger** (`itemization.md:595`, `art-bible.md:92`): chỉ dùng làm nét viền mảnh tĩnh trên giáp/khiên, **không** tạo hào quang phát sáng rộng khi Idle.
  - Tuân thủ `C6-A`: cấm `#9E1A1A`, `#EB3C3C`, `#B41E1E`.

### 4.5 Class Overlays (Crest & Tabard) vs Reference Armor (`DECISIONS.md:271`)
- **Lớp bất biến của Templar**:
  - **Crest (`32×32`)**: Đôi cánh thép nhỏ vát lên hai bên thái dương (`character-visual-system.md:235`), đặt theo metadata giới tính Nam `(64, 36)` / Nữ `(64, 38)`.
  - **Tabard (`48×64` tại `(64, 60)`)**: Áo tabard Trắng Xương viền hổ phách thả dài quá đầu gối.
  - **Vũ khí & thế đứng**: Đại Thuẫn tháp dựng đứng che mạn trái + Chùy 1 tay `Weapon.1H.Mace`.
- **Bộ giáp tham chiếu** *(thuộc nhóm chung `Heavy Plate` ở `itemization.md:235`)*: Mũ Greathelm chóp nhọn vòm Gothic, giáp trụ đen dày thẳng đứng.

### 4.6 Weapon Profile (§7)
- **MainHand**: Chùy 1 tay (`Weapon.1H.Mace`), đầu múi thép chạm rãnh hổ phách, giơ ngang hông phải nhô ngoài thân 15–18 px.
- **OffHand**: Đại Thuẫn / Khiên Tháp (`Item.Shield.Tower`) hình chữ nhật vát chóp Gothic dựng từ cằm xuống sát chân.

### 4.7 Idle & Combat Stance
- **Tư thế**: Đứng thẳng 90°, ngực ưỡn cao, chân đóng chắc xuống đất — **ngoại lệ có chủ đích** của quy tắc 80/20 S/C (`pixel-asset-specifications.md:30`, `character-visual-system.md:81`), vẫn giữ độ lệch nhẹ ở tay chùy và vạt tabard để không đơ.
- **VFX (Niagara 2D)**: Phản chiếu cơ chế chặn đòn tích ánh sáng phản sát thương (`game-concept.md:119`, `advanced-classes.md:59`); giữ viền hổ phách ở dạng nét mảnh tĩnh, không tạo hào quang phát sáng rộng khi Idle để tránh lẫn cột sáng loot `Legendary` (`TP2-A`, `itemization.md:595`). *(Chi tiết VFX Niagara chờ Phase 4.)*

### 4.8 5-Direction Notes (`DECISIONS.md:171-173`)
- `S (0°)`: Nổi bật cạnh dựng thẳng tuyệt đối của Đại Thuẫn tháp, chóp mũ nhọn và dải tabard Trắng Xương chính giữa.
- `SE (45°)` *(góc chủ đạo)*: Đại Thuẫn chếch bảo vệ toàn thân trái, chùy giơ ngang hông phải nhô 15–18 px.
- `E (90°)`: Nổi bật chóp mũ Gothic, đôi cánh thép nhỏ bên thái dương và bề dày tấm Đại Thuẫn.
- `NE (135°)` & `N (180°)`: Thấy toàn bộ tấm tabard Trắng Xương viền hổ phách thả dài quá gối sau lưng.
- *Các hướng phía Tây (`SW / W / NW`)*: Lật ngang runtime; chấp nhận khiên/chùy đổi tay theo `DECISIONS.md:173`.

### 4.9 Art Gate & Production Notes
- Cần kiểm tra Overlay Clash (`character-visual-system.md:325-329`) để cánh thép nhỏ hai bên thái dương nằm gọn trong vùng `32×32` của `Socket_HelmCrest` tại `(64, 36)` / `(64, 38)` mà không cắt biên trên canvas `128×128`.
- Bộ proxy hiện tại trong `Scripts/build_class_idle_crest_tabard.py:95` đang vẽ `Tabard_Templar_GoldCross` vàng rực toàn mảng — Phase 4 phải làm lại đúng tabard Trắng Xương `#E8ECEB` viền hổ phách tiết chế.

---

## 5. Connections & Player Relevance

- **Tài liệu liên kết**: `production/DECISIONS.md` (§2, §7, §13), `design/art/pixel-asset-specifications.md` (§0), `design/gdd/advanced-classes.md`, `design/gdd/game-concept.md`, `design/gdd/character-visual-system.md`, `design/gdd/itemization.md`, `design/narrative/world/world-bible.md` (`:65-66`), `design/narrative/world/geography.md` (`:39-41`), `design/narrative/factions/amber-see.md`, `design/narrative/factions/mending-choir.md`.
- **Người chơi thấy trong game**: Kỳ ngộ thanh tẩy **Tomb of Saint Osvan** trước `The Mending Choir`; dáng tháp Gothic cao 79/77 px cầm Đại Thuẫn + Chùy dễ nhận diện lập tức ở vai trò Tanker tổ đội 4 người; tiếng nói của cánh bảo hộ `The Amber See`.

---

## 6. Contradictions Check

Mọi mục dưới đây mang mức **`Under Review`** cho đầu việc code / art / story riêng:

| # | Chủ đề | Nguồn lệch (`file:dòng`) | Hướng xử lý |
| :---: | :--- | :--- | :--- |
| 1 | **Comment C++ xếp nhầm họ vũ khí** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:63` (xếp nhầm Templar vào dòng kiếm 1 tay trong comment) | Đầu việc code riêng (C7-A): xóa Templar khỏi dòng `Blade_1H`, giữ đúng `MaceRelic_1H` (`:69`) khớp `DECISIONS.md:119`. |
| 2 | **Socket mào cố định `(64, 40)` lọt vào đầu 79/77 px** | `Source/ProjectAscendant/Private/Character/PACharacterVisualIdentityTests.cpp:36`; `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:101` | Đầu việc code riêng (G2-A): chuyển sang metadata offset Nam `(64, 36)` / Nữ `(64, 38)` và cập nhật test AC-1. |
| 3 | **Proxy script sai màu tabard** | `Scripts/build_class_idle_crest_tabard.py:91-95` (`Tabard_Templar_GoldCross` toàn mảng vàng `(220, 185, 45)`) | Phase 4: làm lại tabard Trắng Xương `#E8ECEB` viền hổ phách mảnh đúng `TP2-A`. |
| 4 | **Thiếu trường giới tính (G1)** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h`; `Services/Backend/db.py:95-106`; `Services/Backend/service.py:116-160` | Đầu việc code/backend riêng: bổ sung trường giới tính cho nhân vật. |
