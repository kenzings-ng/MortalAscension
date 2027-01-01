# Minimal Combat HUD & Feedback

> **Status**: Approved  
> **Author**: Systems Designer & UI/UX Specialist  
> **Last Updated**: 2027-01-01 (UI/HUD, DECISIONS §13)<br>
> **Trước đó**: 2026-09-15<br>
> **Implements Pillar**: True Skill Expression & Responsive Combat  
> **Target Engine**: Unreal Engine 5 (UMG, CommonUI, Slate & Niagara Screen Systems)

---

## Overview

HUD chiến đấu của *Mortal Ascension* dành phần lớn màn hình cho sàn đấu. [Quyết định UI/HUD §13](../../production/DECISIONS.md) quy định bố cục, màu và phím mặc định. [Thư viện tương tác](../ux/interaction-patterns.md) mô tả hành vi từng thành phần.

Người chơi cần đọc được ba nhóm thông tin trong giao tranh.
1. **Góc dưới trái** hiển thị HP, Thể lực, Mana, Posture của người chơi, Action Deck và Quickbar.
2. **Đỉnh giữa** hiển thị tên, máu, Posture và bộ phận của boss theo dữ liệu từng trận.
3. **Tại mục tiêu** hiển thị tâm ngắm kết liễu và số sát thương. Phản hồi né hoàn hảo, máu thấp và kiệt sức xuất hiện khi trạng thái tương ứng kích hoạt.

---

## Player Fantasy

*Bạn vừa né được cú đập. Thanh Thể lực lóe vàng và chữ “PERFECT!” hiện lên trên nhân vật. Thanh Posture của boss đã đầy. Dấu gạch trên biểu tượng cho biết bộ phận nào đã gãy. Khi đến lượt kết liễu, bạn nhìn thấy tâm ngắm hổ phách cùng phím có thể bấm ngay tại tử huyệt.*

Trong trận nhiều người, người gây vỡ thế được ưu tiên kết liễu trong 1,5 giây đầu. Nếu người này tử trận hoặc bị khống chế cứng, quyền mở sớm. Khi hết ưu tiên mà chưa ai kết liễu, những người tham chiến còn lại có thể ra đòn đến hết giây thứ ba. Xem [quy tắc ưu tiên](multiplayer-coop.md) và [AC-07, AC-08](zone-system.md).

---

## Detailed Design

### Core Rules

HUD dùng UMG trong Unreal Engine 5.8. CommonUI hiển thị biểu tượng theo thiết bị và phím đang gán. Khung sắt rèn `#1A1715` vát góc 45° có viền đồng cổ `#C89B3C`, dựng bằng SDF hoặc 9-slice. Dùng Cormorant Garamond cho tiêu đề, Be Vietnam Pro cho nội dung và Barlow Condensed cho số. Việc đóng gói font và ghi giấy phép OFL thuộc bước tích hợp.

#### 1. Sơ Đồ Bố Cục Màn Hình (HUD Layout Hierarchy)
Màn hình duy trì tỷ lệ hiển thị thoáng đạt 85% không gian cho trận đấu 2.5D Isometric:

- **Cụm Đấu Trùm (`WBP_BossHealthBar` - Đỉnh Giữa Màn Hình):**
  - Kích thước: 900px $\times$ 45px.
  - Tên boss dùng Cormorant Garamond, cấp độ dùng Barlow Condensed. Huy hiệu cho biết khu vực.
  - Thanh Máu Boss: Chia 3 phân đoạn bằng 2 vạch khấc ở mốc **75%** và **25% Max HP** (đánh dấu mốc chuyển Pha chiến đấu).
  - Thanh Posture `#E6A122` nằm dưới thanh máu, tích dần từ 0% đến 100%. Khi đầy, thanh nứt và nhấp nháy trong `State.Staggered` tối đa 3 giây. Dừng hiệu ứng khi kết liễu hoặc hết cửa sổ.
  - Hiển thị tối đa 4 biểu tượng cạnh tên boss theo danh sách bộ phận của từng boss. Ẩn ô thừa. Gạch chéo bộ phận đã gãy bằng màu hổ phách `#E6A122`. Danh sách của Stone Golem chờ duyệt ở [N6](../../production/ROADMAP.md).

