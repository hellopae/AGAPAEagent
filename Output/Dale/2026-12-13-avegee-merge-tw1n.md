# Build note: AVEGEE merge TW1n (แก้ท่าเดินข้างไทยแบกมัดหนาม)

วันที่ 13 ธ.ค. 2569 · ใบงาน `Output/Claudy/briefs/2026-12-13-avegee-merge-tw1n.md` · repo `/Users/agapae/agapae-work/AVEGEE`

## อะไรเปลี่ยน
- merge `--no-ff` ของ `codex/20261212T160631Z-559d0e0c` (67728528) เข้า main เป็น **`ed959bf0`** (`TW1n: ...`)
- `worker-th-carry-side-v1` -> `v2` (webp + json) แก้เฉพาะ set thorns; carry/shards ไม่เปลี่ยน
- `workerCarryFiles()` ใน `src/workers.js`: th + `-side` ใช้ v2; `index.html` แท็ก `?v=...-tw1n`; `img/preload-catalog.json`; เทสต์; `.gitignore`
- ไฟล์เพิ่มนอกรายการใบงาน: `docs/art-reviews/2026-12-12-tw1n/metrics.md` (เอกสาร metrics ของ Codex ไม่กระทบรันไทม์)

## รีวิว diff (ขั้น 1)
9 ไฟล์ ไม่มี `output/` ติดมา; `git grep worker-th-carry-side-v1` บน main หลัง merge เหลือเฉพาะ `docs/art-reviews/2026-12-12-tw1m/metrics.md` (บันทึกประวัติ) ไม่มีโค้ด/แคตตาล็อกอ้างอีก

## เทสต์ (ขั้น 3)
`node --test --test-concurrency=6 tests/*.test.mjs`: tests 2955, pass 2955, fail 0

## ตรวจในเกม (ขั้น 4) `http://127.0.0.1:8942` (ไม่ได้ kill)
Playwright/Chromium DPR 2 จ้างอสูรผู้ช่วยโซนไทยจริง ตรึง x/y/cargo/face/walkDistance: ถาดข้าว, มัดหนาม, ตะกร้าเศษ x หันขวา/ซ้าย x 8 ระยะเดิน
- โหลด `worker-th-carry-side-v2.json/.webp` จริง, ไม่มี 404, ไม่มี console/page error (`results.json`)
- มัดหนาม: ไม้พาดไหล่ต่อเนื่องถึงมัด, ลำตัวตรงขา, ขาก้าวสลับ; ข้าว/เศษดาบปกติ
- ภาพ: `Output/Dale/evidence-tw1n/th-{thorns,rice,shards}-walk-right-left.png` (แถวบนขวา แถวล่างซ้าย), `full-*.png`, `results.json`
- ไม่ได้ทดสอบ: โซนอื่น (ไม่ได้แตะ), มือถือในเกมจริง (Steam first)

## Deploy (ขั้น 5)
- push `e66fadb1..ed959bf0` (ไม่ force); Deploy Pages run id **49003389449** success
- `version.json` บนเว็บ = `{"build":"ed959bf0"}`; v2.webp บนเว็บ 360,904 B ตรงในเครื่อง; v2.json 200; workers.js บนเว็บมีตรรกะ v2 และ importmap มี `tw1n`
- เปิดเว็บจริงที่ความกว้าง 390 โหลดได้ ไม่มี error/404 (ยังไม่ได้ดูภาพ sprite บนเว็บจริง คุณเป้ยังต้องดู)

## ขั้น 6
ไม่ลบ worktree `/Users/agapae/agapae-work/.codex-worktrees/20261212T160631Z-559d0e0c` และ branch `codex/20261212T160631Z-559d0e0c` (67728528)

## Rollback
`cd /Users/agapae/agapae-work/AVEGEE && git revert -m 1 ed959bf0` + `npm run build` + push

## ให้ Chris/คุณเป้ตรวจ
เปิด https://hellopae.github.io/AVEGEE/ (Cmd+Shift+R) เช็ก version.json = ed959bf0; โซน 1 จ้างผู้ช่วย ให้แบกมัดหนาม เดินข้างซ้าย/ขวา: ไม้ต่อเนื่อง ลำตัวตรงขา
