# Vanguard — Tiên Phong

> **Canon**: `Established` cho danh mục class, vũ khí (§7), hướng art *Iron Bastion* (§10), giới tính Nam & Nữ (G1), chiều cao/socket G2-A, bộ mục G3-A, mào đỏ gỉ trầm (V3-A / C6-A), trọng tâm 60/40 (V4-A), giữ họa tiết chữ thập đồng cổ trên khiên đã duyệt (V5-A phần hình ảnh), từ vựng kỹ năng (C4-A), giữ 4 file nữ cũ làm legacy (C9-B) và định hướng Phase 4 (C5-A); `Provisional` cho phần diễn giải lore đề xuất (V1-A, V2-A, ý nghĩa thế tục của dấu thập gắn đội tiên phong `The Beacon League` trong V5-A, cảm giác chơi chờ playtest); `Under Review` cho các chỗ code/script/story/test còn lệch (mục 6).
> **Người chơi thấy**: Có (thông tin class khi nhận class đầu tiên qua nhiệm vụ thử thách T1 — cách trình bày chờ GDD hệ thống nhiệm vụ, trang bị/paperdoll, thoại mẫu sau khi qua localization; không thấy bảng kỹ thuật socket/code và Contradictions Check).
> **Nguồn quyết định**: Chủ dự án chọn trong phiên Claude Code, 2026-11-29; trang đề xuất N5 lô 1 (vòng sửa 2); cách nhận class đầu tiên theo khối `DECISIONS.md` §13 "Chọn nghề qua nhiệm vụ sau phần mở đầu".

| Trường | Giá trị |
| :--- | :--- |
| **Class (Canon)** | `Vanguard` |
| **Chú thích VN** | Tiên Phong (`DECISIONS.md:28`) |
| **GameplayTag** | `Class.Line.Guard.Vanguard` |
| **Nhánh / Bậc** | Guard Line (Nhánh Hộ Vệ) — Bậc T1 (Sơ cấp) |
| **Vũ khí (§7)** | Kiếm 1 tay (`Weapon.1H.Blade`) + Khiên Sắt Vuông (`Item.Shield.Square`) |
| **Master Rig** | Rig 1: Heavy Tank |
| **Nhóm giáp** | Hạng Nặng (`Heavy Plate`, `itemization.md:235`) |
| **Địa điểm mở khóa** | Khởi đầu tại **Verdant Bastion** (`geography.md:29`); nhận làm class đầu tiên khi hoàn thành nhiệm vụ thử thách riêng của `Vanguard` sau phần mở đầu ~15–20 phút (nơi diễn ra phần mở đầu, nhiệm vụ thử thách và chi tiết nhiệm vụ chờ GDD hệ thống nhiệm vụ — chủ dự án duyệt) |

---

## 1. Core Concept

`Vanguard` là tuyến đầu kiên cố của nhánh Hộ Vệ — *"Bức Tường Thép Bất Hoại"* (`foundational-classes.md:23`), giữ trọn tạo hình giáp trụ hiệp sĩ gothic nặng và khiên sắt vuông của hướng art **Iron Bastion** (`DECISIONS.md:175`).

- **Hợp nhất giữa độ bền Tank nặng và nhịp Parry/càn lướt (V1-A — `Provisional` về cảm giác chơi chờ playtest)**: Giữ nguyên toàn bộ chỉ số và kỹ năng GDD (`120 HP`, `120 Posture`, `110 Stamina`, tốc chạy `520 cm/s`, cửa sổ Perfect Parry `0.15s`, *Shield Bash* lao `300 cm`, *Earth Splitter*). Trong lore và định hướng hoạt ảnh, giáp của `Vanguard` là **giáp đột kích khớp động** (*Articulated Frontline Plate*) có khớp vai–hông linh hoạt trên nền áo vải *Worn Azure*: khi đứng yên giữ dáng đầm chắc của Rig 1, còn khi vào đòn (`Weapon.1H.Blade`) bật gọn sang cú giật khiên và quét kiếm dứt khoát theo nhịp *Children of Morta* (`vanguard-mood-board.md:46-50`).
- **Vai trò nhánh**: Là gốc Bậc T1 duy nhất dẫn sang cả nhánh nặng (`Templar`, `Berserker` → `Dragon Knight`) lẫn nhánh kiếm nhanh (`Swordmaster` → `Void Blade`) (`DECISIONS.md:28-31`).
- **Chủ đề Dark Fantasy**: Phàm nhân đứng vững trước lưỡi đao Lãnh Chúa bằng thép rèn, kỷ luật đội hình và phản xạ căn từng tích tắc, thay vì chờ phép màu (`tone-guide.md:10,14`).

