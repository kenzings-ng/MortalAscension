# Dragon Knight — Long Kỵ Sĩ

> **Canon**: `Established` cho danh mục class, vũ khí (§7 & §13 — chỉ `Weapon.2H.Polearm`, C7-A), giới tính Nam & Nữ (G1), chiều cao/socket G2-A, khối hình ảnh & bảng màu DK3-A, nguyên tắc không rèn bộ phận boss vào trang phục class (`DECISIONS.md:223`), cách ly màu đỏ PK (C6-A); `Provisional` cho diễn giải lore "Long/Wyrm" là tên dân gian của đại thú biến dị vì mảnh thần (DK1-A) và bản sắc vượt phép thử *Hỏa Long Lãnh Chúa* (DK2-A — tên/vị trí boss cụ thể chờ N6); `Under Review` cho các chỗ code/script/test và mô tả N6 còn lệch (mục 6).
> **Người chơi thấy**: Có (kỳ ngộ thăng chức T3, ngoại hình paperdoll, thoại mẫu sau khi qua localization; không thấy bảng kỹ thuật socket/code và Contradictions Check).
> **Nguồn quyết định**: Chủ dự án chọn trong phiên Claude Code, 2026-11-29; trang đề xuất N5 lô 1 (vòng sửa 2).

| Trường | Giá trị |
| :--- | :--- |
| **Class (Canon)** | `Dragon Knight` |
| **Chú thích VN** | Long Kỵ Sĩ (`DECISIONS.md:30`) |
| **GameplayTag** | `Class.Line.Guard.DragonKnight` |
| **Nhánh / Bậc** | Guard Line (Nhánh Hộ Vệ) — Bậc T3 (Cao cấp) |
| **Vũ khí (§7 & §13)** | **Chỉ** Vũ khí cán dài (`Weapon.2H.Polearm` — Chiến Kích; không dùng 2H Heavy, `DECISIONS.md:122,219`, C7-A) |
| **Master Rig** | Rig 1: Heavy Tank |
| **Nhóm giáp** | Hạng Nặng (`Heavy Plate`, `itemization.md:235`) |
| **Địa điểm mở khóa** | Thăng chức từ `Templar` hoặc `Berserker` (Class Level 20) bằng `Epic Promotion Scroll` (`advanced-classes.md:18,34-41,117`) + hạ gục, chặt đứt sừng của *Hỏa Long Lãnh Chúa* (`game-concept.md:130`, `skill-progression-system.md:198` — tên/vị trí boss chính thức thuộc N6) |

---

## 1. Core Concept

`Dragon Knight` là đỉnh cao hạng nặng của nhánh Hộ Vệ: hội tụ kỷ luật bền bỉ của `Templar` và uy lực đột phá của `Berserker` vào một kỵ sĩ Chiến Kích chuyên bật nhảy không chiến giáng đòn phá thế cực mạnh (*Posture Crush*) cùng luồng lửa diện rộng (`advanced-classes.md:62`, `game-concept.md:130`).

- **Diễn giải chữ "Dragon / Long" trong thế giới Kelmarn (DK1-A — `Provisional`)**: Không thêm chủng loài rồng sinh học mới vào `world-bible.md` và không tạo khái niệm mới *"mảnh thần lửa"*. **"Long / Wyrm"** là tên dân gian cư dân Kelmarn gọi chung các **đại thú hóa vảy, sừng, cánh do nuốt mảnh thần** (`world-bible.md:34`) — mảnh thần biến đổi thân xác đại thú theo môi trường và sức mạnh nó hấp thụ (bao gồm cả *Verdant Wyrm* vùng 1 lẫn *Hỏa Long Lãnh Chúa* vùng 2).
- **Ranh giới N6 & bộ phận boss (DK2-A)**: `Dragon Knight` là kỵ sĩ đã vượt phép thử *Hỏa Long Lãnh Chúa* và học được cách kích phát sức nóng mảnh thần qua chữ thần trên Chiến Kích; cặp sừng trên mũ là **Crest thép rèn biểu tượng của class** (`character-visual-system.md:236`), **tuyệt đối không rèn từ bộ phận boss** (`DECISIONS.md:223`, `stagger-system.md:59`).