- **Cụm Trạng Thái Người Chơi (`WBP_PlayerVitals` - Góc Dưới Trái):**
  - Bố cục B rộng khoảng **560–600 px ở 1080p**. Các thanh nằm bên trái. Bốn ô Action Deck và bốn ô Quickbar xếp ngang bên phải các thanh trong cùng cụm.
  - HP `#C42021` giảm ngay khi nhận sát thương. Thanh bóng mờ (Ghost Bar) màu hổ phách `#D49B2A` giữ mức cũ trong 0,40 giây rồi co về lượng máu hiện tại.
  - Thể lực dùng màu cyan `#1ED5C6`.
    - Khi lướt, thanh hiển thị chi phí do GAS trừ. Mức cơ bản là 25 điểm. [Biến thể Ranger](foundational-classes.md) dự kiến tốn 20 điểm, chờ triển khai.
    - Theo [thiết kế né hoàn hảo](dash-evasion.md), thanh lóe vàng trong 0,20 giây. Khi tính năng hoàn 15 Thể lực được triển khai, thanh nhận giá trị mới từ GAS. HUD không tự cộng điểm.
    - Khi có `State.Exhausted`, thanh chuyển xám tro và hiện biểu tượng khóa đến khi trạng thái kết thúc. [Thời gian cơ bản](attributes-system.md) là 1,5 giây. Mốc 2,2 giây thuộc đề xuất Cú lướt tuyệt vọng.
  - Mana dùng màu cobalt `#205FC4`. Thanh chỉ phản ánh Mana do GAS cung cấp. [Hồi Mana khi đánh trúng](combat-system.md) vẫn là thiết kế chờ triển khai.
  - Thanh Posture của người chơi là một vạch mảnh `#B0B4BC`, tự mờ khi về 0.
  - [Action Deck](skill-progression-system.md) hiển thị hồi chiêu các ô Q, E, R của class chính và F của class phụ. [Quickbar](inventory-system.md) dành các phím 1–4 cho vật phẩm tiêu hao.

- **Phản Hồi Trực Diện Trong Thế Giới 3D (Diegetic World Feedback):**
  - **Tâm ngắm kết liễu** (`WBP_ExecutionReticle`) chiếu từ `Socket_Execution` lên màn hình. Khi có quyền kết liễu và đứng trong **250 cm** của mục tiêu vỡ thế, hiện vòng hổ phách `#E6A122` kèm **Tấn công (chuột trái)** hoặc **Tương tác (G)**. Tương tác NPC dùng **G trong 300 cm**. Trong gameplay, **Space luôn lướt né**.
  - **Số sát thương** tồn tại 0,60 giây và dùng chung bộ nhớ cấp sẵn cho tối đa 50 phần tử (`MaxPoolSize`).
    - Đòn thường dùng `#E8ECEB` viền đen, bay lên 60 px rồi rơi nhẹ.
    - Bạo kích dùng `#FFD700`, phóng 1,5× và nảy mạnh.
    - Sát thương Posture dùng `#E6A122`, nhỏ hơn số thường và bay vào thanh Posture của mục tiêu.
  - **Chữ Nổi Nghệ Thuật ("PERFECT!"):** Xuất hiện trên đầu nhân vật bằng chữ thư pháp mạ vàng ánh bạc trong 0.5s mỗi khi né hoàn hảo.

- **Hiệu Ứng Hậu Kỳ Màn Hình (Post-Process Feedback):**
  - **Viền Máu Nguy Cấp (Low Health Vignette):** Khi Máu $< 20\%$, bốn góc màn hình nhấp nháy vệt máu đỏ thẫm theo nhịp tim dồn dập (Vignette Pulsing).
  - **Viền Kiệt Sức (Exhaustion Graying):** Khi dính `State.Exhausted`, toàn bộ viền màn hình bị khử bão hòa màu sắc (Desaturated 50%) tạo cảm giác khó thở, nặng nề.

### States and Transitions

```mermaid
flowchart LR
    GAS[ASC: UAscendantAttributeSet] -->|OnAttributeChanged| Controller[AscendantPlayerController]
    Controller -->|Push Model Update| HUD[WBP_Ascendant_CombatHUD]
    
    subgraph UMG_Widgets [Giao Diện Hiển Thị]
        HUD --> Vitals[WBP_PlayerVitals: HP / Stamina / Mana / Posture]
        HUD --> Slots[Action Deck 4 + Quickbar 4]
        HUD --> BossUI[WBP_BossHealthBar: HP / Posture / Parts]
        HUD --> Reticle[WBP_ExecutionReticle: World-to-Screen]
        HUD --> PostProcess[PostProcess: LowHealth / Exhausted]
    end
```

### Interactions with Other Systems

