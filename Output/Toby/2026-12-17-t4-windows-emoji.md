# Toby T4 — ไอคอนดอกบัวไม่ขึ้นบน Windows 10 (WN1) · 17 ธ.ค. 2569

Branch `toby/t4-win-emoji` (worktree `/Users/agapae/agapae-work/.toby-worktrees/t4-win-emoji`) · แตกจาก origin/main 57b7da32 · ไม่ merge/push

## สิ่งที่ build
- สาเหตุตามที่ Claudy ตรวจ: 🪷 = U+1FAB7 (Emoji 14) Windows 10 ไม่มีฟอนต์ → กล่องว่าง
- `src/emoji-safe.js` (helper เดียว): `lotusIcon()` คืน `<img class="emoji-lotus" src="img/item-lotus.webp">` · `iconize(html)` แปลงตัวอักษรดอกบัวที่หลงอยู่ในข้อความ HTML (log, save เก่า) เป็นภาพ
- CSS `.emoji-lotus` ใน index.html: สูง/กว้าง 1.15em จัดแนวกับตัวอักษร
- จุดที่เปลี่ยนเป็นภาพ: บรรทัดบุญในหน้าสอบสวน (`publicMeritLine`, `row-truth` ฝั่งปิดคดี), ไอคอนคำอ้าง `SAID_ICON.claim`, แถวบุญหน้า diagnosis, ร้านดอกบัวที่ศาลาน้ำชา, แผง log ด้านข้าง (ผ่าน `iconize` รวมของใน save เก่า) ; ข้อความ log ใน game.js ใช้ `LOTUS_CHAR`
- glyph ตัวหนังสือสำรองของบุญ/ไอเทมดอกบัว (canvas/placeholder) เปลี่ยนเป็น 🌸
- emoji ตัวอื่นที่ Windows 10 ไม่มี (ดูตารางด้านล่าง) เปลี่ยนเป็นรุ่นเก่าที่ความหมายใกล้กัน ในทุกที่ใน src/ — ข้อความ/กติกาเกมไม่เปลี่ยน มีแค่ตัว emoji
- เทสต์กันถอย `tests/emoji-win10.test.mjs` (3 เทสต์): สแกน src/ + index.html ไม่ให้มี codepoint ช่วงเสี่ยง (ไม่มี allow-list) · ตรวจ helper/CSS/จุดใช้งาน · ลองใส่ 🪷 ในไฟล์ชั่วคราวแล้วเทสต์แดงจริง

### รายการ emoji เสี่ยงที่เจอใน src/ (ก่อนแก้) และสิ่งที่ทำ
| ตัว | codepoint | Emoji | จำนวน | ไฟล์หลัก | ทำ |
|---|---|---|---|---|---|
| 🪷 | U+1FAB7 | 14 | 10 | ui.js 728/832/921/1332, diagnosis-ui.js 35, game.js 5942/6000, data.js 388/658/659 | ภาพ item-lotus (หน้าจอ HTML+log) / 🌸 (glyph สำรอง) |
| 🪞 | U+1FA9E | 13 | 14 | game.js, cases.js, quest-cases.js, data.js (กระจกวิเศษ/หอส่องกรรม), training/mirror.js | 🔮 |
| 🪙 | U+1FA99 | 13 | 5 | ui.js 705/1004/3210, data.js 847/855 | 💰 |
| 🪵 | U+1FAB5 | 13 | 3 | scene.js 885/905, data.js 669 | 🔥 |
| 🪨 | U+1FAA8 | 13 | 3 | data.js 671, minigames/lan.js, training/host.js | 🗿 |
| 🫁 | U+1FAC1 | 13 | 1 | training/breath.js | 💨 |
| 🪭 | U+1FAAD | 15 | 1 | minigames/krata.js | 🍃 |
| 🪽 | U+1FABD | 15 | 1 | scene.js 938 | 🕊️ |
| 🩸 | U+1FA78 | 12 | 4 | game.js 4587, weapons.js 106, i18n.js 1235/1297 | ❤️ |
| 🩹 | U+1FA79 | 12 | 1 | scene.js 906 | 💊 |
| 🪔 | U+1FA94 | 12 | 1 | lamp.js 34 (คอมเมนต์) | 🏮 |
| 🪓 | U+1FA93 | 12 | 3 | training/targets.js | 🔪 |
| 🧊 | U+1F9CA | 12 | 2 | data.js 251, minigames/lokan.js | ❄️ |
ตัวที่ตรวจแล้วไม่เสี่ยง (Emoji ≤11) เช่น 🧳 🧢 🧑 🦇 🤝 🕊 🗺 ไม่แตะ

หมายเหตุ: Emoji 12.0 (🩸🩹🪔🪓🧊) Windows 10 รุ่นใหม่ (1909+) น่าจะวาดได้ แต่แก้ไว้ด้วยเพราะใบงานสั่ง "12.0 ขึ้นไป" และเครื่องทดสอบของคุณเป้ไม่รู้ว่ารุ่นไหน