---

## 2. Origins & World Ties (History / Rules)

- **Gốc gác & phép thử (DK2-A — `Provisional`, ranh giới N6)**: Dù bước lên từ lời thề của `Templar` hay sức đánh của `Berserker`, người đạt tới `Dragon Knight` đều đã đối diện *Hỏa Long Lãnh Chúa* (`game-concept.md:130`) và vượt qua phép thử sinh tử trước cơn thịnh nộ của nó. Họ đội cặp sừng thép rèn uốn ngược làm dấu hiệu danh dự của class (Crest) và dồn cả sức bảo hộ lẫn sức đột phá vào cú giáng Chiến Kích từ trên cao. *(Không chạm cơ chế rèn 4 bộ phận boss của `DECISIONS.md:223`.)*
- **Quan hệ phe phái (`Provisional`)**:
  - `The Beacon League` & `The Amber See`: Đều kính nể, nhưng `Dragon Knight` không còn nằm trọn dưới quyền chỉ huy của phe nào.
  - `The Mending Choir`: Là mối đe dọa trực diện với dị giáo, vì `Dragon Knight` săn Lãnh Chúa để giữ trật tự thay vì gom mảnh thần dựng lại thần.
- **Lộ trình & quy tắc thế giới**: Cần đạt Class Level 20 ở `Templar` hoặc `Berserker` (`advanced-classes.md:117`, `skill-progression-system.md:76,78`), có `Epic Promotion Scroll` và vượt kỳ ngộ *Hỏa Long Lãnh Chúa*; đổi class thực hiện tại Tòa Thành (`world-bible.md:31`).

---

## 3. Voice & Sample Lines

- **Giọng điệu**: Uy nghiêm, nặng sức ép, bình thản như than hồng trước khi bùng cháy (`tone-guide.md:10`).
- **Câu thoại mẫu** *(≤ 120 ký tự/dòng cho localization)*:
  1. `"Cặp sừng thép trên mũ này không để khoe. Nó nhắc ta cái giá để sống sót."` *(72 ký tự)*
  2. `"Nhìn lên trời đi. Một cú giáng của chiến kích đủ gãy thế mọi Lãnh Chúa."` *(71 ký tự)*

---

## 4. Visual Specification (Bản Nam & Bản Nữ)

### 4.1 Silhouette & Shape Grammar
- **Khối hình học**: Mũi thương chọc trời (*Ascending Lance*, `character-visual-system.md:86`) — **điểm cao nhất trong toàn bộ 16 class**.
- **Điểm nhận diện 16×16 / 32×32**: Chiến Kích lưỡi trăng khuyết dựng góc 75° vươn vượt đỉnh mũ **24 px** + cặp sừng rồng thép rèn vuốt dài nhọn về phía sau + cầu vai vảy xếp lớp.

### 4.2 Proportions, Height, Master Rig & Socket Offsets (G2-A)
- **Kiểu thân**: Kiểu Nặng (*Heavy / Broad*), **Rig 1: Heavy Tank**, tỷ lệ **3.2–3.5 đầu**, canvas `128×128`, PPU `1.0`, khóa cứng chung eo `Y=80` và pivot `(64, 114)` (`pixel-asset-specifications.md` §0). Cao ngang `Templar` ở đỉnh mũ, cộng thêm +24 px mũi Chiến Kích phía trên.

| Giới tính | Chiều cao (tới đỉnh mũ) | Chiều rộng vai | Đỉnh mũ | Đường mắt / vành mũ | `Socket_HelmCrest` (32×32) | `Socket_Tabard` (48×64) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản Nam** | **79 px** | **26 px** | `Y=36` | `Y=41` | `(64, 36)` | `(64, 60)` |
| **Bản Nữ** | **77 px** | **24 px** | `Y=38` | `Y=43` | `(64, 38)` | `(64, 60)` |

