# Skill dùng chung cho agent (`.claude/skills/`)

Thư mục này chứa skill (file `SKILL.md`) mà Claude Code nạp khi việc đang làm khớp với mô tả của skill.

## Nguồn

- Repo gốc: https://github.com/gamedev-skills/awesome-gamedev-agent-skills
- Commit đã lấy: `93d39af1870675611f2542b4aa417cd42b2314a0` (2026-11-30)
- License: Apache-2.0. Bản gốc ở `LICENSE-awesome-gamedev-agent-skills` và `NOTICE-awesome-gamedev-agent-skills` trong thư mục này.

## Các skill đã lấy (9)

| Skill | Đường dẫn trong repo gốc | Dùng cho |
| :--- | :--- | :--- |
| `unreal-cpp-gameplay` | `skills/unreal/unreal-cpp-gameplay` | C++ gameplay, UCLASS/UPROPERTY, GC, Build.cs |
| `unreal-blueprints` | `skills/unreal/unreal-blueprints` | Blueprint, Interface, Event Dispatcher |
| `unreal-enhanced-input` | `skills/unreal/unreal-enhanced-input` | Input Action, Mapping Context |
| `unreal-behavior-trees` | `skills/unreal/unreal-behavior-trees` | AI quái: Behavior Tree, EQS, StateTree |
| `unreal-niagara` | `skills/unreal/unreal-niagara` | VFX Niagara |
| `unreal-packaging` | `skills/unreal/unreal-packaging` | Cook, đóng gói, RunUAT |
| `game-feel` | `skills/disciplines/game-feel` | hit-stop, rung màn hình, knockback |
| `game-ai` | `skills/disciplines/game-ai` | chọn FSM/BT/utility, perception, pathfinding |
| `performance-optimization` | `skills/disciplines/performance-optimization` | đo và xử lý FPS, giật khung hình |

## Thay đổi so với bản gốc

Mỗi `SKILL.md` được chèn một khối "Project Ascendant note" ngay sau phần frontmatter, nằm giữa `<!-- project-ascendant-note -->` và `<!-- /project-ascendant-note -->`. Nội dung khối:

- **Cả 9 skill**: khi skill mâu thuẫn với `CLAUDE.md`, `production/DECISIONS.md`, `production/ROADMAP.md`, ADR trong `docs/architecture/` hoặc GDD trong `design/`, các file đó được ưu tiên; không tạo thuật ngữ, tiền tệ, thang độ hiếm hay hệ thống mới ngoài GDD; không nâng engine (phiên bản ghim ở `docs/engine-reference/unreal/VERSION.md`), không sửa CI, `Config/*.ini` hay quy trình build ngoài phạm vi task; skill liên quan không có trong thư mục này là chưa cài.
- **6 skill Unreal**: mạng server-authoritative trên Dedicated Server, Iris, chỉ số qua AttributeSet của GAS (Mixed cho người chơi, Minimal cho quái/boss) theo DECISIONS §11, ADR-0001, ADR-0002.
- **5 skill Unreal có hướng dẫn test** (`unreal-cpp-gameplay`, `unreal-blueprints`, `unreal-enhanced-input`, `unreal-behavior-trees`, `unreal-niagara`): vị trí và cách đặt tên test `ProjectAscendant.[System].[Feature]` (`Tests/README.md`); chạy bằng `Tools/QA/run_headless_tests.sh --ue` (có `--filter=`, cần `UE_EDITOR_PATH` trên Windows); thay đổi gameplay/combat cần thêm `--net-replication` (1 server + 2 client); test cần renderer không chạy được với `-nullrhi` của script, phải ghi "chưa chạy" chứ không ghi PASS.
- **Riêng**: `unreal-niagara` thêm quy định art và license asset; `unreal-packaging` ghi rằng dự án chưa có target Server và skill không nói về đóng gói server; `game-feel` dùng số liệu trong GDD, mọi thay đổi cảm giác chơi phải chờ chủ dự án duyệt; `performance-optimization` ghi rõ `perf_profile_paper2d_batches.py` chỉ là ước tính (không phải số đo) và số của `run_insights_combat_profile.py` là số đo trong editor.

Ngoài khối ghi chú trên, nội dung còn lại giữ nguyên bản gốc. Các file `references/` không sửa.

Đây là công cụ cho agent, không đóng gói vào game, nên không ghi vào `THIRD_PARTY_ASSETS.md` (sổ đó dành cho asset của game).

## Không lấy và lý do

Mọi skill khác của repo gốc đều không lấy. Một số nhóm đáng chú ý:

- `create-game-assets`: hướng dẫn tạo asset, kèm script Python. Quy trình asset của dự án đã chốt riêng (chỉ CC0 được tự thêm; asset AI duyệt theo lô; chuẩn ở `design/art/pixel-art-asset-standard.md`).
- `save-systems`: ví dụ viết bằng Godot và Python; lưu dữ liệu của dự án đi qua backend `Services/` và Postgres.
- Skill thể loại (`rpg`, `roguelike`, …): có công thức chỉ số, XP, vật phẩm riêng, dễ dẫn agent tự tạo hệ thống ngoài GDD.
- `game-docs`: mẫu GDD một trang, khác cấu trúc GDD và validator hiện có. Các workflow khác (`game-jam`, `prototype-fast`, `steam-publish`, `itch-publish`) chưa cần ở giai đoạn này.
- Các discipline còn lại (`ai-behavior-trees-utility-ai`, `audio-design`, `camera-systems`, `dialogue-systems`, `game-ui-ux`, `input-systems`, `level-design`, `physics-tuning`, `procedural-gen`, `shader-programming`): chưa lấy để giữ danh sách skill gọn; có thể thêm sau nếu một đầu việc cần.
- Skill của engine khác (Godot, Unity, web, Roblox, …) và skill `router`: không dùng cho UE 5.8.

## Những phần chưa có skill

Repo gốc không có skill cho GAS, Iris replication, test replication 1 server + 2 client, Paper2D/PaperZD, Spine 4.3, autotile Wang corner, đóng gói Dedicated Server và backend. Các phần này vẫn theo `production/DECISIONS.md` và tài liệu trong `docs/`.

## Cập nhật

1. Chép bản mới của từng skill từ repo gốc (ghi commit mới vào mục "Nguồn").
2. Chèn lại khối "Project Ascendant note" với nội dung như mục "Thay đổi so với bản gốc".
3. `.claude/` nằm trong `.gitignore`, nên file mới phải thêm bằng `git add -f`. File đã được theo dõi thì sửa và commit như bình thường.
