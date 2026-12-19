# ใบงาน Toby — VO1b ตัดเสียงอัดใหม่แทนท่อนที่แตก · 20 ธ.ค. 2569

## ที่มา
คุณเป้ฟัง VO1 แล้วอัดใหม่ "ที่ต้นฉบับแตก" มาให้: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-17-avegee-battle-fb/input/vo1/Rerec-1220.m4a` (5.08 วิ mono 48 kHz, peak −0.66 dB ไม่มี clip)
ท่อนที่ VO1 รายงานว่าแตก/น่าห่วง (`Output/Review/vo1/README.md`, `Output/Toby/2026-12-19-vo1-wire.md`): **team-start-B "พร้อมกันนะ!"**, **hurt-A "โอ๊ย!"** (ต้นฉบับ clip) และ **hurt-B "อึก!"** (เบามาก เร่ง +15 dB)
Claudy วัดไว้: มี 3 ก้อนเสียง ≈ 0.33–1.16 (มีลมสั้นต้นก้อน) · 1.65–2.98 · 3.81–4.44 — **ยังไม่รู้ว่าก้อนไหนคือประโยคไหน**

## งาน
1. ระบุว่าแต่ละก้อนคือประโยคไหน โดยเทียบจำนวนพยางค์/รูปคลื่น/pitch contour กับคลิปเดิม `audio/voice/yama-th-team-start-B.mp3` `yama-th-hurt-A.mp3` `yama-th-hurt-B.mp3` (พร้อมกันนะ = 4 พยางค์มีเสียงก้อง · โอ๊ย = 1 พยางค์ก้องขึ้น-ลง · อึก = สั้น เสียงลมในคอ) ถ้าไม่มั่นใจก้อนไหน ระบุในรายงาน อย่าเดาเงียบๆ
2. ตัด + ปรับความดังแบบเดียวกับ VO1 (RMS ช่วงพูด −19 dBFS, limiter, peak ≤ −1.5 dBFS, mono 96 kbps, เผื่อหัวท้าย 40 ms) ทับไฟล์เดิมใน `audio/voice/`
3. bump cache ของไฟล์เสียง (ตามระบบที่ VO1 ใช้ — VOICE_LINES/?v=) ให้เบราว์เซอร์ไม่ใช้ของเก่า · เทสต์ `node --test tests/*.test.mjs` เขียว
4. ทำใน worktree เดิม `/Users/agapae/agapae-work/.toby-worktrees/vo1` (rebase/แตก branch `toby/vo1b-recut` จาก main ล่าสุด a114a792) · ไม่ merge main เอง · ไม่ deploy
5. อัปเดต `Output/Review/vo1/`: mp3 ใหม่ + `00-all-in-order.mp3` ใหม่ (20 ท่อนเรียงลำดับ เว้น 0.8 วิ) + `waveform-vo1b.png` + เติม README หัวข้อ "VO1b 20 ธ.ค."

## เกณฑ์รับงาน
1. ก้อน→ประโยค ระบุชัด พร้อมเหตุผล · 2. ไฟล์ใหม่ peak/RMS ผ่านเกณฑ์ ไม่มี clip · 3. เทสต์เขียว + branch/commit · 4. ไฟล์ฟังรวมใหม่พร้อม