- **Attributes System (`attributes-system.md`):** Đồng bộ trực tiếp các chỉ số `Health`, `Stamina`, `Mana`, `Posture` qua các delegate của GAS; kích hoạt hiệu ứng xám màn hình khi có thẻ `State.Exhausted`.
- **Dash & Evasion (`dash-evasion.md`):** Lắng nghe sự kiện Perfect Dodge để phát Golden Flash trên thanh Stamina và hiện chữ nổi "PERFECT!".
- **Core Combat System (`combat-system.md`):** Nhận sự kiện sát thương gây ra để sinh ra số sát thương nảy động (Floating Damage Text).
- [Stagger & Part Breaking](stagger-system.md) cung cấp trạng thái vỡ thế, vị trí tử huyệt và trạng thái từng bộ phận. Đóng tâm ngắm khi kết liễu hoặc hết cửa sổ.
- **Prototype Boss AI (`boss-ai.md`):** Hiển thị thanh máu Boss ở đỉnh màn hình kèm vạch chia 3 pha chiến đấu (75% và 25%).

---

## Formulas

### 1. Hiệu Ứng Trượt Bóng Mờ Catch-Up (`Ghost Bar Interpolation`)
$$\text{Percent}_{\text{Ghost}}(t) = \text{FInterpTo}(\text{Percent}_{\text{Ghost}}, \text{Percent}_{\text{Health}}, \Delta t, \text{InterpSpeed} = 3.5)$$
- *Độ trễ kích hoạt:* Giữ nguyên vị trí trong **0.40s** (`CatchUpDelay`) sau nhát chém rồi mới co dần về vị trí máu thực tế.

### 2. Tần Số Nhịp Tim Khi Máu Thấp (Heartbeat Vignette Frequency)
$$f_{\text{BPM}}(\text{HP}) = 60 + (100 - 60) \times \left(1 - \frac{\text{CurrentHP}}{0.20 \times \text{MaxHP}}\right)$$
- Khi máu tụt từ 20% về sát 1%, nhịp đập viền máu màn hình tăng tốc dồn dập từ 60 BPM lên 100 BPM.

### 3. Quỹ Đạo Phân Tán Số Sát Thương (Damage Number Scatter Arc)
$$\vec{P}(t) = \vec{P}_0 + \vec{V}_0 \cdot t + \frac{1}{2} \vec{g} \cdot t^2$$
- Với vận tốc ban đầu $\vec{V}_0 = (v_x, v_y, 180\text{ cm/s})$, trọng lực $\vec{g} = (0, 0, -300\text{ cm/s}^2)$, biến mất mờ dần sau $0.60\text{s}$.

---

## Edge Cases

- **Số Sát Thương Dồn Dập Trong 1 Giây (Text Clustering):**
  - Khi người chơi chém trúng nhiều mục tiêu cùng lúc (Cleave), các số sát thương tự động tản ra theo hình cánh quạt (Radial Offset $\pm 25\text{px}$) thay vì đè chồng lên nhau, đảm bảo đọc rõ ràng từng con số.
- **Chuyển Đổi Thiết Bị Điều Khiển Tức Thời (Hot-swapping Input):**
  - Khi đang dùng Bàn phím/Chuột mà người chơi chạm vào cần gạt Gamepad: Toàn bộ biểu tượng phím trên Action Deck và Tâm ngắm Tử huyệt tự động chuyển đổi sang ký hiệu Gamepad trong đúng 1 frame thông qua CommonUI.
- **Độ Phân Giải Siêu Rộng (Ultrawide 21:9 / 32:9):**
  - Cụm người chơi và cụm Boss được neo theo chuẩn Safe Zone 16:9 để người chơi không phải liếc mắt quá xa về hai góc màn hình trong lúc giao tranh căng thẳng.
- **Boss Bị Hạ Gục Khi Thanh Máu Đang Co:**
  - Thanh máu Boss lập tức biến thành vệt sáng vàng tan biến (Dissolve Effect) và hiển thị biểu ngữ chiến thắng vang dội: *"THỦ LĨNH ĐÃ BỊ TIÊU DIỆT"*.

---

## Dependencies

- **Attributes System (`attributes-system.md`):** Đồng bộ các chỉ số `Health`, `Stamina`, `Mana`, `Posture`.
- **Stagger & Part Breaking (`stagger-system.md`):** Cung cấp trạng thái Staggered và vị trí tử huyệt kết liễu.
- **Boss AI (`boss-ai.md`):** Cung cấp các mốc chuyển pha 75% và 25% của thanh máu Boss.

---

## Tuning Knobs

