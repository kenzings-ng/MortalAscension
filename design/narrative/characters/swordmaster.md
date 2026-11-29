# Swordmaster — Kiếm Sư

> **Canon**: `Established` cho danh mục class, lộ trình `Swordmaster (T2) → Void Blade (T3)` (§2), vũ khí (§7 — kiếm 1 tay không khiên), di chỉ `The Old Salle` & tông phái đã tàn `Order of the Bare Blade` (N4), giới tính Nam & Nữ (G1), chiều cao/socket G2-A, khối hình ảnh & bảng màu S2-A, nhóm giáp Hạng Vừa `Medium Leather` (C10-A), làm sạch từ vựng (C4-A), cách ly màu đỏ PK (C6-A); `Provisional` cho phần diễn giải lore đề xuất (S1-A); `Under Review` cho các chỗ code/script/story/test còn lệch (mục 6).
> **Người chơi thấy**: Có (kỳ ngộ `The Old Salle`, ngoại hình paperdoll, thoại mẫu sau khi qua localization; không thấy bảng kỹ thuật socket/code và Contradictions Check).
> **Nguồn quyết định**: Chủ dự án chọn trong phiên Claude Code, 2026-11-29; trang đề xuất N5 lô 1 (vòng sửa 2).

| Trường | Giá trị |
| :--- | :--- |
| **Class (Canon)** | `Swordmaster` |
| **Chú thích VN** | Kiếm Sư (`DECISIONS.md:29`) |
| **GameplayTag** | `Class.Line.Guard.Swordmaster` |
| **Nhánh / Bậc** | Guard Line (Nhánh Hộ Vệ) — Bậc T2 (Trung cấp) |
| **Vũ khí (§7)** | Kiếm 1 tay (`Weapon.1H.Blade`), **không dùng khiên**, tay trái tự do (`DECISIONS.md:121`) |
| **Master Rig** | Rig 2: Agility (`character-visual-system.md:142`) |
| **Nhóm giáp** | Hạng Vừa (`Medium Leather`, C10-A, `itemization.md:236`) |
| **Địa điểm mở khóa** | `Rare Promotion Scroll` (`advanced-classes.md:17`) hoặc giải mã chữ thần khắc đá và hạ tinh anh kiếm thuật tại **The Old Salle** (`geography.md:42-44`) |

---

## 1. Core Concept

`Swordmaster` là ngã rẽ tốc độ và độ chuẩn xác trong nhánh Hộ Vệ: rời bỏ tấm khiên vuông của `Vanguard` để giải phóng hoàn toàn tốc độ vung kiếm, bộ pháp lướt né thanh thoát, phản kích chuẩn xác từng khung hình và đường kiếm sắc bén xuyên giáp (`advanced-classes.md:61`, `game-concept.md:120`).

- **Chuyển trục trong Guard Line**: Khác với `Templar` và `Berserker` giữ Rig 1 Heavy Tank và giáp `Heavy Plate`, `Swordmaster` chuyển sang **Rig 2: Agility** và nhóm giáp **Hạng Vừa (`Medium Leather`, C10-A)**, tạo đường dẫn khóa cứng lên **`Void Blade` (T3)** (`DECISIONS.md:31`).
- **Tông từ vựng (C4-A)**: Giữ khái niệm **Kiếm Tông** (`Order of the Bare Blade`, `tone-guide.md:30`) như một hội kiếm sĩ kiểu trung cổ; bỏ hoàn toàn các từ tiên hiệp (*kiếm khí*, *kiếm ý*) khỏi mô tả chiêu thức và VFX.

---

## 2. Origins & World Ties (History / Rules)