---

## 2. Origins & World Ties (History / Rules)

- **Gốc gác trong Kelmarn (V2-A — `Provisional`)**: Kiểu giáp thép đen và tabard xanh hải quân *Worn Azure* là quy cách chiến tuyến đầu tiên mà các đội tiên phong mở cổng **Verdant Bastion** dùng khi dọn đường ra **Verdant Frontier**. Các `Ascendant` mang tia lửa sau khi thức tỉnh thường học thế thủ khiên vuông cơ bản từ truyền thống quân đồn trú **`The Beacon League`**, nhưng không bị ràng buộc phải phục tùng Liên Minh trọn đời.
- **Dấu thập đồng cổ trên khiên (V5-A — `Provisional` về diễn giải lore theo `V2-A`)**: Mặt khiên vuông giữ nguyên dấu thập đồng cổ như trên design sheet đã duyệt (`Art_Gallery/vanguard_design_sheet_5dir.png`), định nghĩa là **nẹp chữ thập gia cố thép thế tục** của đội tiên phong `The Beacon League`, không phải biểu tượng tôn giáo của `The Amber See`.
- **Quan hệ phe phái (`Provisional`)**:
  - `The Beacon League`: Gần gũi thực tế nhờ dùng chung kỷ luật chiến tuyến và quy cách giáp khởi đầu.
  - `The Amber See`: Tôn trọng nhưng giữ khoảng cách thế tục.
  - `The Mire Knives`: Cảnh giác trên tuyến đường ngoài thành.
  - `The Mending Choir`: Chống đối trực diện.
- **Mở khóa & quy tắc thế giới**: Không chọn ở màn tạo nhân vật; nhân vật khởi đầu tại **Verdant Bastion** (`geography.md:29`) và nhận `Vanguard` làm class đầu tiên khi hoàn thành nhiệm vụ thử thách riêng của class này sau phần mở đầu ~15–20 phút (`foundational-classes.md:42`; chỉ là bước gameplay, cốt truyện tia lửa của vị thần giữ nguyên; nơi diễn ra và chi tiết nhiệm vụ chờ GDD hệ thống nhiệm vụ — chủ dự án duyệt). Mọi thao tác đổi Class hoặc hoán đổi Chính ↔ Phụ chỉ thực hiện tại Tòa Thành (`world-bible.md:31`, `DECISIONS.md:301`); giới tính giữ nguyên khi đổi class (G1).

---

## 3. Voice & Sample Lines

- **Giọng điệu**: Trầm tĩnh, gọn gàng, thực dụng kiểu người lính chiến tuyến đã thấy đồng đội ngã xuống trước Lãnh Chúa (`tone-guide.md:10`).
- **Câu thoại mẫu** *(≤ 120 ký tự/dòng cho localization)*:
  1. `"Giữ vững mũi chân. Khiên còn nguyên thì hàng sau còn đường sống."` *(64 ký tự)*
  2. `"Chữ thần dạy cách vung kiếm, nhưng giữ được nhịp đỡ hay không là ở tay ta."` *(74 ký tự)*

---

## 4. Visual Specification (Bản Nam & Bản Nữ)

