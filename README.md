# HMI Simulator – Sensi Hydro Heat Pump Wired Controller

ตัวจำลองหน้าจอ Wired Controller เครื่องทำน้ำร้อนฮีตปั๊ม Sensi Hydro by Copeland สำหรับอบรมลูกค้า (Customer Training)

- เปิด `index.html` ในเบราว์เซอร์ได้ทันที ไฟล์เดียว ใช้งานออฟไลน์ได้
- รุ่น R-410A (Set สูงสุด 55°C) และ R-134a (Set สูงสุด 75°C)
- บทเรียนแบบทีละขั้น · จำลอง Alarm · ไดอะแกรมการทำงานของเครื่องแบบเคลื่อนไหว
- แผงผู้สอน (PIN 1234)

## โครงสร้าง
| ไฟล์ | หน้าที่ |
|---|---|
| `index.html` | ไฟล์ที่ใช้งาน (สร้างจาก build) |
| `src_template.html` | ซอร์สหลัก |
| `assets.json` | รูปไอคอน/โลโก้ (base64) |
| `build.py` | `python3 build.py` → สร้าง `sim.html` จาก template + assets |

จำลองเพื่อการฝึกอบรมเท่านั้น ไม่ใช่ซอฟต์แวร์ของผู้ผลิต ค่าที่ไม่ได้มาจากผู้ผลิตระบุไว้ในแท็บ "ข้อสมมติ"

©2026 Sangchai Group by Mr.9
