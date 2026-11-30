# 2D Pixel Asset Technical Specifications & Production Contract
## Hợp Đồng Quy Chuẩn Kỹ Thuật Đồ Họa 2D Pixel — Mortal Ascension

> **Mã hợp đồng**: `SPEC-ART-2026-09-23-V2`  
> **Cơ quan ban hành**: Lead Game Designer & Technical Art Director  
> **Tiêu chuẩn áp dụng**: `game-art-studio` (Anti-AI Craft Guide, Asset Contract Presets & Meowa Pipeline)  
> **Game tham chiếu chuẩn mực (Benchmarks)**: *Octopath Traveler II* (Square Enix — HD-2D dynamic lighting & volumetric fog), *Dark Souls / Elden Ring* (FromSoftware — Gritty combat weight & weathered iron armor, không lấy tông màu u tối), *Children of Morta* (Dead Mage — Fluid action choreography & weight), *Triangle Strategy* (Artdink/Square Enix — Military armor blocks & deep tonal ramps).  
> **Engine mục tiêu**: Unreal Engine 5.7 (Paper2D / PaperZD / CommonUI / Lumen HD-2D)  
> **Hiệu lực**: **BẮT BUỘC THỰC THI (MANDATORY)** — Mọi tài nguyên đồ họa vi phạm bất kỳ điều răn nào sẽ bị hệ thống QA Gate Check tự động từ chối.

---

## 0. Bảng Thông Số Sprite Nhân Vật (Nguồn Duy Nhất)

> Chốt ngày 2026-11-11 (ROADMAP Giai đoạn N, mục N2; DECISIONS §13 "Thông số sprite nhân vật"). Mọi file khác (`art-bible.md`, `vanguard-mood-board.md`, `character-visual-system.md`, story, epic) **trỏ về bảng này, không lặp số**. Báo cáo có ngày (m1–m6, `art-gate-report-batch-01.md`) là hồ sơ lịch sử; số liệu của chúng đã được bảng này thay thế.

| Thông số | Giá trị chuẩn | Nguồn |
| :--- | :--- | :--- |
| Hướng nhìn | Vẽ 5 hướng S, SE, E, NE, N; lật ngang ra SW, W, NW. Chấp nhận vũ khí/khiên đổi tay khi lật. Ngắm và di chuyển 8 hướng là logic, hiển thị bằng 5 hướng này. | DECISIONS §10 |
| Canvas | $128 \times 128$ | `art-gate-criteria.md` |
| Chiều cao nhân vật | **75 px** (Vanguard Nam chuẩn đã đo: đỉnh mũ $Y = 40$, chân $Y = 114$). Cập nhật **G1 + G2-A (2026-11-29)**: cả Nam và Nữ ở 16 class, chia **3 kiểu thân** (Nặng / Nhanh nhẹn / Cân đối–Áo choàng) trong biên **71–79 px** ($75 \pm 4$ px), giữ chung eo $Y = 80$ và pivot `(64, 114)` — xem **Phụ lục A** ở cuối file (6 class nhánh Hộ Vệ đã chốt ở N5 lô 1; các nhánh khác tạm chờ N5 lô 2–3). | Chủ dự án chọn 2026-11-11 & 2026-11-29 (G1, G2-A) |
| Tỷ lệ | 3.2–3.5 đầu, **không chibi**. | `vanguard-mood-board.md` §1.4; `art-gate-criteria.md` |
| Pivot chân | `(64, 114)` | `art-gate-criteria.md` |
| Mốc giải phẫu | Thắt lưng $Y = 80$ (khóa cứng chung); cổ áo / giáp ngực $Y = 56$; mắt / vành mũ lấy $Y = 44$ làm mốc Vanguard Nam 75 px và dịch theo metadata nhóm/giới ở **Phụ lục A** cuối file. | `art-gate-criteria.md`; mood board; G2-A (2026-11-29) |
| Socket mào (Crest) | Vùng $32 \times 32$; `(64, 40)` là mốc Vanguard Nam 75 px và nay trở thành **dữ liệu metadata theo nhóm/giới** (xem **Phụ lục A** cuối file). *Ghi chú code*: test `Source/ProjectAscendant/Private/Character/PACharacterVisualIdentityTests.cpp:36` và code (`PAPaperdollTypes.h:101`) còn dùng `(64, 40)` cố định → sửa ở đầu việc code riêng. | `art-gate-criteria.md`; `PAPaperdollComponent.cpp`; G2-A (2026-11-29) |
| Socket tabard | `(64, 60)`, vùng $48 \times 64$ | `art-gate-criteria.md`; `PAPaperdollComponent.cpp` |
| Socket tay | `HandSocket_R (96, 76)` / `HandSocket_L (32, 76)` là **mốc tham chiếu**; vị trí thật đọc theo từng frame từ metadata (Vanguard đã duyệt: `(80, 76)` / `(48, 76)` ở frame 0). | Chủ dự án chọn 2026-11-11 |
| Pixels per unit | **1.0** | Mood board §1.1; chủ dự án xác nhận 2026-11-11 |
| Lớp render paperdoll | **5 lớp** `EPAPaperdollLayer` (BaseBody, ChestArmor, Helmet, MainhandWeapon, OffhandShield) **+ 2 lớp phủ theo class** (HelmCrest, Tabard). Slot trang bị là dữ liệu, không phải lớp vẽ: theo `inventory-system.md`. | Chủ dự án chọn 2026-11-11 |
| Tư thế | Mặc định đường cong S/C, trọng tâm 80/20. Class có dáng thẳng, cân bằng 50/50, hoặc trọng tâm 60/40 của Vanguard (`character-visual-system.md:76`, V4-A, 2026-11-29) trong `character-visual-system.md` §2.1 là **ngoại lệ có chủ đích**, nhưng vẫn cần một lệch nhỏ (đầu, vai hoặc vạt áo) để không đơ. | Chủ dự án chọn 2026-11-11 & 2026-11-29 (V4-A) |
| Viền ngoài | **Không bắt buộc** viền tối 1 px. Silhouette tách khỏi nền bằng tông tối nhất của ramp ở mép khuất sáng (như design sheet Vanguard đã duyệt). | Chủ dự án chọn 2026-11-11 |
| Ramp màu | 4 nấc có hue-shift (§5.3 mục 3). | `art-gate-criteria.md` |
| Nguồn sáng | Key light hướng 10 giờ (trên-trái). | `art-gate-criteria.md` |
| Ngân sách màu | Icon $16 \times 16$: tối đa 16 màu. Icon $32 \times 32$: 16–24 màu. Sprite nhân vật: tối đa 32 màu mỗi frame. Số màu trong các prompt mẫu (§8, §9) chỉ là ví dụ. | Chủ dự án chọn 2026-11-11 |
| Bộ animation | Thân dưới: Idle 4, Walk 6, Run 6, Dash 3, HitStun 2 (frame/hướng). Thân trên theo weapon family: Combo 12 + Guard 4. Idle riêng của class: 4. Thêm **Stunned** và **Dead**: số frame chờ chốt khi chủ dự án duyệt cảm giác chơi. | `character-visual-system.md` §4.3; chủ dự án chọn 2026-11-11 |
| Atlas | Tối đa $2048 \times 2048$ mỗi bộ flipbook nhân vật; sheet dài hơn xuất nhiều hàng. | `control-manifest.md`; chủ dự án xác nhận 2026-11-11 |
| Lọc texture | Nearest, không mipmap. | `art-bible.md` §8 |
| Khung độ hiếm | Màu theo `inventory-system.md` §1. Viền 2 px. | DECISIONS §13 (màu); §6.2 (viền) |
| Vanguard | Khiên Sắt Vuông `Item.Shield.Square`; tabard navy "Worn Azure" (asset `Tabard_Vanguard_CrimsonSash` màu đỏ phải làm lại); mào lông bờm ngựa gọn 5–6 px đỏ gỉ trầm `#A23D37`/`#762C32`/`#4C2429` (V3-A, C6-A — cấm `#9E1A1A`; cần chủ dự án duyệt thẩm mỹ cả Bản Nam & Bản Nữ có mào trước Phase 4). | DECISIONS §7, §10; mood board §2; chủ dự án chọn 2026-11-11 & 2026-11-29 (G1, V3-A, C6-A) |

