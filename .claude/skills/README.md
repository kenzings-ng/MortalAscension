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

Mỗi `SKILL.md` được chèn một khối "Project Ascendant note" ngay sau phần frontmatter, đánh dấu bằng `<!-- project-ascendant-note -->`:

- Khi skill mâu thuẫn với `CLAUDE.md`, `production/DECISIONS.md`, `production/ROADMAP.md`, `.claude/docs/` hoặc GDD trong `design/`, các file đó được ưu tiên. Skill không được dùng để tạo thuật ngữ, tiền tệ, thang độ hiếm hay hệ thống mới ngoài GDD.
- Năm skill Unreal có hướng dẫn chạy test (`unreal-cpp-gameplay`, `unreal-blueprints`, `unreal-enhanced-input`, `unreal-behavior-trees`, `unreal-niagara`) có thêm ghi chú: không dùng `-ExecCmds="...;Quit"`, vì lệnh này làm test thoát sớm (`production/PROGRESS.md` §1). Thay vào đó dùng `Tools/QA/run_headless_tests.sh --ue`.

Ngoài khối ghi chú trên, nội dung còn lại giữ nguyên bản gốc. Các file `references/` không sửa.

## Không lấy và lý do

- `create-game-assets`: hướng dẫn tạo asset, kèm script Python. Quy trình asset của dự án đã chốt riêng (chỉ CC0 được tự thêm; asset AI duyệt theo lô; chuẩn ở `design/art/pixel-art-asset-standard.md`).
- `save-systems`: ví dụ viết bằng Godot và Python; lưu dữ liệu của dự án đi qua backend `Services/` và Postgres.
- `rpg`, `roguelike` và các skill thể loại khác: có công thức chỉ số, XP, vật phẩm riêng, dễ dẫn agent tự tạo hệ thống ngoài GDD.
- `game-docs`: mẫu GDD một trang, khác cấu trúc GDD và validator hiện có.
- Skill của engine khác (Godot, Unity, web, Roblox, …) và skill `router`: không dùng cho UE 5.8.

## Những phần chưa có skill

Repo gốc không có skill cho GAS, Iris replication, test replication 1 server + 2 client, Paper2D/PaperZD, Spine 4.3, autotile Wang corner và backend. Các phần này vẫn theo `production/DECISIONS.md` và tài liệu trong `docs/`.

## Cập nhật

1. Chép bản mới của từng skill từ repo gốc (ghi commit mới vào mục "Nguồn").
2. Chèn lại khối "Project Ascendant note" (giữ nguyên nội dung ở mục "Thay đổi so với bản gốc").
3. `.claude/` nằm trong `.gitignore`, nên file mới phải thêm bằng `git add -f`. File đã được theo dõi thì sửa và commit như bình thường.
