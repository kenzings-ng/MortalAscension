# Master Art Bible — Mortal Ascension

> **Status**: Approved (Sections 1–4: Visual Identity Foundation)  
> **Target Aesthetic**: 2.5D Isometric HD-2D (PaperZD Pixel Art Sprites + 3D Volumetric Lighting)  
> **Engine**: Unreal Engine 5.8 (Lumen, Niagara VFX, Paper2D/PaperZD)<br>
> **Last Updated**: 2027-01-01 (UI/HUD, DECISIONS §13)<br>
> **Trước đó**: 2026-11-30 (DECISIONS §13: hướng màu theo từng vùng, bỏ tông u tối chung); 2026-11-29 (N4, DECISIONS §13: bỏ Lửa Trại, ánh sáng an toàn gắn với Tòa Thành); 2026-09-16<br>
> **Core References**: *Octopath Traveler*, *Triangle Strategy*, *Hades*, *Dark Souls* *(chỉ tham khảo trọng lượng đòn đánh và giáp thép, không lấy tông màu)*  

---

## 1. Visual Identity Statement

### 1.1. Quy Tắc Thị Giác Cốt Lõi (One-Line Visual Rule)
> **"Pixel Precision Meets Dynamic Environment Lighting — Tinh hoa Pixel Art 2D sắc sảo đặt trong không gian ánh sáng động 3D theo môi trường từng vùng."**

Mọi quyết định về tạo hình, dựng shader và ánh sáng trong game đều phải trả lời câu hỏi: *“Yếu tố này có tôn vinh nét vẽ pixel sắc nét của nhân vật, tôn trọng bảng màu từng vùng và làm nổi bật sự nguy hiểm của thế giới hay không?”*

### 1.2. Ba Nguyên Tắc Thị Giác Trụ Cột (Supporting Visual Principles)

1. **Nguyên Tắc 1: Nhận Diện Dáng Hình Tuyệt Đối (Silhouette Readability First)**
   - *Nguyên tắc*: Ở góc camera Isometric -45° với hàng chục nhân vật trên màn hình, vũ khí và tư thế của 4 Class (Vanguard, Ranger, Arcanist, Acolyte) phải được nhận diện ngay lập tức ở kích cỡ thu nhỏ (Thumbnail size) thông qua hình khối đặc trưng.
   - *Design Test*: Khi có sự mơ hồ về việc bổ sung chi tiết trang phục, nguyên tắc này yêu cầu **loại bỏ chi tiết vụn vặt để giữ vững độ tương phản và dáng hình viền sắc nét**.
   - *Trụ cột phục vụ*: *True Skill Expression* (Nhận biết nhanh để né đòn).

2. **Nguyên Tắc 2: Ánh Sáng Làm Nổi Bật Điểm Nhấn Nguy Hiểm (Lighting Carries the Danger)**
   - *Nguyên tắc*: Màu sắc cảnh quan đi theo môi trường từng vùng (tươi sáng ở Verdant Frontier, xám tro và dung nham ở Ashen Wilderness, lạnh/tím đang đề xuất ở Forbidden Sanctum). Mọi nguồn sáng chủ động đều dẫn hướng sống còn: cột hào quang và ánh lửa ấm tại Tòa Thành (Citadel Sanctuary), hào quang kỹ năng thi triển, hoặc vùng đỏ rực báo động đòn quét của Boss (Telegraph Decals).
   - *Design Test*: Khi băn khoăn về ánh sáng của một khu vực, nguyên tắc này yêu cầu **giữ ánh sáng và bảng màu đúng bản sắc từng vùng, đồng thời dùng độ tương phản ánh sáng động để dẫn dắt sự chú ý của người chơi vào tâm điểm chiến đấu**.
   - *Trụ cột phục vụ*: *High Stakes Wilderness & Living World*.

3. **Nguyên Tắc 3: Gắn Kết Chân Thực Vào Không Gian 3D (Authentic Grounding)**
   - *Nguyên tắc*: Nhân vật 2D Sprite tuyệt đối không phải là những hình dán phẳng (flat stickers) trôi nổi trên mặt đất. Sprite nhân vật phải nhận ánh sáng thực từ Lumen, đổ bóng chiếu xiên thời gian thực xuống địa hình 3D, và in bóng phản chiếu trên mặt nước.
   - *Design Test*: Khi cân nhắc giữa hiệu ứng 2D vẽ sẵn và tích hợp hiệu ứng ánh sáng động 3D, nguyên tắc này yêu cầu **chọn giải pháp tương tác ánh sáng vật lý để tạo cảm giác hòa quyện HD-2D chân thực**.
   - *Trụ cột phục vụ*: *LitRPG Immersion*.