### 0.1 Tile & prop môi trường

> Chốt ngày 2026-11-28 (DECISIONS §13 "Môi trường — tile 64×64"). Bộ tham chiếu: lô Verdant Frontier B01, metadata `Content/Art/Environment/metadata/verdant_frontier_b01.json`.

| Thông số | Giá trị chuẩn | Nguồn |
| :--- | :--- | :--- |
| Kích thước tile | **$64 \times 64$** px. Bộ $32 \times 32$ cũ (M6) giữ tới khi PCG chuyển sang bộ mới. | Chủ dự án chọn 2026-11-28 |
| Chuyển tiếp địa hình | Wang corner, 16 tile mỗi cặp vật liệu, mask `[TL, TR, BL, BR]` (0 = vật liệu A, 1 = vật liệu B). Hai tile thuần khớp từng pixel với tile nền. | DECISIONS §13 (2026-11-28) |
| Prop | Canvas tự do (B01: cây $192 \times 256$, prop nhỏ $96 \times 96$, mảnh cầu $64 \times 128$ / $128 \times 64$, cầu đá vòm $256 \times 192$). Pivot = `anchor_px` (điểm chạm đất) ghi trong metadata. | Metadata B01 |
| Alpha | Nhị phân (0 hoặc 255); không còn pixel đục màu nền key `#FF00FF`. | `environment_art_gate.py` |
| Ngân sách màu | Tối đa 32 màu mỗi file (B01 đo được tối đa 15). | `environment_art_gate.py` |
| Pixels per unit / lọc | PPU 1.0; Nearest, không mipmap. | Bảng §0; `art-bible.md` §8 |
| Thiết lập texture khi import | Tắt Virtual Texture Streaming (bật thì engine tự đổi "không mipmap" thành Simple Average); LOD group Pixels2D; nén UserInterface2D (RGBA). | `Scripts/import_verdant_frontier_env.py` |
| Tên file | **Không** kết thúc bằng `_` + số 1001–1999: importer của Unreal coi đó là ô UDIM và gộp các file cùng tên gốc thành một virtual texture (lô B01 dính lỗi này ở mask `1001`–`1111`, nên tile chuyển tiếp đặt tên `..._M<mask>`). | Lô B01, 2026-11-28 |

> **Chuẩn chính thức cho asset môi trường mới (chủ dự án chọn 2026-11-29, cập nhật vòng 3)**: áp dụng [`pixel-art-asset-standard.md`](pixel-art-asset-standard.md) (thắng `art-bible.md` cho mọi asset môi trường mới, kể cả pack mua ngoài) — **Color Count Policy** dạng guideline theo từng nhóm asset (4–20 màu tùy nhóm, không phải giới hạn cứng; ưu tiên shared palette gồm **20 màu lõi + màu riêng từng biome đã duyệt**; riêng **Ashen Wilderness đã chốt** 15 màu lõi + `#FFC45C` vàng ember tại [`palette-ash.json`](approved-samples/ashen/palette-ash.json)), quy chuẩn riêng cho **Ground Tiles** & **Tileability** (tile phủ kín ô xuất opaque; không làm 3 test silhouette mà đạt 7 tiêu chí Tileability trên lưới 3×3, checklist 15 mục vẫn áp dụng với mục silhouette tính là đạt; nền RGBA trong suốt chỉ cho isolated sprites), đặt tên props **`MA_[CATEGORY]_[BIOME]_[NAME]_[VARIANT]_[SIZE]`** và tile mặt đất **`MA_TILE_[BIOME]_[NAME]_[VARIANT]`** (bỏ cỡ vì tile luôn 64×64; tile chuyển tiếp Wang thêm `_M<mask>`), tier kích thước **S (32–64) / M (64–128) / L (128–256) / XL (256–512) px** (3/4 isometric cho props đứng; tile mặt đất vẽ thẳng từ trên xuống 64×64 Wang corner, PPU 1.0).  
> Lô Verdant Frontier B01 đã duyệt trước chuẩn này giữ nguyên tên (`TILE_VF_*`, `PROP_VF_*`) và quy cách ở bảng trên (≤32 màu/file); 5 mẫu chuẩn Ashen Wilderness đã được chủ dự án duyệt ngày 2026-11-29 ([`approved-samples/ashen/README.md`](approved-samples/ashen/README.md)); lô Ashen Wilderness B02 đang tạm dừng; sẽ làm lại theo chuẩn mới, lấy 5 mẫu làm chuẩn; B02 v2 chỉ lưu tham khảo (nhánh `art/ashen-wilderness-env-b02`).

