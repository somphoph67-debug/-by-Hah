"""ทดสอบเบื้องต้น: pytest -q"""
from pathlib import Path

HTML = Path(__file__).parent / "index.html"


def test_html_exists_and_nonempty():
    assert HTML.exists()
    assert HTML.stat().st_size > 10_000


def test_html_has_all_views():
    text = HTML.read_text(encoding="utf-8")
    for view_id in ("retire", "estate", "guide", "checklist", "contact"):
        assert f'id="{view_id}"' in text, f"missing view: {view_id}"


def test_contact_placeholders_replaced_before_launch():
    # เตือนถ้ายังไม่ได้แก้ข้อมูลติดต่อ (ลบ test นี้ได้ถ้าไม่ต้องการ)
    text = HTML.read_text(encoding="utf-8")
    leftovers = [p for p in ("@your-line-id", "hello@example.com", "0X-XXX-XXXX") if p in text]
    assert not leftovers, f"ยังไม่ได้แก้ข้อมูลติดต่อ: {leftovers}"
