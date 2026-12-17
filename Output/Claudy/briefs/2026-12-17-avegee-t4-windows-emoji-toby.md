# ใบงาน Toby T4 — ไอคอนดอกบัวไม่ขึ้นบน Windows · 17 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` · แตกจาก **origin/main ล่าสุด** (`git fetch`) · worktree ใหม่ `/Users/agapae/agapae-work/.toby-worktrees/t4-win-emoji` branch `toby/t4-win-emoji` · ห้าม merge/push main (Dale merge)

## ที่มา (รหัส WN1)
คุณเป้ลองชุดทดสอบ Windows (WIN1) บน PC จริง: "เล่นได้ ไม่กระตุก · จุดเดียวที่เห็นคือ icon ดอกบัวไม่ขึ้น"
ภาพถ่ายจอ (Windows 10, วงแดง): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-17-avegee-battle-fb/input/win/20261217_134230.jpg` (+ 134321, 134430)
— หน้าสอบสวน แผง "สำนวนที่นิราอ่านให้ฟัง" บรรทัดบุญ ขึ้นเป็นกล่องว่าง ▯ แทน 🪷

สาเหตุ (Claudy ตรวจ): 🪷 = U+1FAB7 (Emoji 14.0, 2021) ฟอนต์ Segoe UI Emoji ของ Windows 10 ไม่มี · Mac/Windows 11 มี
จุดที่ใช้บน origin/main: `src/ui.js` 725, 829, 918, 1329 (`SAID_ICON.claim`) · `src/diagnosis-ui.js:35` · `src/game.js` 5942, 6000 (ข้อความ log) · `src/data.js` 388 (glyph บุญ), 658–659 (ไอเทม lotus glyph/fallback)

## ขอบเขต
1. แทน 🪷 ที่แสดงบนจอทุกจุดด้วยภาพจริงของเกม `img/item-lotus.webp` (ไอคอนเล็กสูงเท่าบรรทัด จัดแนวกับตัวอักษร) — ทำเป็น helper เดียวใช้ซ้ำ ไม่ copy markup หลายที่ · ข้อความ log ที่เป็น text ล้วน ใช้ helper เดียวกันถ้า log แสดงเป็น HTML ได้ ถ้าไม่ได้ให้ตัด emoji ออก
2. **สแกนหา emoji ตัวอื่นที่ Windows 10 ไม่มี** (Emoji 12.0 ขึ้นไป เช่น U+1FA70–1FAFF, 1F971–1F9FF บางตัว, 1FAE0+ ฯลฯ) ใน src/ index.html css i18n — ทำรายการ (ตัว, codepoint, ไฟล์:บรรทัด) และแก้ตัวที่แสดงบนจอด้วยวิธีเดียวกันหรือเปลี่ยนเป็น emoji รุ่นเก่าที่ความหมายเท่ากัน
3. เพิ่มเทสต์กันถอย: สแกน src ไม่ให้มี codepoint ในช่วงที่ Windows 10 ไม่มี (ยกเว้นรายการที่ระบุเหตุผล)

## ข้อห้าม
ห้ามเปลี่ยนข้อความ/กติกาเกม · ห้ามวาดภาพใหม่ · ห้ามแตะงาน T1–T3

## เกณฑ์รับงาน (Dale รีวิว)
1. หน้าสอบสวนบรรทัดบุญแสดงไอคอนดอกบัวเป็นภาพ (ภาพหลักฐาน) + จุดอื่นที่แก้
2. รายการ emoji เสี่ยงทั้งหมด + สิ่งที่ทำกับแต่ละตัว
3. เทสต์ใหม่ + ชุดเต็มผ่าน · หลักฐานลง `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/t4-win-emoji/` · รายงาน branch/commit/ไฟล์/ผลเทสต์