### 4.1 Silhouette & Shape Grammar
- **Khối hình học**: Hình thang đáy lớn (*Heavy Trapezoid*, `character-visual-system.md:76`), bề rộng tổng đo thật trên design sheet **43–53 px** (`PROGRESS.md:1202`).
- **Điểm nhận diện 16×16 / 32×32**: Khối khiên sắt vuông góc cạnh chiếm 35–40% mạn trái + bờm lông đỏ gỉ trầm gọn trên đỉnh mũ + mũi kiếm hạ 45°.

### 4.2 Proportions, Height, Master Rig & Socket Offsets (G2-A)
- **Kiểu thân**: Kiểu Nặng (*Heavy / Broad*), **Rig 1: Heavy Tank**, tỷ lệ **3.2–3.5 đầu** (không chibi), canvas `128×128`, PPU `1.0`, khóa cứng chung eo `Y=80` và pivot bàn chân `(64, 114)` (`pixel-asset-specifications.md` §0).
- **Bảng thông số theo giới tính (G1 + G2-A)**:

| Giới tính | Chiều cao | Chiều rộng vai | Đỉnh mũ | Đường mắt / vành mũ | `Socket_HelmCrest` (32×32) | `Socket_Tabard` (48×64) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản Nam** *(mốc gốc đã đo)* | **75 px** | **28 px** | `Y=40` | `Y=44` | `(64, 40)` | `(64, 60)` |
| **Bản Nữ** | **73 px** | **25 px** | `Y=42` | `Y=46` | `(64, 42)` | `(64, 60)` |

### 4.3 Bản Nam vs Bản Nữ — Giống & Khác (G1 + G2-A)
> Nguyên tắc chung: Bản Nữ mặc giáp thực chiến đầy đủ, không khuôn ngực phô trương phản thực tế (`tone-guide.md:10`, `vanguard-mood-board.md:41-42`).

| Tiêu chí | Giống nhau (Shared) | Bản Nam *(đã đo design sheet)* | Bản Nữ *(theo G1 + G2-A)* |
| :--- | :--- | :--- | :--- |
| **Chiều cao & Mốc đầu** | Chung đường eo `Y=80`, pivot `(64, 114)`, tỷ lệ 3.2–3.5 đầu | 75 px, đỉnh `Y=40`, mắt `Y=44`, Crest `(64, 40)` | 73 px, đỉnh `Y=42`, mắt `Y=46`, Crest `(64, 42)` |
| **Vai & Eo** | Khối hình thang vững + khiên vuông che mạn trái | Vai rộng 28 px, giáp ngực thẳng hộp, ống chân giáp dày | Vai 25 px (thon hơn 3 px), giáp ngực tấm liền vát eo chữ V nhẹ gọn, giáp hông hơi xòe che đùi |
| **Mũ & Đầu** | Mũ Greathelm kín mặt, khe ngắm tối ánh `#FFB446`, bờm đỏ gỉ trầm | Đỉnh mũ phẳng vuông vức, cổ dày | Greathelm thu gọn 1–2 px bề ngang, vát hàm sắc hơn; tùy chọn lọn tóc buộc thấp tối màu thò ngắn 2–3 px sau gáy (`E/NE/N`) |
| **Lớp phủ & Vũ khí** | Bờm đỏ gỉ trầm, tabard *Worn Azure*, khiên vuông `Item.Shield.Square`, kiếm `Weapon.1H.Blade` | Tấm cầu vai khối vuông dày | Cầu vai xếp tầng vát chéo gọn hơn, găng tay và xà cạp ôm chân hơn |

