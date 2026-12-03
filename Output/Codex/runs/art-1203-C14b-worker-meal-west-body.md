# ใบงาน Codex — C14b แก้รอบเดียว: ลำตัวท่ารับ/กิน ปัจฉิม (west) แคบเกิน · 3 ธ.ค. 2569
**รอบนี้:** งบไม่เกิน 20 นาที · ImageGen ไม่เกิน 4 ครั้ง
Repo: AVEGEE (worktree ของ run นี้) · ห้าม push หรือ merge main เอง

## ขั้นแรก
`git merge --no-ff codex/20261203T123654Z-1d89a9c4` (C14 · รวม C13 แล้ว)

## ผลตรวจ C14 (Claudy)
- asia, cyberhell: **ผ่าน** ทุกข้อ → ห้ามแตะ (`worker-asia-meal-v6.webp`, `worker-cyberhell-meal-v6.webp`, ค่าของสองโซนนี้ใน `src/worker-region-rig-assets.js` ต้องไบต์ตรงกับ C14)
- west: หัว +0.79% ผ่าน · **ลำตัวไม่ผ่าน** — idle 123 px แต่ชุดรับ/กินได้ 115–121 px (−1.63% ถึง −6.50%) แก้เกินจากอ้วนกลายเป็นผอม คุณเป้จะเห็นกระตุกกลับทิศ

## สิ่งที่ต้องทำ (west เท่านั้น)
1. ทำให้ลำตัว (ช่วง 45–70% ของความสูง ตามสูตร `measure-poses.py`) ของ `receive lift openMouth biteFood bittenFood swallow` อยู่ใน 121–125 px (±1.5% จาก 123) · หัวคงในเกณฑ์ ±1.5% · H 297 ±2 · เท้า y=319 · feet_x ±3
2. วิธีเดียวกับ C14: วาดใหม่ด้วย ImageGen โดยใช้ idle/hold ของ west เป็นแบบ (เสื้อคลุม/ขนคอ/แขนเสื้อ กว้างเท่า idle) · ห้ามบิด/ยืด/บีบภาพ · สเกลเดียวทั้งโซน ผ่าน `scripts/art/rig-worker-regions.py`
3. ถ้าวาดใหม่แล้วบางท่ายังไม่เข้า 121–125 ให้เลือกชุดที่ใกล้ที่สุด แล้วรายงานตัวเลขจริงตามจริง ไม่ต้องวนต่อ
4. วัดจุดจับ GRIPS ของ west ใหม่ถ้าภาพเปลี่ยน · bump cache id `worker-region-rig-assets.js` ทั้งสองที่ใน importmap

## ส่งงาน
หัวข้อ C14b ต่อท้าย `docs/art-reviews/2026-12-02-worker-meal-motion/README.md` (ตาราง measure-poses ของ west ก่อน C14 / C14 / C14b พร้อม % เทียบ idle) + GIF `worker-meal-c14b-1x.gif` และ `-2x.gif` แบบเดียวกับ C14 · commit บน branch ของ run นี้

## เกณฑ์รับงาน
1. west: ลำตัวทุกท่ารับ/กิน 121–125 px · หัว ±1.5% · H ±2 · เท้า y=319
2. asia/cyberhell และโซน 1 ไบต์ตรงกับ C14 · ท่าเดินทุกโซนไม่ถูกแตะ · ไม่มีการบิดภาพ (`grep -n "map_coordinates\|fit_meal_pose\|keep_standing_parts" scripts/art/rig-worker-regions.py` ไม่เจอ)
3. ข้าวปั้นอยู่ในมือทุกเฟรม · เทสต์ `worker-meal-motion` ผ่าน · เทสต์เต็มไม่มีข้อตกใหม่ (ฐาน 14 ข้อ)