---

## 2. Mood & Atmosphere

| Trạng Thái Game | Cảm Xúc Mục Tiêu (Mood Target) | Đặc Tính Ánh Sáng (Lighting Character) | Yếu Tố Thị Giác Dẫn Dắt | Mức Độ Năng Lượng |
|---|---|---|---|:---:|
| **1. Khám Phá Dã Ngoại (Wilderness Exploration)** | Căng thẳng, cô độc, cảnh giác cao độ (*Suspense, Desolation*) | Ánh sáng thay đổi theo từng vùng (tươi sáng ở Verdant Frontier, sương tro và ánh hắt dung nham ở Ashen Wilderness, ánh sáng lạnh mờ ~6500K ở hầm ngục/Forbidden Sanctum — đề xuất), sương mù thể tích (Volumetric Fog), tương phản trung bình. | Rêu lân tinh phát sáng le lói trên phế tích cổ; đom đóm hoặc bụi tro trôi dạt tùy theo vùng. | *Measured, Tense* |
| **2. Giao Tranh Boss Thế Giới (Boss Encounter)** | Kịch tính, ngột ngạt, dồn dập (*High Stakes, Adrenaline*) | Tương phản cực cao (High Contrast). Đấu trường lấy màu của vùng nó nằm, chỉ tối hơn một chút để Boss nổi bật (riêng vùng Hư Không / Void Domain giữ tông tím tối); nhấn bằng ánh mắt rực lửa của Boss (~2500K). | Decal cảnh báo quét đòn đỏ rực (Telegraphs) tương phản mạnh với mặt sân đấu của vùng; mảnh vụn đá nổ tung. | *Frenetic, Explosive* |
| **3. Tòa Thành An Toàn (Citadel Sanctuary)** | Nhẹ nhõm, ấm cúng, an tâm (*Relief, Haven*) | Ánh lửa vàng hổ phách ấm áp (~2200K) từ lò than Thợ rèn xua tan bóng tối trong bán kính 1000cm. | Tàn than hồng bay lơ lửng, khói bếp bốc lên nhẹ nhàng; mặt nước hồ phản chiếu ánh lửa. | *Contemplative, Peaceful* |
| **4. Chạm Trán Đồ Tể (Wanted PK Confrontation)** | Đe dọa, rình rập, nguy hiểm chết chóc (*Dread, Predatory*) | Tông màu toàn cảnh bị khử bão hòa nhẹ (Desaturate 15%), nổi bật luồng hào quang đỏ thẫm (Crimson Outline) quanh kẻ PK. | Vệt bóng mờ đen kéo dài sau mỗi bước chạy của kẻ Đồ Tể; ánh mắt rực đỏ như thú săn mồi. | *Sudden, Threatening* |

---

## 3. Shape Language

### 3.1. Triết Lý Tạo Dáng Nhân Vật (Character Silhouette Philosophy)
Mỗi Class nhân vật trong *Mortal Ascension* được định hình bởi một khối hình học cơ bản bất biến, bảo đảm người chơi nhận diện ngay tức khắc ở góc nhìn chéo -45° từ khoảng cách 12 mét:

- **Vanguard (Tiên Phong)** — **Khối Hình Thang / Vuông (Heavy Trapezoid)**:
  - *Tạo hình*: Trọng tâm thấp, vai giáp bản to gồ ghề, chiếc khiên lớn chiếm $40\%$ bề ngang thân hình. Tư thế đứng bám rễ vững chắc như pháo đài thép.
- **Ranger (Xạ Thủ)** — **Tam Giác Ngược / Đường Cắt Xiên (Inverted Triangle & Sharp Slits)**:
  - *Tạo hình*: Dáng người thon gọn, áo choàng rách bay tà nhọn theo gió, cây cung dài vắt chéo qua lưng tạo thành đường xiên động lực học.
- **Arcanist (Bí Thuật Sư)** — **Hình Thoi / Hình Trụ Đứng (Diamond & Vertical Column)**:
  - *Tạo hình*: Tà áo choàng dài rủ chạm đất, cây trượng dựng thẳng đứng, quanh người có các khối ngọc ma pháp bay lơ lửng tạo thành hình thoi bảo hộ.
