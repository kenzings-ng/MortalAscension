#!/usr/bin/env python3
"""Index the project's review pages without copying source or runtime images."""

from html import escape
from pathlib import Path

GALLERY_DIR = Path(__file__).resolve().parents[1] / "Art_Gallery"
REVIEWS = (
    ("Verdant Frontier · B01", "verdant_frontier_env_b01_review.html"),
    ("Ashen Wilderness · Mẫu chuẩn", "ai_batches/ashen_master_samples/review.html"),
    ("Ashen Wilderness · B03", "ai_batches/ashen_wilderness_env_b03/review.html"),
    ("UI và HUD · Phương án thiết kế", "ui_direction_review.html"),
    ("Phase A1 · Duyệt concept", "../art/reviews/phase_a1_visual_approval.html"),
)


def generate_html_gallery(gallery=GALLERY_DIR):
    links = [
        f'<li><a href="{escape(path)}">{escape(title)}</a></li>'
        for title, path in REVIEWS if (gallery / path).is_file()
    ]
    if not links:
        raise SystemExit("No review pages found. The gallery was left unchanged.")
    index = gallery / "index.html"
    index.write_text(f"""<!doctype html>
<html lang="vi">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Duyệt mỹ thuật · Mortal Ascension</title>
<style>
  body {{ max-width: 42rem; margin: 10vh auto; padding: 0 1.25rem; font: 1rem/1.7 system-ui, sans-serif; color: #E8ECEB; background: #1A1715 }}
  h1 {{ line-height: 1.3 }}
  a {{ color: #C89B3C; text-underline-offset: .2em }}
  li {{ margin-block: .5rem }}
</style>
<main>
  <p>Mortal Ascension</p>
  <h1>Duyệt mỹ thuật</h1>
  <p>Chọn lô để xem. Đối chiếu trạng thái phê duyệt trong
    <a href="../production/DECISIONS.md">quyết định của dự án</a> trước khi dùng mẫu.</p>
  <ul>{"".join(links)}</ul>
</main>
</html>
""", encoding="utf-8")
    print(f"Indexed {len(links)} review pages in {index}")


if __name__ == "__main__":
    generate_html_gallery()
