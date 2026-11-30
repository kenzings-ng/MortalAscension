# PROJECT ASCENDANT -- LOCKED ARCHITECTURAL & DESIGN DECISIONS (DECISIONS.md)

> **Status**: APPROVED & LOCKED  
> **Authority**: System Architect & Project Lead  
> **Last Updated**: 2026-11-30 (§13 khối "Nhân vật test: đi bộ mặc định, giữ Shift để chạy; art nhân vật vẽ mới bằng agent-sprite-forge"; §13 khối "Camera FOV 30°"; §13 khối "Chạy thử vào thẳng game; nhân vật chờ art mới"; §13 khối "Hướng màu art theo từng vùng, bỏ tông u tối chung"; §13 khối "Chọn nghề qua nhiệm vụ sau phần mở đầu", gồm bổ sung về 3 class T1 còn lại; §13 khối "Lô Ashen Wilderness ASH-B03 — duyệt lô và dung nham"); trước đó 2026-11-29 (§13 khối "UI/HUD — hướng thiết kế"; §13 chuẩn pixel art cho asset môi trường v1.0; §13 khối "Địa lý và phe phái — N4"; §13 agent được đổi `[ ]` → `[x]` trong ROADMAP; mục 🛑 cần thêm xác nhận của chủ dự án; sửa số dòng ROADMAP ở §13 "Thứ tự ưu tiên" và "ROADMAP & quy trình"; ghi chú mục `:32` đã đổi lại `[x]`); trước đó 2026-11-28 (§13 bổ sung tile môi trường 64×64 và lô AI Verdant Frontier B01); trước đó 2026-11-11 (§7 dòng God Slayer; §13 bổ sung Narrative, ngôn ngữ tên gọi, thông số sprite nhân vật)  
> **Scope**: Bắt buộc tuân thủ tuyệt đối trong toàn bộ quá trình phát triển (Giai đoạn 0 → 7 và Giai đoạn N — Nền tảng Narrative, theo ROADMAP; cập nhật 2026-10-10 và 2026-11-11 §13). Mọi sửa đổi phải có sự chấp thuận trực tiếp từ Project Lead.

---

## 1. Thuật Ngữ & Phân Định Bậc Chức Nghiệp vs Độ Hiếm

- **Bậc Chức Nghiệp (Class Rank)**:
  - T1: Sơ cấp (Novice / Foundational)
  - T2: Trung cấp (Intermediate / Advanced)
  - T3: Cao cấp (Master / Specialist)
  - T4: Ẩn / Tối thượng (Apex / Mythic)
- **Quy tắc phân lập**: TUYỆT ĐỐI KHÔNG dùng chung chữ "Tier" cho Bậc Chức Nghiệp và Độ Hiếm Vật Phẩm.
  - Chức nghiệp dùng **Bậc (Rank)**: T1, T2, T3, T4.
  - Vật phẩm dùng **Độ Hiếm (Rarity)**.

---

## 2. Cây Chuyển Chức 4 Nhánh (15 Class) & Apex Class (Tổng Cộng 16 Class)

Cấu trúc cây chức nghiệp chuẩn đã được duyệt gồm 15 class thuộc 4 nhánh chính bắt nguồn từ 4 class T1 nền tảng, cùng 1 class Apex đa nhánh (tổng cộng 16 class):

1. **Nhánh Hộ Vệ (Guard Line - 6 Class)**:
   - **T1**: `Vanguard` (Tiên Phong)
   - **T2**: `Templar` (Thánh Hiệp Sĩ), `Berserker` (Cuồng Chiến Sĩ), `Swordmaster` (Kiếm Sư)
   - **T3**: `Dragon Knight` (Long Kỵ Sĩ), `Void Blade` (Hư Không Kiếm)
   - *Lộ trình nhánh Kiếm*: `Swordmaster (T2) → Void Blade (T3)`.
2. **Nhánh Du Hiệp (Scout Line - 3 Class)**:
   - **T1**: `Ranger` (Xạ Thủ)
   - **T2**: `Shadowblade` (Ảnh Nhẫn)
   - **T3**: `Phantom Stalker` (U Hồn Đoạt Mệnh)
3. **Nhánh Pháp Sư (Caster Line - 3 Class)**:
   - **T1**: `Arcanist` (Bí Thuật Sư)
   - **T2**: `Elementalist` (Nguyên Tố Sư)
   - **T3**: `Chronomancer` (Thời Gian Pháp Sư)
4. **Nhánh Tín Đồ (Faith Line - 3 Class)**:
   - **T1**: `Acolyte` (Tập Sự)
   - **T2**: `Inquisitor` (Thẩm Phán Dị Giáo)
   - **T3**: `Seraph` (Thiên Sứ Lục Dực - Phương án 1: chân chạm đất, dùng chung Lower Body Rig, 50 asset mới)
5. **Class Ẩn Tối Thượng (Apex Class - 1 Class Đa Nhánh)**:
   - **T4**: `God Slayer` (Kẻ Diệt Thần - Yêu cầu hoàn thành kỳ ngộ và đạt T3 từ nhiều nhánh). Tag chuẩn: `Class.Line.Apex.GodSlayer`.

---

## 3. Cơ Chế Class Chính & Class Phụ (Dual-Class System)

- Mỗi nhân vật có đúng **1 Class Chính (Primary Class)** và **1 Class Phụ (Secondary Class)**:
  - **Class Chính**: Quyết định ngoại hình (idle stance, crest, tabard, paperdoll chính), vai trò tổ đội cốt lõi, vũ khí chính, và phần lớn Action Deck (3 kỹ năng chủ động + 2 passive).
  - **Class Phụ**: Bổ trợ lối chơi, cung cấp 1 kỹ năng chủ động + 1 passive cho Action Deck.
- **Ràng buộc cấp bậc**:
  - $\text{Bậc Class Phụ} \le \text{Bậc Class Chính}$.
- **Tiến trình & Hoán đổi**:
  - Khi đổi Class Phụ sang một class mới, class mới bắt đầu từ T1. Tiến trình của class cũ được lưu vĩnh viễn trong `class_progression_history` (JSONB), chọn lại không mất.
  - **Quy tắc A1 (Hoán đổi Chính ↔ Phụ)**: Người chơi được phép hoán đổi vị trí Chính ↔ Phụ (nếu class phụ đã đủ điều kiện làm chính) để nhận 100% Class EXP từ chiến đấu nhằm cày tiến trình nhanh hơn.

---

## 4. Hệ Thống Cấp Độ Song Song (Dual-Track Progression)

Hệ thống tiến trình phân tách thành 2 trục song song:
1. **Character Level (1–50)**:
   - Tích lũy qua mọi hoạt động (quái, boss, quest).
   - Tăng Base Stats (Max HP, Max Mana, Base Attack/Defense).
   - Mở khóa slot trang bị và ngưỡng sử dụng item.
2. **Class Level (1–20)**:
   - Mỗi class có thanh EXP riêng.
   - Khi chiến đấu: Class Chính nhận 70% Class EXP, Class Phụ nhận 30% Class EXP.
   - Thăng cấp Class Level mở khóa kỹ năng nội tại (passives) và các thẻ kỹ năng trong Action Deck.

---

## 5. Thang Độ Hiếm Phân Lập (Two Independent Rarity Scales)

Tuyệt đối tuân thủ 2 thang độ hiếm riêng biệt:

1. **Thang Độ Hiếm Trang Bị (5 Bậc)** - Theo `itemization.md`:
   - `Common` (Trắng)
   - `Uncommon` (Xanh lá)
   - `Rare` (Xanh dương)
   - `Epic` (Tím)
   - `Legendary` (Cam)
   *(Giữ nguyên số lượng affix, màu sắc và thuộc tính đã quy định trong GDD)*.

2. **Thang Độ Hiếm Kỹ Năng & Quyển Trục (4 Bậc)** - Theo `skill-progression-system.md`:
   - `Normal` (Trắng - Sách T1)
   - `Rare` (Xanh dương - Quyển Trục T2)
   - `Epic` (Tím - Quyển Trục T3)
   - `Mythic` (Đỏ ánh kim - Quyển Trục T4)
   *(KHÔNG thêm Legendary hay Divine vào thang kỹ năng/quyển trục)*.

3. **Tiền Tệ Phân Rã Quyển Trục**:
   - Không tạo tiền tệ mới "Ash Shards".
   - Mọi quyển trục dư thừa/không dùng phân rã thành **Tàn Trang (Skill Shards - `item_skill_shard`)** hiện có trong GDD để hợp thành hoặc trao đổi.

---

## 6. Quy Tắc Kinh Tế & Giao Dịch Quyển Trục

- **Giai đoạn MVP / Pre-Production / Alpha**:
  - Không cho phép giao dịch P2P trực tiếp đối với Quyển Trục Thăng Chức (giao dịch giữa người chơi để sau MVP).
  - MVP chỉ bán quyển trục cho NPC Thương nhân lấy vàng.
  - Chợ Đen Cấm Địa được bán lại quyển trục (xoay vòng hàng hiếm hoặc mua lại).
  - Phân rã quyển trục thành Tàn Trang (`item_skill_shard`) theo tỷ lệ trong `skill-progression-system.md`.