| Tên Biến Số | Giá Trị Mặc Định | Biên Độ Khuyến Nghị | Ý Nghĩa Cân Bằng |
| :--- | :---: | :---: | :--- |
| `CatchUpDelay` | 0.40s | 0.25s – 0.50s | Thời gian bóng mờ giữ nguyên trước khi co lại. |
| `CatchUpInterpSpeed` | 3.5 | 2.5 – 5.0 | Tốc độ co dần của bóng mờ máu. |
| `GoldenFlashDuration` | 0.20s | 0.15s – 0.30s | Độ dài tia chớp vàng trên Stamina khi né chuẩn. |
| `DamageNumberDuration` | 0.60s | 0.45s – 0.80s | Thời gian tồn tại của số sát thương trên màn hình. |
| `LowHealthThreshold` | 0.20 | 0.15 – 0.25 | Ngưỡng máu (< 20%) kích hoạt nhịp tim nguy cấp. |
| `StaggerBlinkRate` | 4.0 Hz | 3.0 – 5.0 Hz | Tần số nhấp nháy của thanh Posture khi vỡ thế. |

---

## Visual/Audio Requirements

- **VFX & Textures:**
  - `T_Vignette_Blood`: Texture viền máu đỏ độ phân giải 2K với alpha mask mềm.
  - `T_Reticle_Execution`: Icon vòng tròn tử huyệt có gai nhọn ma thuật xoay tròn.
- **Âm thanh (Audio SFX):**
  - `SFX_LowHealth_Heartbeat`: Tiếng tim đập trầm ấm, dồn dập vang vọng.
  - `SFX_Exhaustion_Gasp`: Tiếng thở dốc của nhân vật khi thanh Stamina cạn kiệt.

---

## UI Requirements

- **Menu Hệ Thống** mở bằng Esc khi ngoài giao tranh và không có hộp thoại đang mở. Bốn mục lần lượt là Tiếp tục, Cài đặt & Trợ năng, Đổi nhân vật và Đăng xuất. Thế giới online vẫn chạy. Viền vàng tại Safe Zone báo miễn sát thương.
- **Khả năng tiếp cận & Cài đặt (Settings / Accessibility)**
  - Tùy chọn Bật/Tắt số sát thương nảy động (Toggle Floating Damage Numbers).
  - Tùy chọn Bật/Tắt hiệu ứng rung màn hình (Toggle Camera Shake).
  - Thanh trượt chỉnh độ trong suốt của HUD (HUD Opacity Slider: 50% – 100%).

---

## Acceptance Criteria

- [ ] **AC-1** — Ở 1080p, cụm dưới trái rộng khoảng 560–600 px, có đủ 4 ô kỹ năng và 4 ô vật phẩm. HP, Thể lực, Mana và Posture theo GAS. Thanh Posture người chơi tự mờ khi về 0.
- [ ] **AC-2** — Khi nhận sát thương, HP giảm ngay. Ghost Bar hổ phách bắt đầu co sau 0,40 giây. Perfect Dodge làm thanh Thể lực lóe vàng và hiện “PERFECT!”.
- [ ] **AC-3** — Posture boss đầy mở cửa sổ tối đa 3 giây. Kiểm tra cả chuột trái và G ở 250 cm, ngoài 250 cm và khi đã hết quyền. Tâm ngắm và gạch chéo bộ phận gãy cùng dùng `#E6A122`. HUD không hiện quá 4 bộ phận.
- [ ] **AC-4** — Viền màn hình chuyển xám khi Kiệt Sức và báo nguy khi HP dưới 20%.
- [ ] **AC-5** — Trong cùng trận, kiểm tra riêng số thường, bạo kích và Posture. Tất cả mờ hết sau 0,60 giây, bạo kích lớn gấp 1,5 lần số thường và số phần tử đồng thời không vượt quá 50.
- [ ] **AC-6** — Esc đóng hộp thoại trên cùng nếu có. Ngoài giao tranh, khi không còn hộp thoại, Esc mở đúng 4 mục. Vào Safe Zone hoặc mở menu đều không dừng thế giới.

---

## Open Questions

- Phím tay cầm cho tương tác và kết liễu còn chờ duyệt. Thứ tự ưu tiên của G khi đồng thời có NPC và mục tiêu vỡ thế trong tầm cũng chưa chốt.
- **Chênh lệch với bản chơi thử** — [PABasePlayerController.cpp](../../Source/ProjectAscendant/Private/Controller/PABasePlayerController.cpp) hiện gán F cho tương tác và E hoặc chuột phải cho kết liễu. Bảng phím ở trên là thiết kế đã duyệt. Việc đổi binding và kiểm tra trong game thuộc đầu việc code riêng.
