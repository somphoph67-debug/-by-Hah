"""บ้านหลังเกษียณ — แสดงเว็บวางแผนเกษียณและมรดก (index.html) ผ่าน Streamlit

รัน:  streamlit run app.py
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

APP_DIR = Path(__file__).parent
HTML_FILE = APP_DIR / "index.html"

st.set_page_config(
    page_title="บ้านหลังเกษียณ",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ลบขอบ/หัว/ท้ายของ Streamlit ให้หน้าเว็บเต็มจอ
st.markdown(
    """
    <style>
      #MainMenu, footer, header[data-testid="stHeader"] {visibility: hidden; height: 0;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {border: 0; width: 100%;}
    </style>
    """,
    unsafe_allow_html=True,
)

if not HTML_FILE.exists():
    st.error(f"ไม่พบไฟล์ {HTML_FILE.name} — ต้องวางไว้โฟลเดอร์เดียวกับ app.py")
    st.stop()


@st.cache_data
def load_html(path: str, mtime: float) -> str:
    # mtime ใช้เป็น cache key: แก้ index.html แล้วรีเฟรชจะเห็นผลทันที
    return Path(path).read_text(encoding="utf-8")


html = load_html(str(HTML_FILE), HTML_FILE.stat().st_mtime)

with st.sidebar:
    st.header("ตั้งค่าการแสดงผล")
    height = st.slider("ความสูงหน้าเว็บ (px)", 600, 2000, 1000, 50)
    st.download_button(
        "ดาวน์โหลด index.html",
        data=html,
        file_name="index.html",
        mime="text/html",
    )

# scrolling=True: เลื่อนอ่านภายในกรอบ (เมนูบนสุดของเว็บจะติดอยู่ด้านบน)
components.html(html, height=height, scrolling=True)