- **Gốc gác & số phận `Order of the Bare Blade` (S1-A — `Provisional`, nối mạch `VB1-A`)**: Không còn ai sống để dạy kiếm ở **The Old Salle** (`factions/order-of-the-bare-blade.md:26`). Các `Swordmaster` ngày nay tự đứng trước những phiến đá khắc chữ thần mà `Order of the Bare Blade` từng chép lại (`world-bible.md:26-27`), bỏ khiên xuống và lặp lại từng nhịp chân cho đến khi cơ thể tự hiểu. Lý do Kiếm Tông sụp đổ từ trước khi ba Tòa Thành thành hình là một cuộc **chia rẽ nội bộ**: một nửa giữ nguyên lưỡi thép phàm trần, nửa kia tìm cách tôi kiếm bằng thứ từ tâm xác thần — ngã rẽ cấm kỵ mở đường lên `Void Blade` (`DECISIONS.md:31`, `void-blade.md`).
- **Địa điểm mở khóa (canon N4)**: **The Old Salle** (*Kiếm Đường Cũ*, `geography.md:42-44`, `skill-progression-system.md:194`) — di chỉ kiếm đường bỏ hoang của `Order of the Bare Blade`.
- **Quan hệ phe phái (`Provisional`)**:
  - `Order of the Bare Blade`: Tôn kính di sản tàn tích (hội đã diệt vong, không còn sư phụ sống).
  - `The Beacon League` & `The Amber See`: Giữ độc lập, không lệ thuộc.
  - `The Mire Knives`: Xem thường thủ đoạn đánh lén từ sau lưng.

---

## 3. Voice & Sample Lines

- **Giọng điệu**: Điềm tĩnh, ngắn, sắc bén — nói ít như một nhát kiếm không thừa lực (`tone-guide.md:10,15`).
- **Câu thoại mẫu** *(≤ 120 ký tự/dòng cho localization)*:
  1. `"Bỏ khiên đi, ngươi mới thấy khoảng hở trong đòn đánh của đối thủ."` *(65 ký tự)*
  2. `"Kiếm Tông đã mất, nhưng vết chém trên đá ở The Old Salle vẫn còn nói."` *(69 ký tự)*

---

## 4. Visual Specification (Bản Nam & Bản Nữ)

### 4.1 Silhouette & Shape Grammar
- **Khối hình học**: Đường kiếm thanh thoát (*Sharp Stance*, `character-visual-system.md:82`) — thân nghiêng 15°, chân trước kiễng nhẹ, tay trái thủ sau lưng, bờ vai trái hoàn toàn tự do.
- **Điểm nhận diện 16×16 / 32×32**: Không khiên, không mũ kín, bờ vai trái thoáng hẳn + lưỡi kiếm đơn vát chéo 45° mảnh nét + đuôi băng trán và áo choàng nửa vai bay nhẹ.

### 4.2 Proportions, Height, Master Rig & Socket Offsets (G2-A)
- **Kiểu thân**: Kiểu Nhanh nhẹn (*Lean / Agile*), **Rig 2: Agility**, tỷ lệ **3.2–3.5 đầu**, canvas `128×128`, PPU `1.0`, khóa cứng chung eo `Y=80` và pivot `(64, 114)` (`pixel-asset-specifications.md` §0). Vai thon hơn `Vanguard` 5–6 px.

| Giới tính | Chiều cao | Chiều rộng vai | Đỉnh đầu | `Socket_HelmCrest` (32×32) | `Socket_Tabard` (48×64) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Bản Nam** | **75 px** | **22 px** | `Y=40` | `(64, 40)` | `(64, 60)` |
| **Bản Nữ** | **73 px** | **20 px** | `Y=42` | `(64, 42)` | `(64, 60)` |

### 4.3 Bản Nam vs Bản Nữ — Giống & Khác (G1 + G2-A)

| Tiêu chí | Giống nhau (Shared) | Bản Nam | Bản Nữ |
| :--- | :--- | :--- | :--- |
| **Chiều cao & Mốc đầu** | Chung eo `Y=80`, pivot `(64, 114)`, đầu để trần lộ băng trán thép | 75 px, đỉnh `Y=40`, Crest `(64, 40)` | 73 px, đỉnh `Y=42`, Crest `(64, 42)` |
| **Vai & Thân** | Bỏ khiên, vai trái thoáng gọn, thế nghiêng 15° sắc cạnh, trang phục kín đáo thực chiến | Vai 22 px, vóc thon săn chắc, áo *brigandine* vuông eo | Vai 20 px, vóc thanh nhẹ, eo áo chiết gọn với vạt dưới hông xẻ sắc |
| **Tóc & Crest** | Băng trán thép mảnh có đuôi vải *Worn Azure* bay sau gáy | Tóc ngắn gọn ôm gáy | Tóc buộc đuôi ngựa thấp gọn sau băng trán bay cùng đuôi vải (dùng Spring Bones tốn 0 frame) |
| **Tabard & Vũ khí** | Áo choàng nửa vai phải *Worn Azure* + dải đai vải chéo hông + kiếm đơn `Weapon.1H.Blade` vát chéo 45° | Vạt choàng nửa vai thẳng bản hơn | Vạt choàng và dải đai cắt chéo thanh gọn hơn |

