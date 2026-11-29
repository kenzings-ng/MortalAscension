# The Beacon League

> **Canon**: `Established` cho tên gọi, bản chất chính thể ba Tòa Thành, mục tiêu giữ mảnh thần/thi hành Karma và quản lý The Toll Pits; `Provisional` cho các chi tiết diễn giải đề xuất của agent (đánh dấu rõ từng chỗ) và chú thích tiếng Việt; `Under Review` cho các mâu thuẫn với GDD/tài liệu khác (mục Contradictions Check).
> **Người chơi thấy**: Có.
> **Nguồn quyết định**: Chủ dự án chọn trong phiên Claude Code, 2026-11-29; trang đề xuất N4 lượt 1 và lượt 2.

---

## Core Concept

**The Beacon League** (*Liên Minh Hải Đăng* — chú thích VN `Provisional`) là chính thể thế tục của ba Tòa Thành dựng quanh ba mảnh thần lớn nhất tại **Kelmarn**: **Verdant Bastion**, **Torchward** và **Sanctum Fortress** (`world-bible.md:48`, `:59`).

- **Lý do tên gọi**: Lấy từ cột hào quang ánh sáng vàng kim cao 10.000 cm mà mỗi Tòa Thành phóng thẳng lên trời (`zone-system.md:300`). *(Provisional — đề xuất của agent)*: cư dân và lữ khách ngoài tường thành gọi họ theo dấu hiệu ánh sáng duy nhất nhìn thấy từ xa giữa hoang dã tối tăm (`tone-guide.md:14`).
- **Thành phần**: Hội đồng quản trị ba thành *(Provisional — đề xuất của agent)*, Vệ Binh cấp 50 mượn sức mạnh mảnh thần qua vũ khí và tháp canh (`world-bible.md:30`, `:49`; `zone-system.md:40`), thợ rèn (Tier 1 tại Verdant Bastion, Tier 2 tại Torchward), Thương Nhân Tiền Trạm và cư dân thường sống trong bán kính an toàn.
- **Màu xám cốt lõi**: Liên Minh cấm dựng lại thần, nhưng chính họ sống nhờ và dựng quyền lực trên ba mảnh thần lớn trong ba Tòa Thành (`world-bible.md:73`; `tone-guide.md:17`).

### Goals (Mục tiêu)
1. Bảo vệ ba mảnh thần lớn và duy trì ba ngọn lửa Tòa Thành (`world-bible.md:48`, `:59`).
2. Giữ trật tự xã hội trong các khu an toàn và dọc tuyến đường bằng cách đọc dấu Karma và thi hành hình phạt (`world-bible.md:48`; `merchant-economy.md:20`).
3. Ngăn chặn mọi nỗ lực gom mảnh thần để dựng lại vị thần (`world-bible.md:73`).

### Territory (Lãnh thổ)
- Ba Tòa Thành: **Verdant Bastion** (vùng 1), **Torchward** (vùng 2), **Sanctum Fortress** (vùng 3) (`world-bible.md:48`).
- Hệ thống đường đá nối giữa ba Tòa Thành (`Scripts/build_pcg_biome_graphs.py:31-35`, tag `CitadelConnectingRoad` tại `:42`).
- Hố mỏ giam tội phạm **The Toll Pits** (`design/narrative/world/geography.md`; `zone-system.md:102`).

---

## Rules

1. **Không viết luật Karma — chỉ đọc và thi hành**: Karma là phản xạ vô tri của luật xác thần (`world-bible.md:47-48`). Vệ Binh Liên Minh căn cứ trực tiếp vào màu tên: từ chối giao dịch với tội phạm (Karma $< -50$ ở `merchant-economy.md:20`, `:91`), truy sát kẻ mang dấu Karma đỏ (*Wanted Outlaw*) khi áp sát thành bằng sức mạnh mảnh thần (*Thần Uy Trấn Áp*, *Thần Phạt* — `world-bible.md:49`; `zone-system.md:248`, `:252`) và áp giải vào **The Toll Pits** (`zone-system.md:102`, `:397`).
2. **Bảo hộ tuyệt đối trong bán kính Tòa Thành**: Bên trong 5.000 cm quanh mỗi Tòa Thành, PvP bị cấm (`State.Pacified`) và quái vật bị chặn ngoài cổng (`zone-system.md:47-50`).
3. **Cấm dựng lại thần**: Mọi hành vi gom mảnh thần và Linh Hồn Lãnh Chúa nhằm lắp lại xác thần đều bị coi là trọng tội (`world-bible.md:73`).

---

## History

- Thành lập ở mốc thứ tư trong lịch sử **Kelmarn**, khi người sống sót dựng ba Tòa Thành quanh ba mảnh thần lớn nhất và thắp lửa để đẩy lùi bóng tối và Hư Không (`world-bible.md:59`). *(Thời điểm mở tuyến đường nối ba thành và lập **The Toll Pits** chưa chốt trong dòng lịch sử.)*
- *(Provisional — đề xuất của agent, chủ dự án chưa xác nhận riêng; xem `amber-see.md`)*: Quá trình cầm quyền thế tục quanh ba mảnh thần dẫn đến việc giới giữ lễ tách ra thành giáo hội tự quản `The Amber See` (F6-A).