## ไฟล์ที่แตะ
- ใหม่: `src/emoji-safe.js`, `tests/emoji-win10.test.mjs`
- แก้: `index.html` (CSS), `src/ui.js`, `src/diagnosis-ui.js`, `src/game.js`, `src/data.js`, `src/scene.js`, `src/cases.js`, `src/quest-cases.js`, `src/weapons.js`, `src/i18n.js`, `src/lamp.js`, `src/minigames/{lan,lokan,krata}.js`, `src/minigames/training/{host,mirror,targets,breath}.js`
- เทสต์เดิมที่ปรับตัว emoji: `tests/b8-training.test.mjs`, `tests/battle-target-weapon-hud.test.mjs`, `tests/n3b-merit.test.mjs` (คอมเมนต์)
- ไม่แตะ: fixture `tests/fixtures/b1-v3.json` (snapshot save เก่า; save เก็บแค่ key ของทีม ไม่ใช้ glyph จากไฟล์)

## วิธีรัน/ทดสอบเอง
```
cd /Users/agapae/agapae-work/.toby-worktrees/t4-win-emoji
python3 -m http.server 8961 --bind 127.0.0.1
# เปิด http://127.0.0.1:8961/index.html
node --test tests/*.test.mjs
```
บนเกม: เปิดศาล → พิจารณาคดี → ถึงหน้าสอบสวน แผง "สำนวนที่นิราอ่านให้ฟัง" ต้องเห็นดอกบัวชมพูเป็นภาพข้างบรรทัดบุญ (ต้องมีวิญญาณที่มีบุญ ในเกมเริ่มต้นอาจต้องเล่นหลายคดี) · ภาพหลักฐานทำโดยตั้งบุญให้วิญญาณผ่าน console ของเกมจริง
ที่ต้องดูจริงบน Windows 10: เปิดหน้าสอบสวนเดิมที่เคยเห็นกล่องว่างอีกครั้ง

## ผลเทสต์
- `node --test tests/*.test.mjs` (branch, commit ba82b0d9): 3316 ผ่าน, 0 แดง, 1 ไฟล์ค้าง = `tests/balance28b.test.mjs` (ลูป `while(foes hp>0) battleAct('atk')` บรรทัด ~363 วนไม่จบเป็นบางครั้ง) — **เป็น flake เดิมของ main ไม่เกี่ยวกับงานนี้**: รันไฟล์นั้นเดี่ยว ๆ บน origin/main 57b7da32 ค้าง 6/120 ครั้ง, บน branch 3/60 · รันเดี่ยวบน branch ที่ไม่ค้างผ่าน 14/14 ทุกครั้ง · ควรให้ Dale/Chris ใส่ลิมิตรอบในลูปนั้น (ไม่ได้แตะ เพราะอยู่นอกขอบเขต)
- ระหว่างทางเทสต์เดิม 4 ตัวแดงจากงานนี้ แล้วแก้แล้ว: import-map ของ index.html ต้องมี entry ของไฟล์ใหม่ (`emoji-safe.js?v=...` เพิ่มแล้ว), เทสต์ vm 2 ตัวขาด `lotusIcon`, e6-name-labels ใช้ 🩹

## ภาพหลักฐาน (`/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/t4-win-emoji/`)
- `trial-desktop.png` (1280x800) · `trial-390.png` (390x844) · `trial-lotus-zoom.png` (ซูมบรรทัดบุญ) — ดอกบัวเป็นภาพ
- ตรวจ DOM: `.emoji-lotus` โหลดแล้ว 512px แสดง 17x17 · log แผงข้างได้ `<img class="emoji-lotus">` จากข้อความที่มี U+1FAB7 (ไม่มีภาพเพราะแผง log ซ่อนอยู่ใน layout เดสก์ท็อป)
- ไม่มี console error

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มี (ใช้ `img/item-lotus.webp` เดิม; ถ้า Kittanate วาดดอกบัวไอคอนเล็กโดยเฉพาะ ให้ 64x64 โปร่งใส ชื่อ `img/item-lotus.webp` ทับได้เลย โค้ดไม่ต้องแก้)

## สิ่งที่ยังไม่ทำ / ข้อจำกัดตามจริง
- ไม่ได้ทดสอบบน Windows 10 จริง (ไม่มีเครื่อง) — ยืนยันแค่ว่าไม่มีตัวอักษร emoji รุ่นใหม่เหลือใน src และดอกบัวเป็นภาพบน Chromium Mac
- จุดดอกบัวที่ไม่ได้เห็นด้วยตา: ร้านดอกบัวที่ศาลาน้ำชา, แถวบุญ diagnosis, ไอคอนคำอ้าง claim ในหน้าสอบสวน (ใช้ helper เดียวกัน, เทสต์ตรวจโค้ด)
- emoji ที่ใช้แทน (🔮 💰 🔥 🗿 ฯลฯ) เป็นการเลือกของ Toby ให้ความหมายใกล้เคียง ถ้า Vera/Kittanate อยากเปลี่ยนตัว แก้ที่เดียวแล้วเทสต์จะคุมให้
- ข้อความจาก i18n/เคสที่ผู้เขียนอาจพิมพ์ emoji ใหม่ในอนาคต เทสต์จะจับให้