- **Giai đoạn Post-MVP / Commercial**:
  - Giao dịch giữa người chơi / Nhà Đấu Giá (Auction House) để sau MVP khi cơ chế kiểm soát lạm phát và chống gian lận kinh tế hoàn thiện.

---

## 7. Quy Chuẩn Vũ Khí & Trang Bị Theo 16 Class

Thống nhất dứt điểm mọi phân bổ weapon family cho toàn bộ 16 Class từ `character-visual-system.md` và `itemization.md`:

1. **Nhánh Hộ Vệ (Guard Line)**:
   - **Vanguard (T1)**: Khiên Sắt Vuông (`Item.Shield.Square`) + Kiếm 1 tay (`Weapon.1H.Blade`).
   - **Templar (T2)**: Đại Thuẫn / Khiên Tháp (`Item.Shield.Tower`) + Chùy 1 tay (`Weapon.1H.Mace`).
   - **Berserker (T2)**: Vũ khí 2 tay hạng nặng (`Weapon.2H.Heavy` - Đại Đao).
   - **Swordmaster (T2)**: Kiếm 1 tay (`Weapon.1H.Blade`), không dùng khiên. Tay trái tự do (Paperdoll tách biệt `Layer_Arms/Hands` khỏi `Layer_Equipment_Offhand`).
   - **Dragon Knight (T3)**: Vũ khí cán dài (`Weapon.2H.Polearm` - Chiến Kích). *(Lưu ý: `itemization.md` dòng 200 còn ghi thêm `Weapon.2H.Heavy`, đang trình duyệt xác nhận)*.
   - **Void Blade (T3)**: Kiếm đơn Hư Không (`Weapon.1H.Blade`).
2. **Nhánh Du Hiệp (Scout Line)**:
   - **Ranger (T1)**: Cung 2 tay (`Weapon.2H.Bow`). *(Sub-set: Đoản đao `Weapon.Dual.Daggers` theo itemization.md)*.
   - **Shadowblade (T2)**: Song đao / Dao găm (`Weapon.Dual.Daggers`).
   - **Phantom Stalker (T3)**: Song đao ám khí (`Weapon.Dual.Daggers`). *(Lưu ý: `character-visual-system.md` ghi `Dual.Daggers / Cung ám khí`; `itemization.md:198-205` đang thiếu, đang trình duyệt)*.
3. **Nhánh Pháp Sư (Caster Line)**:
   - **Arcanist (T1)**: Pháp trượng (`Weapon.2H.Staff`).
   - **Elementalist (T2)**: Pháp trượng (`Weapon.2H.Staff` / Orbs).
   - **Chronomancer (T3)**: Thánh tích thời gian (`Weapon.1H.Mace` / `Relic` - Đồng Hồ Cát).
4. **Nhánh Tín Đồ (Faith Line)**:
   - **Acolyte (T1)**: Chùy chuông (`Weapon.1H.Mace` / `Relic`).
   - **Inquisitor (T2)**: Chùy 1 tay (`Weapon.1H.Mace`). Bỏ hoàn toàn roi xích.
   - **Seraph (T3)**: Chùy thánh / Thánh tích (`Weapon.1H.Mace` / `Relic`).
5. **Nhánh Apex (Tối Cao)**:
   - **God Slayer (T4)**: Thần Binh Tự Biến Hình (Morphing Relic): một vũ khí biến đổi giữa hai dạng Kiếm 1 tay (`Weapon.1H.Blade`) và Vũ khí cán dài (`Weapon.2H.Polearm`). *(Cập nhật 2026-11-11, chủ dự án chọn "gộp hai ý": mô tả "Thần Binh Tự Biến Hình" của GDD và hai weapon family đã chốt là một. Trước đó dòng này chỉ ghi hai weapon family.)*

---

## 8. Quy Chuẩn GameplayTags

- Cấu trúc Tag Class chuẩn:
  `Class.Line.<Nhánh>.<Class>`  
  *(Ví dụ: `Class.Line.Guard.Vanguard`, `Class.Line.Guard.DragonKnight`, `Class.Line.Guard.Swordmaster`, `Class.Line.Guard.VoidBlade`)*.
- **Quy chuẩn riêng cho Apex Class**: `Class.Line.Apex.GodSlayer`.
- Điều kiện chuyển chức không hardcode trong Tag mà nằm trong Data Asset của quyển trục (`AllowedSourceClassTags`, `RequiredMinRank`).
- Bỏ hoàn toàn các tag cũ định dạng cấp độ hoặc thiếu nhánh (`Class.TierX.*`, `Class.RankX.*`, `Class.Vanguard`). Tag của Void Blade là `Class.Line.Guard.VoidBlade`.

---

## 9. Cơ Sở Dữ Liệu & Giao Dịch Chống Dupe (Database Schema & Anti-Dupe)

- **Bảng `items` Độc Lập**:
  Mọi vật phẩm (kể cả trong hòm đồ chung `SHARED_STASH`) được lưu trữ ở bảng `items` riêng biệt:
  ```sql
  CONSTRAINT uk_owner_slot UNIQUE (owner_type, owner_id, slot_type, slot_index) DEFERRABLE INITIALLY DEFERRED
  ```
- **Giao Dịch Thăng Chức Nguyên Tử (Atomic Promotion Transaction)**:
  Dedicated Server bắt buộc thực hiện khóa dòng bằng `SELECT ... FOR UPDATE`, đối soát `item_def_id` đúng là quyển trục và người chơi đủ điều kiện. Nếu sai lập tức `ROLLBACK`. Chỉ `COMMIT` khi cập nhật slot và class đồng thời thành công.

---

## 10. Tiêu Chuẩn Art Gate, Quy Chuẩn 5 Hướng & Nguồn Art Hybrid

- Phong cách chủ đạo: **Action-First HD-2D**, kết hợp Paper2D/PaperZD cho nhân vật và Spine 4.3 cho boss.
- **Nguồn Art Hybrid (Hybrid Asset Pipeline)**:
  - Nhân vật: Thiết kế và sản xuất riêng bằng AI + Aseprite.
  - Môi trường: Có thể sử dụng asset pack bên ngoài, nhưng bắt buộc phải qua kiểm tra bảng màu (palette check) và bản quyền (license check hợp lệ).
- **Quy Chuẩn Hướng Nhìn Nhân Vật (5-Direction Isometric System)**:
  - Nhân vật sử dụng **5 hướng nhìn** vẽ tay gốc: Nam (`S`), Đông Nam (`SE`), Đông (`E`), Đông Bắc (`NE`), Bắc (`N`).
  - 3 hướng phía Tây (Tây Nam `SW`, Tây `W`, Tây Bắc `NW`) được tạo bằng cách **lật ngang (horizontal flip)** từ các hướng phía Đông tương ứng.
  - Chấp nhận vật phẩm cầm tay (vũ khí/khiên) đổi tay khi lật hình (mirror flip trade-off) để tối ưu ngân sách vẽ và dung lượng bộ nhớ.
- **Ngoại Lệ Art Gate**: Boss Stone Golem dùng Spine 4.3 được chấp nhận có rotation artifacts (nội suy xoay khớp xương), không bị cổng `pixel-review` đánh rớt.
- **Vanguard Art Direction**: Chọn Phương án A (Iron Bastion) - Giáp trụ hiệp sĩ gothic nặng, khiên sắt vuông, phong thái kiên cường vững chãi.

---

## 11. Kiến Trúc Netcode & An Toàn Đồng Bộ Mạng (100% Server-Authoritative)

- **Nguyên tắc cốt lõi (ADR-0001)**: Mọi logic trò chơi là **100% Server-Authoritative**. Dedicated Server là thẩm quyền duy nhất (Single Source of Truth) quyết định máu, sát thương, hiệu ứng khống chế, vị trí thực tế, nhặt đồ và thăng chức. Client chỉ chạy mô phỏng dự đoán (Client-side Prediction) và hiển thị kết quả.
- **Iris Network Replication**: Bắt buộc bật Iris Replication (`net.Iris.UseIrisReplication=1`) cho Unreal Engine 5.8+, tối ưu băng thông cho kiến trúc MMO/Co-op diện rộng.
- **Gameplay Ability System (GAS) Replication Mode**:
  - Nhân vật người chơi (Player Characters / Pawns): Sử dụng `EGameplayEffectReplicationMode::Mixed` (Replicate GameplayEffects tới Owner Client để hiển thị UI/HUD lập tức; chỉ Replicate GameplayTags và GameplayCues tới các Simulated Proxies khác để tối ưu đường truyền).
  - Quái vật / Boss / NPC: Sử dụng `EGameplayEffectReplicationMode::Minimal` (Chỉ replicate GameplayTags và GameplayCues).
- **Kiểm thử tự động mạng**: Mọi tính năng gameplay/combat đều phải có bài test headless replication xác thực tính nhất quán giữa Server và ít nhất 2 Clients.

---

## 12. Quyết Định Bổ Sung Sau Rà Soát Plan ↔ Code (2026-10-09)

