# ใบงาน Dale: merge CT1 (โรงอาหารโซน 1 + ลบป้าย "จุดฝึก") เข้า AVEGEE main

Claudy ตรวจแล้ว PASS (17 ธ.ค.): overlay ตรงภาพคุณเป้ (Output/Claudy/2026-12-17-canteen-walk/input/) · ต้นไม้ขวาอยู่หลังรั้วไม่ลงบันได · ต้นไม้+รั้วเป็นชั้นบน · เงาเมฆเฉพาะอาคาร · ป้าย "จุดฝึก" หายจากลานตรากตรำ (วงฝึกยังอยู่ กด Space เข้าเกมแบกหินได้) · เทสต์ใน worktree 3322/0

- worktree: `/Users/agapae/agapae-work/.codex-worktrees/20261216T184903Z-1e286711` · branch `codex/20261216T184903Z-1e286711` · commit `dd99b3eb` · base `57cf377f` (main ตอนนี้ `7ac52d4c` — มี TJC2+TR404 แล้ว)
- หลักฐาน Codex: `<worktree>/output/coordination/2026-12-17-ct1/`

## ขั้นตอน
1. รีวิว diff (16 ไฟล์: room.js, room-open-areas.js, ui.js, index.html, ภาพ th-canteen-*.webp 8 ไฟล์, เทสต์) — ห้ามมี output/ art-src/ docs/ ติด commit · ภาพต้องเป็น .webp
2. ใน `/Users/agapae/agapae-work/AVEGEE` merge `--no-ff` ชื่อ "CT1: โรงอาหารโซน 1 — พื้นที่เดิน + ชั้นหน้า + ลบป้ายจุดฝึก" · conflict ที่คาด: `.gitignore` (เก็บทุกบรรทัด), `index.html`/`ui.js?v=` (ต่อแท็กเวอร์ชันให้มีทั้งของ main และ ct1 ทั้ง import map และ script tag), เทสต์ sl5/fb3 ที่ CT1 แก้
3. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` ต้อง fail 0
4. อัปเดต 8942 ด้วย skill `avegee-preview` แล้วตรวจในเบราว์เซอร์จริง: เข้าโรงอาหารโซน 1 → เดินชนเคาน์เตอร์/รั้ว, เดินผ่านหลังต้นไม้ซ้ายแล้วถูกบัง, ต้นไม้ขวาไม่บังบันได, ลงบันไดออกได้, เงาเมฆไม่เลยไปท้องฟ้า, จ้างคนเสิร์ฟแล้วเดินถูกทาง · ลานตรากตรำไม่มีคำว่า "จุดฝึก" · เก็บภาพไว้ `Output/Dale/evidence-1217c/`
5. push main (Pages deploy ล้มเพราะเกิน 1 GB ไม่ถือว่างานตก)
6. ลบ worktree + branch local/remote ของ run นี้
7. build note `Output/Dale/2026-12-17-avegee-merge-ct1.md` (commit, วิธีตรวจ, rollback)

ตอบท้าย PASS หรือ FIX LIST 1–7