- **Acolyte (Tập Sự)** — **Khối Đồng Hồ Cát / Chữ Thập (Hourglass & Sacred Cross)**:
  - *Tạo hình*: Cầu vai giáp nhô cao kết hợp dải khăn kinh thánh buông dài đối xứng; tay cầm chùy xích và đỉnh hương tạo thế cân bằng tâm linh.

### 3.2. Ngôn Ngữ Hình Khối Môi Trường (Environment Geometry)
- **Kiến trúc Hoang Dã & Di Tích**: Thống trị bởi **Đường nét góc cạnh, nứt nẻ và gãy khúc (Angular & Fractured Brutalism)** — những cột đá gothic đổ nát, vách đá sắc nhọn thể hiện sự khắc nghiệt và suy tàn của thế giới.
- **Thiên Nhiên Bị Tha Hóa**: Sử dụng **Đường cong xoắn vặn bất thường (Gnarled & Distorted Curves)** — rễ cây cổ thụ đen kịt quấn chặt tảng đá, nấm phát quang mọc chùm méo mó.

### 3.3. Hình Học Boss & Quái Vật (Enemy Shape Grammar)
- **Stone Golem Boss**: Khối cự thạch khổng lồ không đối xứng. Các phiến đá sắc nhọn chắp vá quanh lõi năng lượng phát sáng rực rỡ; tạo cảm giác bất khả chiến bại nhưng để lộ những vết nứt hình học nơi người chơi có thể nhắm vào để phá Posture.

### 3.4. Ngôn Ngữ Giao Diện UI (UI Shape Grammar)
- Dùng khung sắt rèn `#1A1715` vát góc 45° và viền đồng cổ `#C89B3C`. Dựng khung CommonUI bằng SDF hoặc 9-slice. Phóng icon pixel theo hệ số nguyên. [HUD chiến đấu](../gdd/combat-hud.md) đặt boss ở đỉnh giữa và cụm người chơi ở góc dưới trái.
- Dùng Cormorant Garamond cho tiêu đề, Be Vietnam Pro cho nội dung và Barlow Condensed cho số. Theo [DECISIONS §13](../../production/DECISIONS.md), khi đóng gói font OFL phải ghi giấy phép vào `THIRD_PARTY_ASSETS.md`.

---

## 4. Color System

### 4.1. Bảng Màu Cốt Lõi (Primary Palette - 6 Mã Màu Nền Tảng)

```
[#121316] Obsidian Black    ── Nền tảng thế giới, đá phế tích, bóng tối sâu thẳm
[#2C3038] Charcoal Slate    ── Giáp sắt hoen rỉ, thân gỗ cháy, đất đá trung tính
[#9E1A1A] Crimson Blood     ── Báo đòn boss, sát khí Wanted và vạch máu quái
[#E6A122] Amber Gold        ── Viền Tòa Thành, Posture boss, cơ hội kết liễu và Vàng
[#1ED5C6] Spectral Cyan     ── Lướt né, ma pháp Arcanist và thanh Thể lực
[#E8ECEB] Sacred Bone White ── Ánh sáng Thánh tẩy Acolyte, chữ viết UI sắc nét
```

### 4.2. Từ Điển Màu Ngữ Nghĩa (Semantic Color Vocabulary)

| Màu Sắc | Mã Màu | Ý Nghĩa Trong Trò Chơi | Ứng Dụng Thực Tế |
|---|:---:|---|---|
| 🔴 **Đỏ Máu (Crimson)** | `#9E1A1A` | **Cực Kỳ Nguy Hiểm & Tử Trận** | Decal cảnh báo đòn Boss (Telegraph), Thanh Máu kẻ thù, Hào quang kẻ PK Red-Name. |
| 🟡 **Vàng hổ phách** | `#E6A122` | An toàn và cơ hội | Viền Tòa Thành, thanh và số Posture boss, tâm ngắm kết liễu và gạch chéo bộ phận đã gãy. |
| 🔵 **Xanh ngọc** | `#1ED5C6` | Thể lực và né | Thanh Thể lực, vệt lướt né và kỹ năng dịch chuyển. |
| **Xanh cobalt** | `#205FC4` | Năng lượng | Thanh Mana. |
| **Bạc** | `#B0B4BC` | Posture người chơi | Thanh mảnh tự mờ khi về 0. |
| **Đỏ HP** | `#C42021` | Máu người chơi | Thanh HP phía trước bóng mờ `#D49B2A`. |
| **Vàng sáng** | `#FFD700` | Bạo kích | Số sát thương phóng 1,5×. |
| ⚪ **Trắng Xương (Bone White)** | `#E8ECEB` | **Thông Tin Trung Tính & Thánh Thiện** | Chữ số sát thương cơ bản, Font chữ HUD, Hào quang hồi phục của Acolyte. |
| 🟣 **Tím Hư Không (Void Purple)** | `#6A1B9A` | **Tha Hóa & Nguyền Rủa** | Vùng đất Contested độc hại, Hiệu ứng trừ giáp. |

