# Tone Guide — Mortal Ascension

> **Canon**: Established.
> **Người chơi thấy**: Không (tài liệu nội bộ cho người viết và người vẽ).
> **Nguồn quyết định**: chủ dự án chọn qua hộp chọn trong terminal ngày 2026-11-11 (ROADMAP Giai đoạn N, mục N3): tông **"U tối có phẩm giá"** (`10A`); lượt hỏi thứ hai cùng ngày: từ vựng **"Giữ cái có tương đương trung cổ"** (`9C`), danh sách cấm (chỉ hai mục được chọn ở §5). Ghi tại `production/DECISIONS.md` §13 "World bible (N3)".
> **Đi cùng**: `world-bible.md` cùng thư mục.

## 1. Core Concept

U tối có phẩm giá (grim-heroic), cùng họ với các tham chiếu art đã duyệt (Dark Souls / Elden Ring, `design/art/vanguard-mood-board.md` §1.2). Thế giới đang chết, con người thì chưa.

## 2. Rules (năm nguyên tắc)

1. **Thế giới đang chết, con người thì chưa.** Ánh sáng ấm chỉ có ở Tòa Thành và quanh người (`design/art/art-bible.md` §2); hoang dã lạnh và u tối.
2. **Nói ít, để môi trường kể.** Tàn tích, xác Lãnh Chúa, chữ thần trên đá kể chuyện thay lời thoại dài.
3. **Mọi sức mạnh có giá.** Thần tính vay mượn luôn đi kèm mất mát (Tàn Trang cháy thành tro, Quặng Hư Không mang cơn đói).
4. **Không ai hoàn toàn đúng, trừ cơn đói của Hư Không là sai.** Liên Minh, phe dựng thần, Chợ Đen đều có lý lẽ.
5. **Hệ Thống được nói như luật tự nhiên, không như giao diện.** Các từ cấp độ, class, kỹ năng được dùng tự nhiên vì Hệ Thống là có thật trong thế giới.

## 3. Mức độ

- **U tối**: cao. Có chết chóc, tha hóa, thân xác biến dạng. Không máu me chi tiết (pixel art); không bạo lực tình dục; không hại trẻ em trên màn hình *(chủ dự án chọn 2026-11-11)*.
- **Hài hước**: hiếm, khô, đen; chỉ đến từ NPC, không phá không khí.
- **Độ tuổi nhắm tới**: chưa chốt (cần chủ dự án quyết khi chuẩn bị phát hành).

## 4. Từ vựng (theo lựa chọn `9C`)

**Giữ** (có tương đương trung cổ):
- **Tràng Hạt**: chuỗi hạt cầu nguyện.
- **Kiếm Tông** (**Order of the Bare Blade**, cập nhật N4, 2026-11-29): một dòng kiếm thuật, hội kiếm sĩ.

**Loại** khỏi văn bản trong game và mô tả thiết kế mới:
- Khí công, Chân Khí, các từ tiên hiệp.
- Plasma, vũ trụ, thiên hà, sao, "thực thể vũ trụ".

**Đổi mô tả, không đổi tên**:
- **Void Sovereign**: thực thể Hư Không (cơn đói từ xác thần), không phải thực thể vũ trụ.
- **Chronomancer**: thời gian gãy quanh xác thần (`world-bible.md` luật 10). Không lộ bánh răng hay máy móc (`production/qa/art-gate-criteria.md`). Địa điểm mở khóa: **Sandglass Spire** — tháp đồng hồ cát, đồng bộ vũ khí Đồng Hồ Cát của Chronomancer (cập nhật N4, 2026-11-29; chỉ tên tháp, việc có boss hay không và tên boss để N6).
- **Seraph**: cánh là ánh sáng của mảnh thần; chân chạm đất (DECISIONS §2).

Không đổi tên class nào (DECISIONS §2). Việc sửa từng chỗ trong GDD làm ở N5 (class) và các đầu việc sau; danh sách chỗ lệch tông ở `world-bible.md` mục 11.

## 5. Danh sách cấm

- Sci-fi, súng, máy móc cơ khí lạc thời, bánh răng lộ ra (`production/qa/art-gate-criteria.md`).
- Hình ảnh vũ trụ, sao, thiên hà, plasma.
- Meme, tiếng lóng hiện đại, tham chiếu văn hóa đại chúng trong văn bản trong game. Lưu ý: tên chiêu "Judgement Cut" (`game-concept.md:131`, `advanced-classes.md:63`) trùng tên chiêu của một tác phẩm khác — **đã xử lý ở N5 lô 1 (đổi thành `Rift Sever`, VB3-A, 2026-11-29)**.
- Thành ngữ không dịch được (`.claude/rules/narrative.md`).
- Sao chép mô típ đặc trưng của tác phẩm khác (ví dụ đống lửa nghỉ chân, "linh hồn" làm tiền tệ). *(Hai mục meme và mô típ tác phẩm khác: chủ dự án chọn 2026-11-11.)* Nét riêng của game: Hệ Thống là **chữ** của thần, người chơi là **mảnh của chính vị thần**.

Không cấm: từ ngữ meta ("server", "respawn"…) trong văn bản trong game. Mục này đã được đề xuất nhưng chủ dự án không chọn (2026-11-11).

## 6. Ngôn ngữ

- Tên riêng canon bằng tiếng Anh; diễn giải trong tài liệu bằng tiếng Việt; văn bản trong game qua localization (DECISIONS §13 "Ngôn ngữ tên gọi").
- Lời thoại tối đa 120 ký tự một dòng (`.claude/rules/narrative.md`).

## 7. History

Không áp dụng: tài liệu quy tắc viết, không có dòng thời gian. Lịch sử thế giới ở `world-bible.md` mục 3.

## 8. Connections

`world-bible.md`; `design/art/art-bible.md` §2 (ánh sáng); `design/art/vanguard-mood-board.md` (tham chiếu); `production/qa/art-gate-criteria.md` (cấm sci-fi, máy móc); `.claude/rules/narrative.md`.

## 9. Player Relevance

Người chơi không đọc tài liệu này; họ cảm nhận nó qua văn bản trong game, art và âm thanh.

## 10. Contradictions Check

Không có mâu thuẫn với DECISIONS. Các chỗ trong GDD đang trái tone guide được liệt kê ở `world-bible.md` mục 11 và sửa ở các đầu việc sau.