### 4.4 4-Tone Color Palette
- **Thép đen (*Blackened Iron*, đã duyệt — `vanguard-mood-board.md:83-87`)**: `#E0E6ED` (Specular) · `#7A889B` (Midtone) · `#373F4D` (Shadow) · `#191D24` (Deep).
- **Vải Tabard (*Worn Azure*, đã duyệt — `DECISIONS.md:269`, `vanguard-mood-board.md:88-92`)**: `#5B8AB5` (Specular) · `#32527B` (Midtone) · `#1E2F47` (Shadow) · `#101826` (Deep).
- **Đồng cổ (*Antique Bronze*, viền khiên/nẹp chữ thập/khóa/chuôi — đã duyệt, `vanguard_phase2_design_sheet_review.html:182-187`)**: `#F5D06E` · `#B88A30` · `#734E1A` *(Deep `#191D24`)*.
- **Đai da (*Leather Belt*, pixel thật đã duyệt trên `Art_Gallery/vanguard_design_sheet_5dir.png`)**: `#543422` (Midtone) · `#301C12` (Shadow) · `#191D24` (Deep).
- **Ánh mắt khe mũ (*pixel thật đã duyệt trên `Art_Gallery/vanguard_design_sheet_5dir.png`*)**: `#FFB446` (1–2 px tiết chế).
- **Mào đỏ gỉ trầm (*V3-A* + *C6-A*, mượn từ bảng lõi môi trường `pixel-art-asset-standard.md:64`, chủ dự án chọn 2026-11-29 (N5 lô 1))**: `#A23D37` (Specular — giữ diện tích nhỏ để tách biệt trực giác với đỏ PK) · `#762C32` (Midtone) · `#4C2429` (Shadow) · `#191D24` (Deep).
- **Quy tắc cách ly màu đỏ (C6-A)**: Giữ nguyên luật cách ly tuyệt đối tại `itemization.md:595` và `art-bible.md:91` không ngoại lệ; **cấm tuyệt đối** `#9E1A1A`, `#EB3C3C`, `#B41E1E` trên mọi ramp nhân vật.

### 4.5 Class Overlays (Crest & Tabard) vs Reference Armor (`DECISIONS.md:271`)
- **Lớp bất biến của Vanguard** *(giữ nguyên khi thay mọi bộ giáp Paperdoll)*:
  - **Crest (`32×32`)**: Bờm lông ngựa gọn vát ngược về sau (nhô 5–6 px trên đỉnh mũ, đỏ gỉ trầm `V3-A`), đặt theo metadata giới tính Nam `(64, 40)` / Nữ `(64, 42)`.
  - **Tabard (`48×64` tại `(64, 60)`)**: Dải vải *Worn Azure* rách nhẹ gấu áo chạy qua rãnh ngực và rủ giữa hai chân.
  - **Vũ khí & thế đứng**: Tay phải `Weapon.1H.Blade` mũi hạ 45°, tay trái `Item.Shield.Square` che 35–40% thân trái.
- **Bộ giáp tham chiếu / khởi đầu minh họa** *(thuộc hệ giáp chung `Heavy Plate` ở `itemization.md:235`, không khóa riêng cho class)*: Mũ Greathelm đỉnh phẳng, giáp ngực thép rèn xước thực chiến trên áo lót tối, xà cạp sắt khớp gối, đai da `#543422`/`#301C12` khóa đồng.

### 4.6 Weapon Profile (§7)
- **MainHand**: Kiếm bản rộng 1 tay (`Weapon.1H.Blade`), chuôi đồng cổ, mũi hạ 45° vươn ngoài biên thân 15–20 px.
- **OffHand**: Khiên Sắt Vuông (`Item.Shield.Square`), mặt thép xước có viền đinh tán và nẹp chữ thập gia cố đồng cổ (`V5-A`).

### 4.7 Idle & Combat Stance
- **Trọng tâm 60/40 (V4-A)**: Giữ trọng tâm 60/40 của `character-visual-system.md:76` và xác nhận là **ngoại lệ có chủ đích** khớp trực tiếp `Art_Gallery/vanguard_design_sheet_5dir.png` (vẫn có lệch nhẹ ở tay kiếm/khiên để không đơ theo `SPEC §0`).
- **VFX (Niagara 2D)**: Vệt chém màu thép xám văng tia lửa cam (`character-visual-system.md:196`); Perfect Parry lóe tia lửa kim loại vàng cam và vòng sóng khúc xạ (`foundational-classes.md:365`).
- **Từ vựng kỹ năng đã chuẩn hóa (C4-A)**: *Trảm Vòng Cung (Blade Arc)* thay cho tên cũ bị loại; *Ý Chí Thép (Iron Resolve)* thay cho tên cũ bị loại.

