# ใบงาน Dale — รีวิว + merge 3 branch Codex เข้า AVEGEE main (ทีละอัน ตามลำดับ)

## บริบท
- clone ของเรา `/Users/agapae/agapae-work/AVEGEE` main = `721c87c8` (PF1/FX1/ZM1) · ห้ามแตะ clone ของ Codex
- เทสต์ main ตก 17 ข้อ (รายชื่อใน `Output/Dale/2026-12-10-avegee-merge-perf-border34.md`)
- feedback ต้นฉบับ: `Output/Claudy/2026-12-09-avegee-feedback/owner-comments.md` (FN1 GT1 GT2 NM1)

## ลำดับ merge (merge --no-ff ทีละอัน แก้ชน index.html โดยรวม suffix ?v สองฝั่ง และแท็ก `<script src="src/ui.js?v=…">` ต้องตรง import map)
1. **FN1/GT1/GT2** — `codex/20261209T190532Z-55ad6632` (`a79aeab8`) · รายงาน `Output/Codex/runs/20261209T190532Z-55ad6632/report.md`
   - ตรวจในเกมจริง (Chromium, http://127.0.0.1:8942/ — server รันจาก clone ของเรา): ยามาเดินทับรั้ว/สะพาน/เสาไม่ได้ และรั้วบังยามาเมื่อยืนหลัง ใน 7 ฉาก (ลานประตู 4 โซน + ทาง 1–2, 2–3, 3–4) อย่างน้อยภาพครอปจุดในรูป 1–2 ของคุณเป้ (`input/1.png 2.png`)
   - ลานประตูโซน 2: ไปโซน 1 และ 3 ได้ · โซน 3: ไปโซน 2 และ 4 ได้ (ใช้ travel.json ของ Codex ประกอบ ถ้าเปิดฉากเองไม่ได้)
   - หลักฐานภาพ Codex ใน `output/review/` อย่าให้เข้า main — ย้ายไป `Output/Review/2026-12-10-fn1-border/`
2. **NM1 ทัณฑบดี** — `codex/20261209T201142Z-6e8ec3b9` (`fa1b3857`) · เช็คว่าไม่เหลือ "บิดาทัณฑสูร"/"Tanthasura’s Father" ใน src (`git grep`)
3. **T1 เทสต์แดง** — `codex/20261209T203533Z-f551320b` (`df38fed6`) · ข้อที่แก้เทสต์ต้องตรวจพฤติกรรมจริง ไม่ใช่ลบ assert (ดูตารางในรายงาน)

## เกณฑ์รับงาน
1. แต่ละ merge มีข้อความขึ้นต้นด้วยรหัส ("FN1/GT1/GT2:", "NM1:", "T1:")
2. หลัง merge ครบ รันเทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` → **fail 0** (ถ้ายังตก ระบุชื่อ + ตกเพราะ branch ไหน แก้เองถ้าเป็นเรื่องเล็ก เช่น ?v ไม่ตรง)
3. push main · `https://hellopae.github.io/AVEGEE/version.json` = SHA ที่ push
4. ลบ worktree + branch ของ 3 run ที่ merge แล้ว (local+remote) · ไม่แตะอย่างอื่น
5. build note `Output/Dale/2026-12-10-avegee-merge-fn1-nm1-t1.md` + คำสั่ง revert · git status AGAPAE Agent สะอาด
6. ตอบ PASS หรือ FIX LIST สั้น ๆ