---

## 1. Giao Thức Khởi Tạo Hợp Đồng Bắt Buộc (Mandatory Asset Contract)

> 🛑 **NGUYÊN TẮC TỐI THƯỢNG**: CẤM ĐOÁN MÒ VÀ CẤM SINH ẢNH BỪA BÃI KHI THIẾU RÀNG BUỘC KỸ THUẬT.  
> Việc sinh ảnh tự do không qua hợp đồng sẽ tạo ra các bức ảnh "nhựa", sai tỷ lệ (mixels), mờ nhòe (pillow shading) và lệch khung lưới UI, gây lãng phí tài nguyên và công sức làm lại.

### Quy Trình Khóa Hợp Đồng 2 Nhánh (Two-Branch Contract Resolution):

```mermaid
flowchart TD
    Request[Yêu Cầu Vẽ Tài Nguyên Đồ Họa] --> Check{Có Chỉ Định Game Cụ Thể?}
    
    Check -->|Có: Stardew / Capcom / Octopath| Preset[Nhánh 1: TỰ ĐỘNG KHÓA PRESET CHUẨN]
    Preset --> P_Stardew[Preset Stardew Valley: Lưới 16x16 / 24x24, 8-16 Màu, Góc 45°]
    Preset --> P_Capcom[Preset Capcom CPS2: Lưới 64x64 / 128x128, Hue-Shifting, 1px Dark Contour]
    Preset --> P_Octopath[Preset HD-2D: PPU theo §0, Normal Mapping, Lumen Grounding]
    
    Check -->|Không: Yêu cầu chung chung| Interrogate[Nhánh 2: KHẢO SÁT 3 BƯỚC BẮT BUỘC]
    Interrogate --> Q1[1. Phong Cách: 16x16 Micro / 32-bit Arcade / Stylized HD]
    Interrogate --> Q2[2. Mục Đích & Góc Đặt: Icon 45° / Sprite 5 hướng + lật / Tileset]
    Interrogate --> Q3[3. Bảng Màu & Độ Hiếm: 4-Tone Ramp / 5 Độ Hiếm]
    
    P_Stardew --> Exec[Áp Dụng Bộ Lọc Anti-AI & Xuất Xưởng Engine]
    P_Capcom --> Exec
    P_Octopath --> Exec
    Q3 --> Exec
```

---

## 2. Các Bộ Hợp Đồng Định Sẵn (Asset Contract Presets)

### Preset A: *Mortal Ascension HD-2D* (Chunky 32×32 Pixel Standard — Kế Thừa Tinh Hoa Stardew & Octopath)
* **Hệ quy chiếu lưới pixel**:
  * **Kích thước bản vẽ gốc (Native Grid)**: Chuẩn hóa **$32 \times 32$ pixel** (Vũ khí tiêu chuẩn, khiên, dược phẩm, quặng khoáng sản) và **$40 \times 40$ pixel** (Đại kiếm 2 tay, trượng đại pháp sư).
  * **Kích thước xuất xưởng cho UI (Export Canvas)**: Phóng to thuật toán **Nearest Neighbor $8\times$ thành $256 \times 256$ pixel** (hoặc $2\times$ thành $64 \times 64$ trong kho đồ dạng lưới).
  * **Kích thước hạt pixel**: Đạt tỷ lệ vàng giữa độ dày dặn cổ điển (Chunky) và độ sắc nét chi tiết của game HD-2D, thể hiện rõ từng vết xước thép, góc vát giác ngọc và cổ ngữ ma thuật.
* **Ngân sách màu (Color Budget)**:
  * Ngân sách màu: xem bảng §0 (icon $32 \times 32$: 16–24 màu).
  * Phân bậc màu dứt khoát: Mỗi vật liệu tuân thủ **4 nấc sắc độ (4-Tone Color Ramp)** không dùng gradient mờ.

### Quy Chuẩn Màu Sắc Linh Hoạt Theo Môi Trường (Zone-Adaptive & Dynamic Lighting)
> 💡 **NGUYÊN TẮC THIẾT KẾ CỐT LÕI**: *"Không đóng khung trò chơi vào một màu u tối duy nhất. Màu sắc của vật phẩm phản ánh bản chất nguyên tố, còn độ sáng và đổ bóng sẽ biến đổi động học theo từng khu vực."*

1. **Bản Vẽ Gốc (Base Albedo / Pure Element)**:
   - Tài nguyên gốc thể hiện trọn vẹn màu sắc tự nhiên, rực rỡ của nguyên tố: Lửa đỏ cam ấm áp, Băng tinh thể xanh ngọc trong trẻo, Thánh quang hoàng kim rạng ngời, Hư không tím thẫm ma mị.
2. **Biến Đổi Theo 4 Phân Vùng Môi Trường (Zone Ambient Adaptability)**:
   - **Khu An Toàn / Lò Rèn (Sanctuary / Forge)**: Hưởng ánh sáng vàng hổ phách ấm áp (~2200K), màu sắc tươi sáng, rực rỡ, độ bão hòa cao, mang lại cảm giác bình yên và giàu sức sống.
   - **Dã Ngoại Theo Vùng Sinh Thái (Wilderness Exploration)**: Ánh sáng biến đổi theo từng vùng (tươi sáng tại Verdant Frontier, sương tro và ánh hắt dung nham tại Ashen Wilderness, ánh sáng lạnh ~6500K với sương mù thể tích tại hầm ngục và Forbidden Sanctum — đề xuất); bóng đổ ngả sắc chàm tím, rêu lân tinh le lói.
   - **Đấu Trường Boss (Boss Arena)**: Lấy bảng màu của vùng đấu trường tọa lạc nhưng tối hơn một chút để Boss nổi bật, tương phản cao (High Contrast), tôn vinh ánh sáng phát quang của đòn đánh (riêng vùng Hư Không giữ tông tím tối).
   - **Vùng Đất Tha Hóa (Contested / Void Domain)**: Tông màu u uất, ánh tím hư không (`#6A1B9A`), khử bão hòa nhẹ để thể hiện sự suy tàn chết chóc.
3. **Tương Tác Với Unreal Engine Lumen**:
   - Sprite nhân vật và vũ khí nhận ánh sáng trực tiếp từ nguồn sáng điểm (Point Lights) và đèn định hướng (Directional Sun) trong Unreal Engine 5.7, tự động đổ bóng xiên thời gian thực xuống địa hình 3D.

---