### 4.8 5-Direction Notes (`DECISIONS.md:171-173`)
- `S (0°)`: Khiên vuông che nửa trái, tabard *Worn Azure* chạy dọc giữa, bờm đỏ gỉ trầm hiện đỉnh tròn gọn.
- `SE (45°)` *(góc chủ đạo)*: Khiên chắn góc hiểm trước ngực, kiếm giương chéo ra ngoài 15–20 px, thấy rõ dáng vát ngược của bờm lông.
- `E (90°)`: Profile ngang thấy bề dày mặt khiên, mũi kiếm vươn trước, bờm lông đổ về sau (Bản Nữ lộ ngắn đuôi tóc buộc sau gáy nếu bật).
- `NE (135°)`: Chếch lưng, lộ tấm giáp vai sau, tà tabard lưng *Worn Azure* và cạnh khiên mạn sườn.
- `N (180°)`: Lưng trực diện, vạt tabard lưng che sống lưng, bao kiếm đeo chéo hông, bờm lông rủ xuống gáy mũ.
- *Các hướng phía Tây (`SW / W / NW`)*: Lật ngang runtime từ `SE / E / NE`; chấp nhận khiên/kiếm đổi tay theo `DECISIONS.md:173`.

### 4.9 Art Gate & Production Notes
- **Cổng duyệt thẩm mỹ bắt buộc (`DECISIONS.md:269`, `CLAUDE.md:49`)**: Trình chủ dự án duyệt **cả Vanguard Nam có mào lẫn Vanguard Nữ có mào** trước khi nhân bản hàng loạt ở Phase 4.
- **Làm lại asset Phase 3 ở Phase 4 (C5-A)**: Thay thế `Tabard_Vanguard_CrimsonSash` (đỏ) và Khiên Heater nhọn trong bộ proxy Phase 3 bằng tabard *Worn Azure* + Khiên Sắt Vuông đúng chuẩn.
- **Asset nữ cũ (C9-B)**: Giữ 4 file `Content/Art/Characters/Paperdoll/T_Hero_Female_Female_*_Transparent.png` ở khu legacy tham khảo (không xóa, không nạp runtime); tạo bộ mới theo chuẩn N5 + G1.

---

## 5. Connections & Player Relevance

- **Tài liệu liên kết**: `production/DECISIONS.md` (§2, §7, §10, §13), `design/art/pixel-asset-specifications.md` (§0), `design/art/vanguard-mood-board.md`, `design/gdd/foundational-classes.md`, `design/gdd/advanced-classes.md`, `design/gdd/character-visual-system.md`, `design/gdd/itemization.md`, `design/narrative/world/geography.md`, `design/narrative/factions/beacon-league.md`.
- **Người chơi thấy trong game**: Class T1 nhận làm class đầu tiên khi hoàn thành nhiệm vụ thử thách riêng của `Vanguard` sau phần mở đầu (giới tính Nam hoặc Nữ đã chọn lúc tạo nhân vật được giữ nguyên; chi tiết nhiệm vụ chờ GDD hệ thống nhiệm vụ — chủ dự án duyệt); phong thái kỵ sĩ chiến tuyến *Worn Azure* + khiên vuông + bờm đỏ gỉ trầm; nhịp Block/Perfect Parry 0.15s đanh thép trước quái và Lãnh Chúa; cầu nối tự nhiên sang 3 lối rẽ T2 (`Templar`, `Berserker`, `Swordmaster`).

---

## 6. Contradictions Check