### 4.4 4-Tone Color Palette (*"Băng Trán Thép & Áo Choàng Nửa Vai Worn Azure"*, S2-A)
> 100% sử dụng bảng màu đã duyệt của `Vanguard` và `SPEC:210` (không thêm màu mới).
- **Giáp mảng nhẹ thép tối (*Blackened Iron*, `vanguard-mood-board.md:83-87`)**: `#E0E6ED` (Specular) · `#7A889B` (Midtone) · `#373F4D` (Shadow) · `#191D24` (Deep).
- **Vải áo choàng nửa vai, dải chéo & đuôi băng trán (*Worn Azure*, `vanguard-mood-board.md:88-92`)**: `#5B8AB5` · `#32527B` · `#1E2F47` · `#101826` *(giữ sợi dây nhận diện T2 kế thừa từ `Vanguard`)*.
- **Điểm sáng bạc lưỡi kiếm**: `#F0F4F8` (`pixel-asset-specifications.md:210`) · `#E8ECEB` (`art-bible.md:84`).
- **Đai da tối (*Leather Belt*, pixel thật đã duyệt trên `Art_Gallery/vanguard_design_sheet_5dir.png`)**: `#543422` · `#301C12`.
- **Cách ly màu đỏ (C6-A)**: Cấm `#9E1A1A`, `#EB3C3C`, `#B41E1E`.

### 4.5 Class Overlays (Crest & Tabard) vs Reference Armor (`DECISIONS.md:271`, C10-A)
- **Lớp bất biến của Swordmaster**:
  - **Crest (`32×32`)**: Băng trán thép mảnh có đuôi vải *Worn Azure* bay nhẹ sau gáy, đặt theo metadata giới tính Nam `(64, 40)` / Nữ `(64, 42)`.
  - **Tabard (`48×64` tại `(64, 60)`)**: Áo choàng ngắn vắt lệch vai phải (chừa trống hoàn toàn bờ vai trái tự do theo `character-visual-system.md:82`) kèm dải đai vải chéo hông buông 1 vạt.
  - **Vũ khí & thế đứng**: Kiếm đơn `Weapon.1H.Blade` chúc 45°, không khiên, tay trái thủ sau lưng.
- **Bộ giáp tham chiếu** *(thuộc nhóm chung **Hạng Vừa `Medium Leather`** theo `C10-A`, `itemization.md:236`)*: Áo giáp *brigandine* (tấm thép mỏng khâu trong vải/da dày) ôm gọn thân trên, đầu để trần lộ băng trán thép để tương phản lập tức với mũ kín `Vanguard`/`Templar`.

### 4.6 Weapon Profile (§7)
- **MainHand**: Kiếm 1 tay (`Weapon.1H.Blade`), lưỡi thon sắc hơn bản kiếm rộng của `Vanguard`, chúc đất góc 45° vươn ngoài chân phải.
- **OffHand**: **Bỏ trống** (`DECISIONS.md:121`, `inventory-system.md:93` — Paperdoll tách biệt `Layer_Arms/Hands` khỏi `Layer_Equipment_Offhand`).

### 4.7 Idle & Combat Stance
- **Line of Action**: Thân người nghiêng 15°, chân trước kiễng nhẹ, tay trái thủ sau lưng, kiếm đơn chúc đất 45° (`character-visual-system.md:82`).
- **VFX (Niagara 2D — C4-A)**: Vệt chém ánh bạc sắc bén trong vắt (*Pure Silver Arc*, `character-visual-system.md:197`) — bỏ cụm *"kiếm khí"* và *"kiếm ý"*.

### 4.8 5-Direction Notes (`DECISIONS.md:171-173`)
- `S (0°)`: Nổi bật dáng nghiêng bất đối xứng không khiên và đường kiếm đơn vát chéo ngoài chân phải.
- `SE (45°)` *(góc chủ đạo)*: Khoe rõ chân trước kiễng nhẹ, bờ vai trái tự do, tay trái giấu sau lưng và lưỡi kiếm vươn sắc.
- `E (90°)`: Profile mỏng gọn hơn hẳn `Vanguard`/`Templar`; đuôi băng trán và vạt choàng bay nhẹ sau lưng.
- `NE (135°)` & `N (180°)`: Lộ rõ tay trái đặt sau thắt lưng và bao kiếm rỗng đeo hông trái.
- *Các hướng phía Tây (`SW / W / NW`)*: Lật ngang runtime; chấp nhận kiếm/vai choàng đổi bên theo `DECISIONS.md:173`.