## 3. Bản Đồ 5 Dấu Hiệu "Mùi AI" & Giải Pháp Thủ Công Triệt Để

| Dấu Hiệu AI (AI Tell) | Bản Chất Lỗi Của AI | Hậu Quả Trong Game | Giải Pháp Nghệ Nhân Thủ Công (Master Cure) |
| :--- | :--- | :--- | :--- |
| **1. Pillow Shading (Đánh bóng gối ôm)** | AI lấy trung bình màu và làm tối dần từ mép ngoài vào tâm mọi chi tiết, không có nguồn sáng vật lý. | Vật thể phồng như gối ôm, mềm nhũn như đất sét, mất chất kim loại cứng. | **Khóa chặt nguồn sáng đơn góc $45^\circ$ (Key Light)** từ góc trên-trái ($10$ giờ). Đổ bóng đổ cứng (Cast Shadow) dứt khoát dưới cằm, lưỡi kiếm, vạt áo. |
| **2. Micro-Color Bleed (Dải màu bẩn)** | AI pha trộn hàng nghìn dải màu trung gian mờ mờ thay vì dùng bảng màu giới hạn (Indexed Palette). | Tranh bị đục, bẩn, tái ngắt, mất độ trong trẻo retro của pixel art. | **Quy tắc dải màu 3–4 bậc (3-4 Color Ramp)** kết hợp **Hue-Shifting** (Sáng ngả Vàng chanh, Tối ngả Tím Navy). |
| **3. Ornate Greeble (Chi tiết rác ngẫu nhiên)** | Khi prompt từ khóa "knight" hay "sword", AI tự ý thêm hoa văn vàng uốn lượn, ren ren, dây đai chằng chịt. | Gây nhiễu thị giác cực độ, không thể đọc được hình dạng nhân vật từ camera -45°. | **Quy tắc tỉ lệ chi tiết 70 - 20 - 10**. Dành trọn 70% diện tích là mảng phẳng trơn để mắt nghỉ ngơi. Cấm hoa văn vàng vô nghĩa. |
| **4. Stiff Mannequin Poses (Tư thế ma-nơ-canh)** | AI luôn vẽ nhân vật đứng thẳng tưng $90^\circ$, hai chân chịu lực đều 50/50, mắt nhìn vô hồn vào camera. | Nhân vật đơ cứng như tượng sáp hoặc đồ chơi nhựa chưa bóc hộp. | **Line of Action (Đường cong chữ C/S)**, **Contrapposto (Trọng tâm chân trụ 80/20)**, thân người ngả góc $15^\circ-25^\circ$. Dáng thẳng hoặc 50/50 chỉ được dùng khi là ngoại lệ có chủ đích theo §0. |
| **5. Pixel Sins (Lỗi vỡ hạt điểm ảnh)** | AI sinh "pixel giả": pixel to nhỏ lẫn lộn (mixels), pixel đơn độc trôi nổi (orphan pixels), bậc thang gãy khúc (jaggies). | Trông như ảnh JPG chất lượng thấp bị giảm phân giải cẩu thả chứ không phải pixel art thật. | **Đường nét phân bậc toán học (1-1-1, 2-2-2, 1-2-3)**, **tách silhouette bằng tông tối nhất của ramp ở mép khuất sáng** (không bắt buộc viền ngoài — §0), và **Selout** (viền nội bộ theo màu gốc). |

---

## 4. Tỷ Lệ Chi Tiết Vàng 70 - 20 - 10 (Resting Area Rule)

Để loại trừ tận gốc căn bệnh "AI Greeble" (nhồi nhét chi tiết vô nghĩa), mọi thiết kế nhân vật và vũ khí bắt buộc phân bổ diện tích theo tỷ lệ:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        70% VÙNG NGHỈ MẮT                               │
│       (Mảng giáp ngực phẳng, tà áo choàng trơn, phiến lưỡi kiếm)       │
│               ── Giúp mắt người chơi định vị khối lớn ──               │
├───────────────────────────────────┬────────────────────────────────────┤
│       20% CHI TIẾT CHỨC NĂNG      │      10% ĐIỂM NHẤN TIÊU ĐIỂM       │
│ (Khóa thắt lưng, nẹp ủng, quấn cán)│ (Lóe sáng mũi nhọn, ngọc đính đốc) │
└───────────────────────────────────┴────────────────────────────────────┘
```

1. **70% Vùng nghỉ mắt (Resting Areas / Broad Planes)**:
   - Tấm giáp sắt phẳng, ống quần trơn, tà áo choàng buông thẳng, thân kiếm không hoa văn.
   - Tạo cảm giác đồ họa vững chãi, khỏe khoắn, giúp nhận diện rõ silhouette từ khoảng cách xa.
2. **20% Chi tiết chức năng (Functional Secondary Elements)**:
   - Dây nịt đai, khóa cài kim loại, rãnh thoát máu trên kiếm, đường chỉ may trên áo da.
   - Chỉ vẽ chi tiết khi chi tiết đó có mục đích công năng thực tế.
3. **10% Điểm nhấn tiêu điểm (Focal Highlights)**:
   - Điểm sáng trắng 1px phản quang trên chóp mũi kiếm, vết nứt le lói trên viên ngọc quyền trượng, con ngươi mắt phát sáng.

---

## 5. Quy Chuẩn Động Lực Học Nhân Vật (Meowa Action-First Pipeline)

```
       ❌ DÁNG ĐỨNG AI (Cứng đơ)                  ✅ DÁNG ĐỨNG THỦ CÔNG (Sống động)
           [ O ] (Đầu thẳng)                          [ O ]  (Đầu nghiêng ngắm mục tiêu)
          /  |  \                                     /   \
         |   |   | (Tay ép sát sườn, cột sống 90°)   /  S  \ (Đường cong S-line mạnh mẽ)
         |   |   |                                  /       \
            / \                                    /  /|     \ (Chân trước tấn, chân sau đẩy)
           |   | (Chân chia lực 50/50)            *   |
                                                  (Trọng tâm lệch 80% chân trước)