### 4.3 Bản Nam vs Bản Nữ — Giống & Khác (G1 + G2-A)

| Tiêu chí | Giống nhau (Shared) | Bản Nam | Bản Nữ |
| :--- | :--- | :--- | :--- |
| **Chiều cao & Mốc đầu** | Cao đứng đầu hàng kỵ sĩ, chung eo `Y=80`, pivot `(64, 114)` | 79 px, đỉnh `Y=36`, mắt `Y=41`, Crest `(64, 36)` | 77 px, đỉnh `Y=38`, mắt `Y=43`, Crest `(64, 38)` |
| **Vai & Thân giáp** | Cầu vai vảy xếp lớp, giáp vảy hắc thạch kín thực chiến | Vai 26 px, cầu vai vảy dày bản vuông, thân giáp trụ uy vệ | Vai 24 px, cầu vai vảy vuốt chéo sắc góc hơn, giáp ngực liền mảnh thắt eo sắc sảo với vạt giáp hông chia múi vảy che đùi tạo dáng mũi thương thanh thoát |
| **Mũ & Crest** | Cặp sừng rồng thép rèn vuốt dài nhọn về sau (`CVS:236`), khe ngắm lóe `#E6A122` | Gốc sừng dày, mũ Greathelm bản rộng | Mũ tham chiếu vuốt thon giúp cặp sừng vuốt ngược nổi bật mạnh ở mọi góc nhìn |
| **Tabard & Vũ khí** | Tabard xẻ tà viền vảy đồng cổ + Chiến Kích `Weapon.2H.Polearm` dựng 75° vượt đỉnh mũ 24 px | Cán kích và bản lưỡi dày uy lực | Giữ nguyên độ vươn +24 px của Chiến Kích để bảo toàn silhouette cao nhất game |

### 4.4 4-Tone Color Palette (*"Hắc Giáp Vảy Đồng Cổ & Rãnh Lửa Hổ Phách"*, DK3-A)
- **Giáp vảy thép đen–hắc thạch**: `#E0E6ED` · `#7A889B` · `#373F4D` · `#191D24` (`vanguard-mood-board.md:83-87`) · `#121316` (`art-bible.md:79`).
- **Viền sừng & nẹp vảy đồng cổ (*Antique Bronze*)**: `#F5D06E` · `#B88A30` · `#734E1A` (`vanguard_phase2_design_sheet_review.html:182-187`).
- **Ánh khe mũ & rãnh Chiến Kích**: `#E6A122` (`art-bible.md:82`) · `#FEF08A` · `#F59E0B` *(lấy từ palette-swap nguyên tố vũ khí Hỏa Diệm `pixel-asset-specifications.md:281`, chủ dự án chọn 2026-11-29 (N5 lô 1); **bỏ `#DC2626`** theo `DK3-A`)*.
- **Tabard than đỏ gỉ** *(C6-A)*: `#762C32` · `#4C2429` *(mượn bảng lõi `pixel-art-asset-standard.md:64`, chủ dự án chọn 2026-11-29 (N5 lô 1))*.
- **Ràng buộc cách ly & tiết chế màu**:
  - **Cấm tuyệt đối** `#9E1A1A`, `#EB3C3C`, `#B41E1E` (`C6-A`); bỏ `#DC2626` khỏi bảng màu nhân vật (`DK3-A`).
  - `#F59E0B` và `#E6A122` trùng màu chốt cứng của **đồ rơi `Legendary`** (`itemization.md:595,609`, `art-bible.md:92`): chỉ dùng vài pixel tĩnh ở khe mũ và rãnh mảnh trên Chiến Kích, **không** tỏa hào quang lớn khi Idle.
  - Tuân thủ luật *"No AI Greeble"* (`vanguard-mood-board.md:41`): tiết chế mật độ vảy để tránh nhiễu hạt ở 32×32.

