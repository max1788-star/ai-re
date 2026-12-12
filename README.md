# ai-re — ทีม AI ทำคอนเทนต์เพจ Facebook

ทีม AI ร่างบทความ + prompt ภาพใน Claude Project → มนุษย์ตรวจ → สคริปต์โพสต์รูปพร้อมข้อความขึ้นเพจ

```
claude-project/
  instructions.md            วางในช่อง Project instructions
  knowledge/brand-guide.md   กรอกแล้วอัปโหลดเป็น knowledge
  knowledge/content-pillars.md
posts/                       เก็บ JSON ร่างโพสต์ที่อนุมัติแล้ว
tools/post_to_facebook.py    โพสต์รูป + ข้อความผ่าน Graph API
```

## 1. ตั้งค่า Claude Project
1. claude.ai → Projects → Create project
2. วางเนื้อหา `claude-project/instructions.md` ในช่อง instructions
3. กรอก `brand-guide.md`, `content-pillars.md` แล้วอัปโหลดเป็น Project knowledge
4. ลองสั่ง: `เขียนโพสต์เรื่อง ... 1 โพสต์` หรือ `แผน 7 วัน`
5. คัดลอกบล็อก JSON ท้ายคำตอบไปบันทึกเป็น `posts/<ชื่อ>.json`

## 2. สร้างภาพ
นำ `image_prompt` ไปสร้างภาพในเครื่องมือที่ใช้ (หรือใช้ภาพจริงของเพจ) บันทึกเป็นไฟล์ jpg/png

## 3. เตรียม Facebook
1. สร้างแอปที่ developers.facebook.com
2. ขอสิทธิ์ `pages_manage_posts`, `pages_read_engagement`, `pages_show_list`
3. ใช้ Graph API Explorer ดึง **Page access token** (ไม่ใช่ user token) และ Page ID
4. `cp .env.example .env` แล้วกรอกค่า — ห้าม commit `.env`

## 4. โพสต์
ทดลองก่อน (ไม่โพสต์จริง):
```bash
python3 tools/post_to_facebook.py posts/example.json --image image.jpg
```
โพสต์จริง:
```bash
python3 tools/post_to_facebook.py posts/example.json --image image.jpg --publish
```
สคริปต์จะไม่โพสต์ถ้า `needs_fact_check` ยังมีรายการค้างอยู่