```

### 5.1 Kỹ Thuật Tư Thế Mở Đầu Hành Động (Action-First Pose)
Trong hoạt ảnh game hành động hardcore, khung hình đầu tiên của animation chính là nguồn phát động lực:
* **Đòn Đánh (Attack Animation)**: Tư thế đầu tiên phải là nhân vật **đã giương kiếm/kéo căng dây cung sẵn sàng vung đòn**, không bắt đầu từ tư thế đứng im (Neutral Idle) làm trễ nhịp combo.
* **Chạy / Lướt (Run / Dash)**: Khung hình đầu tiên là hai chân đã bước sải rộng, thân người chúi về phía trước $20^\circ$.
* **Khoảng đệm chuyển động (Directional Motion Padding)**:
  * Phía trước hướng mặt: Dành riêng **$32$px không gian trong suốt** để chứa vệt chém kiếm (Slash Trail VFX).
  * Phía trên đỉnh đầu: Dành riêng **$14$px không gian trong suốt** để chứa động tác nhảy hoặc vung búa lên cao.

### 5.2 Khóa Tọa Độ Mốc Giải Phẫu Khung Paperdoll (Modular Landmarks)
Để đảm bảo khi người chơi click thay đổi trang bị từ Áo vải sang Giáp sắt, Áo da hay Pháp bào, các lớp sprite gắn khít $100\%$ không bị trôi lệch:

```
(0, 0) ───────────────────────────────────────────────────────────── (128, 0)
│                                                                           │
│                      [Trục Mắt / Nón Mũ: Y = 44]                          │
│                      [Cổ Áo / Giáp Ngực: Y = 56]                          │
│  [Tay Cầm Phụ (Khiên)]                        [Tay Cầm Chính (Vũ Khí)]    │
│    (X: 32, Y: 76)                                  (X: 96, Y: 76)         │
│           (mốc tham chiếu; vị trí thật theo metadata từng frame — §0)     │
│                      [Thắt Lưng / Quần: Y = 80]                           │
│                                                                           │
│                   ▼ PIVOT ANCHOR CHÂN TIẾP ĐẤT (X: 64, Y: 114)            │
│                       (Khóa cứng với UE5 Capsule)                         │
(0, 128) ───────────────────────────────────────────────────────── (128, 128)
```

### 5.3 Quy Chuẩn Hình Học Nhân Vật SPEC-ART V2 (Mood Board Benchmarked)
Căn cứ quyết định thẩm mỹ từ 4 game tham chiếu (*Octopath Traveler II*, *Dark Souls*, *Children of Morta*, *Triangle Strategy*), quy chuẩn hình học nhân vật được khóa cứng như sau:

1. **Tỷ Lệ Cơ Thể (Head-to-Body Proportion)**:
   - Chuẩn hóa: **$3.2 - 3.5$ đầu**, không chibi (bảng §0).
   - Chiều cao nhân vật: xem bảng §0 (chuẩn 75 px trên canvas $128 \times 128$).
   - Tỷ lệ này tạo độ đầm chắc, trọng lượng cơ bắp rõ rệt của chiến binh trong thế giới Fantasy hành động thực chiến, đồng thời giữ được mắt to vừa đủ để người chơi nhận diện cảm xúc và hướng ngắm từ góc nhìn Isometric $-45^\circ$.

2. **Khóa Tọa Độ Điểm Neo Tiếp Đất (Pivot Foot Anchor)**:
   - Điểm neo tiếp đất cố định tại tọa độ: **`(64, 114)`**.
   - Khớp thắt lưng / đai hông: $Y = 80$.
   - Khớp cổ áo / nẹp giáp ngực: $Y = 56$.
   - Trục mắt / vành mũ: $Y = 44$.
   - Đảm bảo khi cắm vào Unreal Engine `CapsuleComponent`, nhân vật đứng vững chắc trên mặt sàn 3D, không bay bổng, không chìm lún chân.

3. **Bảng Màu 4 Nấc Sắc Độ (4-Tone Color Ramp with Hue-Shifting)**:
   - Mọi vật liệu (sắt thép, da thú, vải thô, da người) đều tuân thủ chặt chẽ 4 nấc sắc độ:
     * **Tone 1 (Specular / Highlight)**: Ánh sáng gắt phản xạ (ngả vàng chanh `#FFF2A8` hoặc trắng ngà `#F0F4F8`).
     * **Tone 2 (Base Albedo)**: Màu nền nhận diện vật liệu.
     * **Tone 3 (Core Shadow)**: Vùng bóng đổ thân khối (Hue-shifted ngả tím Navy `#2E284A` hoặc xanh chàm sẫm `#1C2938`).
     * **Tone 4 (Ambient Occlusion / Creep)**: Rãnh kẹt giáp, nếp nhăn tối sâu nhất (than sẫm `#120E1C`).

4. **Quy Chuẩn 5 Hướng Quan Sát & Lật Ngang (5-Directional Isometric + Horizontal Mirroring)**:
   - Tối ưu hóa bộ nhớ và sản xuất thông qua 5 hướng kết xuất thực:
     * **South (S)**: Trực diện phía trước ($0^\circ$).
     * **South-East (SE)**: Chếch trước bên phải ($45^\circ$).
     * **East (E)**: Nhìn ngang mạn phải ($90^\circ$).
     * **North-East (NE)**: Chếch sau lưng bên phải ($135^\circ$).
     * **North (N)**: Lưng trực diện ($180^\circ$).
   - 3 hướng đối xứng được lật ngang tự động bằng runtime (`X = -1`):
     * **South-West (SW)**: Lật ngang từ **SE**.
     * **West (W)**: Lật ngang từ **E**.
     * **North-West (NW)**: Lật ngang từ **NE**.
   - Với trang bị bất đối xứng (Khiên tay trái, Kiếm tay phải), khi lật sang hướng Tây vũ khí và khiên đổi tay; dự án chấp nhận đánh đổi này (DECISIONS §10).

---

## 6. Quy Chuẩn Kỹ Thuật Icon Trang Bị & Ma Trận 5 Độ Hiếm

*(Cập nhật 2026-10-10 (X13): "Bậc Hiếm"/"5-Tier Rarity" → "Độ Hiếm" ở mục 6, 6.2, sơ đồ đầu tài liệu và mục "Đóng Khung"; bỏ nhãn "Tier N" trong chú thích `RARITY_COLORS` — độ hiếm gọi bằng tên, DECISIONS.md §1. Màu sắc không đổi.)*

### 6.1 Bố Cục Góc Đặt Thẩm Mỹ Chuẩn Mực