### 4.5 Class Overlays (Crest & Tabard) vs Reference Armor (`DECISIONS.md:271`)
- **Lớp bất biến của Dragon Knight**:
  - **Crest (`32×32`)**: Cặp sừng rồng thép rèn vuốt dài nhọn về phía sau (`character-visual-system.md:236`), đặt theo metadata giới tính Nam `(64, 36)` / Nữ `(64, 38)`.
  - **Tabard (`48×64` tại `(64, 60)`)**: Cầu vai vảy xếp lớp & dải tabard than đỏ gỉ xẻ tà viền vảy đồng cổ (`itemization.md:238`).
  - **Vũ khí & thế đứng**: Chiến Kích lưỡi trăng khuyết `Weapon.2H.Polearm` dựng góc 75° vượt đầu 24 px.
- **Bộ giáp tham chiếu** *(thuộc nhóm chung `Heavy Plate` ở `itemization.md:235`)*: Mũ Greathelm vuốt nhọn về sau có đuôi giáp cổ xếp vảy, khe ngắm lóe `#E6A122`, giáp trụ vảy thép đen.

### 4.6 Weapon Profile (§7 & §13)
- **MainHand (2 tay khóa cứng, không khiên)**: **Chỉ** Vũ khí cán dài (`Weapon.2H.Polearm` — Chiến Kích lưỡi trăng khuyết; `DECISIONS.md:122,219`, C7-A).
- **Góc cầm & tầm**: Dựng góc 75° vượt đỉnh mũ 24 px khi Idle; tầm đâm thẳng 400 cm, quét 360° trên không và phá Posture mạnh (`itemization.md:201`).

### 4.7 Idle & Combat Stance
- **Line of Action**: Đứng chéo chân kiên cố, ngực vươn cao theo trục Chiến Kích 75° (`character-visual-system.md:86`), dồn trọng tâm vững sẵn sàng bật nhảy không chiến.
- **VFX (Niagara 2D)**: Gắn với đòn bật nhảy không chiến phá Posture và luồng lửa diện rộng (`advanced-classes.md:62`, `game-concept.md:130`) kích phát sức nóng mảnh thần qua chữ thần trên Chiến Kích (`DK1-A`, `Provisional`). *(Chi tiết VFX Niagara chờ Phase 4; tuân thủ `C6-A` và không tỏa hào quang lớn màu `#F59E0B`/`#E6A122` khi Idle theo `DK3-A`.)*

### 4.8 5-Direction Notes (`DECISIONS.md:171-173`)
- `S (0°)`: Thấy mũi Chiến Kích chọc cao lệch một bên tạo đỉnh nhọn áp đảo và đuôi sừng thép vươn hai bên sau mũ.
- `SE (45°)` *(góc chủ đạo)*: Khoe rõ đường chéo 75° của Chiến Kích từ chân lên quá đỉnh đầu + dáng vươn ngực uy vệ.
- `E (90°)`: Nổi bật đường cong sừng vuốt dài về sau gáy và độ dài cán Chiến Kích.
- `NE (135°)` & `N (180°)`: Thấy rõ cặp sừng xuôi sau mũ, cầu vai vảy và tà tabard xẻ đôi viền đồng cổ.
- *Các hướng phía Tây (`SW / W / NW`)*: Lật ngang runtime; chấp nhận bên cầm Chiến Kích đổi bên theo `DECISIONS.md:173`.

### 4.9 Art Gate & Production Notes
- **Mục cần kiểm khi sản xuất (đệm trên đỉnh đầu vs mũi Chiến Kích)**: Với đỉnh mũ tại `Y=36` (Nam) / `Y=38` (Nữ), vùng đệm 14 px trên đỉnh đầu (`pixel-asset-specifications.md:173`) nằm ở `Y=22..35` / `Y=24..37`, trong khi mũi Chiến Kích vươn +24 px chạm tới khoảng `Y=12..14` — **vượt ra ngoài vùng đệm 14 px** (dù vẫn nằm bên trong canvas `128×128`). Cần kiểm trực tiếp góc dựng/độ dài mũi kích và bài test Zero Border Bleed (`Alpha = 0` trên 4 cạnh biên) khi sản xuất sprite và hoạt ảnh nhảy/vung kích ở Phase 4.
- Proxy `Scripts/build_class_idle_crest_tabard.py:116-119` đang dùng giáp màu đỏ gạch sáng `(170, 60, 50)` — Phase 4 phải thay bằng giáp vảy hắc thạch + đồng cổ + tabard than đỏ gỉ trầm theo `DK3-A`.

