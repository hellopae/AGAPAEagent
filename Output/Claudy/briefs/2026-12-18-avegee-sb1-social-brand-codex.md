# ใบงาน Codex SB1 — วาดภาพโปรไฟล์ + แบนเนอร์โซเชียล AVEGEE ตามสเปก Mind

## บริบท
- คุณเป้สั่ง 18 ธ.ค. 2569: "ให้ mind ออกแบบแล้ว ส่งให้ codex วาด logo profile banner รูปต่างๆที่ต้องใช้"
- **สเปกเต็ม (ยึดตามนี้ทุกข้อ):** `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Mind/2026-12-18-avegee-social-brand-spec.md` — ขนาด, โซน, prompt ข้อ 5, ไฟล์ส่งมอบข้อ 6, เกณฑ์ตรวจข้อ 7
- ข้อมูลอ้างอิงยามา: Claudy ดูแล้ว `img/hero-yama-th-atk-cutscene-v3.webp` ตรงกับคำบรรยายของ Mind (ผิวแดง เขาแดงสั้น มงกุฎชฎาทองยอดแหลม เสื้อดำขอบทอง ผ้าแดง สไตล์ SD พิกเซลอาร์ต) · ไม่มีภาพยามาความละเอียดสูง → วาดใหม่โดยแนบสไปรต์เป็น reference

## ขอบเขต
1. ImageGen ชิ้นที่ 1: แบนเนอร์ master ตามสเปก 5.1 (ไม่มีตัวอักษร) → ขยาย/outpaint ให้ได้ 3840×2160
2. ImageGen ชิ้นที่ 2: โปรไฟล์แนว ก (ยามา) ตามสเปก 5.2
3. โปรไฟล์แนว ข (โมโนแกรม) ด้วยโค้ด ตามสเปก 5.3/6
4. วางโลโก้จริง (`img/ui/logo-eng.webp`) + tagline ด้วย Pillow ตามสเปกข้อ 6 · ทำตัวแปร **A** (Hell needs a CEO. Temporarily.) และ **B** (COMING TO STEAM) · ตัวแปร C ไทย **ไม่ต้องทำ**
5. ตัดไฟล์ทุกช่องตามรายการสเปกข้อ 6 (FB, YouTube, X, Discord; โปรไฟล์ 1024 + 400) · png/jpg ไม่ใช่ webp
6. ไฟล์ตรวจ: `proof-overlay.png` (เส้นโซนปลอดภัยแต่ละช่อง), `proof-circle-110.png` (โปรไฟล์ทั้ง 2 แนวที่ 110 px วงกลม)
7. **แผ่นรวมให้คุณเป้ดู** `contact-sheet.jpg` (ทุกชิ้นย่อในแผ่นเดียว ติดป้ายชื่อ ≤ 2500 px กว้าง)

## ที่เก็บไฟล์
- ใน repo (worktree ของ run นี้): `art-src/promo/social/` — ภาพดิบ ImageGen, build.py, README, ไฟล์ส่งมอบทั้งหมด (art-src ไม่ขึ้นเว็บ)
- **คัดลอกไฟล์ส่งมอบ + proof + contact-sheet ไปที่พาธเต็ม** `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/social/` ด้วย (ให้ Claudy ตรวจ)

## ข้อห้าม
- ห้ามให้ ImageGen วาดตัวอักษร/โลโก้/ตัวเลข · ห้ามโลโก้แพลตฟอร์ม · ห้ามสัญลักษณ์ศาสนาแบบล้อเลียน คนแขวน กองกะโหลก ท่าไหว้ จีวรส้ม (สเปกข้อ 3.2)
- ห้ามแตะ `src/`, `img/`, `index.html`, เทสต์ — งานนี้ไม่เกี่ยวกับตัวเกม · ห้าม deploy
- ห้ามใส่ชื่อจริง/อีเมลบนภาพ

## เกณฑ์รับงาน
ตามสเปก Mind ข้อ 7 ทั้ง 11 ข้อ + ยามาต้องจำได้ว่าเป็นตัวเดียวกับในเกม + โลโก้เป็นไฟล์จริงไม่เพี้ยน + contact-sheet อยู่ใน Output/Review/social/