| Nhóm Vật Phẩm | Góc Đặt Quy Chuẩn | Mô Tả Kỹ Thuật Chi Tiết |
| :--- | :---: | :--- |
| **Vũ Khí Cận Chiến** (Kiếm, Đại kiếm, Dao găm, Chùy, Rìu, Lưỡi hái) | **$45^\circ$ Đường Chéo** | Chuôi kiếm nằm tại góc dưới-trái, mũi kiếm vươn tới góc trên-phải. Chiếm trọn $85-90\%$ đường chéo ô đồ. |
| **Vũ Khí Tầm Xa & Gậy Phép** (Cung tên, Trượng ma pháp) | **$45^\circ$ Đường Chéo** | Thân cung vắt chéo, đầu trượng chứa khối ngọc/tinh thể phát sáng ở góc trên-phải. |
| **Khiên Phòng Ngự** | **Nghiêng nhẹ $15^\circ$** | Mặt khiên hướng chính diện, vát mép $15^\circ$ để thấy độ dày tấm kim loại/gỗ sồi. |
| **Bình Dược Phẩm (Potions)** | **Thẳng đứng $90^\circ$** | Cổ bình thắt nút bấc ở đỉnh, thân bình chứa dung dịch $70\%$, vệt sáng phản quang thủy tinh 1px trắng chéo qua thân. |
| **Nguyên Liệu Quặng & Thỏi Kim Loại** | **Khối 3D Isometry** | Vát 3 mặt diện rõ ràng (Mặt đỉnh đón nắng, Mặt trái chuyển sắc, Mặt phải bóng đổ sẫm). |
| **Đá Quý Cắt Giác (Cut Gems)** | **Đa giác kim cương $0^\circ$** | Cắt giác hình học sắc nét. Tâm ngọc sáng rực, viền ngoài đổ bóng sâu tạo độ khúc xạ thủy tinh. |
| **Trang Bị Mặc (Áo Giáp, Mũ, Ủng)** | **Chính diện $0^\circ$** | Dạng trưng bày trên giá đỡ (Armor Stand), trục dọc cân đối đối xứng. |

### 6.2 Khung Viền Phân Hạng 5 Độ Hiếm (5-Rarity Color Matrix)
Tích hợp trực tiếp với script tự động `generate_item_icon_sheet.py`. Màu lấy theo `design/gdd/inventory-system.md` §1 (DECISIONS §13); không tự chọn màu.

```python
RARITY_COLORS = {
    "common":    (209, 213, 219, 255),  # Trắng / Xám #D1D5DB
    "uncommon":  (16, 185, 129, 255),   # Xanh Lục #10B981
    "rare":      (59, 130, 246, 255),   # Blue #3B82F6 (Xanh lam cobalt)
    "epic":      (139, 92, 246, 255),   # Tím #8B5CF6
    "legendary": (245, 158, 11, 255),   # Gold #F59E0B (Hoàng kim rực lửa)
}
```

* Quy chuẩn viền: Độ dày viền đúng **2px** bao quanh mép icon (`border_width=2`).

---

## 7. Kiến Trúc Biến Thể & Đột Biến Trực Quan Động (Living Equipment Mutation System)

> 🔮 **QUY CHUẨN THIẾT KẾ ĐỘT PHÁ**: *"Một trang bị trong Mortal Ascension không bao giờ là một bức ảnh tĩnh bất biến. Một cây kiếm có thể sở hữu hàng trăm biến thể trực quan dựa trên hành trình nâng cấp, khảm ngọc nguyên tố, trạng thái tác chiến và môi trường của người chơi."*  
> *(Kế thừa trọn vẹn từ module Consistent Upgrades & Variants trong `game-art-studio/references/ui-and-image-editing.md`).*

### 7.1 Ma Trận 4 Cấp Độ Đột Biến Cường Hóa (4-Tier Evolution Mutation Matrix)

