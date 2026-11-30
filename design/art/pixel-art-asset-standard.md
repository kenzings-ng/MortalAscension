# Mortal Ascension — Pixel Art Asset Standard v1.0

> **Trạng thái**: Chuẩn chính thức (cập nhật 2026-11-30 theo DECISIONS §13: hướng màu theo từng vùng, bỏ tông u tối chung; chủ dự án chọn 2026-11-29; cập nhật vòng 3 sau duyệt 5 mẫu chuẩn Ashen Wilderness, bảng màu Ashen, cổng tile và quy ước tên tile ngày 2026-11-29)  
> **Phạm vi**: Asset môi trường mới (`ENV`, `PROP`, `MOD`, ground tiles, kể cả pack mua ngoài; `FX` gắn nhãn **PROPOSED** vì chưa có quy định camera/prompt riêng)  
> **Nguồn**: [`production/plans/art-standard-source-2026-11-29.md`](../../production/plans/art-standard-source-2026-11-29.md) (bản chép từ [ChatGPT Share](https://chatgpt.com/share/6b0b934a-ba60-83ec-afd8-717998598ce0) cùng đầy đủ lựa chọn, điều chỉnh lượt 1–2 và kết quả duyệt mẫu ngày 2026-11-29 của chủ dự án; yêu cầu của chủ dự án thắng nội dung gốc khi có khác biệt).  
> **Art Direction**: `Fantasy · Isometric · Handcrafted Pixel Art · màu theo từng vùng`

---

## 01 — Art Identity

- Thế giới cổ đại đã sụp đổ; kiến trúc và vật thể có lịch sử, từng được sử dụng, nay hư hại.
- Màu sắc theo môi trường từng vùng, có chiều sâu; giữ độ rõ và cảm giác nguy hiểm đúng ngữ cảnh nhưng không lạm dụng glow hay hiệu ứng.
- Hình khối rõ, mạnh, dễ nhận diện từ góc camera gameplay.
- Pixel art được thiết kế có chủ đích, **không** phải ảnh render rồi giảm độ phân giải.
- **Visual keywords**: `Handcrafted · Cluster-based · Biome-Adaptive Color · Angular · Asymmetrical · Readable · Atmospheric · Grounded`.

---

## 02 — Camera & Perspective Lock (LOCKED)

> **Quyết định của chủ dự án (2026-11-29)**: Quy tắc camera **3/4 isometric** chỉ áp dụng cho **props / asset đứng** (`ENV`, `PROP`, `MOD`). **Tile mặt đất** tiếp tục vẽ **thẳng từ trên xuống**, kích thước **$64 \times 64$ px**, chuyển tiếp **Wang corner** (16 tile mỗi cặp vật liệu), theo `production/DECISIONS.md` §13 ("Môi trường — tile 64×64") và [`design/art/pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường). Riêng **`FX`** chưa có quy định camera riêng (**PROPOSED**).

### Đối với props & asset đứng (`ENV`, `PROP`, `MOD`)
- Phép chiếu **Isometric / 3-quarter overhead projection**.
- Nhìn rõ mặt trên vật thể; mặt đứng có chiều sâu, không phẳng như icon.
- Mặt trên thấy rõ; mặt trước và mặt bên phân biệt bằng giá trị màu (value).
- Hướng mặt trên và hướng bóng nhất quán giữa mọi asset; đọc rõ từ camera gameplay.
- **Không dùng**:
  - Asset chụp chính diện;
  - Side-view / side-scrolling;
  - Top-down $90^\circ$ phẳng hoàn toàn;
  - Camera angle tùy ý;
  - Phối cảnh lens mạnh hoặc perspective kiểu concept cinematic.

### Đối với tile mặt đất
- Vẽ **thẳng từ trên xuống**, kích thước **$64 \times 64$ px**, **Wang corner** (mask `[TL, TR, BL, BR]`, 16 tile mỗi cặp vật liệu; hai tile thuần khớp từng pixel với tile nền — trích [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường)).

---

## 03 — Pixel Resolution & Density

- Crisp pixel art; hard edges; **anti-aliasing OFF**; **blur OFF**; **smooth gradient OFF**; **pixel noise OFF**.
- Cluster có chủ đích; dithering hạn chế; chi tiết tập trung vào điểm nhận diện; không bắt buộc outline đen đồng nhất.
- **Cluster rules**:
  - Pixel kết thành cụm, không rải lẻ (orphan pixels).
  - Cụm màu chạy theo form; cluster tạo vật liệu, chiều sâu và silhouette.
  - Không dùng hạt ngẫu nhiên giả texture; không chấm highlight ở mọi cạnh; không vẽ quá nhiều crack nhỏ.
  - Tiêu chuẩn đạt: **thấy khối trước, texture sau**.

---

## 04 — Color Palette System

### Bảng màu lõi (Core Palette — 20 màu dùng chung) & màu riêng từng biome

> **Quyết định của chủ dự án (2026-11-29, lượt 1, lượt 2 & duyệt mẫu)**: Dùng **20 màu lõi dùng chung** cho mọi asset môi trường mới; **mỗi biome được thêm một ít màu riêng** (ví dụ xanh olive cho Verdant Frontier, vàng ember `#FFC45C` cho Ashen Wilderness). **Ashen Wilderness đã chốt bảng màu giới hạn** (15 màu lõi + `#FFC45C` vàng ember, xem [`design/art/approved-samples/ashen/palette-ash.json`](approved-samples/ashen/palette-ash.json)). Mã hex màu riêng của **Verdant Frontier** và **Forbidden Sanctum** vẫn ở trạng thái **PROPOSED**, sẽ chốt khi chủ dự án duyệt mẫu của từng biome.

| Family | Mã hex (5 giá trị) |
| :--- | :--- |
| **Neutral / Shadow** | `#17171C` · `#24232A` · `#33313A` · `#46434D` · `#5B5761` |
| **Stone / Surface** | `#6A6470` · `#807985` · `#96909A` · `#B0A6A0` · `#C4B9AB` |
| **Earth / Organic** | `#393027` · `#514033` · `#6C503A` · `#826343` · `#9C8057` |
| **Accent / Corruption** | `#4C2429` · `#762C32` · `#A23D37` · `#CE5D3E` · `#E79455` |

### Color Count Policy

Không áp dụng giới hạn 5–12 màu cho tất cả asset; phân loại số lượng màu khuyến nghị theo từng nhóm:

| Asset Type | Recommended Colors |
| :--- | :---: |
| Small props / debris | 4–8 |
| Individual props | 5–12 |
| Large environment assets | 8–16 |
| Basic ground tiles | 6–12 |
| Complex ground tiles | 10–18 |
| Ground transition tiles | 8–16 |
| Special terrain tiles | 10–20 |

> **Lưu ý quan trọng**: Bảng trên là **guideline**, **không phải giới hạn cứng**. **Shared project palette** (20 màu lõi + màu riêng từng biome đã duyệt) và **visual consistency** luôn được ưu tiên hơn số lượng màu tuyệt đối.

### Quy tắc sử dụng màu
- Mỗi asset mới chọn màu từ các family phù hợp trong **bảng màu lõi 20 màu** cùng **màu riêng của biome đã duyệt** (riêng **Ashen Wilderness** giới hạn trong **15 màu lõi + `#FFC45C`** đã chốt tại [`design/art/approved-samples/ashen/palette-ash.json`](approved-samples/ashen/palette-ash.json)).
- Số lượng màu tham chiếu theo bảng **Color Count Policy** ở trên (không áp đặt giới hạn cứng).
- Màu sáng nhất phải có lý do (edge, vật liệu, focal).
- Tránh saturation cao diện rộng; không dùng pure white / pure black tràn lan.
- Màu emissive chỉ dành cho ma thuật, lava, rune, nguồn sáng hoặc vật đặc biệt.

### Biome Palettes

| Biome | Định hướng / bảng màu | Trạng thái mã hex |
| :--- | :--- | :--- |
| **Ashen Wilderness** | **Bảng màu giới hạn cho asset Ashen**: **15 màu lõi** (8 than/tro: `#17171C`, `#24232A`, `#33313A`, `#46434D`, `#5B5761`, `#6A6470`, `#807985`, `#96909A`; 1 sáng mép đá vỡ: `#B0A6A0`; 5 nâu hữu cơ: `#393027`, `#514033`, `#6C503A`, `#826343`, `#9C8057`; 1 nguồn nhiệt: `#CE5D3E`) **+ `#FFC45C`** (vàng ember dành riêng cho điểm nóng dung nham và than hồng) | **ĐÃ CHỐT (2026-11-29)** — nguồn: [`design/art/approved-samples/ashen/palette-ash.json`](approved-samples/ashen/palette-ash.json) |
| **Verdant Frontier** | Tươi sáng như lô B01 đã duyệt; olive, green, earthy brown; accent warm gold | **PROPOSED** — mỗi biome được thêm một ít màu riêng; chốt mã hex khi chủ dự án duyệt mẫu biome |
| **Forbidden Sanctum** | Cold gray, dark violet, black; accent crimson / arcane | **PROPOSED** — mỗi biome được thêm một ít màu riêng; chốt mã hex khi chủ dự án duyệt mẫu biome |

> **Chi tiết bảng màu Ashen Wilderness (ĐÃ CHỐT 2026-11-29)**: Là **bảng màu giới hạn cho mọi asset Ashen Wilderness**, gồm 15 màu lõi trích từ Core Palette và 1 màu biome accent (`#FFC45C` lấy từ bảng tham khảo "Ashen Wasteland Palette" trong cuộc trò chuyện gốc, chỉ dùng cho điểm nóng dung nham và than hồng; các mã hex cũ khác trong bảng tham khảo không còn áp dụng). File định nghĩa chính thức: [`design/art/approved-samples/ashen/palette-ash.json`](approved-samples/ashen/palette-ash.json).

---

## 05 — Lighting & Shading

- **Key light**: hướng **upper-left** (trên-trái).
- Phân bậc ánh sáng theo mặt khối:
  - Mặt trên: sáng hơn;
  - Mặt hướng trái: sáng trung bình–sáng;
  - Mặt hướng phải: tối hơn;
  - Mặt dưới / vùng tiếp xúc đất: tối nhất.
- Ambient Occlusion (AO) tập trung ở điểm tiếp xúc và khe sâu.
- **Cast shadow** không bake vào sprite, trừ asset có thiết kế đặc biệt.
- **Lava**: ánh cam chỉ tác động lên mặt hoặc cạnh gần nguồn lava.
- **Cấm**:
  - Mỗi asset một hướng sáng khác nhau;
  - Outline sáng chạy quanh toàn vật thể;
  - Highlight trắng ở mọi cạnh;
  - Glow mờ kiểu concept;
  - Gradient airbrush;
  - AO đen bẩn phủ toàn asset;
  - Ánh sáng cinematic không theo quy luật.

---

## 06 — Silhouette & Shape Language

- **Hierarchy** *(tỷ lệ visual attention, không đo diện tích)*:
  - **Primary — 70%**: khối chính, nhận ra ngay lập tức;
  - **Secondary — 20%**: khối phụ, vết vỡ lớn;
  - **Accent — 10%**: rune, rêu, ember, crack.
- Ưu tiên khối lớn; bất đối xứng có chủ đích; có negative space.
- Không lặp chi tiết đều; không đặt nhánh cây, đá hay vết nứt ngẫu nhiên.
- Mỗi asset có ít nhất một điểm nhận diện riêng (**1–3 điểm mạnh**, không phải 30 điểm yếu).
- *Ví dụ cây chết đạt chuẩn*: 3–5 nhánh chính có hướng rõ, 2 nhánh phụ cân bằng, gốc lớn và lệch, vài đầu gãy.

### 3 bài test silhouette bắt buộc *(cho props & asset đứng)*
> **Lưu ý cho tile mặt đất (chủ dự án chọn 2026-11-29)**: Tile mặt đất **không** làm 3 bài test silhouette này mà thay bằng **7 tiêu chí Tileability** (ghép thử tối thiểu **lưới 3×3**, xem mục **Tileability Requirements** và **14 — Quality Gate**).

1. **Black test**: tô đen toàn bộ silhouette vẫn đọc ra vật thể là gì.
2. **Thumbnail test**: thu nhỏ về kích thước hiển thị gameplay vẫn phân biệt được.
3. **Scene test**: đặt cạnh 3–5 asset khác vẫn giữ cá tính riêng, không hòa thành đám nhiễu (noise).

> **Test nhanh**: thu nhỏ **50%** mà hình biến thành đám nhiễu = **chưa đạt**.

---

## 07 — Material Language

| Vật liệu | Đặc trưng biểu diễn pixel art |
| :--- | :--- |
| **Stone** | Mặt phẳng góc cạnh, vết vỡ lớn, cluster ngắn sắc, highlight theo plane. |
| **Wood** | Thớ theo hướng, cluster dài, sợi gãy, undertone nâu ấm. |
| **Metal** | Highlight cạnh sắc, specular nhỏ, biến thể rỉ, không chrome. |
| **Organic** | Mọc có hướng, cluster không đều, saturation thấp, không lặp pattern. |
| **Bone** | Kem desaturate ấm, hình cứng, highlight tối thiểu, không trắng tinh. |
| **Arcane / Corruption** | Accent đỏ, pattern có chủ đích, ít pixel emissive, không phủ glow toàn vật. |
| **Tro và đất** | Mảng phẳng, crack lớn thưa, chênh lệch giá trị thấp. |
| **Lava** | Mảng sáng lớn có hướng chảy, màu đen phân tách luồng, vàng chỉ ở điểm nóng, không rải hạt lửa ngẫu nhiên. |

- **Quy tắc tiếp giáp vật liệu**: Hai vật liệu chạm nhau phải phân biệt bằng ít nhất một yếu tố trong 5 yếu tố: `value`, `hue`, `cluster pattern`, `edge shape`, hoặc `highlight treatment`.

---

## 08 — Gameplay Readability

- **Detail hierarchy**:
  - **Primary** (silhouette, body, mass): tương phản **cao**;
  - **Secondary** (cấu trúc, mặt phẳng): tương phản **trung bình**;
  - **Tertiary** (crack, rêu, debris): tương phản **thấp**;
  - **Accent** (rune, loot, ember): tương phản **cao nhưng rất ít**.
- Không để chi tiết asset môi trường cạnh tranh với nhân vật; không đặt quá nhiều điểm sáng.
- Props không che vùng di chuyển ngoài ý muốn; ground contact rõ; vật cản quan trọng đọc được ngay qua silhouette.
- Props trang trí giảm tương phản so với props tương tác (interactive); phân cấp thị giác rõ giữa nguy hiểm / interactable / loot / decoration.

---

## Visual Hierarchy

Cần phân biệt rõ vai trò thị giác của từng loại asset trong cảnh:

- **Ground**: tạo không gian và nền thị giác.
- **Environment props**: tạo nhận diện và đặc trưng của khu vực.
- **Characters**: là trọng tâm gameplay.
- **Interactive objects**: phải dễ nhận biết.
- **Special terrain**: tạo điểm nhấn nhưng không cạnh tranh quá mức với nhân vật.

> **Quy tắc tương phản**: **Ground thường cần contrast thấp hơn props và characters.**

---

## 09 — Asset Size & Density (Production Guideline)

- **Thông số gốc cố định** (chủ dự án chọn 2026-11-29): **PPU 1.0**, **tile mặt đất $64 \times 64$ px**.

### Tier kích thước cho asset đứng (`ENV`, `PROP`, `MOD`)

| Size Tier | Kích thước tham chiếu | Ví dụ loại asset |
| :---: | :---: | :--- |
| **S** | `32–64 px` | Đá nhỏ, debris, cỏ, nấm, xương |
| **M** | `64–128 px` | Stump, bụi, props nhỏ |
| **L** | `128–256 px` | Cây, monument, wreckage |
| **XL** | `256–512 px` | Landmark, ruin lớn, prop môi trường độc nhất |

### Quy tắc mật độ pixel & biến thể
- Không upscale asset nhỏ để giả asset lớn; không tạo asset lớn với chi tiết siêu nhỏ.
- Canvas ≠ kích thước hiển thị; mật độ pixel phải thống nhất giữa mọi tier (`L`/`XL` vẫn dùng cluster rõ như `S`/`M`).
- Luôn kiểm tra ở đúng khoảng cách camera gameplay.
- **Biến thể (Variation)**:
  - Thay silhouette trước khi thay texture; thay đổi chiều cao, độ rộng, hướng nghiêng và cấu trúc.
  - Không chỉ recolor; không lạm dụng mirror; không xoay cùng một asset $90^\circ$ để giả nhiều asset.
  - Mỗi biến thể phải có lý do thiết kế (ví dụ nhóm dead trees: cao gầy, gãy thấp, nghiêng, thân đôi, còn một nhánh lớn).
  - *Gợi ý số lượng cơ bản* (**PROPOSED**): 5 cây chết, 8–12 đá, 3 stump, 3 loại cỏ chết, 3 debris cluster.

---

## 10 — Transparency, Crop & Pivot

> **Phân tách yêu cầu export**: Ground textures và isolated environment sprites có yêu cầu export khác nhau. **Nền RGBA trong suốt chỉ áp dụng cho isolated sprites**; **không** áp dụng nền trong suốt cho ground tiles phủ kín ô (**tile mặt đất xuất opaque**).

### Định dạng file & nền — Isolated Sprites (`ENV`, `PROP`, `MOD`)
- **PNG**, **RGBA 8-bit/kênh**, **alpha trong suốt thật** — nhị phân (`0` hoặc `255`, không bán trong suốt, nguồn: [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường), dòng 50).
- Nền trong suốt; không checkerboard baked; không watermark; không text.
- Full object không bị cắt biên; chừa padding hợp lý (**asset nhỏ ~10–15%**, **asset lớn ~5–10%**).
- Không bake glow (trừ thiết kế đặc biệt); không bake shadow môi trường; không còn pixel lẻ ngoài silhouette.

### Định dạng file & nền — Ground Tiles phủ kín ô
- **PNG** xuất **opaque** (phủ kín hoàn toàn ô $64 \times 64$ px, **không** dùng nền trong suốt); kiểm tra đầy đủ theo mục **Ground Tiles** và **Tileability Requirements**.

### Pivot / Ground Anchor
Không đặt pivot ở giữa canvas mặc định cho props đứng (tile mặt đất $64 \times 64$ giữ pivot giữa ô theo pipeline Paper2D hiện hành):

| Loại asset | Vị trí pivot / ground anchor |
| :--- | :--- |
| **Tree** | Giữa chân gốc |
| **Rock** | Giữa đáy tiếp xúc |
| **Grass** | Gốc |
| **Ruin** | Tâm footprint |
| **Statue** | Tâm đế |
| **Wagon** | Tâm vùng tiếp xúc đất |
| **Debris** | Tâm footprint |
| **Wall / Pillar** | Tâm đế |

---

## 11 — Asset Categories

- **`ENV`**: Cây, đá, bụi, stump, debris, xác động vật — silhouette rõ, biến thể tự nhiên.
- **`PROP`**: Cột đá, tượng, altar, xe, lồng, thùng, xác, props tương tác — form rõ, footprint rõ, phân biệt interactive và decoration.
- **`MOD`**: Wall, cliff, floor edge, bridge, ruin pieces — hình học ghép nối được, cạnh và tỷ lệ có quy chuẩn.
- **`FX` (`PROPOSED`)**: Ember, flame, smoke, magic, corruption, ambient — tiết chế, không phá bảng màu hoặc silhouette. *(Gắn nhãn **PROPOSED**: chưa có quy định camera và prompt riêng cho `FX`.)*

---

## Ground Tiles

Ground tiles cần có quy chuẩn riêng vì chúng được sử dụng để phủ những vùng diện tích lớn trong game. Ground tiles phủ kín ô xuất **opaque** (không áp dụng nền trong suốt), kích thước **$64 \times 64$ px**, vẽ thẳng từ trên xuống (**Wang corner** cho tile chuyển tiếp), số lượng màu tham chiếu theo **Color Count Policy** (mục 04). Chia thành 3 nhóm:

### A. Ground Base
- Dùng phủ diện tích lớn.
- Texture nhẹ, ít chi tiết nổi bật.
- Contrast thấp.
- Không có focal point.
- Có khả năng seamless theo chiều ngang và dọc.
- Hạn chế pattern dễ nhận biết.

### B. Ground Variation
- Dùng để phá sự lặp lại của ground base.
- Có thể thêm cracks, rocks, dry patches và material variations.
- Không làm thay đổi visual language.
- Phải kết hợp tự nhiên với ground base.

### C. Ground Special
- Dành cho terrain đặc biệt như lava, corruption, magical ground hoặc khu vực có dấu vết môi trường đặc biệt.
- Được phép có accent và contrast cao hơn.
- Không lạm dụng emissive effects.
- Vẫn phải giữ pixel density và cluster style thống nhất.

---

## Tileability Requirements

Các tiêu chí bắt buộc đối với mọi ground tile *(theo quyết định chủ dự án 2026-11-29: **"Tile thay test silhouette bằng Tileability"** — ground tile không làm 3 bài test silhouette ở mục 06 mà phải đạt đủ 7 tiêu chí dưới đây)*:

1. Seamless horizontal and vertical tiling.
2. Không có visible seams tại tile boundaries.
3. Không có sự thay đổi brightness đột ngột ở mép tile.
4. Không để chi tiết lớn bị cắt vô lý tại ranh giới tile.
5. Không tạo pattern lặp lại dễ nhận thấy khi ghép nhiều tile.
6. Ground variations phải có thể kết hợp tự nhiên.
7. Phải kiểm tra bằng cách ghép ít nhất một **grid 3×3**.

---

## 12 — UE5.8 Integration

- PNG sạch (alpha trong suốt sạch cho isolated sprites; **opaque** cho ground tiles phủ kín ô); không crop mất chi tiết; không blur hoặc lọc mượt ngoài ý muốn.
- Texture filtering: **Nearest / Point**, **không mipmaps**; kiểm tra mipmaps và compression không làm hỏng bảng màu/cluster.
- Thiết lập import Paper2D theo pipeline thực tế của dự án (tham chiếu [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường) và `Scripts/import_verdant_frontier_env.py`: tắt Virtual Texture Streaming trước khi đặt không mipmap, LOD group `Pixels2D`, nén `UserInterface2D (RGBA)`).
- Pivot đúng ground contact; **PPU 1.0** và world scale thống nhất.
- Kiểm tra sorting / depth / overlap trong cảnh thực tế; sprite không che nhân vật sai.
- Kiểm tra trên cả nền sáng và nền tối, đúng kích thước camera gameplay, silhouette đọc rõ.

---

## 13 — Naming & Organization

### Quy ước đặt tên (asset mới)

- **Props & asset đứng**:
```text
MA_[CATEGORY]_[BIOME]_[NAME]_[VARIANT]_[SIZE]
```
- **Ground tiles (chủ dự án chọn 2026-11-29)** *(bỏ phần cỡ `[SIZE]` vì tile mặt đất luôn cố định $64 \times 64$ px; tile chuyển tiếp Wang thêm hậu tố `_M<mask>`)*:
```text
MA_TILE_[BIOME]_[NAME]_[VARIANT]
MA_TILE_[BIOME]_[NAME]_M<mask>
```

- **Ví dụ chuẩn**:
  - `MA_ENV_ASH_DEADTREE_A_L`
  - `MA_ENV_ASH_ROCKCLUSTER_A_M`
  - `MA_ENV_ASH_DEBRIS_A_S`
  - `MA_PROP_ASH_RUINPILLAR_A_L`
  - `MA_PROP_ASH_BRAZIER_A_M`
  - `MA_MOD_ASH_WALL_STRAIGHT_A_L`
  - `MA_TILE_ASH_ASHGROUND_A` *(ground tile thường — $64 \times 64$ px)*
  - `MA_TILE_ASH_ASHLAVA_M0110` *(tile chuyển tiếp Wang — $64 \times 64$ px)*
  - `MA_FX_ASH_EMBER_LOOP_A_M` *(nhóm `FX`: **PROPOSED**)*
- **Prefix chuẩn**: `MA_ENV`, `MA_PROP`, `MA_MOD`, `MA_TILE`, `MA_FX` (**PROPOSED**), `MA_ICON`, `MA_CHAR`, `MA_VFX`.
- **Mã `[BIOME]`**:
  - Ashen Wilderness: **`ASH`**
  - Verdant Frontier: **`PROPOSED`** — chưa chốt mã mới cho chuẩn `MA_` *(lô B01 cũ giữ tên `TILE_VF_*` / `PROP_VF_*`)*
  - Forbidden Sanctum: **`PROPOSED`** — chưa chốt mã mới cho chuẩn `MA_`
- **Quy tắc tránh lỗi UDIM của Unreal** (theo [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường)): không kết thúc tên file bằng `_` + số `1001–1999` (tile chuyển tiếp Wang dùng hậu tố `_M<mask>`, ví dụ `MA_TILE_ASH_ASHLAVA_M0110`).

### Tổ chức thư mục (`PROPOSED`)
- **Thư mục gợi ý (bản gốc — `PROPOSED`, chưa thống nhất với cây thư mục hiện hành trong repo)**:
  - `ArtBible/` (`Palette`, `Camera`, `PixelRules`, `ApprovedSamples`)
  - `Environment/` (`VerdantFrontier`, `AshenWilderness`, `ForbiddenSanctum`)
  - `Props/`, `Modular/`, `FX/`, `Rejected/`, `Export/`
- Asset bị reject phải lưu riêng ở `Rejected/`, **không** đưa vào thư viện sản xuất (production library).

---

## 14 — Quality Gate

- **Ngưỡng đạt**: **≥ 13 / 15** mục (checklist 15 mục áp dụng cho **cả props/asset đứng và ground tiles**), **đồng thời**:
  - **Props / asset đứng**: phải vượt qua **3 bài test silhouette** ở mục 06 (`Black test`, `Thumbnail test`, `Scene test`).
  - **Ground tiles** *(chủ dự án chọn 2026-11-29: **"Tile thay test silhouette bằng Tileability"**)*: **không** làm 3 bài test silhouette mà phải đạt đủ **7 tiêu chí Tileability** (ghép thử tối thiểu **lưới 3×3**); trong checklist 15 mục, **mục 2 (silhouette) tính là đạt** cho tile.
- **Lỗi nghiêm trọng → REJECT NGAY bất kể tổng điểm** *(đúng 5 lỗi theo nguồn)*:
  1. Sai camera;
  2. Alpha lỗi;
  3. Blur;
  4. Artifact;
  5. Silhouette yếu *(áp dụng cho props/asset đứng; với ground tiles, không làm test silhouette mà kiểm tra 7 tiêu chí Tileability trên lưới 3×3)*.
  *(Anti-aliasing vẫn là một tiêu chí chấm điểm trong 15 mục — mục 13 — không nằm trong danh sách loại ngay.)*

### Checklist 15 mục
1. Đúng camera của Mortal Ascension (3/4 isometric cho props/asset đứng; vẽ thẳng từ trên xuống $64 \times 64$ Wang corner cho tile mặt đất).
2. Silhouette nhận diện ngay lập tức *(đối với ground tiles: **tính là đạt** — tile không làm 3 bài test silhouette mà thay bằng 7 tiêu chí Tileability trên lưới 3×3)*.
3. Shape language có chủ đích, không random.
4. Pixel density đồng nhất với pack.
5. Cluster sạch, không noise / không pixel lẻ.
6. Palette hợp biome và art direction (tuân thủ bảng màu lõi 20 màu + màu riêng của biome đã duyệt; riêng Ashen Wilderness giới hạn trong 15 màu lõi + `#FFC45C` tại [`palette-ash.json`](approved-samples/ashen/palette-ash.json); số màu tham chiếu theo **Color Count Policy**, không áp giới hạn cứng).
7. Lighting upper-left nhất quán.
8. Vật liệu đọc được rõ mà không lạm dụng texture.
9. Đọc rõ ở kích thước gameplay.
10. Có variation design thực sự, không chỉ recolor.
11. Ground contact và pivot đúng quy định.
12. Alpha sạch, không checkerboard *(đối với isolated sprites — alpha nhị phân `0/255` theo [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường), dòng 50; ground tiles phủ kín ô xuất **opaque**)*.
13. Không blur, không anti-aliasing.
14. Không artifact AI, không chi tiết vô nghĩa hay hình dị dạng.
15. Đặt cạnh các asset khác trong cùng cảnh không bị lệch style.

---

## 15 — Master Environment Asset Prompt

> **Lưu ý**: Prompt dưới đây **được dựng lại từ các mục 01–14** vì link gốc không chứa bản nguyên văn đầy đủ. Áp dụng cho asset môi trường đứng (`ENV`, `PROP`, `MOD`) theo góc camera 3/4 isometric (`FX` là **PROPOSED** — chưa có quy định camera/prompt riêng nên không đưa vào placeholder). **Mỗi lần sinh ảnh chỉ thay nội dung trong khối `ASSET DESCRIPTION`.**

```text
PROJECT ART DIRECTION:
Fantasy, Isometric, Handcrafted Pixel Art with biome-adaptive color for Mortal Ascension.
An ancient fallen world with weathered, damaged architecture and objects that carry history.
Biome-adaptive environmental color with grounded depth (bright, fresh daylight tones as in the approved Verdant Frontier B01 batch, ash-gray and lava in Ashen Wilderness, cold violet proposed for Forbidden Sanctum); readable atmosphere without overusing glow or effects.
Strong, clear silhouettes readable from gameplay camera.
Visual keywords: Handcrafted, Cluster-based, Biome-Adaptive Color, Angular, Asymmetrical, Readable, Atmospheric, Grounded.

CAMERA:
Isometric / 3-quarter overhead projection.
Top surface clearly visible; vertical planes show depth, never flat like an icon; front and side planes differentiated by value.
Consistent top-plane angle and lighting direction readable from gameplay camera.
Strictly no side-view, no front-facing view, no side-scrolling, no pure 90-degree flat top-down, no strong lens distortion, no arbitrary camera angle, and no cinematic concept perspective.

PIXEL ART:
Intentional handcrafted pixel art, not a downscaled render.
Crisp pixels, hard edges, anti-aliasing OFF, blur OFF, smooth gradient OFF, pixel noise OFF.
Intentional pixel clusters following form to build material, depth, and silhouette; limited dithering; detail focused on key recognizable areas; uniform black outline not required.
No stray orphan pixels, no random grain pretending to be texture, no highlight dots on every edge, no excessive tiny cracks. Form reads first, texture second.

SHAPE LANGUAGE:
Visual attention hierarchy: Primary 70% (main mass, instant recognition), Secondary 20% (sub-forms, major fractures), Accent 10% (runes, moss, embers, cracks).
Prioritize large readable shapes, intentional asymmetry, and clear negative space.
No evenly repeated details, no random branches, rocks, or cracks.
Include 1 to 3 strong identifying features instead of many weak details.
Must read cleanly in black silhouette test, gameplay thumbnail test, and next to 3 to 5 other scene assets without turning into noise.

COLOR PALETTE:
Use the 20-color core palette plus the approved biome accent colours:
- Neutral / Shadow: #17171C, #24232A, #33313A, #46434D, #5B5761
- Stone / Surface: #6A6470, #807985, #96909A, #B0A6A0, #C4B9AB
- Earth / Organic: #393027, #514033, #6C503A, #826343, #9C8057
- Accent / Corruption: #4C2429, #762C32, #A23D37, #CE5D3E, #E79455
- Approved Biome Accent / Locked Biome Palettes:
  * Ashen Wilderness (LOCKED 2026-11-29 — restricted palette for all Ashen assets, see design/art/approved-samples/ashen/palette-ash.json): 15 core colours (#17171C, #24232A, #33313A, #46434D, #5B5761, #6A6470, #807985, #96909A [charcoal & ash], #B0A6A0 [fracture light], #393027, #514033, #6C503A, #826343, #9C8057 [dead organics], #CE5D3E [heat source]) + #FFC45C (ember yellow for lava hot spots and live embers only).
  * Verdant Frontier & Forbidden Sanctum: [PROPOSED — insert approved biome accent hexes once locked].
Follow the Color Count Policy guideline by asset type (small props/debris 4–8, individual props 5–12, large environment assets 8–16); these counts are guidelines rather than hard limits—shared project palette and visual consistency take priority over exact color count.
Brightest colors must have clear justification (edges, material, or focal point).
Avoid broad high saturation; no widespread pure white or pure black; reserve emissive colors strictly for magic, lava, runes, light sources, or special objects.

LIGHTING:
Consistent upper-left key light.
Top planes brightest, left-facing planes mid-bright, right-facing planes darker, bottom and ground-contact areas darkest.
Darkest values only at contact points and deep crevices.
Do not bake cast shadows into the sprite unless specially designed.
No inconsistent lighting directions, no bright outlines wrapping the object, no white highlights on every edge, no blurry concept glow, no airbrush gradients, no dirty black crevice shading covering the whole asset, and no arbitrary dramatic lighting.
If near lava, warm orange light affects only faces and edges closest to the lava.

MATERIAL DEFINITION:
Separate touching materials using at least one of value, hue, cluster pattern, edge shape, or highlight treatment:
- Stone: angular flat planes, major fractures, short crisp clusters, plane-aligned highlights.
- Wood: directional grain, long clusters, broken fibers, warm brown undertone.
- Metal: crisp edge highlights, small speculars, rusted variation, no chrome.
- Organic: directional growth, irregular clusters, low saturation, no repeating pattern.
- Bone: warm desaturated cream, rigid shapes, minimal highlights, not pure white.
- Arcane / Corruption: restrained red accents, purposeful patterns, few emissive pixels, no full-object glow wash.
- Ash / Earth: flat planes, sparse large cracks, low value contrast.
- Lava: large bright flowing masses with directional flow, black separating streams, yellow only at hot spots, no random fire specks.

GAME ASSET REQUIREMENTS:
Single isolated game asset, RGBA 8-bit PNG with true transparent background.
Full object intact, uncropped, with clean padding (~10–15% for small assets, ~5–10% for large assets).
No baked checkerboard, no watermark, no text, no baked environment shadow, no baked glow (unless specially designed), no stray pixels outside the silhouette.
Clear ground contact aligned for ground-anchor pivot.
Consistent pixel density matching size tier (S 32–64 px, M 64–128 px, L 128–256 px, XL 256–512 px).
Gameplay readability over surface detail; must not visually compete with player characters.

ASSET DESCRIPTION:
[REPLACE PER ASSET — category (ENV/PROP/MOD), biome, object name, structural silhouette, size tier (S/M/L/XL), and 1–3 key identifying features]

FINAL QUALITY:
Unified handcrafted pixel art with biome-adaptive environmental color that reads immediately at gameplay scale and 50% zoom without collapsing into noise; zero AI artifacts, zero meaningless detail, zero blur, zero anti-aliasing, zero malformed shapes.
```

---

## 16 — Default Rules

- Handcrafted pixel art với màu theo môi trường từng vùng; one unified visual language.
- Isometric 3/4 overhead camera cho props và asset đứng (`ENV`, `PROP`, `MOD`); tile mặt đất vẽ thẳng từ trên xuống **$64 \times 64$ px**, **Wang corner**, **PPU 1.0**.
- Upper-left lighting nhất quán.
- Bảng màu theo môi trường từng vùng (từ **bảng màu lõi 20 màu + màu riêng của từng biome đã duyệt**); số lượng màu theo **Color Count Policy** (guideline theo nhóm asset, không phải giới hạn cứng — shared palette và visual consistency ưu tiên hơn số màu tuyệt đối).
- Strong silhouette *(cho props/asset đứng; ground tiles thay 3 test silhouette bằng 7 tiêu chí Tileability trên lưới 3×3)*, clean pixel clusters; không chi tiết ngẫu nhiên kiểu AI; không painterly, không blur, không anti-aliasing.
- **True transparent RGBA** (alpha nhị phân `0/255` theo [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường), dòng 50) chỉ cho **isolated sprites**; **không** áp dụng nền trong suốt cho ground tiles phủ kín ô (tile xuất **opaque**); không bake shadow hay glow.
- Clear ground pivot cho props.
- Gameplay readability luôn ưu tiên hơn chi tiết bề mặt; ground thường có contrast thấp hơn props và characters.

---

## Các Quy Tắc Giữ Nguyên

Các tiêu chuẩn đã thống nhất dưới đây **giữ nguyên không thay đổi**:

- **Handcrafted Pixel Art · màu theo từng vùng** (đổi 2026-11-30, DECISIONS §13).
- **2.5D Isometric camera** *(3/4 isometric cho props/asset đứng; tile mặt đất vẽ thẳng từ trên xuống $64 \times 64$ Wang corner theo lựa chọn chủ dự án 2026-11-29)*.
- **Consistent upper-left lighting**.
- **Controlled pixel clusters**.
- **No anti-aliasing**.
- **No blur**.
- **No random pixel noise**.
- **Consistent material language**.
- **Strong silhouette** *(cho props/asset đứng; ground tiles thay 3 bài test silhouette bằng 7 tiêu chí Tileability trên lưới 3×3)*.
- **True transparent RGBA cho isolated sprites** (alpha nhị phân `0/255` theo [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường), dòng 50).
- **Unreal Engine 5.8 integration requirements**.

> **Lưu ý export**: Ground textures và isolated environment sprites có yêu cầu export khác nhau. **Không** áp dụng nền trong suốt cho ground tiles cần phủ kín ô (tile mặt đất xuất **opaque**); nền **RGBA trong suốt thật** chỉ áp dụng cho **isolated sprites**.

---

## Mẫu Chuẩn Đã Duyệt

### Ashen Wilderness *(chủ dự án duyệt ngày 2026-11-29)*

5 mẫu trong [`design/art/approved-samples/ashen/`](approved-samples/ashen/README.md) là **chuẩn so sánh (master style samples)** cho toàn bộ asset Ashen Wilderness (xem chi tiết canvas, số màu, điểm tự chấm, pivot và các hạng mục chờ kiểm trong UE5.8/Aseprite MCP tại [`design/art/approved-samples/ashen/README.md`](approved-samples/ashen/README.md); bảng màu giới hạn đã chốt tại [`design/art/approved-samples/ashen/palette-ash.json`](approved-samples/ashen/palette-ash.json)):

| Mẫu chuẩn (Tên asset) | Loại | Size Tier |
| :--- | :--- | :---: |
| `MA_ENV_ASH_DEADTREE_A_L` | Cây chết (`dead tree`) | **L** |
| `MA_ENV_ASH_ROCK_A_M` | Đá (`rock`) | **M** |
| `MA_ENV_ASH_DEADGRASS_A_S` | Bụi cỏ (`grass / bush`) | **S** |
| `MA_ENV_ASH_STUMP_A_M` | Gốc cây cụt (`stump`) | **M** |
| `MA_PROP_ASH_RUINPILLAR_A_L` | Prop tàn tích (`ruin prop`) | **L** |

Mọi asset Ashen Wilderness mới (bao gồm khi làm lại lô B02) phải đối chiếu phong cách, mật độ pixel, cluster và bảng màu trực tiếp với 5 mẫu này.

---

## Workflow & Công Cụ Sản Xuất

### Workflow 5 bước
1. **01 Silhouette pass**: Dựng 3–5 silhouette khác nhau, chọn phương án rõ và có cá tính nhất.
2. **02 Color block pass**: Đổ mảng màu theo **Core Palette 20 màu + màu riêng của biome đã duyệt** (với Ashen Wilderness: giới hạn trong 15 màu lõi + `#FFC45C` tại [`palette-ash.json`](approved-samples/ashen/palette-ash.json); tham chiếu Color Count Policy).
3. **03 Pixel cluster pass**: Chỉnh cạnh, gom cluster theo khối, đặt crack và highlight có chủ đích, loại bỏ toàn bộ noise và pixel lẻ.
4. **04 Integration test**: Kiểm thử trong **UE5.8** về tỷ lệ (PPU 1.0), góc camera, hướng sáng, độ đọc ở kích thước gameplay và nền sáng/tối (với ground tiles: kiểm tra grid tối thiểu **3×3**).
5. **05 Pack approval**: Đánh giá theo **Quality Gate 15 mục** (≥ 13/15, không mắc 5 lỗi loại ngay); **props/asset đứng** kèm 3 bài test silhouette, còn **ground tiles** không làm 3 bài test silhouette mà phải đạt đủ **7 tiêu chí Tileability** (ghép thử lưới **3×3**) và mục silhouette trong checklist 15 mục tính là đạt; chỉ asset đạt chuẩn mới vào thư viện sản xuất.

### Quy tắc 5 mẫu chuẩn (bắt buộc trước khi sản xuất hàng loạt)
- Trước khi sản xuất hàng loạt cho một biome mới, mẫu của biome đó và bảng màu biome phải được chủ dự án duyệt (mã hex chốt khi duyệt mẫu của từng biome). **PROPOSED**: dùng lại bộ 5 loại mẫu của Ashen (cây/thực vật, đá, bụi cỏ, gốc cây cụt, prop tàn tích) cho các biome khác — chủ dự án mới chọn bộ 5 mẫu cho Ashen.
- **Ashen Wilderness**: **đã hoàn thành và được chủ dự án duyệt 5 mẫu chuẩn cùng bảng màu giới hạn ngày 2026-11-29** (xem mục **Mẫu Chuẩn Đã Duyệt** và [`design/art/approved-samples/ashen/README.md`](approved-samples/ashen/README.md)).
- **Lô Ashen Wilderness B02**: đang tạm dừng; sẽ làm lại theo chuẩn mới, lấy 5 mẫu làm chuẩn; B02 v2 chỉ lưu tham khảo (nhánh `art/ashen-wilderness-env-b02`).

### Bộ công cụ sản xuất (chủ dự án chọn 2026-11-29)
1. **Sinh ảnh**: **Codex** sinh ảnh thô bằng Master Prompt (mục 15).
2. **Làm sạch tự động (script)**: ép màu về **core + biome palette đã duyệt** (Ashen Wilderness: [`palette-ash.json`](approved-samples/ashen/palette-ash.json)), loại bỏ pixel lẻ (orphan pixels), kiểm tra cluster và đảm bảo alpha nhị phân sạch (`0/255` theo [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường), dòng 50) cho isolated sprites (hoặc xuất **opaque** cho ground tiles phủ kín ô).
3. **Hoàn thiện thủ công**: mở và chỉnh trực tiếp từng pixel/cluster trong **Aseprite** thông qua MCP **`aseprite-ai-artist`**.

---

## Quan Hệ Với Tài Liệu & Tài Sản Cũ

- **Thứ tự ưu tiên (chủ dự án chọn 2026-11-29, lượt 2)**: Đối với **asset môi trường mới, kể cả pack mua ngoài**, chuẩn này **thắng [`design/art/art-bible.md`](art-bible.md)** — thay thế các quy định cũ của `art-bible.md` cho mảng môi trường mới (bao gồm 6 bài kiểm tra QA Gate cũ, tỷ lệ 70/20/10 theo diện tích, bảng 6 màu đá phế tích và quy tắc cấm pha đen/xám). **`art-bible.md` vẫn tiếp tục áp dụng cho nhân vật, icon và UI.**
- **Lô Verdant Frontier B01**: là tài sản đã được chủ dự án duyệt trước chuẩn này (2026-11-28, `production/DECISIONS.md` §13 "Môi trường — tile 64×64"). **Giữ nguyên** quy ước tên cũ (`TILE_VF_*`, `PROP_VF_*`) và ngân sách màu cũ (**≤ 32 màu/file**, thực đo tối đa 15 màu theo [`pixel-asset-specifications.md` §0.1](pixel-asset-specifications.md#01-tile--prop-môi-trường)); không làm lại hay đổi tên lô B01.
- **Lô Ashen Wilderness B02**: đang tạm dừng; sẽ làm lại theo chuẩn mới, lấy 5 mẫu làm chuẩn (5 mẫu chuẩn và bảng màu Ashen đã duyệt ngày 2026-11-29); B02 v2 chỉ lưu tham khảo (nhánh `art/ashen-wilderness-env-b02`), không đưa vào thư viện sản xuất.
- **Quan hệ với tài liệu art khác**:
  - [`design/art/pixel-asset-specifications.md`](pixel-asset-specifications.md): bảng §0 tiếp tục là nguồn duy nhất cho sprite nhân vật; §6 cho icon trang bị; §0.1 giữ thông số tile $64 \times 64$ Wang corner, PPU 1.0, thiết lập import UE5 và ngoại lệ B01, đồng thời trỏ về tài liệu này cho asset môi trường mới.
  - [`design/art/art-bible.md`](art-bible.md): mục 6 (Environment Design Language) trỏ về tài liệu này là chuẩn chính thức thắng `art-bible.md` cho mọi asset môi trường mới (kể cả pack mua ngoài); `art-bible.md` tiếp tục áp dụng cho nhân vật, icon và UI.