### 4.3. Thiết Kế An Toàn Cho Người Mù Màu (Colorblind Accessibility)
Mọi màu sắc mang tính cảnh báo sống còn **tuyệt đối không được đứng đơn độc**, bắt buộc phải có hỗ trợ hình học đi kèm:
1. **Decal Báo Động Đỏ (Boss Telegraph)**: Luôn đi kèm vân sọc chéo $45^\circ$ chuyển động nhấp nháy bên trong vòng tròn + âm thanh rít gió (Audio Cue).
2. **Vỡ thế** đi kèm hình khiên vỡ. Tâm ngắm màu hổ phách cho biết lúc có thể kết liễu bằng Tấn công (chuột trái) hoặc Tương tác (G) trong 250 cm.
3. **Kẻ PK Đồ Tể (Wanted Outlaw)**: Ngoài tên màu đỏ, luôn có **Biểu Tượng Đầu Lâu Màu Trắng** hiển thị cố định bên cạnh thanh máu.

---

## 5. Character Design Direction
- **Tỷ Lệ Cơ Thể**: 3.2 - 3.5 Đầu, không chibi. Chiều cao và mọi số đo: xem [bảng §0 của SPEC](pixel-asset-specifications.md#0-bảng-thông-số-sprite-nhân-vật-nguồn-duy-nhất).
- **Hệ Thống Modular Paperdoll**: 5 lớp render cộng 2 lớp phủ theo class; mốc giải phẫu và socket theo bảng §0 của SPEC, để hoán đổi trang bị liền mạch theo thời gian thực.
- **Động Lực Học (Line of Action)**: Mặc định dáng đứng uốn lượn chữ S hoặc C, trọng tâm chân chịu lực 80/20 (Contrapposto). Class có dáng thẳng hoặc cân bằng trong `character-visual-system.md` §2.1 là ngoại lệ có chủ đích (bảng §0 của SPEC).
- *Chi tiết quy chuẩn*: Xem tài liệu chi tiết tại [`design/art/pixel-asset-specifications.md` §0](pixel-asset-specifications.md#0-bảng-thông-số-sprite-nhân-vật-nguồn-duy-nhất).

---

## 6. Environment Design Language
- **Camera 2.5D Isometric & tile môi trường**: Góc camera nghiêng $-45^\circ$ Pitch, $45^\circ$ Yaw. Tile môi trường là ô $64 \times 64$ px, Wang corner (DECISIONS §13 "Môi trường — tile 64×64"; bảng chi tiết ở [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường)). _(Sửa 2026-11-29 cho khớp DECISIONS §13: mô tả cũ "Isometric Diamond $128 \times 64$" là hình thoi 2:1 của phép chiếu khoảng 30°, chưa từng khớp camera $-45^\circ$.)_ **Chuẩn chính thức cho asset môi trường mới (2026-11-29)**: xem [`pixel-art-asset-standard.md`](pixel-art-asset-standard.md) (thắng tài liệu này cho mọi asset môi trường mới, kể cả pack mua ngoài; tài liệu này vẫn áp dụng cho nhân vật, icon, UI).
- **Gạch Địa Hình Chuyển Tiếp (Dual-Grid Autotiling 4x4)**: Atlas 16 ô gạch Wang corner chuyển tiếp tự nhiên giữa Cỏ - Đá, Đất - Nước, Tro tàn - Nham thạch.
- **Ánh Sáng Khối Thể Tích (Volumetric Grounding)**: Sử dụng Lumen và sương mù thể tích (Volumetric Fog) để tạo độ sâu không gian, đồng thời điều chỉnh sắc độ và độ dày sương phù hợp từng vùng sinh thái (biomes).

---

## 7. UI/HUD Visual Direction & Item Icons
- **Quy Cách Icon Vật Phẩm (Chunky Micro-Pixel Style)**:
  - Bản vẽ gốc: $32 \times 32$ pixel (Vũ khí/Trang bị/Nguyên liệu/Potion) hoặc $40 \times 40$ pixel (Đại kiếm/Trượng lớn).
  - Xuất xưởng UI Engine: $256 \times 256$ pixel (phóng to thuật toán Nearest Neighbor $8\times$ sắc nét từng hạt điểm ảnh, tuyệt đối không làm mờ nội suy).
- **Góc Đặt Thẩm Mỹ Chuẩn Mực**:
  - Vũ khí cận chiến & Cung trượng: Đặt chéo góc cố định $45^\circ$ từ góc dưới-trái lên góc trên-phải (chuẩn *Stardew Valley*).
  - Potion & Trang bị mặc: Đặt thẳng đứng $90^\circ$ chính diện.
- **Khung Viền Phân Hạng 5 Cấp Độ Hiếm (5-Rarity Scale)**:
  - [Trang bị](../gdd/itemization.md) có năm dấu đi kèm màu khung. Common ● `#D1D5DB`, Uncommon ◆ `#10B981`, Rare ▲ `#3B82F6`, Epic ⬟ `#8B5CF6`, Legendary ★ `#F59E0B`.
  - [Sách kỹ năng](../gdd/skill-progression-system.md) dùng thang Normal / Rare / Epic / Mythic. Đỏ ánh kim của Mythic chờ duyệt mã riêng. Giữ `#9E1A1A` và `#EF4444` cho cảnh báo boss, máu quái và Wanted. Không dùng cột sáng đỏ cho đồ rơi.
- *Chi tiết quy chuẩn*: Xem tài liệu chi tiết tại [`design/art/pixel-asset-specifications.md` §6](pixel-asset-specifications.md#6-quy-chuẩn-kỹ-thuật-icon-trang-bị--ma-trận-5-độ-hiếm).

---

## 8. Asset Standards & Pipeline (Pixel HD-2D)
- **Pixel Density (PPU)**: 1.0 (bảng §0 của SPEC).
- **Texture Filtering**: Nearest Neighbor (Strictly NO Mipmapping).
- **Atlas Resolution**: Max $2048 \times 2048$ per character flipbook set (bảng §0 của SPEC).
- **Frame Pivot Point**: Ghim đáy giữa theo bảng §0 của SPEC, đồng bộ với chân Capsule trong UE.
- **Lighting Shader**: Custom unlit/lit hybrid sprite material receiving directional sun + local point lights with custom normal mapping.

---

## 9. Style Prohibitions (Điều Răn Cấm Kỵ)
- **CẤM Pillow Shading**: Đánh bóng viền đều mờ mịt làm mất khối kim loại cứng.
- **CẤM Dải màu bẩn (Color Bleed)**: Pha đen/xám để tạo bóng; bắt buộc dùng kỹ thuật Hue-shifting (bóng đổ ngả tím/navy).
- **CẤM Hoa văn rác AI (Ornate Greeble)**: Giữ vững tỷ lệ 70% bề mặt phẳng nghỉ mắt, 20% chi tiết chức năng, 10% điểm nhấn tiêu điểm.
- **CẤM Mixels & Jaggies**: Trộn pixel to nhỏ bất nhất hoặc đường gấp khúc pixel răng cưa dị tật.
- **CẤM Cắt Cụt Biên (Border Bleeding)**: Không để pixel chạm sát mép biên canvas làm cụt chuôi kiếm hay mũi tên.

---

## 10. Hợp Đồng Sản Xuất & Nghiệm Thu Chất Lượng (Production Contract & Gate Check)
Mọi asset đồ họa pixel trong game bắt buộc phải vượt qua 6 bài kiểm tra nghiệm thu khắt khe trước khi được chấp thuận:
1. `Blackout Silhouette Test` (Nhận diện vật thể khi đổ đen 100%).
2. `Zero Border Bleed Test` (Đảm bảo alpha=0 tại 4 cạnh biên, không cụt góc).
3. `Color Budget Audit` (ngân sách màu theo bảng §0 của SPEC).
4. `Mixel-Free Audit` (Đồng nhất tỷ lệ hạt pixel 1:1 giữa nhân vật và vật phẩm).
5. `Landmark Lockstep Test` (Khớp tuyệt đối 100% khi ghép trang phục Paperdoll).
6. `HD-2D Lighting Test` (Khối phản xạ ánh sáng chân thực dưới đèn thời gian thực).

> Toàn văn hợp đồng kỹ thuật xem tại: [`design/art/pixel-asset-specifications.md`](pixel-asset-specifications.md).
