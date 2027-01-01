# Kho ảnh cũ đã ngừng sử dụng

Ngày 2027-01-01, chủ dự án duyệt danh sách `DELETE` gồm toàn bộ 327 ảnh dưới `Art_Gallery/legacy/` tại commit `2d17e599`. Quyết định này cho phép ngoại lệ một lần với các ảnh `REWORK` ở [ROADMAP, Giai đoạn 4](../../production/ROADMAP.md). Các lô khác vẫn cần được duyệt riêng.

| Thư mục | Số ảnh đã xoá |
|---|---:|
| `armor/` | 8 |
| `characters/` | 182 |
| `environment/` | 3 |
| `misc/` | 63 |
| `ui/` | 1 |
| `weapons/` | 70 |
| **Tổng** | **307 PNG, 15 GIF, 5 JPG** |

Tên từng ảnh nằm trong [commit xoá ảnh](https://github.com/kenzings-ng/MortalAscension/commit/3505cb1f). Các đường dẫn nguồn cũ trong báo cáo và metadata chỉ ghi nhận xuất xứ. 16 gói Unreal, tệp atlas và JSON của Spine còn ở đây là dữ liệu lịch sử. Atlas thiếu trang ảnh nên không dùng để dựng lại rig hoặc nhập vào game.

## Khi vẽ hoặc xuất art

- Chọn mẫu đã được duyệt theo [quyết định mỹ thuật](../../production/DECISIONS.md) và [đặc tả pixel](../../design/art/pixel-asset-specifications.md). Với môi trường, xem [chuẩn môi trường](../../design/art/pixel-art-asset-standard.md) và [mẫu Ashen](../../design/art/approved-samples/ashen/README.md).
- Chạy `python Scripts/setup_art_gallery.py` để lập chỉ mục các trang duyệt hiện hành. Không dùng kho này làm moodboard, ảnh đầu vào hay nguồn nhập vào Unreal.
- Với `Tools/Aseprite/aseprite_export_pipeline.py`, chỉ rõ `--input` khi dùng `--weapons` hoặc `--armor`. Chế độ thư mục cho vũ khí đọc `*_32x32_native.png`. Nếu có ảnh `REWORK_REQUIRED`, lệnh trả mã 1. Ảnh đạt vẫn được xuất kèm metadata. Khi ảnh ở ổ đĩa khác trên Windows, metadata lưu đường dẫn tuyệt đối. Kiểm tra đường dẫn này trước khi chia sẻ.
- Các script tách Stone Golem trong `Tools/Spine/` yêu cầu `--master` trỏ đến PNG 1024×1024 đã duyệt có tư thế khớp mặt nạ. Kiểm tra lại các vùng cắt nếu đổi hình. Kích thước đúng chưa bảo đảm tư thế đúng.