Mọi dòng vũ khí và áo giáp đều khởi đầu từ một **Khung Hình Học Cơ Sở (Base Archetype Silhouette)** và tiến hóa hình ảnh qua 4 nấc rèn đúc tại Thợ rèn ([`blacksmithing-system.md`](file:///mnt/Data/Projects/project-games/design/gdd/blacksmithing-system.md)):

```
[ LEVEL 0: SẮT THÔ (+0) ]  ──►  [ LEVEL 1: THÉP BÉN (+1..+3) ]  ──►  [ LEVEL 2: CỔ NGỮ & NGỌC (+4..+6) ]  ──►  [ LEVEL 3: THẦN BINH (+7..+10) ]
• Sắt xỉn màu, vết sứt mẻ       • Mài vát lưỡi sáng loáng             • Khắc rãnh cổ ngữ (Runes)             • Tinh thể thần thánh/plasma
• Chuôi quấn vải thô sờn        • Nẹp đinh tán thép bóng bẩy          • Khảm ngọc nguyên tố (Ruby/Sapphire) • Phát quang hào quang vũ trụ
• 0 hiệu ứng ánh sáng           • Phản xạ ánh nắng mặt cắt             • Khói lửa/sương tuyết nhấp nháy       • Cải biến toàn bộ cơ chế chiêu
```

### 7.2 Hệ Thống Đổi Màu Nguyên Tố Động (Elemental Palette Swaps)
Thay vì tạo file ảnh rác, hệ thống sử dụng bảng tra màu động (Palette LUT) của `game-art-studio`:
* **Hỏa Diệm (Fire / Ruby)**: Tráo mảng màu lưỡi kiếm sang dải nhiệt lượng: Vàng chanh (`#FEF08A`) $\rightarrow$ Cam hổ phách (`#F59E0B`) $\rightarrow$ Đỏ máu (`#DC2626`).
* **Băng Tuyết (Ice / Sapphire)**: Tráo sang dải tinh thể lạnh: Trắng xanh tuyết (`#E0FBFC`) $\rightarrow$ Lam cyan (`#00F5D4`) $\rightarrow$ Xanh navy sẫm (`#1D3557`).
* **Hư Không & Độc (Void / Amethyst)**: Tráo sang dải độc dược: Oải hương sáng (`#E9D5FF`) $\rightarrow$ Tím ma mị (`#A855F7`) $\rightarrow$ Tím than hắc thạch (`#181124`).
* **Thánh Quang (Holy / Diamond)**: Tráo sang dải bạch kim: Trắng ngà (`#FFFFFF`) $\rightarrow$ Hoàng kim ánh kim (`#EAB308`) $\rightarrow$ Đồng đỏ (`#78350F`).

### 7.3 Lớp Phủ Tác Chiến Thời Gian Thực (Dynamic Combat & Action Overlays)
Sprite trang bị có khả năng hiển thị các lớp phủ (Overlays) tương tác với hành động của người chơi:
1. **Lớp Vấy Máu Chiến Trường (Blood Splatter Decal)**:
   - Kích hoạt khi người chơi thực hiện Combo 3-Hit tiêu diệt quái vật.
   - Thân kiếm xuất hiện các đốm pixel đỏ tươi `#9E1A1A` loang lổ, tự động mờ dần sau 15 giây hoặc khi người chơi tra kiếm vào bao.
2. **Lớp Rạn Nứt Độ Bền (Low Durability Fracture Decal)**:
   - Kích hoạt khi độ bền trang bị tụt xuống dưới $20\%$.
   - Lưỡi kiếm xuất hiện các đường răng cưa nứt vỡ 1px màu đen than `#18181B`, nhắc nhở người chơi cần ghé thợ rèn sửa chữa.
3. **Lớp Tương Tác Môi Trường (Zone Reactive Shading)**:
   - Trong hang nham thạch: Toàn bộ vũ khí kim loại tự động nhận ánh sáng ấm, ửng hồng mép thép.
   - Trong đầm lầy u tối: Thân kiếm phủ một lớp rêu phong xỉn màu.

---

## 8. Quy Tắc Soạn Thảo Prompt: "Chống Mùi AI"

### 8.1 Từ Điển Đen Tuyệt Đối Cấm (Negative Blacklist)
> ❌ **CẤM SỬ DỤNG CÁC TỪ KHÓA SAU**:
> `masterpiece`, `hyperdetailed`, `ultra-realistic 8k`, `intricate filigree`, `unreal engine render`, `octane render`, `cinematic lighting`, `volumetric fog`, `diffuse bloom`, `ambient occlusion`, `trending on artstation`, `photorealistic`.
> *(Các từ khóa này kích hoạt thuật toán nội suy tạo hạt mịn, làm nhòe viền và sinh ra hoa văn rác vàng kim đặc trưng của AI slop).*

### 8.2 Từ Điển Vàng Thủ Công (Positive Craft Keywords)
> ✅ **BẮT BUỘC SỬ DỤNG**:
> - **Pixel Art**: `16-bit arcade sprite, authentic Stardew Valley chunky pixel grid, Capcom CPS2 aesthetic, strict 4-tone color ramp, dynamic S-curve line of action, hue-shifted cool violet shadows, no pillow shading, flat solid background #FF00FF`.
> - **HD 2D / Icons**: `Clean 32-bit RPG inventory icon, angled diagonally at 45 degrees, readable chunky silhouette, hard-edged cel-shaded facets, limited 12-color palette, solid dark charcoal border, flat solid background #FF00FF, perfectly pixelated with zero anti-aliasing`.

---

## 9. Ví Dụ Đối Chiếu Mẫu: Dở vs Xuất Sắc

### Ví Dụ 1: Sprite Nhân Vật Tiên Phong Lao Đánh (Combat Sprite)

* ❌ **Prompt Kém (Đầy mùi AI, kết quả đơ cứng và bẩn màu)**:
  ```text
  A fantasy knight warrior swinging a sword, masterpiece, 8k, hyper detailed armor with gold ornaments, dynamic lighting, octane render, unreal engine 5, beautiful background.
  ```
  *(Hậu quả: Giáp đầy hoa văn vàng rác vụn vặt, người đứng thẳng tưng vô hồn, bóng viền mờ căm như đất sét, nền lem nhem).*

* ✅ **Prompt Chuẩn Studio (Đậm chất nghệ nhân thủ công Stardew/Capcom)**:
  ```text
  16-bit arcade pixel art sprite of an athletic rogue knight mid-strike with an executioner sword. Action-first pose: body lunging forward at 20-degree angle, weight heavy on front bent knee, claymore swinging in a sharp motion arc. Clean Capcom CPS2 palette: burnished steel armor with crisp cel-shaded plane shifts, sunlight highlights from top-left shifting to deep indigo shadows. 70 percent clean resting metal plates, zero filigree, clear negative space between legs and blade, pure magenta background #FF00FF, no floor shadow.
  ```

---

### Ví Dụ 2: Biểu Tượng Trang Bị Kiếm Băng (Item Icon)

* ❌ **Prompt Kém**:
  ```text
  Magic sword icon, ultra realistic glowing crystal sword, epic detailed, fantasy concept art, artstation.
  ```

* ✅ **Prompt Chuẩn Studio (Stardew Valley 45° Chunky Style)**:
  ```text
  Authentic 16x16 chunky pixel art inventory icon of a runic frost broadsword, displayed at 45-degree diagonal from bottom-left to top-right. Chunky readable silhouette, clear geometric crossguard, deep cobalt steel blade with crisp cyan-white edge highlight. No blurry glow, hard-edged cel-shaded facets, limited 8-color palette, solid dark slate border #121316, flat solid background #000000, perfectly pixelated with zero anti-aliasing.
  ```

---

## 10. Pipeline Tự Động Hóa Xuất Xưởng Engine (CLI Commands)

Tất cả các script trong bộ kỹ năng `game-art-studio` được gọi theo đúng cú pháp CLI chuẩn hóa:

### 1. Cắt Ghép Tách Nền & Ghim Pivot Chân:
```bash
python3 /home/kenzings/.gemini/config/skills/game-art-studio/scripts/slice_spritesheet.py \
    --input_sheet <path_to_spritesheet.png> \
    --output_dir <output_frames_folder> \
    --frames 8 \
    --color_key auto \
    --tolerance 35 \
    --anchor bottom_center
```

### 2. Đóng Khung 5 Độ Hiếm Cho Icon Trang Bị:
```bash
python3 /home/kenzings/.gemini/config/skills/game-art-studio/scripts/generate_item_icon_sheet.py \
    --input_sheet <icons_raw.png> \
    --output_dir <output_dir> \
    --grid 4x4 \
    --rarity rare
```

### 3. Ghép GIF Hoạt Ảnh Xem Trước:
```bash
python3 /home/kenzings/.gemini/config/skills/game-art-studio/scripts/assemble_flipbook_gif.py \
    --frames_dir <output_frames_folder> \
    --output_gif <preview.gif> \
    --fps 12.0
```

### 4. Tự Động Import Vào Unreal Engine 5 Paper2D / PaperZD:
```bash
/mnt/Data/Engine/Binaries/Linux/UnrealEditor-Cmd \
    ProjectAscendant/ProjectAscendant.uproject \
    -ExecutePythonScript="scripts/import_ue_flipbooks.py --frames_dir <output_frames_folder> --dest_path /Game/Art/Flipbooks --name FB_Hero_Attack --fps 12.0" \
    -nullrhi -nosound -unattended
```

---

## 11. Bảng Kiểm Tra Nghiệm Thu Chất Lượng (QA Gate Check Checklist)

Trước khi bất kỳ file đồ họa nào được chấp thuận đưa vào game, kiểm tra viên (Art QA) phải tích đủ 6 tiêu chí:

- [ ] **1. Blackout Silhouette Test**: Đổ đen toàn bộ sprite thành `#000000` trên nền trắng $\rightarrow$ Phải phân biệt rõ class/loại vũ khí trong 0.2 giây.
- [ ] **2. Zero Border Bleed Test**: Quét mảng alpha 4 cạnh biên (Top, Bottom, Left, Right) $\rightarrow$ Bắt buộc Alpha = 0, không cụt góc hay mất chuôi kiếm.
- [ ] **3. Color Budget Audit**: Đếm số màu độc nhất $\rightarrow$ Không vượt ngân sách màu ở bảng §0.
- [ ] **4. Mixel-Free Audit**: Kiểm tra kích thước pixel trên toàn màn hình $\rightarrow$ Kích thước hạt pixel của vũ khí trên tay phải đồng nhất $1:1$ với cơ thể nhân vật.
- [ ] **5. Landmark Lockstep Test**: Ghép thử trang phục lên khung nhân vật $\rightarrow$ Khớp $100\%$ tại các mốc và socket ở bảng §0, không lòi da thịt.
- [ ] **6. HD-2D Lumen Test**: Chiếu đèn thời gian thực trong UE5 $\rightarrow$ Khối phản xạ ánh sáng nổi khối chân thực, không bị phẳng lì.

---

## Phụ Lục A: Bảng 3 Kiểu Thân, Chiều Cao Nam/Nữ & Metadata `Socket_HelmCrest` (G1 + G2-A, 2026-11-29)

> **Nguồn duy nhất**: Bảng §0 và Phụ lục A này là **nguồn duy nhất** cho thông số chiều cao và tọa độ socket; các character sheet trong `design/narrative/characters/` chỉ phản chiếu lại, không thay thế bảng này (khớp §0 dòng 15). Khóa cứng chung đường ghép eo `Y = 80` và pivot `(64, 114)` cho mọi nhóm/giới. 6 class nhánh Hộ Vệ (Guard Line) đã chốt ở N5 lô 1; ký hiệu `*` = **tạm** (số liệu các nhánh ngoài Guard Line, chờ duyệt chi tiết ở N5 lô 2–3).

| Kiểu thân (Body Type) | Master Rig & Class | Bản Nam (Vai / Cao) | Bản Nữ (Vai / Cao) |
| :--- | :--- | :--- | :--- |
| **1. Kiểu Nặng (`Heavy / Broad`)** | Rig 1 Heavy Tank: `Vanguard`, `Berserker`, `Templar`, `Dragon Knight` *(+ `Inquisitor`\*)* | Vai 26–28 px · **75–79 px** (`Vanguard 75`, `Berserker 75` [khom 25°], `Inquisitor 77`*, `Templar 79`, `Dragon Knight 79`) | Vai 23–25 px · **73–77 px** (`Vanguard 73`, `Berserker 73` [khom 25°], `Inquisitor 75`*, `Templar 77`, `Dragon Knight 77`) |
| **2. Kiểu Nhanh nhẹn (`Lean / Agile`)** | Rig 2 Agility: `Swordmaster`, `Void Blade` *(+ `Ranger`\*, `Shadowblade`\*, `Phantom Stalker`\*, `God Slayer`\*)* | Vai 20–23 px · **72–76 px** (`Ranger 72`*, `Shadowblade 72`* [khom ~75%], `Phantom Stalker 72`*, `Swordmaster 75`, `Void Blade 75`, `God Slayer 76`*) | Vai 18–21 px · **71–74 px** (`Ranger 71`*, `Shadowblade 71`* [khom ~75%], `Phantom Stalker 71`*, `Swordmaster 73`, `Void Blade 73`, `God Slayer 74`*) |
| **3. Kiểu Cân đối – Áo choàng (`Balanced / Robed`)** | Rig 3 Caster & Rig 4 Faith: `Arcanist`\*, `Elementalist`\*, `Chronomancer`\*, `Acolyte`\*, `Seraph`\* | Vai 20–23 px · **75–78 px** (`Acolyte 75`*, `Arcanist 77`*, `Elementalist 77`*, `Chronomancer 77`*, `Seraph 78`*) | Vai 18–21 px · **73–76 px** (`Acolyte 73`*, `Arcanist 75`*, `Elementalist 75`*, `Chronomancer 75`*, `Seraph 76`*) |

*Tọa độ metadata đã chốt cho 6 class nhánh Hộ Vệ (Guard Line — N5 lô 1; dấu `*` ở bảng trên = tạm chờ N5 lô 2–3):*

| Class | Nam (Cao / Vai / Đỉnh mũ / Mắt / `Socket_HelmCrest`) | Nữ (Cao / Vai / Đỉnh mũ / Mắt / `Socket_HelmCrest`) |
| :--- | :---: | :---: |
| **Vanguard** | 75 px / 28 px / `Y=40` / `Y=44` / `(64, 40)` | 73 px / 25 px / `Y=42` / `Y=46` / `(64, 42)` |
| **Templar** | 79 px / 26 px / `Y=36` / `Y=41` / `(64, 36)` | 77 px / 23 px / `Y=38` / `Y=43` / `(64, 38)` |
| **Berserker** *(khom 25°)* | 75 px / 28 px / `Y=40` / — / `(64, 40)` | 73 px / 25 px / `Y=42` / — / `(64, 42)` |
| **Swordmaster** | 75 px / 22 px / `Y=40` / — / `(64, 40)` | 73 px / 20 px / `Y=42` / — / `(64, 42)` |
| **Dragon Knight** | 79 px / 26 px / `Y=36` / `Y=41` / `(64, 36)` | 77 px / 24 px / `Y=38` / `Y=43` / `(64, 38)` |
| **Void Blade** | 75 px / 21 px / `Y=40` / — / `(64, 40)` | 73 px / 19 px / `Y=42` / — / `(64, 42)` |
