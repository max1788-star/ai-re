# ai-re — ทีม AI ร่างโพสต์เพจ "คู่หูทำงาน" ทุกเช้า

ทุกวันจันทร์–ศุกร์ ก่อน 07:00 (เวลาไทย) scheduled task ของ Claude รันทีม 4 agent:
ค้นข่าว → เขียนโพสต์ 2 แบบ → เตรียมภาพ/อินโฟกราฟิก → Editor ตรวจแก้
แล้ววางผลลงโฟลเดอร์ Google Drive ให้เจ้าของเพจตรวจและกดโพสต์เอง

```
.claude/agents/
  researcher.md     Agent 1 ค้นข่าว + ลิงก์ (9 ช่องข้อมูล, ยืนยัน 2 แหล่ง)
  writer.md         Agent 2 เขียนแบบ A (350–450) และ B (850–950 ตัวอักษร)
  art-director.md   Agent 3 prompt ภาพ, รูปฟรี, รูปจากแหล่ง, อินโฟกราฟิก
  editor.md         Agent 4 ตรวจแก้ + Final Morning Brief
workflow/
  morning.md                  ขั้นตอนของ agent หลัก (scheduled task สั่งให้อ่านไฟล์นี้)
  brand.md                    กติกาเพจ — แก้ที่นี่ที่เดียว ทุก agent ใช้ร่วมกัน
  infographic-template.html   แม่แบบอินโฟกราฟิก 1080×1350
tools/render.js               แปลง HTML เป็น PNG (เตือนเมื่อข้อความล้นกรอบ)
```

## ผลลัพธ์ใน Google Drive
```
AI ทำงาน – FB Drafts/
  2026-12-14/
    00 ลิสต์หัวข้อ     ทุกเรื่องที่เจอ + คะแนน + ลิงก์
    01 ร่างโพสต์       Final Morning Brief (คัดลอกไปโพสต์ได้เลย)
    infographic.png    เฉพาะวันที่เรื่องเหมาะ
    source-1.jpg       รูปจากแหล่งที่มา (ถ้าดาวน์โหลดได้)
```

## อยากได้เรื่องเพิ่ม
เปิดเซสชันของเช้านั้นในแอป Claude แล้วพิมพ์ เช่น `ทำเรื่องข้อ 3 ด้วย`

## แก้กติกา
- โทน ความยาว คำต้องห้าม ชื่อเพจ → `workflow/brand.md`
- งานเฉพาะของแต่ละ agent → ไฟล์ใน `.claude/agents/`
- ใช้ใน Claude Project: อัปโหลด `workflow/brand.md` เป็น Project knowledge

## ทดสอบเรนเดอร์อินโฟกราฟิก
```bash
node tools/render.js workflow/infographic-template.html out/test.png
```
