# Nguồn: "Mortal Ascension — Pixel Art Asset Standard" (bản chép từ cuộc trò chuyện ChatGPT chủ dự án chia sẻ, 2026-11-29)

Link: https://chatgpt.com/share/6b0b934a-ba60-83ec-afd8-717998598ce0 (Claude đọc và chép lại nội dung chuẩn; các đoạn hội thoại khác bỏ qua).

Art direction: Dark Fantasy · Isometric · Ruined World · Handcrafted Pixel Art.

## 01 — Art identity
Thế giới cổ đại đã sụp đổ; kiến trúc/vật thể có lịch sử, từng dùng, nay hư hại; tông u tối, trầm, có chiều sâu; nguy hiểm nhưng không lạm dụng glow/hiệu ứng; hình khối rõ, mạnh, dễ nhận diện từ góc gameplay; pixel art thiết kế có chủ đích, không phải ảnh render rồi giảm độ phân giải.
Visual keywords: Handcrafted · Cluster-based · Muted · Angular · Asymmetrical · Readable · Atmospheric · Grounded.

## 02 — Camera & perspective lock (LOCKED)
Isometric / 3-quarter overhead projection. Không side-view. Không phối cảnh lens mạnh. Nhìn rõ mặt trên vật thể. Mặt đứng có chiều sâu, không phẳng như icon. Hướng mặt trên và hướng bóng nhất quán. Đọc được từ camera gameplay. Không dùng: asset chụp chính diện; side-scrolling; top-down 90° phẳng hoàn toàn; camera angle tùy ý; perspective kiểu concept cinematic. Mặt trên thấy rõ; mặt trước và mặt bên phân biệt bằng giá trị màu.

## 03 — Pixel resolution & density
Crisp pixel art; hard edges; anti-aliasing OFF; blur OFF; smooth gradient OFF; pixel noise OFF; cluster có chủ đích; dithering hạn chế; detail tập trung vào điểm nhận diện; không bắt buộc outline đen đồng nhất.
Cluster rules: pixel kết thành cụm, không rải lẻ; cụm màu chạy theo form; cluster tạo vật liệu, chiều sâu, silhouette; không dùng hạt ngẫu nhiên giả texture; không chấm highlight ở mọi cạnh; không vẽ quá nhiều crack nhỏ. Đạt = thấy khối trước, texture sau.

