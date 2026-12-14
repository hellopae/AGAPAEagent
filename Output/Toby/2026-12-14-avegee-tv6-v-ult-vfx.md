# Toby · AVEGEE TV6-V — effect ท่าไม้ตายแบบแสงฟุ้ง

branch `toby/tv6-vfx` (worktree `/Users/agapae/agapae-work/.toby-worktrees/tv6-vfx`) จาก main `017fe307` · commit `f57fbf95` (A) `769b3db3` (B) `dd28a127` (C) · ไม่ได้ merge/push main
handoff สำหรับ Codex/คนต่อ: `docs/handoffs/2026-12-14-tv6-v.md` ในรีโปนั้น

## สิ่งที่ build
- เปลี่ยน effect ท่าไม้ตายทั้ง 78 ท่าใน `ultimateStyles` จากเส้น vector เป็นแสงฟุ้ง: แสงบนพื้น, bloom นุ่ม (แทนดาวแหลม), วงคลื่นขอบไม่เรียบ, ลำแสงเรียวมีแกนสว่าง, ถ่านไฟมีชีวิต (ยืดตามความเร็ว), ควันลอย, aura ตอนเตรียม; ลำแสงพิฆาต/ธอร์/ลูซิเฟอร์/มังกร/ท่าพุ่ง/ดาบมูซาชิ/ยามา เขียนใหม่ตามเอกลักษณ์ของท่า
- ชุดกลาง `src/fx-soft.js` (texture วาดครั้งเดียวลง offscreen แล้ว stamp, ไม่มี ctx.filter/shadowBlur ในลูป, ไม่มีไฟล์ภาพใหม่)
- ตัวเลขเกม/จังหวะกระทบ/เป้า ไม่เปลี่ยน (`contactMs`, `summonContacts` ไม่ถูกแตะ) · โหมดลดการเคลื่อนไหวยังใช้ได้ (ชั้นเดียวอ่อน ๆ) · ไม่แตะ pot-souls / battle-facing / battle-foe-size

## ไฟล์ที่แตะ (ใน worktree)
`src/fx-soft.js` (ใหม่) · `src/battle-ultimate.js` · `src/battle-special.js` · `src/summon-motion.js` · `src/battle-fx.js` · `index.html` (cache `tv6v` + import map ของ fx-soft) · `.gitignore` · `tests/tv6-v.test.mjs` (ใหม่) · ปรับ regex cache id ใน `tests/{fn1-border,tw2-enemy-walk-vertical,tv5-r1c}.test.mjs` · `docs/handoffs/2026-12-14-tv6-v.md`

## วิธีรัน/ทดสอบเอง
- เทสต์: `cd /Users/agapae/agapae-work/.toby-worktrees/tv6-vfx && node --test tests/*.test.mjs` → ชุดเต็ม 3209 (ตก 1 คือ t1c GPU audit แก้ในกลุ่ม C แล้วและรันซ้ำผ่าน)
- ดูในเกม: เสิร์ฟโฟลเดอร์ worktree (`python3 -m http.server 8943` ใน worktree) แล้วเปิดเกม สู้ด้วยท่าไม้ตายตะเกียง (หนุมาน หงอคง มูซาชิ ริวจิน ธอร์ ลูซิเฟอร์) หรือโคลอสเซียมด่าน 4/7/9/10 หรือศึกสุดท้าย (ยามา/อาร์คอน)
- หลักฐานทั้งหมด (ไม่อยู่ใน git) ที่ `/Users/agapae/agapae-work/AVEGEE/output/coordination/2026-12-14-tv6-v/`:
  - `contact-before-after-01..13.jpg` แผ่นเทียบก่อน|หลัง 78 ท่า (เฟรมกระทบ +92 ms)
  - `owner-compare/<เลข>.jpg` ภาพคุณเป้ (ซ้าย ใช้ภาพย่อ) | ภาพหลัง 1920x1080 (ขวา): เลข 1 4 5 9 11 12 13 14 15 16 17 18 19
  - `clips/*.mp4` 10 ท่า · `after-hd/` ภาพ HD · `before/` `after/` ทุกท่า 3 เฟรม (−225/+92/+415 ms)
  - สคริปต์ถ่าย: `serve.mjs`, `run.py`, `sheet.py`, `compare.py`, `clips.sh`, `perf.py` (วิธีใช้ในหัวข้อ "วิธีถ่ายหลักฐาน" ของ handoff)

## ผลวัดเฟรม (ตรงไปตรงมา)
เครื่องที่วัดไม่มี GPU (CPU raster, headless) และโหลดสูง จึงแม้รุ่น main เดิมเฟรมก็ช้ากว่า 33 ms 40–100% — **เกณฑ์ข้อ 4 (≤5%) วัดตามเกณฑ์ไม่ได้ ไม่ขอรับรองว่าผ่าน** เทียบรุ่นต่อรุ่น: JS ต่อเฟรม colMove9 0.6→1.4 ms, copperInferno 1.7→2.4 ms, revokeBolt 0.8→6–9 ms (+1 เฟรมแรก ~60 ms) ; ราสเตอร์ในหน้าเปล่าของท่าหนัก ~12–20 ms (เดิม 1–7 ms) ลด spike texture โดย prewarm ตอนว่าง ต้องวัดซ้ำบนเครื่องมี GPU จริง

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มี (ทุกอย่างวาดด้วยโค้ดจาก gradient; ไม่แตะอาร์ตของ Kittanate) ถ้าคุณเป้อยากให้ตัวมังกร/ขนนก/ค้างคาวเป็นภาพวาดจริง ต้องมีสเปก: PNG/WebP โปร่งใส 256x160 (หัวมังกรหันขวา) / 64x128 (ขนนก) / 128x64 (ค้างคาว) ตั้งชื่อ `img/fx/fx-ult-<name>.webp`

## สิ่งที่ยังไม่ทำ
- วัดเฟรมบน GPU จริง + revokeBolt เฟรมแรก ~60 ms ยังไม่รู้สาเหตุแน่ชัด
- owner-compare ภาพ 2 3 6 7 8 10 (ไม่ใช่ท่าไม้ตายหรือแมปท่าไม่ได้) · ภาพคุณเป้ต้นฉบับ 10MB หาไม่เจอแล้ว (โฟลเดอร์ Desktop/Trailers2 หายระหว่างงาน) จึงใช้ภาพย่อใน scratchpad
- ท่าหมู่ที่เป้ายืนชิดแกนสว่างยังแรง ปรับได้ที่ `inten` ใน `drawUltimate`
- ยังไม่ merge (รอ Claudy ตรวจ → Dale)
