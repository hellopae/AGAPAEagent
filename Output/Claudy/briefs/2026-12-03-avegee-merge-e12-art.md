# ใบงาน Dale: รีวิว + merge E1/E2 (Toby) และงานวาด Codex ที่คุณเป้ผ่านแล้ว

**ผู้ทำ:** Dale · **วันที่:** 3 ธ.ค. 2569 · repo: `/Users/agapae/agapae-work/AVEGEE` (clone ของ Claude) main = `6cdad053`
ห้ามแตะ `/Users/agapae/Documents/Work PAE/Claude/AVEGEE` (clone ของ Codex app)

## สิ่งที่ต้อง merge (ตามลำดับ)
1. **Toby E1/E2** สาขา `toby/e12` (worktree `/Users/agapae/agapae-work/.toby-worktrees/e12`) · commit `447371f5` (E1) + `56371ef0` (E2)
   รายงาน: `Output/Toby/2026-12-03-avegee-e12.md` · หลักฐาน: `Output/Review/2026-12-03-e12/` · ใบงาน: `Output/Claudy/briefs/2026-12-03-avegee-e12-effects.md`
2. **งานวาด Codex ที่คุณเป้ OK แล้ว** (สาขาอยู่ใน origin และใน `/Users/agapae/agapae-work/.codex-worktrees/<run_id>`):
   - `codex/20261202T184529Z-14efada2` วิญญาณโซน 3 (18 ไฟล์ img/z3-events)
   - `codex/20261202T185756Z-a0025f2b` ภาพเปิดสาขาโซน 2 + `img/z2-events/cut-yomathat-flame-lamp-asia.webp` (ใหม่)
   - `codex/20261202T185756Z-56e3246d` ถ้ำยมทัตขวาง + ท่าเรือ (img/z1-events)
   - `codex/20261202T184529Z-e6cb4a52` แบบบิดาทัณฑสูร (เฉพาะ docs/art-reviews)
   **ห้าม merge** `codex/20261202T190811Z-63f5d248` (วิญญาณโซน 4) และ `codex/20261202T190811Z-c516269f` (ถ้ำบิดาแบบ B) — ยังรอคุณเป้

## ขั้นตอน
1. รีวิว diff ของ Toby: แก้แค่โค้ดเอฟเฟกต์/ข้อมูลมาสก์ ไม่แตะภาพศิลป์ · cache id ใน importmap ครบ · ไม่มีโค้ดดีบัก · เทสต์ที่ Toby แก้ (`weather-a`, `weather-b`, `l3-biome-weather`, `scene-fx`) แก้เพราะคุณเป้สั่งเลิกแบ่งครึ่งเอฟเฟกต์ — ตรวจว่าแก้เฉพาะส่วนนั้น ไม่ได้ลดการตรวจอื่น
2. รีวิว diff งานวาด: แตะเฉพาะ `img/` และ `docs/art-reviews/` · ขนาด px เดิม · ไม่มีไฟล์อื่น
3. merge `--no-ff` ทีละสาขาเข้า main ของ clone เรา
4. **ผูกภาพตะเกียง (TX6a):** ใน `src/z2-gate.js` หน้าต่าง `GATE.flameNotice` ยังไม่มีรูป → ใส่ `art:'img/z2-events/cut-yomathat-flame-lamp-asia.webp'` ให้แสดงแบบเดียวกับหน้าต่างอื่นที่มี `art` · bump cache id ที่จำเป็น · เพิ่มเทสต์สั้น ๆ ว่า flameNotice มี art และไฟล์มีอยู่จริง · commit แยก
5. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs > "$TMPDIR/t.log" 2>&1` · ฐาน 14 ข้อตกเดิม (Toby วัด E2: 2713/2699/14) · เกณฑ์: **ไม่มีข้อตกใหม่**
6. push main ตาม `docs/git-push-protocol.md` (fetch → rebase ถ้าขยับ → push ไม่ force) · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่
7. ล้างสาขาที่ merge แล้ว: `git worktree remove` ของ Toby e12 และ Codex 4 run ที่ merge · ลบ branch local + origin ของ 4 run Codex และ `toby/e12`

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวข้อ 1–2 ผ่าน
2. merge ครบ 5 สาขา ไม่ merge 2 สาขาที่รอคุณเป้
3. หน้าต่างยมทัตฝากไฟแสดงรูปตะเกียง
4. เทสต์เต็มไม่มีข้อตกใหม่ (ระบุ tests/pass/fail จริง)
5. push + Pages ตรง SHA · ล้างสาขาแล้ว
บันทึกผลที่ `Output/Dale/2026-12-03-avegee-merge-e12-art.md`
