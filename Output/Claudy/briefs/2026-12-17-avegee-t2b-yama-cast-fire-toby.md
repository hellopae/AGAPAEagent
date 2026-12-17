# ใบงาน Toby T2b — ใส่ท่ายามาร่ายไฟจากฝ่ามือ (YC1) เข้ากับลูกไฟแบบ 2 · 17 ธ.ค. 2569

ที่มา: คุณเป้ 17 ธ.ค. "ท่าปล่อยลูกไฟของเดิม แอบเล็กไปจริงๆ … ท่ายามาปล่อยไฟไม่เห็น" (BT5/T2) · T2 (ลูกไฟแบบ 2) และ T3 (BT5 ขนาดท่าเท่ากัน) merge แล้ว · Codex วาดท่าใหม่ให้แล้ว (YC1) Claudy ตรวจผ่าน · Claudy แจ้งคุณเป้แล้วว่าท่านี้จะเข้าเกมพร้อมงานนี้ (คุณเป้ไม่ค้าน)

## ของที่มี
- Codex worktree (ห้ามแก้/ลบ): `/Users/agapae/agapae-work/.codex-worktrees/20261217T120535Z-5bb9460c` commit `87e2b05e` ฐาน `5b140f23` · แตะ 12 ไฟล์ เป็นภาพ/JSON/เอกสารล้วน:
  - `img/yama-sword-v3/hero-yama-<th|asia|west|cyberhell>-cast-fire.webp` — 6 เฟรม × 640×640 (3840×640) RGBA จุดเท้า (240,570) หันขวา
  - `img/yama-sword-v3/hero-yama-cast-fire.json` — เวลาเฟรม [90,110,100,90,120,200] + พิกัดฝ่ามือเฟรม 2 (charge) และ 3 (release) ต่อชุด
  - `docs/art-reviews/2026-12-17-yc1/` (contact-sheet, gif, README, records.json)
- เฟรม: 0 ตั้งท่า · 1 ดึงมือกลับ · 2 ชาร์จ (ฝ่ามือเปิด) · 3 ปล่อย (ดันฝ่ามือ) · 4 ตามแรง · 5 กลับท่า — ดาบอยู่อีกมือ ไม่มี FX ในภาพ
- ใบงานวาดเดิม: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-17-avegee-yc1-yama-cast-fire-codex.md`
- รายงาน T2 `Output/Toby/2026-12-17-t2-fireball.md` · T3 `Output/Toby/2026-12-17-t3-battle-fixes.md` (BT5: วัดกรอบตัวจริงของภาพ — ชีตใหม่ต้องเข้าได้โดยไม่แก้สูตร)

Repo `/Users/agapae/agapae-work/AVEGEE` · worktree ใหม่ `.toby-worktrees/t2b-cast-fire` branch `toby/t2b-cast-fire` จาก **origin/main ล่าสุด** (หลัง FX2b merge) · ขั้นแรก `git cherry-pick -x 87e2b05e` · ห้าม merge/push main (Dale merge)

## ขั้นตอน
1. เลือกชีตตามชุดยามา (ใช้ทางเดียวกับที่เลือกรูปท่าอื่น — `heroStyleOf()`/outfit) · ชุดที่ไม่มีชีตหรือโหลดไม่ทัน → ใช้ท่าเดิม
2. ท่า อัคคีพิพากษา (`fire`) ของยามา: เล่น 6 เฟรมตามเวลาใน JSON แทนภาพท่าเดิม · **ลูกไฟชาร์จที่ฝ่ามือเฟรม 2 และปล่อยตอนเฟรม 3** (พิกัดจาก JSON แปลงผ่านสเกล/กล้องเดียวกับตัวละคร) · จัดเวลา FIRE_CHARGE_MS/การบินของ T2 ให้ตรงจังหวะเฟรม โดยไม่เปลี่ยนดาเมจ/เวลาเทิร์นรวมเกิน ±50 ms
3. ขนาดตัว: ท่าใหม่สูงเท่าท่ายืนถือดาบ (เกณฑ์ BT5 ±1%) เท้าไม่ขยับ ทั้ง 4 ชุด · หันซ้าย/ขวาถูก (ดู `battle-facing.js`)
4. โหลดชีตเฉพาะชุดที่ยามาใส่ ตอนเริ่มศึก (ไม่โหลดทั้ง 4) · reduced motion = เฟรม 3 ค้างตามเวลาเดิม
5. ไม่แตะท่าอื่นของยามา (ผนึกน้ำแข็งยังใช้ท่าเดิม — งานท่าร่ายผ่านดาบ AN03/AN10 ของ Codex ไม่อยู่ใน main ห้ามพึ่ง)
6. เทสต์: ชีต/JSON ครบ 4 ชุด · เลือกชีตตามชุด · จุดปล่อยลูกไฟ = ฝ่ามือเฟรม 3 · ขนาดตาม BT5 · fallback · เทสต์เต็ม `node --test tests/*.test.mjs`

## ข้อห้าม
- ห้ามแก้ภาพของ Codex (ถ้าภาพมีปัญหา รายงาน Claudy) · ไม่แตะ Codex worktree / `~/.codex` · ไม่ bump cache id (CB1) · ห้ามแตะดาเมจ/balance · ปิดเซิร์ฟเวอร์ทดสอบที่เปิดเอง

## หลักฐาน
`/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/t2b-cast-fire/`: ภาพเรียงเฟรมก่อน/หลังในศึกจริง 1280x720 ทั้ง 4 ชุด (มี ms) ให้เห็นลูกไฟเกิดที่ฝ่ามือ · ภาพเทียบความสูงท่ายืน/ท่าร่าย · commit+push repo AGAPAE Agent เป็นระยะ

## เกณฑ์รับงาน
1. ยามาทั้ง 4 ชุดร่ายอัคคีพิพากษาด้วยท่าดันฝ่ามือใหม่ ลูกไฟออกจากฝ่ามือ
2. ขนาด/เท้าตรงท่ายืนตามเกณฑ์ BT5 · ไม่มีกระพริบตอนสลับภาพ
3. fallback + reduced motion ทำงาน · ไม่เปลี่ยนดาเมจ
4. เทสต์เต็มผ่าน · รายงาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/2026-12-17-t2b-cast-fire.md`