> **Nguồn**: lựa chọn của chủ dự án, lưu lúc 2026-10-09 11:49 UTC trên trang "Ascendant Review Decisions", sau báo cáo `production/qa/review-plan-vs-code-2026-10-09.md`. Kế hoạch thực thi: `production/plans/execution-owner-decisions-2026-10-09.md` (thêm vào bằng một PR riêng).

- **ROADMAP**: Khôi phục `production/ROADMAP.md` theo bản ở commit `493a442`.
- **Talent Tree, Skill Point, Respec của talent**: **Gỡ bỏ** khỏi code và story. Đây là hệ thống không có trong GDD, nên không được phát triển tiếp. Tiến trình kỹ năng vẫn theo Skill Book như `skill-progression-system.md` mô tả. Tính năng đổi bộ kỹ năng (respec) mà GDD đã định nghĩa (`skill-progression-system.md:210`, `foundational-classes.md:445`) **được giữ nguyên**.
- **Thông số Dash / Combo / Finisher**: Giá trị đang có trong code runtime (`PAGameplayAbility_Dash`, `PAGameplayAbility_MeleeAttack`, `PAGameplayAbility_Finisher`) là **chuẩn**. GDD, `control-manifest.md`, `tr-registry.yaml` và story phải sửa cho khớp code. Cảm giác chơi với các giá trị này **vẫn cần chủ dự án duyệt** (điểm bắt buộc dừng và hỏi theo CLAUDE.md) trước khi coi là chốt.
- **Epic Class Chính / Phụ & Thăng Chức** (§3, §4): lập sau khi chốt ROADMAP, xếp vào giai đoạn phù hợp. ROADMAP bản `493a442` đã có sẵn giai đoạn cho hệ thống này: **Giai đoạn 2B — Hệ thống Class Chính / Phụ & Quyển trục**.
- **`item_skill_shard` (Tàn Trang)**: là **tiền tệ thứ hai** theo `merchant-economy.md` (giới hạn 99.999). Mọi chỗ còn dùng "Ash Shards" đều đổi sang `item_skill_shard`, đúng với §5. `inventory-system.md:49,62` (đang xếp `item_skill_shard` vào nhóm Nguyên Liệu) phải sửa cho khớp.

---

## 13. Quyết Định Bổ Sung Của Chủ Dự Án (2026-10-10)