---

## Connections

### Relations (Quan hệ với các phe phái và mạng lưới khác)
- **Với `The Amber See`**: **Đồng minh cộng sinh nhưng căng thẳng ngầm** *(Provisional — đề xuất của agent dựa trên `tone-guide.md:17`, `world-bible.md:73`)*. Liên Minh giữ tường thành, Vệ Binh và thi hành luật Karma, còn `The Amber See` giữ nghi lễ và điện thờ trong ba thành; cả hai cùng cấm dựng lại thần, nhưng dè chừng ảnh hưởng lẫn nhau.
- **Với `The Mending Choir`**: **Thù địch trực tiếp** (`world-bible.md:73`). Liên Minh cấm và truy săn lực lượng gom mảnh thần dựng lại thần.
- **Với `The Mire Knives`**: **Đối đầu / căng thẳng**. Liên Minh truy nã thành viên hội nếu họ mang dấu Karma đỏ (`world-bible.md:48`); *(Provisional — đề xuất của agent)* cư dân đầm lầy oán Liên Minh vì chỉ bảo vệ trong tường thành mà bỏ mặc bên ngoài.
- **Với `Order of the Bare Blade`**: Di tích đã tàn từ quá khứ (`game-concept.md:120`); Liên Minh coi họ là dấu tích lịch sử không còn là thế lực sống.
- **Với mạng lưới Chợ Đen (F5-B, không phải phe)**: Ngoài tầm kiểm soát của Liên Minh tại hoang dã **Forbidden Sanctum** (X2-A); hoạt động buôn mảnh thần lậu cạo dấu Karma (`world-bible.md:50`) trực tiếp phá vỡ trật tự truy nã mà Liên Minh thi hành.

### Tài liệu tham chiếu
- `design/narrative/world/world-bible.md` (`:30`, `:41`, `:48-49`, `:59`, `:73`).
- `design/narrative/world/geography.md` (ba Tòa Thành, **The Toll Pits**, quyết định X1–X3).
- `design/gdd/zone-system.md` (`:40-42`, `:102`, `:131-137`, `:248`, `:252`, `:300`).
- `design/gdd/merchant-economy.md` (`:20`, `:91`).

---

## Player Relevance

- Cung cấp nơi trú ẩn an toàn, điểm hồi sinh khi tử trận (Tòa Thành người đó ghé sau cùng — Last Visited Citadel, X3, khớp `zone-system.md:15`, `:53`, `:124`; `PACitadelComponent.h:16`), dịch chuyển nhanh giữa các thành, đổi Class (`world-bible.md:31`), lò rèn Tier 1 (**Verdant Bastion**) và Tier 2 (**Torchward**, X1-C), cùng Thương Nhân Tiền Trạm.
- Đồng thời là lực lượng thực thi hệ thống Karma/Wanted và giam giữ tội phạm tại **The Toll Pits** (`zone-system.md:102`, `:137`).
- *(Provisional — đề xuất của agent dựa trên `world-bible.md:44`, `:60`)*: Khi cơn đói Hư Không mạnh lên và nhiều `Ascendant` lần lượt thức dậy, Liên Minh cần các `Ascendant` làm lực lượng tiên phong chống Lãnh Chúa và Hư Không, dù vẫn dè chừng sức mạnh vượt tầm kiểm soát của họ.

---

## Contradictions Check

| # | Mâu thuẫn | Nguồn | Trạng thái |
|---|---|---|---|
| 1 | Từ **"Liên Minh"** bị dùng chung cho tổ đội đột kích (*"Liên Minh Đột Kích"*). | `design/gdd/multiplayer-coop.md:314`; `design/narrative/world/world-bible.md:122` | `Under Review` — Đổi tên tổ đội đột kích ở việc sửa GDD riêng để tránh trùng với `The Beacon League`. |
| 2 | `world-bible.md:48` trước đây còn ghi tên thành 2 cũ (`Ashen Keep`) và câu chờ *"Tên tiếng Anh của Liên Minh do N4 đặt"*. | `design/narrative/world/world-bible.md:48` | Đã xử lý (2026-11-29) — `world-bible.md:48` đã cập nhật **The Beacon League** và **Torchward** (giữ mã kỹ thuật `Ashen Keep` theo X4). |
| 3 | Thời gian giam ở **The Toll Pits** lệch giữa **15 phút** và **5 phút**. | `design/gdd/game-concept.md:64`, `docs/architecture/adr-0001-open-world-mmo-combat-networking.md:78` vs `design/gdd/zone-system.md:102,291` | `Under Review` — Chờ chủ dự án chốt ở đầu việc đồng bộ GDD riêng. |
| 4 | `zone-system.md:42,273-274` còn gắn Lò rèn Tier 3 và Chợ Đen vào `Sanctum Fortress` (thuộc kiểm soát Liên Minh). | `design/gdd/zone-system.md:42,273-274` | Đã xử lý (2026-11-29) — đợt đồng bộ N4 GDD đã sửa `zone-system.md:42,273-274` theo X1-C và X2-A: Lò rèn Tier 3 và Chợ Đen nằm ngoài hoang dã **Forbidden Sanctum**. |
