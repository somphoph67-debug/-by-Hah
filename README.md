# บ้านหลังเกษียณ

เว็บวางแผนเกษียณและมรดก (โครงงานทีม ฮา) — หน้าเว็บทั้งหมดอยู่ในไฟล์เดียว `index.html`
และแสดงผลผ่าน **Streamlit** ด้วย `app.py`

## โครงสร้างโปรเจกต์

```
.
├── .streamlit/config.toml   # ธีม/ค่าเซิร์ฟเวอร์
├── app.py                   # แอป Streamlit (ฝัง index.html)
├── index.html               # ตัวเว็บ (คำนวณเกษียณ/มรดก/ภาษี/เช็กลิสต์)
├── requirements.txt
├── test_app.py              # ทดสอบเบื้องต้น
└── README.md
```

## รันในเครื่อง

```bash
pip install -r requirements.txt
streamlit run app.py
```

เปิดเบราว์เซอร์ที่ http://localhost:8501

## ขึ้น GitHub

```bash
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/<ชื่อผู้ใช้>/baan-retire.git
git push -u origin main
```

(หรือใช้เว็บ GitHub: **Add file → Upload files** แล้วลากไฟล์ทั้งหมดรวมโฟลเดอร์ `.streamlit` ไปวาง)

## Deploy บน Streamlit Community Cloud (ฟรี)

1. เข้า https://share.streamlit.io แล้วล็อกอินด้วย GitHub
2. กด **Create app** → เลือก repo `baan-retire`, branch `main`, Main file path: `app.py`
3. กด **Deploy** รอสักครู่จะได้ลิงก์ `https://<ชื่อแอป>.streamlit.app`

## ก่อนเปิดใช้จริง: แก้ข้อมูลติดต่อใน `index.html`

| ค้นหา | แทนด้วย |
|---|---|
| `@your-line-id` | LINE ID จริง |
| `hello@example.com` | อีเมลจริง |
| `0X-XXX-XXXX` | เบอร์โทรจริง |
| `จ.–ศ. 9:00–18:00 น.` | เวลาทำการจริง (มีทั้งไทย อังกฤษ จีน — ค้นหา `dd_hours`) |

## หมายเหตุ

- ปรับความสูงหน้าเว็บได้จาก sidebar (กดลูกศรมุมซ้ายบน)
- ข้อมูลกฎหมายและภาษีเป็นข้อมูล ณ พฤศจิกายน 2569 ควรตรวจทานอย่างน้อยปีละครั้ง
- คำแปลอังกฤษและจีนควรให้ผู้รู้ภาษาตรวจก่อนใช้จริง
- ธีมมืด/ภาษา/เช็กลิสต์ จำค่าด้วย localStorage ของเบราว์เซอร์