> **Nguồn**:
> - Lựa chọn của chủ dự án, lưu lúc 2026-10-10 11:11 UTC trên trang "Ascendant Owner Approvals" (26 câu).
> - Ba câu trả lời trong terminal cùng ngày.
> - Kế hoạch thực thi: `production/plans/playable-slice-and-approvals-2026-10-10.md` (PR #28, đã merge). Các file chịu ảnh hưởng của những quyết định dưới đây được sửa ở các PR Y1, Y3… của kế hoạch đó.

**Cảm giác chơi**
- Thông số dash/combo/finisher trong code (§12): duyệt **sau khi chơi thử**. Chưa coi là chốt cho tới khi chủ dự án chơi thử và xác nhận.
- Cửa sổ Dash Cancel / Dash Attack: lấy mốc cũ co theo tỉ lệ 0.35/0.45, ra khoảng 0.27–0.35s. Chốt khi triển khai.
- Dash của Ranger: **0.30s**.
- Input buffer: chưa chốt, vẫn giữ nhãn "chưa triển khai". Hai giá trị đang lệch nhau: 0.15s (`combat-system.md`) và 250ms (manifest/tr-registry/accessibility). Sẽ chốt khi làm tính năng này.
- FOV camera: **90°** _(đổi thành 30° ngày 2026-11-30 — khối "Camera FOV 30°" ở cuối §13)_.

**Thông số thiết kế**
- Bán kính tương tác với merchant/forge: **300cm** (`merchant-economy.md:24`).
- "điểm kỹ năng" trong dữ liệu auto-save (`zone-system.md:53`) nghĩa là **cấp kỹ năng trong Grimoire**. Không phải Skill Point, vốn đã bị gỡ ở §12.
- Dragon Knight chỉ dùng **`Weapon.2H.Polearm`**, không dùng 2H Heavy. Câu "đang trình duyệt" ở §7 coi như đã đóng.
- Chết ở PvE: rơi **100% Tàn Trang** vào Ash Remnant (`zone-system.md:88`). Code và story phải sửa cho khớp.
- Bản đồ hầm ngục của Smuggler bán bằng **Tàn Trang** (`merchant-economy.md:105`).
- Giá gốc để tính phí sửa đồ Rare: **300** (`inventory-system.md:193`).
- Rèn Boss Soul làm đúng GDD: **4 bộ phận khác nhau** (Sừng, Vảy đuôi, Giáp ngực, Cánh), đồ ra theo class. Chi phí **5.000 Gold**, ghi bổ sung vào `blacksmithing-system.md`.

**ROADMAP & quy trình**
- Phạm vi giai đoạn theo ROADMAP: **0 → 7**, gồm cả 1.5 và 2B. _(Bổ sung 2026-11-11, chủ dự án cho phép sửa dòng này: gồm cả **Giai đoạn N — Nền tảng Narrative**.)_
- Các mục ở `ROADMAP.md:32` và `:36` hạ về `[~]` vì chưa có bằng chứng. Thêm vào Giai đoạn 0 mục "bảo vệ nhánh main", đánh `[x]` với bằng chứng từ X3. _(Sửa số dòng 2026-11-29 theo yêu cầu của chủ dự án; trước đó ghi `:29` và `:33`, là vị trí hai mục "Cổng tự động" và "Job `ue-tests`" lúc viết.)_ _(Ghi chú 2026-11-29, theo yêu cầu của chủ dự án "sửa hết vấn đề ở các file markdown": sau đó mục `:32` đã được đổi lại `[x]` ở PR #46 (`cf21830b`), bằng chứng PR #43, PR #45 ghi trên dòng đó; mục `:36` vẫn `[~]`.)_
- Khi các file mâu thuẫn nhau:
  - Mâu thuẫn chạm tới DECISIONS hoặc ROADMAP: **dừng và hỏi**.
  - Các mâu thuẫn khác: chọn theo file và ghi vào PROGRESS.
- Agent được đổi `[ ]` hoặc `[~]` → `[x]` trong ROADMAP, nhưng chỉ khi có đủ PR đã merge, log test và kết luận reviewer. Mục có 🛑 cần thêm xác nhận của chủ dự án. Phần nội dung còn lại của ROADMAP vẫn chỉ chủ dự án được sửa. _(Bổ sung 2026-11-29, chủ dự án cho phép sửa dòng này và `ROADMAP.md:3`: thêm trường hợp `[ ]` → `[x]`, cho khớp với cách đánh dấu mục Verdant Frontier B01 ở PR #75; sau đó, cùng ngày, chủ dự án thêm điều kiện cho mục 🛑.)_
- Backend: **chưa chốt** NestJS. Để tới Giai đoạn 6 mới quyết, qua ADR-0006.
- Ngày của sprint 5–7: đổi theo ngày commit thật.
- **Chèn luồng "vòng chơi được" lên trước thứ tự ROADMAP.** Luồng gồm: UI login/đăng ký/chọn nhân vật/HUD/shop/forge, đánh boss Stone Golem, và chạy 2 client.
  - Phần 2 client gộp vào Giai đoạn 1.5.
  - Đánh boss kéo theo Giai đoạn 1 và việc gắn boss/stagger vào game.
  - Login thật vẫn thuộc Giai đoạn 6.
- **Thứ tự ưu tiên:**
  - Trên trang duyệt, chủ dự án chọn `i-next` là "Dựng test replication thật (1 server + 2 client)".
  - Sau đó, trong terminal, chủ dự án đổi ưu tiên, nguyên văn: *"làm tới giai đoạn hiện tại chỉ có phần BE không có UI/UX cũng chả có tác dùng gì cũng chả test được BE có hoặc động đúng k"*.
  - Vì vậy test replication thật **vẫn được làm**, nhưng xếp sau bản chơi thử, nằm trong Giai đoạn 1.5 và vẫn giữ 🛑 ở `ROADMAP.md:61`. _(Sửa số dòng 2026-11-29 theo yêu cầu của chủ dự án; trước đó ghi `:57`, nay là dòng trống vì ROADMAP đã thêm dòng.)_
  - **§11 vẫn áp dụng đầy đủ.** Các tính năng gameplay/combat trong vòng chơi được (boss/stagger, shop/forge) chưa được tính là Complete cho tới khi có test replication headless với 1 server và ít nhất 2 client.

**Thẩm mỹ & asset**
- Khung độ hiếm trong `art-bible.md:127-128` dùng bảng màu ở `inventory-system.md` §1. Không tự chọn màu mới.
- Asset sinh bằng AI: duyệt **theo lô**. Mỗi lô gom vào một trang xem trước, và vẫn phải dừng chờ chủ dự án duyệt.
- Đổi tên các asset và nhãn "Divine" sang **Legendary**.
- Art proxy của visual-004..007: chủ dự án sẽ tự xem `Art_Gallery` rồi báo lại.

**Hạ tầng**
- Git LFS áp dụng từ giờ về sau: chuyển các file hiện có bằng **một commit mới**, không viết lại lịch sử.
- Antigravity: chủ dự án tự mở rộng allow-list. Sau đó agy chỉ nhận việc tài liệu/rà soát, và có Claude reviewer kiểm lại.

**Narrative (bổ sung 2026-11-11)**

> **Nguồn**: bốn lựa chọn của chủ dự án trong terminal ngày 2026-11-11 và kế hoạch được duyệt cùng ngày: `production/plans/narrative-foundation-2026-11-11.md`.

- **Phạm vi**: làm nền tảng đầy đủ theo thứ tự world bible → phe phái và vùng đất → bản sắc 16 class → character sheet → boss, quái, NPC. Nội dung nằm trong `design/narrative/`.
- **Tiền đề thế giới**: thế giới fantasy **có thật**. Hệ Thống (cấp độ, class, kỹ năng) là quy luật của thế giới mà cư dân nhìn thấy.
- **Cách tạo canon**: agent đề xuất 2–3 phương án cho mỗi quyết định lớn trên một trang xem trước, chủ dự án chọn. Không tên thế giới, vùng, thành, địa điểm, phe phái, NPC, boss hay quái mới nào được ghi vào repo trước khi chủ dự án chọn; phương án chưa được chọn chỉ nằm trên trang xem trước.
- **ROADMAP**: thêm **Giai đoạn N — Nền tảng Narrative** (N0–N8), chạy **song song** Giai đoạn 4 và không chặn sản xuất art.
- Các mục §1–§12 không đổi, trừ §7 dòng God Slayer (cập nhật 2026-11-11 theo lựa chọn "Gộp hai ý" của chủ dự án, PR #66). Điểm nào của Giai đoạn N chạm tới mục đã chốt (tên nhánh ở §2, boss và phong cách ở §10, bộ phận boss ở §13) vẫn phải dừng và hỏi.
- **Ngôn ngữ tên gọi (chủ dự án chọn trong terminal ngày 2026-11-11, vì game hướng global)**:
  - Tên class: **tên tiếng Anh là tên canon duy nhất**. Mỗi class giữ đúng một chú thích tiếng Việt, là tên trong ngoặc ở §2. Không đổi gì trong code.
  - Tên canon mới của thế giới (tên thế giới, vùng, phe phái, NPC, boss): **tên riêng bằng tiếng Anh**; phần diễn giải trong tài liệu viết tiếng Việt. Văn bản trong game đi qua localization.
- **Thông số sprite nhân vật (N2; chủ dự án chọn trong terminal ngày 2026-11-11)**. Bảng đầy đủ, là nguồn duy nhất: `design/art/pixel-asset-specifications.md` §0.
  - Chiều cao chuẩn **75 px** trên canvas 128×128, đo trên design sheet Vanguard đã duyệt (mood board trước đó ghi 70). Các nhóm class lệch trong ±4 px; số từng nhóm khác Vanguard là tạm, duyệt ở N5.
  - Tư thế: mặc định đường cong S/C, trọng tâm 80/20; dáng thẳng hoặc 50/50 trong `character-visual-system.md` §2.1 là ngoại lệ có chủ đích.
  - Vanguard giữ mào lông đỏ thẫm; vì design sheet đã duyệt chưa có mào, hình Vanguard có mào phải được chủ dự án duyệt. Tabard Vanguard là navy "Worn Azure" theo mood board và design sheet; asset `Tabard_Vanguard_CrimsonSash` (đỏ) phải làm lại.
  - Không bắt buộc viền ngoài tối 1 px.
  - Lớp render paperdoll: 5 lớp `EPAPaperdollLayer` + 2 lớp phủ theo class (mào, tabard); slot trang bị là dữ liệu, không phải lớp vẽ.
  - Animation theo `character-visual-system.md` §4.3, thêm Stunned và Dead với số frame chờ chốt khi duyệt cảm giác chơi.
  - PPU 1.0; atlas tối đa 2048×2048; ngân sách màu icon 16×16 ≤16, icon 32×32 16–24, sprite nhân vật ≤32 mỗi frame; socket tay (96,76)/(32,76) là mốc tham chiếu, vị trí thật đọc theo từng frame từ metadata.
- **World bible (N3; chủ dự án chọn trong terminal ngày 2026-11-11)**. Nguồn duy nhất: `design/narrative/world/world-bible.md` và `tone-guide.md`.
  - **Gói B — Xác Thần**: một vị thần đã rơi và chết; xác ở tâm lòng chảo (Forbidden Sanctum); Hệ Thống là luật còn sót của xác thần; Lãnh Chúa là sinh vật nuốt mảnh thần; Hư Không là cơn đói mục ra từ chỗ thần tính mất, Void Sovereign là ý chí của nó; người chơi mang tia lửa của vị thần nên được nắn lại khi chết; Karma là phản xạ vô tri của luật, Liên Minh chỉ thi hành; God Slayer kết liễu tàn dư thần, đúng hay sai để người chơi tự trả lời.
  - Từ vựng (lượt hỏi thứ hai, "Giữ cái có tương đương trung cổ"): giữ Tràng Hạt, Kiếm Tông; loại khí công, Chân Khí, plasma, hình ảnh vũ trụ; không đổi tên class.
  - Danh sách cấm trong văn bản trong game (lượt hỏi thứ hai): không bạo lực tình dục, không hại trẻ em; không meme, tiếng lóng hiện đại và không sao chép mô típ đặc trưng của tác phẩm khác. Từ ngữ meta ("server", "respawn"…) **không** bị cấm.
  - Sự thật ẩn (lượt hỏi thứ hai, "Cơn đói đánh thức tự vệ"): tia lửa thức dậy vì cơn đói bắt đầu gặm mảnh thần ở ba Tòa Thành, như phản xạ tự vệ của xác thần.
  - Tông: u tối có phẩm giá.
  - Tên nhóm người chơi: **Ascendant**. Tên thế giới: chưa đặt; kiểm tra trùng tên trước, hỏi lại ở N4. _(Đã chốt ở N4, 2026-11-29: **Kelmarn** — xem khối "Địa lý và phe phái (N4)" bên dưới.)_

**Môi trường — tile 64×64 (bổ sung 2026-11-28)**

> **Nguồn**: chủ dự án trả lời trực tiếp trong phiên Claude Code ngày 2026-11-28, theo thứ tự: chọn "Dùng 64×64, cập nhật spec"; sau khi xem trang `Art_Gallery/verdant_frontier_env_b01_review.html`, trả lời "Duyệt cả 4 nhóm"; rồi qua hộp chọn xác nhận ghi mục này vào DECISIONS, duyệt 3 dòng ROADMAP liên quan (Giai đoạn 4 lô B01; Giai đoạn 5 ghi chú chuẩn 64×64 và mục chuyển PCG) và chấp nhận trạng thái pháp lý ở `THIRD_PARTY_ASSETS.md` §5.3.

- **Kích thước tile môi trường mới: 64×64 px** (PPU 1.0, Nearest, không mipmap). Thay chuẩn 32×32 của `ROADMAP.md` Giai đoạn 5 ("Tileset mặt đất 32×32") cho mọi tile môi trường làm từ nay.
- Bộ tile 32×32 cũ (`Content/Art/Environment/Sprites/Tiles/`, `Autotile_Terrain_32x32_Bitmask.json`) **giữ nguyên** cho tới khi PCG chuyển sang bộ 64×64 (mục Giai đoạn 5 trong ROADMAP); chỉ xóa sau đó, theo danh sách DELETE được duyệt.
- Chuyển tiếp địa hình dùng **Wang corner** 16 tile mỗi cặp vật liệu (mask `[TL, TR, BL, BR]`), không dùng bitmask 4 hướng của bộ cũ.
- **Lô AI Verdant Frontier B01 được duyệt cả 4 nhóm**: tile nền (12), bộ chuyển tiếp (4 × 16), props rừng (16), cầu và props ven đường (15). Nguồn gốc ghi ở `THIRD_PARTY_ASSETS.md` §5.3; metadata ở `Content/Art/Environment/metadata/verdant_frontier_b01.json`.

**Địa lý và phe phái — N4 (bổ sung 2026-11-29)**

> **Nguồn**: chủ dự án chọn trực tiếp trong phiên Claude Code ngày 2026-11-29 trên trang đề xuất N4 (lượt 1 và lượt 2, do Antigravity soạn, Claude reviewer kiểm), theo thứ tự: "Theo gợi ý của agent"; qua hộp chọn W1 = Kelmarn, F5 = "Không, chỉ là mạng lưới", F6 = "Có, tách khỏi Liên Minh", các câu gợi ý hai phương án = "Lấy phương án đứng trước"; sau tra trùng tên, L2 đổi qua lượt 2; lượt 2: N2L2 = Tomb of Saint Osvan, N2F6 = The Amber See, X3 viết lại (nguyên văn dưới); rồi "Thành ghé sau cùng", "Ghi vào DECISIONS §13", "MVP bán NPC, sau MVP mới bán người chơi". Nội dung canon: `design/narrative/world/geography.md`, `design/narrative/factions/`.

- **Thế giới**: Kelmarn. **Vùng** giữ tên: Verdant Frontier, Ashen Wilderness, Forbidden Sanctum. **Thành**: Verdant Bastion, **Torchward** (thay Ashen Keep), Sanctum Fortress. **Mã kỹ thuật** (enum, khóa biome PCG, đường dẫn asset, tên map) giữ nguyên, không đổi theo tên canon; chuỗi hiển thị đổi sang tên canon qua localization (N7). Ascendant đăng ký `kind: group` trong `design/registry/entities.yaml`.
- **Địa điểm mở khóa class**: Redcleft (Berserker), Tomb of Saint Osvan (Templar), The Old Salle (Swordmaster), Mirewarren (Shadowblade), The Fourfold Fane (Elementalist), The Lightless Abbey (Inquisitor), Sandglass Spire (Chronomancer — chỉ tên tháp; boss và tên boss để N6). **Ngục Tối Khổ Sai**: The Toll Pits.
- **Phe phái**: The Beacon League (Liên Minh), The Amber See (tín ngưỡng chính, tách khỏi Liên Minh), The Mire Knives (hội sát thủ), Order of the Bare Blade (Kiếm Tông), The Mending Choir (dị giáo muốn dựng lại thần). Chợ Đen không phải phe, chỉ là mạng lưới thương nhân.
- **Lò rèn**: Tier 2 đặt trong thành (Torchward), Tier 3 ngoài hoang dã (Forbidden Sanctum). **Chợ Đen**: ngoài hoang dã vùng 3.
- **Bỏ hẳn Lửa Trại, không có điểm hồi sinh ngoài hoang dã.** Nguyên văn chủ dự án: "không dùng lửa trại nữa mà kiểu như khi người chơi chết thì sẽ hồi sinh về thành được người chơi ghé qua gần nhất, còn khi đăng xuất thì sẽ đánh dấu toạ độ tại vị trí người chơi đăng xuất khi người chơi vào lại game thì sẽ xuất hiện ở vị trí đó". Cụ thể:
  - Chết → hồi sinh ở **Tòa Thành ghé sau cùng** (Last Visited Citadel). Đăng xuất → vào lại đúng tọa độ đăng xuất.
  - Đổi Action Deck và respec kỹ năng: **ở bất kỳ đâu** (thay vị trí Lửa Trại trong `skill-progression-system.md`; mục respec ở §12 vẫn giữ, chỉ đổi nơi làm). Đổi class vẫn chỉ ở Tòa Thành.
  - **Bỏ rương tạm** (Hòm Đệm Lửa Trại): ba lô đầy thì về thành bán đồ; MVP bán cho NPC, bán cho người chơi khác chỉ sau MVP (giữ §6); ba lô nâng cấp được.
  - Thương Nhân Lang Thang xuất hiện **ngẫu nhiên ở bất kỳ đâu**.
  - Nội tại Acolyte "Bất Diệt Ý Chí" hồi theo **thời gian cố định** (số giây chốt khi cân bằng game).
- GDD, code, test và story còn theo thiết kế cũ (Lửa Trại, rương tạm, lò rèn T2 ngoài hoang dã, Ashen Keep trong văn bản) phải sửa ở một đầu việc riêng; danh sách ở `design/narrative/world/geography.md` (Contradictions Check).

**Chuẩn pixel art cho asset môi trường — v1.0 (bổ sung 2026-11-29)**

> **Nguồn**: chủ dự án chia sẻ cuộc trò chuyện ChatGPT "Mortal Ascension — Pixel Art Asset Standard" (https://chatgpt.com/share/6b0b934a-ba60-83ec-afd8-717998598ce0) kèm yêu cầu: giữ định hướng Dark Fantasy Isometric Pixel Art, không tự thay đổi camera, palette, pixel density hoặc lighting rules, điểm chưa rõ thì hỏi lại. Sau đó trả lời trong phiên Claude Code ngày 2026-11-29 (hộp chọn và một yêu cầu chỉnh sửa viết tay); toàn bộ câu trả lời nguyên văn ở `production/plans/art-standard-source-2026-11-29.md`. Nội dung chuẩn: `design/art/pixel-art-asset-standard.md`.

- **Chuẩn chính thức cho mọi asset môi trường mới, kể cả asset pack mua ngoài**: `design/art/pixel-art-asset-standard.md`. Khi khác `art-bible.md`, chuẩn này thắng đối với asset môi trường; `art-bible.md` vẫn áp dụng cho nhân vật, icon, UI.
- **Camera**: props và vật thể đứng theo góc 3/4 isometric nhìn thấy mặt trên, ánh sáng trên-trái; **tile mặt đất vẫn vẽ thẳng từ trên xuống, 64×64, Wang corner** (khối "Môi trường — tile 64×64" ở trên giữ nguyên), xuất kín ô, không nền trong suốt.
- **Bảng màu**: bảng lõi 20 màu (4 nhóm Neutral/Shadow, Stone/Surface, Earth/Organic, Accent/Corruption) dùng chung; mỗi biome được thêm một ít màu riêng, mã hex chốt khi chủ dự án duyệt mẫu của biome đó. **Ashen Wilderness đã chốt** (2026-11-29): tập con của bảng lõi + `#FFC45C` vàng ember cho điểm nóng dung nham và than hồng — `design/art/approved-samples/ashen/palette-ash.json`.
- **Số màu**: theo bảng nhóm asset của chủ dự án (guideline, không phải giới hạn cứng): small props/debris 4–8; individual props 5–12; large environment assets 8–16; basic ground tiles 6–12; complex ground tiles 10–18; ground transition tiles 8–16; special terrain tiles 10–20. Bảng màu chung và tính nhất quán ưu tiên hơn số màu tuyệt đối.
- **Kích thước**: S 32–64, M 64–128, L 128–256, XL 256–512 px; PPU 1.0; tile 64.
- **Đặt tên asset mới**: `MA_[CATEGORY]_[BIOME]_[NAME]_[VARIANT]_[SIZE]` (mã biome đã dùng: `ASH`). Tile mặt đất: `MA_TILE_[BIOME]_[NAME]_[VARIANT]`, không có phần cỡ; tile chuyển tiếp Wang thêm `_M<mask>` (ví dụ `MA_TILE_ASH_ASHLAVA_M0110`). Lô Verdant Frontier B01 giữ tên cũ (`TILE_VF_*`, `PROP_VF_*`).
- **Cổng duyệt**: checklist 15 mục, cần ≥ 13/15; sai camera, alpha lỗi, blur, artifact, silhouette yếu → loại ngay; 3 bài test silhouette (đen, thu nhỏ, đặt chung cảnh). Tile mặt đất không làm 3 bài test silhouette mà phải đạt 7 tiêu chí ghép liền (kiểm bằng lưới ít nhất 3×3); checklist 15 mục vẫn áp dụng, mục silhouette tính là đạt.
- **Sản xuất**: Codex sinh ảnh, script làm sạch, chỉnh trong Aseprite qua MCP `aseprite-ai-artist`; asset AI vẫn duyệt theo lô (khối "Thẩm mỹ & asset" ở trên). **5 mẫu chuẩn Ashen Wilderness được chủ dự án duyệt ngày 2026-11-29** ("Duyệt 5 mẫu"): `design/art/approved-samples/ashen/`; nguồn gốc ở `THIRD_PARTY_ASSETS.md` §5.5.
- **Lô AI Ashen Wilderness B02**: bản v2 đã được duyệt rồi **tạm dừng**; sau khi có mẫu chuẩn, chủ dự án chọn **làm lại B02 theo chuẩn mới** ("Làm lại theo chuẩn mới"); B02 v2 chỉ lưu tham khảo trên nhánh `art/ashen-wilderness-env-b02` (commit `63340473`, không merge).

**Character sheet — N5 lô 1, nhánh Hộ Vệ (bổ sung 2026-11-29)**

> **Nguồn**: chủ dự án trả lời trong phiên Claude Code ngày 2026-11-29: "cho cả nam nữ ở mỗi class" (G1, trước khi trang đề xuất xong); sau khi xem trang đề xuất N5 lô 1 (Antigravity soạn, Claude reviewer kiểm 3 vòng): "Theo gợi ý của agent"; Claude hỏi lại riêng ba câu 🛑 làm đổi điều đã chốt (G2-A, DK1-A, DK2-A), chủ dự án chọn "Xác nhận cả 3"; sau đó được hỏi có ghi khối này vào DECISIONS §13 không, chủ dự án chọn "Ghi vào DECISIONS §13". Nội dung canon: `design/narrative/characters/{vanguard,templar,berserker,swordmaster,dragon-knight,void-blade}.md`.

- **Giới tính (16 class)**: mỗi class có **cả bản nam và bản nữ**. Chi phí sprite nhân vật tăng khoảng +21,6% đến +98,6% tùy mức dùng chung giữa nam và nữ (mức dùng chung chưa chốt; ước tính trong trang đề xuất N5 lô 1); Vanguard nữ có mào cần chủ dự án duyệt thẩm mỹ như bản nam (khối N2 ở trên). Dữ liệu nhân vật (backend, C++) cần trường giới tính — việc code riêng.
- **Kiểu thân và chiều cao (G2-A)**: 3 kiểu thân (Nặng / Nhanh nhẹn / Cân đối–Áo choàng), chiều cao nam/nữ theo nhóm trong biên 75 ± 4 px, eo giữ `Y=80`. Số chiều cao của 6 class nhánh Hộ Vệ chốt từ 2026-11-29; các nhánh khác vẫn là số tạm trong câu "số từng nhóm khác Vanguard là tạm, duyệt ở N5" của khối N2 ở trên, chờ N5 các lô sau. Vị trí socket mào (64,40) trong `design/art/pixel-asset-specifications.md` §0 trở thành dữ liệu theo nhóm và giới; test `PACharacterVisualIdentityTests.cpp:36` và code còn dùng (64,40) cố định sẽ sửa ở việc code riêng.
- **Bộ mục character sheet (G3-A)**: một file mỗi class trong `design/narrative/characters/`, hai phần Narrative + Art Spec (có bản nam và bản nữ); thay cho mẫu `.claude/docs/templates/narrative-character-sheet.md` không tồn tại.
- **Vanguard**: giữ hướng "Iron Bastion" và thông số GDD, diễn giải độ cơ động bằng giáp khớp động (V1-A); cựu lính tuyến đầu The Beacon League (V2-A); mào bờm lông ngựa gọn 5–6 px màu đỏ gỉ trầm `#A23D37`/`#762C32`/`#4C2429` (V3-A); giữ trọng tâm 60/40 như design sheet đã duyệt, là ngoại lệ có chủ đích (V4-A); giữ dấu thập trên khiên, định nghĩa là nẹp chữ thập gia cố của đội tiên phong Liên Minh (V5-A). Tabard navy "Worn Azure" giữ nguyên.
- **Màu đỏ PK (C6-A)**: giữ nguyên luật cách ly `#9E1A1A` ở `design/gdd/itemization.md:595`, không ngoại lệ; ramp nhân vật không dùng `#9E1A1A`, `#EB3C3C`, `#B41E1E`.
- **Dragon Knight**: không tạo loài rồng; "Long/Wyrm" là tên dân gian cho đại thú biến dị vì mảnh thần (DK1-A, `Provisional`; N6 phải chỉnh mô tả Verdant Wyrm và vật phẩm "rồng/cánh"); người vượt phép thử Hỏa Long Lãnh Chúa, đội crest sừng thép làm biểu tượng, **không rèn bộ phận boss** (DK2-A; ranh giới N6 và khối bộ phận boss ở trên giữ nguyên).
- **Vũ khí (C7-A)**: GDD sửa cho khớp §7: Dragon Knight chỉ `2H.Polearm`, Templar `1H.Mace`, Berserker chỉ Đại Đao `2H.Heavy` (không mở lại §7 dòng Berserker `:120`).
- **Giáp (C10-A)**: Swordmaster và Void Blade thuộc nhóm Hạng Vừa (`Medium Leather`) trong `design/gdd/itemization.md`.
- **Từ vựng (C4-A)**: sửa từ lệch tông của 6 class nhánh Hộ Vệ ngay trong N5; kỹ năng "Judgement Cut" đổi tên **Rift Sever** (VB3-A, tránh trùng IP).
- **Asset cũ (C9-B)**: 4 file paperdoll nữ `T_Hero_Female_Female_*` giữ ở khu legacy để tham khảo (không xóa, không nạp runtime); bộ mới làm theo N5 + G1. Tabard đỏ `CrimsonSash` và khiên Heater làm lại đúng Worn Azure + khiên vuông ở Giai đoạn 4 (C5-A).
- Code, script, story và test còn theo thiết kế cũ (socket mào, DisplayName "Khí Công (Monk)" → "Tín Đồ (Faith)", comment vũ khí, trường giới tính, đủ 16 class trong enum/script) sửa ở một đầu việc code riêng; danh sách ở mục Contradictions Check của từng sheet.

**UI/HUD — hướng thiết kế (bổ sung 2026-11-29)**

> **Nguồn**: chủ dự án trả lời ngày 2026-11-29 sau khi xem trang `Art_Gallery/ui_direction_review.html` (PR #89; Antigravity soạn, Claude reviewer kiểm 3 vòng). Trong phiên Claude Code chính: "Theo gợi ý" cho câu hỏi "Chốt UI theo gợi ý (kể cả các mục 🛑)?"; qua hộp chọn Q4 = "Đỏ pha vàng riêng (Recommended)", Q8 = "4 mục, không dừng game (Recommended)". Trực tiếp trong phiên làm trang: "Theo gợi ý agent"; màu FCT đòn thường = "#E8ECEB trắng xương (Recommended)", FCT Posture = "#E6A122 vàng kim (Recommended)", font OFL = "Duyệt đóng gói"; phím kết liễu = "Theo GDD: Tấn công / G (Recommended)" (thay phần "Space ngữ cảnh" của Q5 đã chọn ở phiên chính); Safe Zone = "Chỉ giữ viền vàng (Recommended)". Câu trả lời nguyên văn, bảng lựa chọn và kiểm tra phím: `production/plans/ui-direction-owner-choices-2026-11-29.md`. Bản kiểm kê: `design/ux/ui-inventory-2026-11-29.md`.

- **Khung A**: sắt rèn vát góc 45° (`art-bible.md:70`), nền `#1A1715`, viền đồng cổ `#C89B3C` (`interaction-patterns.md:52-60`); khung Material SDF/9-slice, icon pixel 32×32 khóa hệ số phóng nguyên lần.
- **Font A**: Cormorant Garamond (tiêu đề) + Be Vietnam Pro (chữ thường) + Barlow Condensed (số). Font OFL, không phải CC0; chủ dự án **duyệt đóng gói** vào `Content/`, ghi `THIRD_PARTY_ASSETS.md` trong PR thêm font.
- **Màu A**: không thêm mã mới, chỉ dùng mã đã có trong `art-bible.md`, `combat-hud.md`, `interaction-patterns.md`; ngoại lệ có chủ đích là mã Mythic ở dòng Q4 bên dưới. Khung độ hiếm vẫn theo `inventory-system.md` §1 (khối "Thẩm mỹ & asset" ở trên).
- **Bố cục B (🛑, chủ dự án chấp nhận)**: boss ở đỉnh giữa; cụm người chơi ở góc dưới trái, Action Deck 4 ô + Quickbar 4 ô đặt ngang cạnh phải các thanh; cụm rộng khoảng 560–600 px @1080p, thay giới hạn `400×160px` ở `combat-hud.md:47`.
- **Màu thanh (Q1, 🛑 chấp nhận)**: Thể lực `#1ED5C6`, Mana `#205FC4`, Posture boss `#E6A122`, Posture người chơi `#B0B4BC`; Ghost Bar amber `#D49B2A` thay "đỏ sẫm" ở `combat-hud.md:48`.
- **FCT (Q2)**: giữ crit phóng 1.5×, tồn tại 0.60 s theo `combat-hud.md` và code; crit `#FFD700`; đòn thường `#E8ECEB`; Posture `#E6A122` (giữ "vàng kim" của `combat-hud.md:61`).
- **Màu đỏ trên UI người chơi (Q3, 🛑 chấp nhận)**: HP người chơi `#C42021`; nút Destructive viền `#A82424`, chữ `#FF6B6B`; tâm ngắm kết liễu và gạch chéo bộ phận gãy dùng hổ phách `#E6A122` thay "đỏ" ở `combat-hud.md:44,57`. Luật cách ly `#9E1A1A`/`#EF4444` (`itemization.md:595`, khối N5 ở trên) giữ nguyên.
- **Mythic (Q4, 🛑 chấp nhận, chạm sắc độ ở §5)**: giữ tên "Đỏ ánh kim" nhưng dùng một mã đỏ pha vàng riêng, tách khỏi `#9E1A1A`/`#EF4444`, không có cột sáng đỏ ngoài sàn đấu. Mã hex chốt khi chủ dự án duyệt lô art UI. Các mục khác của §5 không đổi.
- **Phím và bán kính (Q5)**: Tương tác NPC = **G**; bán kính tương tác **300 cm** (khớp mục "Thông số thiết kế" ở trên; `interaction-patterns.md:101` phải sửa từ 250 cm). Kết liễu giữ quy tắc GDD: đứng trong 250 cm cạnh mục tiêu vỡ thế và bấm phím **Tấn công** hoặc **Tương tác** (G) (`stagger-system.md:45`). **Space luôn là lướt né.** Phím tay cầm chưa chốt.
- **Ký hiệu độ hiếm (Q6)**: Common ●, Uncommon ◆, Rare ▲, Epic ⬟, Legendary ★ (`itemization.md:660-664`); `accessibility-requirements.md:57` sửa cho khớp.
- **HUD boss và Posture (Q7)**: HUD boss đọc danh sách bộ phận theo dữ liệu từng boss, tối đa 4 ô; danh sách bộ phận vẫn chốt ở N6 (🛑 `ROADMAP.md:175`), không chốt cứng theo Stone Golem. Thêm thanh Posture mảnh cho người chơi, tự mờ khi bằng 0. Pool FCT giữ `MaxPoolSize = 50`.
- **Menu Hệ Thống (Q8)**: bấm [ESC] ngoài giao tranh khi không có modal mở → Tiếp tục / Cài đặt & Trợ năng / Đổi nhân vật / Đăng xuất; thế giới online không dừng. Safe Zone chỉ hiện viền vàng báo miễn sát thương; bỏ phần tạm dừng game khi chơi một mình ở `accessibility-requirements.md:123`.
- **Màn tạo/chọn nhân vật: chưa chốt.** Cùng ngày chủ dự án đề xuất luồng chọn nghề mới (không chọn nghề khi tạo nhân vật), sẽ ghi ở một PR tài liệu riêng (nhánh `docs/class-choice-quest-flow`); khối này không chốt thiết kế màn đó.
- GDD (`combat-hud.md`, `interaction-patterns.md`, `art-bible.md`, `merchant-economy.md:180`, `attributes-system.md:169`, `multiplayer-coop.md:262`, `accessibility-requirements.md`) sửa ở một đầu việc tài liệu riêng; CommonUI + HUD thật, đổi binding, Menu Hệ Thống và art UI theo lô là các đầu việc riêng (danh sách ở file nguồn, mục 5).

**Chọn nghề qua nhiệm vụ sau phần mở đầu (bổ sung 2026-11-29)**

> **Nguồn**: chủ dự án đề xuất trong phiên Claude Code ngày 2026-11-29, nguyên văn: "tôi mới nghĩ ra 1 cách mới, khi mới bắt đầu người chơi không cần chọn chức nghiệp, sau khi tạo nhân vật vào game trải nghiệm 1 số nhiệm vụ thì mới làm nhiệm vụ chọn nghề"; rồi trả lời hộp chọn: "Bộ cơ bản chung", "Mỗi nghề một nhiệm vụ", "Ngắn ~15–20 phút", "chọn nghè chỉ là bước gameplay, không thêm ý nghĩa cốt truyện"; về tia lửa của vị thần (world bible N3): "Giữ nguyên"; ghi vào DECISIONS và sửa GDD: "Ghi và sửa GDD (Recommended)".

- **Tạo nhân vật không chọn nghề**: màn tạo nhân vật chỉ gồm tên, giới tính (nam/nữ — khối N5 lô 1) và ngoại hình. Thay quy định "4 class cơ bản mở khóa miễn phí ngay từ màn hình tạo nhân vật" ở `design/gdd/foundational-classes.md:42` và màn chọn 1 trong 4 class ở `:405-406`.
- **Phần mở đầu ~15–20 phút** (khoảng cấp 3–5, số chốt khi cân bằng): nhân vật chiến đấu bằng **bộ cơ bản chung** — một vũ khí thô, đánh thường và lướt né, không có kỹ năng class.
- **Chọn nghề**: mỗi class T1 (Vanguard, Ranger, Arcanist, Acolyte) có **một nhiệm vụ thử thách riêng**; hoàn thành nhiệm vụ nào thì nhận class đó làm class đầu tiên. Đây chỉ là bước gameplay, không thêm ý nghĩa cốt truyện; cốt truyện tia lửa của vị thần (khối N3) giữ nguyên.
- Các luật class khác không đổi (đổi class chỉ tại Tòa Thành, cây chuyển chức §2, class chính/phụ §3).
- GDD chưa có hệ thống nhiệm vụ: nội dung nhiệm vụ mở đầu, nhiệm vụ thử thách từng class, bộ cơ bản chung (vũ khí, chỉ số) và số cấp cần một GDD mới, đưa chủ dự án duyệt. Code (màn chọn nhân vật `PACharacterSelectTypes`, pawn khởi đầu, lưu class) sửa ở đầu việc code riêng.
- **3 class T1 còn lại (bổ sung 2026-11-30)**: nhiệm vụ thử thách chỉ dùng để nhận class đầu tiên; sau đó người chơi đổi tự do sang 3 class T1 còn lại tại Tòa Thành như luật hiện có (`design/gdd/foundational-classes.md:164`, `:295-297`). Chủ dự án trả lời hộp chọn ngày 2026-11-30, nguyên văn: "Đổi tự do như cũ (Recommended)".

**Lô Ashen Wilderness ASH-B03 — duyệt lô và dung nham (bổ sung 2026-11-30)**

> **Nguồn**: chủ dự án xem trang duyệt lô ASH-B03 (Codex làm theo `design/art/pixel-art-asset-standard.md`) trong phiên Claude Code. Ngày 2026-11-29: "những cái khác ổn nhưng còn dung nham nhìn xấu xấu kiểu gì đó"; chọn kiểu dung nham "C" trong 3 ứng viên; ngày 2026-11-30 bấm "Cần sửa thêm" và tả bằng tiếng Anh: dung nham phải là chất lỏng nóng chảy sáng, chiếm ưu thế, lõi vàng cam, kênh cam đỏ, chỉ ít vỏ nguội sát bờ, có bọt và gợi chuyển động, ánh cam hắt lên đất đá xung quanh, tránh mảng đá đen/mặt tối/đá bazan nứt. Hộp chọn cùng ngày: "Thêm 3 màu (Recommended)", "Đèn trong UE (Recommended)", "Tile động vài khung", "Giữ tile nhìn từ trên (Recommended)"; sau khi xem bản v3: "Duyệt cả hai" (bộ dung nham v3 và cách đặt tên khung `_F01`–`_F04`). 54 tile đất cháy xém được sửa sau ngày 2026-11-29 để bỏ một vệt nứt dọc thẳng hàng khi ghép (ảnh trước/sau gửi cùng lượt dung nham kiểu C); chủ dự án duyệt riêng bản đã sửa ngày 2026-11-30: "Duyệt bản đã sửa (Recommended)".

- **Duyệt lô ASH-B03**: tile mặt đất (tro, đất cháy xém — bản đã bỏ vệt nứt, đường bazan, dung nham, các bộ Wang) và asset đứng của lô; dung nham dùng bản v3 (nóng chảy, 4 khung). Kiểu dung nham v1 và kiểu C (v2) bị loại, lưu ngoài repo (`D:\Projects\art_ashen_b03\Rejected\`).
- **Bảng màu Ashen thêm dải dung nham**: `#6E2A1E`, `#E8823A`, `#FFE6A0`, cùng `#CE5D3E` và `#FFC45C` thành dải 5 màu nóng; với dung nham, `#FFC45C` không còn giới hạn ở điểm nóng nhỏ. Không dùng đỏ thẫm (`#9E1A1A`, `#EF4444`, `#EB3C3C`, `#B41E1E`) theo luật cách ly `design/gdd/itemization.md:595`. Ghi ở `design/art/approved-samples/ashen/palette-ash.json` (`lava_ramp`); với dung nham, điều này thay giới hạn "`#FFC45C` vàng ember cho điểm nóng dung nham" ở `:313`. Các tài liệu art còn ghi giới hạn cũ (`design/art/pixel-art-asset-standard.md`, `design/art/pixel-asset-specifications.md:56`, `design/art/approved-samples/ashen/README.md:15`) đồng bộ ở một đầu việc tài liệu riêng.
- **Ánh sáng quanh dung nham**: không vẽ sẵn quầng sáng vào tile hay prop (giữ luật không bake glow của chuẩn); ánh cam hắt lên đất đá và nhân vật làm bằng đèn trong UE khi đặt dung nham lên map.
- **Tile động**: mỗi tile dung nham (nền, biến thể, bộ Wang tro↔dung nham) có 4 khung lặp liền, phát bằng PaperFlipbook trong UE. Thông số kỹ thuật đi kèm bản v3 đã duyệt (theo brief của Claude, không phải câu trả lời riêng của chủ dự án): 180 ms/khung; phần tro và gờ vỏ của tile viền giữ nguyên qua các khung.
- **Góc vẽ**: tile mặt đất vẫn vẽ thẳng từ trên xuống 64×64 (không đổi luật camera ở khối "Chuẩn pixel art").
- **Đặt tên khung**: tile dung nham động thêm hậu tố `_F01`…`_F04` sau tên (ví dụ `MA_TILE_ASH_LAVA_A_F01`, `MA_TILE_ASH_ASHLAVA_M0110_F03`).
- Chưa kiểm: không asset nào của lô (tile và asset đứng) có lượt chỉnh tay hay validate trong Aseprite (MCP mở file cần quyền mà phiên Codex tắt; extension mất kết nối khi làm dung nham v3).

**Hướng màu art theo từng vùng, bỏ tông u tối chung (bổ sung 2026-11-30)**

> **Nguồn**: chủ dự án trong phiên Claude Code ngày 2026-11-30, khi bàn game tham khảo, nguyên văn: "cũng không phải dark fantasy mà màu sắc tuỳ theo map môi trường chứ không mang tông màu u tối như các game tận thế chiến tranh như sekiro hay dark souls". Hộp chọn cùng ngày: hướng màu = "Màu theo từng vùng (Recommended)" (câu hỏi gắn 🛑 vì đổi khối "Chuẩn pixel art cho asset môi trường — v1.0" ở trên); cốt truyện = "Giữ cốt truyện (Recommended)"; cách ghi = "Ghi DECISIONS + sửa tài liệu (Recommended)".

- **Hướng hình ảnh**: không còn tông u tối, trầm chung cho mọi asset. Màu sắc theo môi trường của từng vùng: Verdant Frontier tươi sáng (như lô B01 đã duyệt), Ashen Wilderness xám tro và dung nham (lô ASH-B03), Forbidden Sanctum giữ hướng lạnh/tím đang đề xuất; bảng màu từng vùng vẫn chốt khi chủ dự án duyệt mẫu của vùng đó. Thay câu "Tông u tối, trầm…" và nhãn "Dark Fantasy · Ruined World" của chuẩn pixel art đối với phần hình ảnh.
- **Giữ nguyên**: camera, ánh sáng trên-trái, luật pixel/cluster, cổng 15 mục, kích thước, tên asset, bảng màu Ashen đã chốt và mọi asset đã duyệt.
- **Cốt truyện không đổi**: world bible N3 (tông "u tối có phẩm giá" ở khối Narrative phía trên), N4, N5 giữ nguyên; thay đổi này chỉ áp cho màu sắc hình ảnh.
- Các tài liệu còn ghi hướng hình ảnh u tối/dark fantasy (chuẩn pixel art, art bible, spec pixel, GDD có câu thể loại) sửa ở cùng đầu việc này; danh sách ở PROGRESS.
- **Ba điểm làm rõ (cùng ngày, hộp chọn)**: Dark Souls trong danh sách tham khảo art — "Giữ, chỉ học cảm giác đánh (Recommended)" (chỉ học trọng lượng đòn đánh và giáp thép, không lấy tông màu); đấu trường Boss — "Theo màu vùng (Recommended)" (lấy màu vùng nó nằm, tối hơn một chút để boss nổi bật; vùng Hư Không giữ tông tím tối); màn đăng nhập — "Theo khung UI A (Recommended)" (khung sắt rèn + viền đồng cổ của khối "UI/HUD — hướng thiết kế", nền là cảnh một vùng trong game).

**Chạy thử vào thẳng game; nhân vật chờ art mới (bổ sung 2026-11-30)**

> **Nguồn**: chủ dự án trong phiên Claude Code ngày 2026-11-30: "chưa bỏ cái login nữa hả login vào là nó lag treo không làm gì được", rồi "đã vẽ asset nhân vật đâu mà có nhân vật?". Claude kiểm và báo: game không treo; flipbook nhân vật `FB_Vanguard_Idle` và Boss `FB_Golem_Idle` đều có 0 khung hình nên vào game không thấy gì để điều khiển (lỗi có sẵn trên main). Hộp chọn: nhân vật = "Chờ vẽ nhân vật mới"; đăng nhập = "Bỏ qua khi chạy thử (Recommended)".

- **Bản chạy thử (không phải Shipping), chạy game độc lập `-game`**: tự đăng nhập Fast Playtest và vào thẳng map với class mặc định, không hiện màn đăng nhập và chọn nhân vật; thêm `-ShowLogin` để test lại màn đăng nhập. PIE, automation và bản Shipping giữ luồng đăng nhập như `design/gdd/authentication-account-system.md`.
- **Nhân vật**: chủ dự án chọn "Chờ vẽ nhân vật mới" thay cho hai phương án được đưa ra cùng câu hỏi ("Gắn bộ mẫu Vanguard GĐ3" và "Tạm dùng sprite cũ"); flipbook proxy rỗng `/Game/Art/Characters/Vanguard/flipbooks/FB_Vanguard_Idle` và `/Game/Art/Characters/Boss/flipbooks/FB_Golem_Idle` giữ nguyên. Mục 🛑 chơi thử với art GĐ3 (`production/ROADMAP.md:104`) không đổi.

**Camera FOV 30° (bổ sung 2026-11-30)**

> **Nguồn**: chủ dự án muốn môi trường đẹp gần Albion Online nhưng chọn "Giữ pixel art, nâng cấp (Recommended)". Claude chỉ ra FOV 90° làm pixel art méo (xa nhỏ gần to, hàng rào hở khớp, ô đất lộ rõ). Hộp chọn (gắn 🛑 vì đổi dòng "FOV camera: 90°" ở mục "Cảm giác chơi" phía trên): "FOV hẹp ~30°, cần xa hơn (Recommended)".

- **`FieldOfView` = 30°**, phối cảnh Perspective; **`TargetArmLength` = 5225 cm** (= 1400 / tan 15°, giữ bề rộng ngang của khung nhìn tại vị trí nhân vật; phần mặt đất thấy được phía trên màn hình ngắn lại, phía dưới dài ra). Pitch −45°, Yaw 45° không đổi. Áp cho camera gameplay (`FollowCamera` của nhân vật); camera màn đăng nhập/chọn nhân vật không đổi. Thay dòng "FOV camera: 90°" ở mục "Cảm giác chơi".
- Code: `PAIsometricMovementMath.h` (`kDefaultCameraFieldOfView`, `kDefaultTargetArmLength`), `PABaseCharacter.cpp` đặt FOV tường minh; test camera cập nhật theo. GDD `isometric-controller.md` sửa tại chỗ.
- **Cự ly camera giữ 5225 cm (cùng ngày)**: Claude báo mặt đất thấy được phía trên màn hình (16:9) giảm từ ~25 m xuống ~13 m, tầm cung 12–16 m có thể vượt mép trên, và đưa phương án kéo xa 6400 cm (thấy ~16 m, mọi thứ nhỏ ~18%). Chủ dự án chọn "Giữ 5225 cm".

**Nhân vật test: đi bộ mặc định, giữ Shift để chạy; art nhân vật vẽ mới bằng agent-sprite-forge (bổ sung 2026-11-30)**

> **Nguồn**: chủ dự án: "phải cho t 1 nhân vật để test luôn chứ không có nhân vật cho có cái map không thì làm được gì", rồi trả lời hộp chọn: nhân vật "phải điều khiển được, đi, chạy, đánh các đòn đánh cơ bản, nếu có chức nghiệp thì có luôn các kỹ năng chức nghiệp để test sơ bộ". Hỏi tiếp: hình chọn "Sheet Vanguard 22 khung (Recommended)"; kỹ năng chọn "Cả 3 class Vanguard/Ranger/Arcanist"; nút đi bộ trả lời "sao lại giữ shift để đi bộ chứ bình thường bay à?" (Claude hiểu là: bình thường đi bộ, giữ Shift để chạy). Sau đó chủ dự án gửi `https://github.com/0x0funky/agent-sprite-forge` và viết "không dùng skill này vẽ lại assets model charactors với npcs mà dùng cái legacy xấu vc là sao"; hộp chọn tiếp: đường video trả lời "tại sao phải dùng grok? codex làm được hết mà? khong thì m làm thay cho grok?", lô đầu "3 class + NPC làng (Recommended)", hình tạm "Bỏ hình cũ, chờ art mới".

- **Đi bộ / chạy**: người chơi mặc định đi bộ ở 45% tốc độ class (`UPAIsometricMovementMath::kWalkSpeedMultiplier`, số tạm chờ cân bằng; 234–257 cm/s với 3 class T1, dưới ngưỡng hoạt ảnh chạy 280 cm/s); giữ Shift (tay cầm: nhấn giữ cần trái) để chạy đủ tốc độ class. Cờ `bIsWalking` replicated, client sở hữu gửi `Server_SetWalking`; AI và Boss không gọi nên luôn đủ tốc độ. GDD `isometric-controller.md` ghi chú tại chỗ.
- **Hình nhân vật**: không dùng sheet Vanguard legacy 22 khung (chủ dự án bỏ ở hộp chọn cuối). Code chọn flipbook theo trạng thái (Idle/Walk/Run/Attack1/Dash/Hurt/Death, tên proxy `FB_Vanguard_*`) và chỉ bật khi Idle có khung hình; các flipbook proxy vẫn rỗng nên nhân vật chưa hiện cho tới khi lô art mới được duyệt và nhập vào cùng tên. Mục 🛑 chơi thử với art GĐ3 (`production/ROADMAP.md:104`) không đổi.
- **Art nhân vật và NPC vẽ mới bằng agent-sprite-forge** (MIT, `https://github.com/0x0funky/agent-sprite-forge`) chạy trong Codex, route Codex `image_gen` của chủ dự án (không Grok, không API trả phí): ảnh gốc trước, động tác làm từ ảnh gốc đã chọn bằng các tư thế vẽ riêng (không có clip ảnh→video). Asset AI nên vẫn duyệt theo lô trên trang xem trước. Lô đầu: Vanguard, Ranger, Arcanist (Ranger theo phương án khuyên dùng RG2-A/RG3-A của N5 lô 2 khi chủ dự án chưa chốt) và 4 NPC làng theo vai trò (không đặt tên riêng).
- **Kỹ năng class**: chủ dự án muốn có kỹ năng khởi đầu của cả 3 class T1 (Vanguard, Ranger, Arcanist) theo `design/gdd/foundational-classes.md` để test sơ bộ. Việc này chưa có trong ROADMAP; thêm dòng ROADMAP và làm ở PR riêng (cùng việc chuyển đòn Finisher đang gắn E/chuột phải về nhịp 3 combo chuột trái theo `combat-system.md`).