---

## 5. Connections & Player Relevance

- **Tài liệu liên kết**: `production/DECISIONS.md` (§2, §7, §13), `design/art/pixel-asset-specifications.md` (§0), `design/gdd/advanced-classes.md`, `design/gdd/game-concept.md` (`:130`), `design/gdd/character-visual-system.md` (`:86,112,236`), `design/gdd/itemization.md` (`:185,201,235,238`), `design/gdd/stagger-system.md` (`:59-62`), `design/narrative/world/world-bible.md` (`:34`).
- **Người chơi thấy trong game**: Class T3 uy nghi cao nhất màn hình với mũi Chiến Kích vượt đầu 24 px; thành quả sau khi thăng lên từ `Templar`/`Berserker` và hạ *Hỏa Long Lãnh Chúa*; công cụ phá thế chủ lực trước các Lãnh Chúa khổng lồ.

---

## 6. Contradictions Check

Mọi mục dưới đây mang mức **`Under Review`** cho đầu việc code / art / N6 riêng:

| # | Chủ đề | Nguồn lệch (`file:dòng`) | Hướng xử lý |
| :---: | :--- | :--- | :--- |
| 1 | **Mô tả "rồng cổ đại" & vật phẩm rồng/cánh cần N6 chỉnh (DK1-A)** | `design/gdd/character-visual-system.md:112` (*Verdant Wyrm* ghi *"Rồng cổ đại…"*); `design/gdd/stagger-system.md:60,62` (`Item_Dragon_Tail_Sinew`, `Item_Wyvern_Wing_Membrane`); `design/gdd/itemization.md:235,238` (*Giáp rồng hắc thạch*, *Cầu Vai Rồng*) | **N6**: chỉnh mô tả *Verdant Wyrm* và diễn giải lại vật phẩm theo hướng đại thú biến dị vì mảnh thần (không tạo loài rồng riêng), đồng thời chốt tên/vị trí chính thức của *Hỏa Long Lãnh Chúa*. |
| 2 | **Comment C++ xếp nhầm họ vũ khí (C7-A)** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:64` (còn liệt kê Dragon Knight ở dòng đại khí 2 tay hạng nặng) | Đầu việc code riêng (C7-A): xóa khỏi `Heavy_2H`, chỉ giữ `Polearm_2H` (`:65`) khớp `DECISIONS.md:122,219`. |
| 3 | **Socket mào cố định `(64, 40)` lọt vào đầu 79/77 px** | `Source/ProjectAscendant/Private/Character/PACharacterVisualIdentityTests.cpp:36`; `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h:101` | Đầu việc code riêng (G2-A): chuyển sang metadata offset Nam `(64, 36)` / Nữ `(64, 38)` và cập nhật test AC-1. |
| 4 | **Màu proxy script lệch chuẩn DK3-A** | `Scripts/build_class_idle_crest_tabard.py:116-119` (giáp đỏ gạch sáng `(170, 60, 50)`) | Phase 4: vẽ đúng giáp vảy hắc thạch–đồng cổ và tabard than đỏ gỉ trầm. |
| 5 | **Thiếu trường giới tính (G1)** | `Source/ProjectAscendant/Public/Character/PAPaperdollTypes.h`; `Services/Backend/db.py:95-106`; `Services/Backend/service.py:116-160` | Đầu việc code/backend riêng: bổ sung trường giới tính cho nhân vật. |
