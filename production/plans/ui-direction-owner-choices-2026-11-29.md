# Lựa Chọn Của Chủ Dự Án: Hướng Thiết Kế UI/HUD (2026-11-29)

> **Nguồn**: chủ dự án trả lời ngày 2026-11-29 sau khi xem trang `Art_Gallery/ui_direction_review.html` (PR #89; Antigravity soạn, Claude reviewer kiểm 3 vòng). Có hai đợt: trong phiên Claude Code chính (phiên chính chuyển lại câu trả lời cho phiên làm trang), và trực tiếp trong phiên làm trang. Ghi chính thức ở `production/DECISIONS.md` §13, khối "UI/HUD — hướng thiết kế".
> **Bản kiểm kê đi kèm**: `design/ux/ui-inventory-2026-11-29.md`.

## 1. Câu trả lời nguyên văn

**Đợt 1 — trong phiên chính** (phiên chính chuyển lại):

1. Phiên chính tóm tắt các thẻ "Gợi ý của agent" trên trang: Khung A, Font A, Màu A, Bố cục B 🛑 (vượt khung 400×160 của GDD, rộng 560–600 px), Q1 (tách màu từng thanh; 🛑 Ghost Bar amber `#D49B2A` thay "đỏ sẫm" đã duyệt), Q2 (giữ tỉ lệ của `combat-hud.md`: crit 1.5×, 0.60 s; crit `#FFD700`), Q3 (HP người chơi `#C42021`, destructive `#A82424`/`#FF6B6B`; 🛑 tâm ngắm kết liễu và gạch chéo bộ phận gãy màu hổ phách `#E6A122`), Q6 (5 hình ● ◆ ▲ ⬟ ★, đồng bộ `accessibility-requirements.md:57`), Q7 (HUD boss đọc danh sách bộ phận từ dữ liệu, tối đa 4; thêm thanh Posture mảnh cho người chơi; giữ pool 50). Sau đó hỏi: "Chốt UI theo gợi ý (kể cả các mục 🛑)?" — chủ dự án trả lời: **"Theo gợi ý"**.
   - Ở Q3, gợi ý trên trang để ngỏ "vàng hổ phách `#E6A122` … hay sắc đỏ riêng" (`ui_direction_review.html:1711`); hổ phách là lựa chọn trong bản tóm tắt của phiên chính, chủ dự án đồng ý.
2. Q4, Q5, Q8 không có gợi ý trên trang nên phiên chính hỏi qua hộp chọn:
   - **Q4**: "Đỏ pha vàng riêng (Recommended)".
   - **Q5**: "G và Space ngữ cảnh (Recommended)". Hai phương án của Q5 do phiên chính viết trong hộp chọn, không có trên trang. **Phần "Space" đã được thay ở đợt 2** (mục 3).
   - **Q8**: "4 mục, không dừng game (Recommended)".

**Đợt 2 — trực tiếp trong phiên làm trang:**

3. Chủ dự án bấm **"Theo gợi ý agent"** (xác nhận lại đợt 1). Hộp chọn thứ nhất:
   - Quy tắc Space ngữ cảnh: "Duyệt, thử khi chơi (Recommended)" — **bị thay bằng câu trả lời bên dưới**.
   - Màu số sát thương đòn thường: "#E8ECEB trắng xương (Recommended)".
   - Màu số sát thương Posture: "#E6A122 vàng kim (Recommended)".
   - Đóng gói ba font OFL: "Duyệt đóng gói".
4. Reviewer chỉ ra GDD đã có quy tắc kết liễu bằng phím Tấn công hoặc Tương tác (`stagger-system.md:45`) và quái thường cũng vỡ thế (`stagger-system.md:39`); Claude hỏi lại. Hộp chọn thứ hai:
   - Phím kết liễu: **"Theo GDD: Tấn công / G (Recommended)"**.
   - Dòng Safe Zone ở `accessibility-requirements.md:123`: **"Chỉ giữ viền vàng (Recommended)"**.

## 2. Bảng lựa chọn

| Mục | Lựa chọn | Nội dung | Trạng thái |
|---|---|---|---|
| Khung | **A** — Sắt rèn vát góc 45° | Nền sắt rèn `#1A1715`, viền đồng cổ `#C89B3C` (`interaction-patterns.md:52-60`), vát 45° theo `art-bible.md:70`. Khung dựng bằng Material SDF/9-slice; icon pixel 32×32 bên trong khóa hệ số phóng nguyên lần. | Chốt |
| Font | **A** | Cormorant Garamond (tiêu đề, chữ La Mã cổ điển theo `combat-hud.md:41`), Be Vietnam Pro (chữ thường), Barlow Condensed (số). Cả ba có đủ dấu tiếng Việt. Giấy phép OFL, không phải CC0. | Chốt; **được duyệt đóng gói** vào `Content/` — ghi `THIRD_PARTY_ASSETS.md` trong PR thêm font |
| Màu | **A** — Đá Hắc Diện & Đồng Cổ | Không thêm mã mới: `#121316`, `#1A1715`, `#C89B3C`, `#E6A122`, `#E8ECEB`, `#B0B4BC`, `#C42021`, `#1ED5C6`, `#205FC4`, `#A82424`/`#FF6B6B`. Ngoại lệ có chủ đích: mã Mythic ở Q4. | Chốt |
| Bố cục | **B** 🛑 — Cùng góc neo dưới trái, sắp ngang | Boss ở đỉnh giữa; cụm người chơi ở góc dưới trái; Action Deck 4 ô + Quickbar 4 ô đặt cạnh phải các thanh. Cụm rộng khoảng 560–600 px @1080p, vượt `400×160px` của `combat-hud.md:47`. | Chốt (chủ dự án chấp nhận 🛑) |
| Q1 | Tách màu từng thanh 🛑 | Thể lực Cyan `#1ED5C6`; Mana Cobalt `#205FC4`; Posture boss `#E6A122`; Posture người chơi `#B0B4BC`; Ghost Bar Amber `#D49B2A` (thay "đỏ sẫm" ở `combat-hud.md:48`). | Chốt (chủ dự án chấp nhận 🛑) |
| Q2 | Giữ tỉ lệ `combat-hud.md` | Crit phóng 1.5×, tồn tại 0.60 s (khớp `PACombatTextTypes.h` và test hiện có); Crit `#FFD700`; đòn thường `#E8ECEB` (`art-bible.md:94`); Posture `#E6A122` (giữ "vàng kim" của `combat-hud.md:61`). | Chốt |
| Q3 | Cho phép đỏ tách mã 🛑 | HP người chơi `#C42021`; nút Destructive viền `#A82424`, chữ `#FF6B6B`; tâm ngắm kết liễu và gạch chéo bộ phận gãy dùng hổ phách `#E6A122` (thay "đỏ" ở `combat-hud.md:44,57`). `#9E1A1A`/`#EF4444` vẫn chỉ cho PK, thanh máu quái/boss, decal boss. | Chốt (chủ dự án chấp nhận 🛑) |
| Q4 | Đỏ pha vàng riêng 🛑 | Giữ tên "Đỏ ánh kim" cho Mythic (§5), nhưng dùng mã đỏ pha vàng riêng, tách khỏi `#9E1A1A`/`#EF4444`; không có cột sáng đỏ ngoài sàn đấu. Chạm sắc độ ở `DECISIONS.md` §5; chủ dự án chọn khi biết điều đó. | Chốt hướng; mã hex chờ duyệt ở lô art UI |
| Q5 | G + kết liễu theo GDD | Tương tác NPC = **G**. Kết liễu = phím **Tấn công** (chuột trái) hoặc **Tương tác** (G) khi đứng trong 250 cm cạnh mục tiêu vỡ thế, đúng `stagger-system.md:45`. **Space luôn là lướt né.** Bán kính tương tác **300 cm** (sửa `interaction-patterns.md:101` từ 250 cm). | Chốt. Phím tay cầm chưa chốt |
| Q6 | 5 hình | Common ●, Uncommon ◆, Rare ▲, Epic ⬟, Legendary ★ (`itemization.md:660-664`); sửa `accessibility-requirements.md:57` cho khớp. | Chốt |
| Q7 | Dữ liệu hóa + thanh mảnh + pool 50 | HUD boss đọc danh sách bộ phận theo dữ liệu từng boss, tối đa 4 ô, không chốt cứng bộ phận Stone Golem trước N6; thêm thanh Posture mảnh cho người chơi (tự mờ khi bằng 0); giữ `MaxPoolSize = 50`. | Chốt. Danh sách bộ phận boss vẫn chốt ở N6 (🛑 `ROADMAP.md:175`) |
| Q8 | 4 mục, không dừng game | Bấm [ESC] ngoài giao tranh khi không có modal: Menu Hệ Thống gồm Tiếp tục / Cài đặt & Trợ năng / Đổi nhân vật / Đăng xuất; thế giới online vẫn chạy. Safe Zone chỉ hiện viền vàng báo miễn sát thương, bỏ phần tạm dừng game khi chơi một mình ở `accessibility-requirements.md:123`. | Chốt |

## 3. Kiểm tra phím (Q5)

- **G**: không có `EKeys::G` trong `Source/`, không có mapping trong `Config/*.ini`, không tài liệu nào gán G. Không xung đột.
- **Space** là lướt né (`PABasePlayerController.cpp:261`, `attributes-system.md:55`, `foundational-classes.md:427`) và giữ nguyên.
- **Kết liễu**: GDD và story đã viết theo "phím Tấn công hoặc Tương tác" (`stagger-system.md:45`, `combat-hud.md:57`, `multiplayer-coop.md:111`, `zone-system.md:329,376,381`, `production/epics/presentation-ui/story-002-boss-stagger-reticle.md:31`), nên không phải sửa các chỗ đó. Các chỗ còn ghi phím cụ thể phải sửa sang G: `art-bible.md:100` (`[F]`), `attributes-system.md:169` (`[E]`), `multiplayer-coop.md:262` (`[E]`), `production/epics/foundation-netcode/story-004-shared-finisher-instanced-loot.md:35` (`[E]`).
- **Chưa chốt**: khi cùng lúc có NPC trong 300 cm và mục tiêu vỡ thế trong 250 cm, G ưu tiên tương tác hay kết liễu. Đưa vào đầu việc code để hỏi chủ dự án khi làm.
- **Code phải đổi** (đầu việc code riêng): gỡ E và chuột phải khỏi Finisher (`PABasePlayerController.cpp:263-265`; E là ô kỹ năng Action Deck, chuột phải là Block/Parry của Vanguard ở `foundational-classes.md:66`); cho chuột trái kết liễu khi có mục tiêu vỡ thế trong tầm; đổi F → G cho tương tác và kết liễu (`:268`). Space vẫn là phím kích hoạt nút trong menu (`interaction-patterns.md:61`); không xung đột vì modal giữ input.
- Hai bán kính khác nhau, không gộp: tương tác NPC 300 cm (§13, `merchant-economy.md:179`, code `PABasePlayerController.cpp:228`); cự ly kết liễu 250 cm (`PAGameplayAbility_Finisher.h:87`).

## 4. Phụ thuộc: luồng chọn nghề mới

Cũng ngày 2026-11-29, chủ dự án đề xuất trong phiên chính: người chơi **không chọn nghề khi tạo nhân vật**, mà chơi một đoạn mở đầu ngắn rồi làm nhiệm vụ chọn nghề. Phiên chính sẽ ghi quyết định đó ở một PR tài liệu riêng trên nhánh `docs/class-choice-quest-flow`; lúc viết file này nhánh đó chưa được push và quyết định **chưa có trong DECISIONS**. Hệ quả cho UI: màn tạo/chọn nhân vật chỉ tạo nhân vật (tên, giới tính theo N5 G1, ngoại hình) và liệt kê nhân vật đã có. File này **không chốt thiết kế màn chọn nhân vật**. Các lỗ hổng chọn nghề ở mục 2.2 của bản kiểm kê (thiếu Acolyte, biểu đồ radar, thẻ class) phải xem lại theo luồng mới. Không lựa chọn nào ở mục 2 phụ thuộc vào việc chọn nghề.

## 5. Việc tiếp theo

1. Đầu việc tài liệu riêng, đồng bộ các điểm đã chốt:
   - `combat-hud.md`: `:44,57` (màu tâm ngắm, gạch chéo), `:46-54` (thêm Quickbar, thanh Posture người chơi), `:47` (kích thước cụm), `:48` (Ghost Bar), `:60` (màu crit).
   - `interaction-patterns.md`: `:91` (Ghost Bar), `:92` (Thể lực Cyan), `:100` (phím tương tác G), `:101` (300 cm), `:110` (đòn thường `#E8ECEB`), `:111` (crit 130% → 1.5×), `:114` (Posture FCT `#E6A122`), `:116` (0.60 s), `:117` (pool 50).
   - `art-bible.md`: `:83,93` (Mana Cobalt, tách khỏi Cyan), `:100` (phím kết liễu). `art-bible.md` thuộc phần Approved (`:3`).
   - `merchant-economy.md:180` (tương tác E → G); `attributes-system.md:169` và `multiplayer-coop.md:262` (icon kết liễu `[E]` → G); `accessibility-requirements.md:57` (5 hình), `:123` (bỏ tạm dừng).
2. Đầu việc code riêng: CommonUI + HUD thật, đổi binding (mục 3; kèm `story-004-shared-finisher-instanced-loot.md:35` `[E]` → G), Menu Hệ Thống (Q8), thanh Posture người chơi, HUD boss đọc bộ phận từ dữ liệu, các lỗ hổng replication trong bản kiểm kê.
3. Lô art UI theo lô có duyệt: khung 9-slice, thanh, khung độ hiếm, icon 32×32, tâm ngắm, vignette, mã Mythic của Q4. Thêm 3 font và ghi `THIRD_PARTY_ASSETS.md`.
4. Màn tạo/chọn nhân vật: thiết kế sau khi luồng chọn nghề mới vào DECISIONS (mục 4).