Mọi mục dưới đây mang mức **`Under Review`** và là danh sách đầu việc code / art / story / GDD riêng (không sửa trong phạm vi file được phép của đợt ghi canon này):

| # | Chủ đề | Nguồn lệch (`file:dòng`) | Hướng xử lý |
| :---: | :--- | :--- | :--- |
| 1 | **Socket mào cố định `(64, 40)`** | `Source/ProjectAscendant/Private/Character/PACharacterVisualIdentityTests.cpp:36`; `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:101` | Đầu việc code riêng: chuyển `HelmCrestLocation` sang bảng metadata offset theo nhóm chiều cao & giới tính (G2-A) và cập nhật test AC-1. |
| 2 | **Thiếu trường giới tính (G1)** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h`; `Source/ProjectAscendant/Public/UI/PACharacterSelectTypes.h`; `Services/Backend/db.py:95-106`; `Services/Backend/service.py:116-160` | Đầu việc code/backend riêng: bổ sung `ECharacterGender`, cột giới tính bảng `characters`, payload `create_character` / `get_character`. |
| 3 | **Comment vũ khí & khiên C++** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:64,196` (xếp nhầm Vanguard vào 2H Heavy ở `:64`; ghi *"Khiên tròn"* ở `:196`) | Đầu việc code riêng (C5-A, C7-A): sửa comment khớp `Weapon.1H.Blade` + Khiên Sắt Vuông. |
| 4 | **Chuỗi UI cũ & từ vựng kỹ năng trong C++** | `Source/ProjectAscendant/Private/UI/PACharacterSelectTypes.cpp:14,27`; `Source/ProjectAscendant/Public/UI/PACharacterSelectTypes.h:16` (chuỗi cũ bị loại `"Chiến Binh"` và tên kỹ năng cũ của *Blade Arc*) | Đổi chuỗi hiển thị sang `"Tiên Phong"` và `"Trảm Vòng Cung (Blade Arc)"` ở đầu việc code/N7 *(GDD `design/gdd/skill-progression-system.md:40` đã đồng bộ sang *Trảm Vòng Cung (Blade Arc)* ở vòng sửa 1)*. |
| 5 | **Proxy Phase 3 sai tabard, khiên & màu đỏ tươi** | `Scripts/generate_phase3_vertical_slice_art.py:19,55-58,478-484,581-603`; `Scripts/build_class_idle_crest_tabard.py:37-39`; `THIRD_PARTY_ASSETS.md:212` (`Tabard_Vanguard_CrimsonSash`, Heater Shield, `#EB3C3C`/`#B41E1E`) | Phase 4 (C5-A, C6-A): làm lại art thật đúng tabard *Worn Azure*, Khiên Sắt Vuông và bờm đỏ gỉ trầm `#A23D37`/`#762C32`/`#4C2429`. |
| 6 | **4 file paperdoll nữ cũ & kiểm kê/mood board lệch số** | `Content/Art/Characters/Paperdoll/T_Hero_Female_Female_*_Transparent.png`; `production/art/legacy-art-inventory.md:215` (ghi 12 file vs thực tế 20 file); `design/art/vanguard-mood-board.md:80` (ghi rộng 44 px vs đo thật 43–53 px) | C9-B: giữ 4 file cũ ở khu legacy tham khảo (không xóa, không nạp runtime); cập nhật kiểm kê và số đo mood board ở đầu việc riêng. |
| 7 | **Số lượng class & nhãn DisplayName C++** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:44-47,55`; `Source/ProjectAscendant/Public/UI/PACharacterSelectTypes.h:14-19` (chỉ có 3/4 class T1, thiếu Acolyte); `production/epics/presentation-character-visual/story-004-art-lower-body-master-rigs.md:24-27` | Đầu việc code/story riêng (C8-A): cập nhật đủ 16 class và đổi DisplayName ở `PAPaperdollTypes.h:55` sang `"Tín Đồ (Faith)"`. |