## 04 — Color palette system
Core palette:
- Neutral / Shadow: #17171C #24232A #33313A #46434D #5B5761
- Stone / Surface: #6A6470 #807985 #96909A #B0A6A0 #C4B9AB
- Earth / Organic: #393027 #514033 #6C503A #826343 #9C8057
- Accent / Corruption: #4C2429 #762C32 #A23D37 #CE5D3E #E79455
Rules: mỗi asset chọn màu từ family phù hợp; asset thông thường 5–12 màu chính; màu sáng nhất phải có lý do (edge, vật liệu, focal); tránh saturation cao diện rộng; không pure white / pure black tràn lan; màu emissive chỉ cho ma thuật, lava, rune, nguồn sáng, vật đặc biệt.
Biome palettes (đề xuất, chưa kiểm trong game): Verdant Frontier — dominant olive, green, earthy brown; accent warm gold. Ashen Wilderness — ash gray, charcoal, desaturated brown; accent ember orange. Forbidden Sanctum — cold gray, dark violet, black; accent crimson / arcane.
(Phần "tiêu chuẩn tham khảo" trước đó trong cùng cuộc trò chuyện có bảng "Ashen Wasteland Palette": Void #17171C, Charcoal #29272C, Ash Dark #403B42, Ash Mid #625B63, Ash Light #827A7D, Earth #514034, Rust #765536, Lava Dark #AC682D, Lava #E88832, Ember #FFC45C, Dead Moss #A1A17B, Bone #C1AA82; quy tắc 70% tối/nền, 20% trung sáng, 10% highlight; lava là màu nổi nhất scene.)

## 05 — Lighting & shading
Key light upper-left. Mặt trên sáng hơn; mặt hướng trái sáng trung bình–sáng; mặt hướng phải tối hơn; mặt dưới/vùng tiếp xúc tối nhất; AO tập trung ở điểm tiếp xúc và khe sâu; cast shadow không bake vào sprite trừ asset đặc biệt. Không: mỗi asset một hướng sáng; outline sáng chạy quanh vật; highlight trắng mọi cạnh; glow mờ kiểu concept; gradient airbrush; AO đen bẩn toàn asset; ánh sáng cinematic không quy luật. Lava: ánh cam chỉ tác động mặt/cạnh gần lava.

## 06 — Silhouette & shape language
Hierarchy: Primary 70% (khối chính, nhận ra ngay), Secondary 20% (khối phụ, vết vỡ lớn), Accent 10% (rune, rêu, ember, crack) — tỷ lệ visual attention, không đo diện tích. Ưu tiên khối lớn; bất đối xứng có chủ đích; không lặp chi tiết đều; không random branch/rock/crack; mỗi asset ít nhất một điểm nhận diện riêng (1–3 điểm mạnh, không phải 30 điểm yếu). Có negative space. Ví dụ cây chết đạt: 3–5 nhánh chính có hướng rõ, 2 nhánh phụ cân bằng, gốc lớn và lệch, vài đầu gãy.
3 bài test bắt buộc: Black test (tô đen vẫn đọc được); Thumbnail test (thu về kích thước gameplay vẫn phân biệt); Scene test (đặt cạnh 3–5 asset khác vẫn có cá tính, không hòa thành noise). Test nhanh: thu 50% mà thành đám nhiễu = chưa đạt.

## 07 — Material language
Stone: mặt phẳng góc cạnh, vết vỡ lớn, cluster ngắn sắc, highlight theo plane. Wood: thớ theo hướng, cluster dài, sợi gãy, undertone nâu ấm. Metal: highlight cạnh sắc, specular nhỏ, biến thể rỉ, không chrome. Organic: mọc có hướng, cluster không đều, saturation thấp, không lặp pattern. Bone: kem desaturate ấm, hình cứng, highlight tối thiểu, không trắng tinh. Arcane/Corruption: accent đỏ, pattern có chủ đích, ít pixel emissive, không phủ glow toàn vật. Tro và đất: mảng phẳng, crack lớn thưa, chênh lệch giá trị thấp. Lava: mảng sáng lớn có hướng chảy, đen phân tách luồng, vàng chỉ ở điểm nóng, không hạt lửa ngẫu nhiên. Hai vật liệu chạm nhau phải phân biệt bằng ít nhất một: value, hue, cluster pattern, edge shape, highlight treatment.

## 08 — Gameplay readability
Detail hierarchy: Primary (silhouette, body, mass) — tương phản cao; Secondary (cấu trúc, mặt phẳng) — trung bình; Tertiary (crack, rêu, debris) — thấp; Accent (rune, loot, ember) — cao nhưng ít. Không để chi tiết asset cạnh tranh với nhân vật; không quá nhiều điểm sáng; props không che vùng di chuyển ngoài ý muốn; ground contact rõ; vật cản quan trọng đọc được silhouette; props trang trí giảm contrast so với interactive; nguy hiểm/interactable/loot/decoration có phân cấp visual riêng.

## 09 — Asset size & density (production guideline)
S 32–64 px (đá nhỏ, debris, cỏ, nấm, xương); M 64–128 px (stump, bụi, props nhỏ); L 128–256 px (cây, monument, wreckage); XL 256–512 px (landmark, ruin lớn, prop môi trường độc nhất). Không upscale asset nhỏ để giả asset lớn; không tạo asset lớn với chi tiết siêu nhỏ; canvas ≠ kích thước hiển thị; mật độ pixel thống nhất giữa các tier; L/XL vẫn có cluster như S/M; test ở đúng khoảng cách camera.
Biến thể: thay silhouette trước texture; đổi chiều cao, độ rộng, hướng nghiêng, cấu trúc; không chỉ recolor; không lạm dụng mirror; mỗi biến thể có lý do (ví dụ nhóm dead trees: cao gầy, gãy thấp, nghiêng, thân đôi, còn một nhánh lớn). Phần trước của cuộc trò chuyện gợi ý số lượng: 5 cây chết, 8–12 đá, 3 stump, 3 loại cỏ chết, 3 debris cluster; không xoay cùng một asset 90° để giả nhiều asset.

## 10 — Transparency, crop & pivot
PNG; RGBA 8-bit/kênh; alpha trong suốt thật; nền trong suốt; không checkerboard baked; không watermark; không text; full object không cắt; padding hợp lý (asset nhỏ ~10–15%, lớn ~5–10%); không bake glow (trừ thiết kế đặc biệt); không bake shadow môi trường; không pixel lẻ ngoài silhouette.
Pivot / ground anchor: Tree — giữa chân gốc; Rock — giữa đáy tiếp xúc; Grass — gốc; Ruin — tâm footprint; Statue — tâm đế; Wagon — tâm vùng tiếp xúc đất; Debris — tâm footprint; Wall/pillar — tâm đế. Không đặt pivot giữa canvas mặc định.

## 11 — Asset categories
ENV (cây, đá, bụi, stump, debris, xác động vật — silhouette rõ, biến thể tự nhiên); PROP (cột đá, tượng, altar, xe, lồng, thùng, xác, props tương tác — form rõ, footprint rõ, phân biệt interactive/decoration); MOD (wall, cliff, floor edge, bridge, ruin pieces — hình học ghép được, cạnh và tỷ lệ có quy chuẩn); FX (ember, flame, smoke, magic, corruption, ambient — tiết chế, không phá palette/silhouette).

## 12 — UE5.8 integration
PNG alpha sạch; không crop; không blur/lọc mượt ngoài ý muốn; filter hợp pixel art (nearest/point); pivot đúng ground contact; PPU/world scale thống nhất; kiểm sorting/depth/overlap; sprite không che nhân vật sai; camera gameplay đọc silhouette rõ; test trên nền sáng và tối; test ở kích thước gameplay; kiểm mipmaps và compression không làm hỏng palette/cluster. Thiết lập import cụ thể xác nhận theo pipeline Paper2D thực tế.

## 13 — Naming & organization
`MA_[CATEGORY]_[BIOME]_[NAME]_[VARIANT]_[SIZE]` — ví dụ `MA_ENV_ASH_DEADTREE_A_L`, `MA_ENV_ASH_ROCKCLUSTER_A_M`, `MA_ENV_ASH_DEBRIS_A_S`, `MA_PROP_ASH_RUINPILLAR_A_L`, `MA_PROP_ASH_BRAZIER_A_M`, `MA_MOD_ASH_WALL_STRAIGHT_A_L`, `MA_FX_ASH_EMBER_LOOP_A_M`. Prefix: MA_ENV, MA_PROP, MA_MOD, MA_FX, MA_ICON, MA_CHAR, MA_VFX. Thư mục gợi ý: ArtBible/ (Palette, Camera, PixelRules, ApprovedSamples), Environment/ (VerdantFrontier, AshenWilderness, ForbiddenSanctum), Props/, Modular/, FX/, Rejected/, Export/. Asset bị reject lưu riêng, không vào production library.

## 14 — Quality gate (15 mục; cần ≥13/15; lỗi nghiêm trọng như sai camera, alpha lỗi, blur, artifact, silhouette yếu → reject ngay bất kể điểm)
1 Đúng camera isometric của Mortal Ascension; 2 Silhouette nhận diện ngay; 3 Shape language có chủ đích, không random; 4 Pixel density đồng nhất với pack; 5 Cluster sạch, không noise; 6 Palette hợp biome và art direction; 7 Lighting upper-left nhất quán; 8 Vật liệu đọc được mà không lạm dụng texture; 9 Đọc rõ ở kích thước gameplay; 10 Có variation design, không chỉ recolor; 11 Ground contact và pivot đúng; 12 Alpha sạch, không checkerboard; 13 Không blur, không anti-aliasing; 14 Không artifact AI, chi tiết vô nghĩa hay hình dị dạng; 15 Đặt cạnh asset khác không lệch style.

## 15 — Master environment asset prompt
(Prompt tiếng Anh nguyên văn trong link: PROJECT ART DIRECTION, CAMERA, PIXEL ART, SHAPE LANGUAGE, COLOR PALETTE, LIGHTING, MATERIAL DEFINITION, GAME ASSET REQUIREMENTS, ASSET DESCRIPTION [thay mỗi lần], FINAL QUALITY. Mỗi lần chỉ thay ASSET DESCRIPTION.)

## 16 — Default rules
Dark fantasy handcrafted pixel art; isometric 3/4 overhead camera; upper-left lighting; muted palette; strong silhouette, clean clusters; no AI-style random detail; no painterly/blur/anti-alias; true transparent background; no baked shadow/glow; clear ground pivot; gameplay readability over detail; one visual language.

## Workflow (phần trước của cuộc trò chuyện)
01 Silhouette pass (3–5 silhouette, chọn tốt nhất) → 02 Color block pass (palette cố định) → 03 Pixel cluster pass (cạnh, cluster, crack, highlight, bỏ noise) → 04 Integration test (UE5.8: scale, camera, ánh sáng, độ đọc) → 05 Pack approval (chỉ asset đạt checklist vào thư viện). Bước tiếp theo đề xuất: 5 master style samples (cây chết, đá, bụi cỏ, stump, prop tàn tích), duyệt kỹ rồi mới sản xuất hàng loạt.

# Lựa chọn của chủ dự án (2026-11-29, hộp chọn trong phiên Claude Code)
- Lô Ashen B02: "Dừng B02, làm 5 mẫu chuẩn trước".
- Chuẩn: "Ghi thành chuẩn chính thức".
- Bảng màu: "Dùng bảng màu lõi của ChatGPT".
- Đặt tên: "Chuyển sang MA_... cho asset mới" (B01 giữ tên cũ).
- Camera: quy tắc 3/4 isometric "Chỉ áp dụng cho props"; tile mặt đất vẫn vẽ thẳng từ trên xuống, 64×64 Wang corner.
- Kích thước: "Theo cỡ S/M/L/XL, giữ PPU 1.0, tile 64".
- 5 mẫu chuẩn: "Ashen Wilderness".
- Cách làm: "Codex sinh ảnh + script làm sạch, đã có Aseprite, cài MCP aseprite chỉnh ảnh".
- Tin nhắn kèm link của chủ dự án: nắm rõ quy chuẩn; giữ nguyên định hướng Dark Fantasy Isometric Pixel Art; không tự ý thay đổi camera, palette, pixel density hoặc lighting rules; dùng làm tiêu chuẩn khi đề xuất hoặc tạo environment assets mới; điểm chưa rõ thì hỏi lại thay vì tự suy đoán.

## Lượt hỏi thứ hai (sau rà soát tài liệu chuẩn, 2026-11-29)
- Màu biome: "Được, mỗi biome thêm vài màu" — 20 màu lõi dùng chung; mỗi biome được thêm một ít màu riêng (ví dụ xanh olive cho Verdant, vàng ember cho Ashen); mã hex chốt khi chủ dự án duyệt mẫu của từng biome.
- B02 sau khi 5 mẫu được duyệt: "Làm lại theo chuẩn mới" — vẽ lại theo bảng màu, quy ước tên MA_ và checklist mới, lấy 5 mẫu làm chuẩn; B02 v2 chỉ lưu để tham khảo.
- Thứ tự ưu tiên: "Chuẩn mới thắng, cả pack mua ngoài" — asset môi trường mới, kể cả pack mua ngoài, theo chuẩn mới; art-bible vẫn áp dụng cho nhân vật, icon, UI.
- Giới hạn màu cho tile mặt đất — chủ dự án trả lời bằng yêu cầu cập nhật tài liệu, nguyên văn:

> Tôi muốn bạn cập nhật lại tài liệu Pixel Art Asset Standard của project Mortal Ascension dựa trên điều chỉnh sau:
>
> ## 1. Điều chỉnh Color Count Policy
> Không áp dụng giới hạn 5–12 màu cho tất cả asset. Hãy phân loại số lượng màu theo từng nhóm:
>
> | Asset Type | Recommended Colors |
> |---|---:|
> | Small props / debris | 4–8 |
> | Individual props | 5–12 |
> | Large environment assets | 8–16 |
> | Basic ground tiles | 6–12 |
> | Complex ground tiles | 10–18 |
> | Ground transition tiles | 8–16 |
> | Special terrain tiles | 10–20 |
>
> Đây là guideline, không phải giới hạn cứng. Shared project palette và visual consistency luôn được ưu tiên hơn số lượng màu tuyệt đối.
>
> ## 2. Ground Tiles — Bổ sung tiêu chuẩn riêng
> Ground tiles cần có quy chuẩn riêng vì chúng được sử dụng để phủ những vùng diện tích lớn trong game. Chia thành 3 nhóm:
> ### A. Ground Base
> - Dùng phủ diện tích lớn. - Texture nhẹ, ít chi tiết nổi bật. - Contrast thấp. - Không có focal point. - Có khả năng seamless theo chiều ngang và dọc. - Hạn chế pattern dễ nhận biết.
> ### B. Ground Variation
> - Dùng để phá sự lặp lại của ground base. - Có thể thêm cracks, rocks, dry patches và material variations. - Không làm thay đổi visual language. - Phải kết hợp tự nhiên với ground base.
> ### C. Ground Special
> - Dành cho terrain đặc biệt như lava, corruption, magical ground hoặc khu vực có dấu vết môi trường đặc biệt. - Được phép có accent và contrast cao hơn. - Không lạm dụng emissive effects. - Vẫn phải giữ pixel density và cluster style thống nhất.
>
> ## 3. Tileability Requirements
> Bổ sung các tiêu chí bắt buộc: - Seamless horizontal and vertical tiling. - Không có visible seams tại tile boundaries. - Không có sự thay đổi brightness đột ngột ở mép tile. - Không để chi tiết lớn bị cắt vô lý tại ranh giới tile. - Không tạo pattern lặp lại dễ nhận thấy khi ghép nhiều tile. - Ground variations phải có thể kết hợp tự nhiên. - Phải kiểm tra bằng cách ghép ít nhất một grid 3x3.
>
> ## 4. Visual Hierarchy
> Cần phân biệt vai trò của từng loại asset: - Ground: tạo không gian và nền thị giác. - Environment props: tạo nhận diện và đặc trưng của khu vực. - Characters: là trọng tâm gameplay. - Interactive objects: phải dễ nhận biết. - Special terrain: tạo điểm nhấn nhưng không cạnh tranh quá mức với nhân vật.
> Ground thường cần contrast thấp hơn props và characters.
>
> ## 5. Những quy tắc cũ phải được giữ nguyên
> Không thay đổi các tiêu chuẩn đã thống nhất: - Dark Fantasy Handcrafted Pixel Art. - 2.5D Isometric camera. - Consistent upper-left lighting. - Controlled pixel clusters. - No anti-aliasing. - No blur. - No random pixel noise. - Consistent material language. - Strong silhouette. - True transparent RGBA cho isolated sprites. - Unreal Engine 5.8 integration requirements.
> Lưu ý: Ground textures và isolated environment sprites có yêu cầu export khác nhau. Không áp dụng transparent background cho ground tiles cần phủ kín tile.
>
> ## 6. Yêu cầu thực hiện
> - Cập nhật trực tiếp tài liệu Art Bible hiện tại. - Không tạo một art direction mới. - Không tự ý thay đổi camera, perspective, lighting hoặc palette. - Không áp đặt giới hạn màu cứng. - Giữ tài liệu rõ ràng, có cấu trúc và có thể sử dụng làm production guideline. - Nếu có tiêu chuẩn nào chưa được xác định trong project, hãy đánh dấu là PROPOSED thay vì coi đó là quy định đã được xác nhận.
>
> Sau khi cập nhật, hãy trình bày phần thay đổi và những tiêu chuẩn được giữ nguyên để tôi review.

## Duyệt mẫu (2026-11-29)
- 5 mẫu chuẩn Ashen Wilderness: "Duyệt 5 mẫu" (sau khi xem trang duyệt của lô `Art_Gallery/ai_batches/ashen_master_samples/review.html`).
- Bảng màu Ashen: "Chốt + thêm vàng ember #FFC45C" — tập con 15 màu của bảng lõi do Codex đề xuất (8 than/tro, 1 sáng mép đá vỡ, 5 nâu hữu cơ, `#CE5D3E` dành cho nguồn nhiệt) + `#FFC45C` cho điểm nóng dung nham và than hồng.
- Vị trí ghi chuẩn: "Sửa file pixel-art-asset-standard.md" (không gộp vào art-bible.md).
- Cổng duyệt cho tile mặt đất: "Tile thay test silhouette bằng Tileability" — tile không làm 3 test silhouette mà phải đạt 7 tiêu chí ghép liền (ghép thử lưới 3×3); checklist 15 mục vẫn áp dụng, mục silhouette tính là đạt.
- Tên tile mặt đất mới: "MA_TILE_..., bỏ cỡ" — ví dụ `MA_TILE_ASH_ASHGROUND_A`; tile chuyển tiếp thêm `_M<mask>`, ví dụ `MA_TILE_ASH_ASHLAVA_M0110`.