### 4.9 Art Gate & Production Notes
- **Lưu ý xếp lớp `HelmCrest` đè `Helmet` (`PACharacterVisualIdentityTests.cpp:17`)**: Vì `HelmCrest` có sort priority `36 > 35` của `Helmet`, khi người chơi đội mũ `Greathelm` kín (`itemization.md:235`), cần đặt dải băng trán thép ở **vùng trán cao phía trên khe ngắm** để không cắt ngang khe mắt hay gây cấn lớp.
- Chuyển động phụ của đuôi băng trán, vạt áo choàng nửa vai và đuôi tóc Bản Nữ xử lý bằng PaperZD Spring Bones (0 frame vẽ tay thêm, `character-visual-system.md:192-193`).

---

## 5. Connections & Player Relevance

- **Tài liệu liên kết**: `production/DECISIONS.md` (§2, §7, §13), `design/art/pixel-asset-specifications.md` (§0), `design/gdd/advanced-classes.md`, `design/gdd/game-concept.md`, `design/gdd/character-visual-system.md`, `design/gdd/itemization.md`, `design/gdd/inventory-system.md` (`:93`), `design/narrative/world/geography.md` (`:42-44`), `design/narrative/factions/order-of-the-bare-blade.md`, `design/narrative/characters/void-blade.md`.
- **Người chơi thấy trong game**: Giải mã chữ thần khắc đá tại **The Old Salle** để giác ngộ `Swordmaster`; cảm nhận bước chuyển rõ rệt từ `Vanguard` có khiên sang kiếm sĩ không khiên giáp Hạng Vừa; khám phá dấu vết cuộc chia rẽ dẫn sang `Void Blade`.

---

## 6. Contradictions Check

Mọi mục dưới đây mang mức **`Under Review`** cho đầu việc code / art / story / narrative-sync riêng:

| # | Chủ đề | Nguồn lệch (`file:dòng`) | Hướng xử lý |
| :---: | :--- | :--- | :--- |
| 1 | **Thiếu `Swordmaster` trong C++, story & script (C8-A)** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:44-47,55` (chỉ liệt kê 12/16 class và còn DisplayName `"Khí Công (Monk)"`); `production/epics/presentation-character-visual/story-004-art-lower-body-master-rigs.md:24-27`; `Scripts/build_class_idle_crest_tabard.py:7-14`; `Source/ProjectAscendant/Private/Character/PACharacterVisualIdentityTests.cpp:16,18` | Đầu việc code/story/script riêng (C8-A): bổ sung `Swordmaster` (Rig 2 Agility) cùng đủ 16 class và đổi DisplayName ở `:55` sang `"Tín Đồ (Faith)"`. |
| 2 | **Socket mào cố định `(64, 40)`** | `Source/ProjectAscendant/Private/Character/PACharacterVisualIdentityTests.cpp:36`; `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:101` | Đầu việc code riêng (G2-A): chuyển sang metadata offset theo giới (Nam `(64, 40)` / Nữ `(64, 42)`) và cập nhật test AC-1. |
| 3 | **Đồng bộ lore nguyên nhân Kiếm Tông sụp đổ & tên địa danh** | `design/narrative/factions/order-of-the-bare-blade.md:35,69` (đang ghi `Provisional` chờ N5); `design/gdd/skill-progression-system.md:194` (ghi *"Di chỉ Kiếm Tông"*, chưa ghi tên canon `The Old Salle`) | Đợt đồng bộ nhỏ sau N5: cập nhật chéo kết luận `S1-A` / `VB1-A` sang `order-of-the-bare-blade.md` và tên `The Old Salle` vào `skill-progression-system.md`. |
| 4 | **Thiếu trường giới tính (G1)** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h`; `Services/Backend/db.py:95-106`; `Services/Backend/service.py:116-160` | Đầu việc code/backend riêng: bổ sung trường giới tính cho nhân vật. |
