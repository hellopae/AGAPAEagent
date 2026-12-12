# Build note: AVEGEE merge DR1 (DR1b-1 + DR1b-2) — ลดขนาดเว็บ

วันที่ 12 ธ.ค. 2569 · ผู้ทำ Dale · ใบงาน `Output/Claudy/briefs/2026-12-12-avegee-merge-dr1b.md`

## ผล: PASS

## What changed / why
- merge `--no-ff` branch `codex/20261212T023117Z-6f6b1133` (DR1b-2 `edb2dd38`, ซ้อนบน DR1b-1 `a600ef96`) เข้า main ครั้งเดียว
- **merge commit `bec84ef1`** (`DR1: merge DR1b-1 (47541174) + DR1b-2 (6f6b1133) ...`) · ฐาน `cafabe3c` · push แล้ว `cafabe3c..bec84ef1`
- ทำไม: Pages deploy ก่อนหน้านี้ (TW3 `48924644658`, SR2 `48912577317`) ล้มเหลวเพราะ stage ใกล้/เกินเพดาน 1 GB (workflow เช็ค 1,000,000,000 ไบต์) — DR1 ตัดไฟล์ที่เกมไม่โหลดออกจาก stage และบีบสีของกลุ่มภาพที่ล็อก (alpha เท่าเดิมทุกพิกเซล)
- ไม่มีไฟล์ใน repo ถูกลบ (ตัดจาก stage เท่านั้น) · ไม่มีไฟล์ใน `img/workers/**`, `img/worker-rig-v1/**` ถูกแก้

## รีวิว diff `cafabe3c..edb2dd38` (489 ไฟล์)
- `.github/workflows/pages.yml`: `cp -r` -> `rsync -a --exclude-from=scripts/deploy-exclude.txt index.html .nojekyll src img audio _site/` · runner ubuntu มี rsync · CI รันผ่านจริง
- `scripts/deploy-exclude.txt` (ใหม่) 17 รายการ: terrain atlas เก่า, route v6/zone2-3-v4/zone3-4-v2, cut-arrive/freeze-west เวอร์ชันเก่า, nira-th เก่า, `img/**/*.md|txt`, prompts.json — เทสต์ `asset-paths-runtime.test.mjs` เดินหา URL ที่โค้ด/JSON/atlas/CSS อ้างถึงแล้วเทียบกับรายการ rsync จริง (`scripts/pages-files.mjs`) + มีเคสพิสูจน์ว่า guard จับการตัดเกินได้ (rest-pavilion, nira-th-hybrid)
- เทสต์ที่ถูกแก้ 11 ไฟล์ ไม่มีเทสต์ถูกลบ ไม่มี assertion หลวมเกินเหตุ: ส่วนใหญ่ปรับ regex ให้รับ cache tag `?v=dr1b1-*`/`-dr1b2` เพิ่ม (และบังคับว่า ui.js/preload ต้องลงท้าย `-dr1b2`), `30a`/`r2-battle-runtime` ส่ง `revisedImageUrl` เข้า fixture แล้วตรวจ `image.src` เพิ่ม, `prune-catalogs` ใช้ fixture ไฟล์ที่ถูกตัดจริง
- ไม่มี `output/` หรือภาพหลักฐานใน commit (`.gitignore` เพิ่มแค่ 2 โฟลเดอร์ coordination)
- ภาพ 454 ไฟล์ที่ถูกบีบ: ตรวจเอง (`PIL`) เทียบ `cafabe3c` กับ main — ขนาดพิกเซลและ alpha channel เท่าเดิม **ทุกไฟล์** ยกเว้น 1 ไฟล์ที่ตั้งใจย่อ: `img/minigames/sala-books-v2.webp` 2172x724 -> 1200x400 (โค้ด `src/minigames/sala.js` ปรับ viewBox ด้วย `BOOK_SCALE = 100/181` สอดคล้อง และตรวจในเกมแล้วว่าหนังสือตรงช่อง)
- ข้อสังเกตเล็ก (ไม่บล็อก): `scripts/pages-files.mjs` พึ่ง output ของ `rsync --list-only` — บน Mac ใช้ openrsync, บน CI ใช้ GNU rsync · เทสต์ที่ใช้มันรันบน Mac เท่านั้น (CI ไม่รันเทสต์) ผ่านทั้งคู่ในส่วนที่ใช้

## เทสต์
- `SITE_ROOT=<stage> node --test --test-concurrency=4 tests/*.test.mjs` บน main (`bec84ef1`): **2,947 pass / 0 fail / 0 skip** (ตั้ง `SITE_ROOT` ให้เทสต์ guard ตรวจ stage ที่สร้างจริงด้วย)

## ขนาด stage
- สร้างแบบเดียวกับ workflow บนเครื่อง: 774,758,615 ไบต์ (746 MB), 3,482 ไฟล์
- **CI จริง** (run `48927273510`): `staged bytes: 774752467`, `files: 3481` (< 1,000,000,000) · ก่อน DR1 ~1,015.8 MB

## ตรวจในเกม (Chromium/Playwright 1280x800 + มือถือ 390x844) — เสิร์ฟ stage ที่ตัดแล้วที่ 8943 (ปิดแล้ว) · 8942 ไม่ได้แตะ
| รายการ | ผล |
|---|---|
| คลาน 150 ขั้น `scripts/asset-404-scan.py` (4 โซน, ทุกปุ่ม HUD, ต่อสู้ 1/3 ตัวทุกชนิด, สอบสวนทุกโซน) | 0 x 4xx, 0 รูปพัง, 0 page error |
| 4 โซน + สถานีทุกแห่งวางบนแผนที่ (st-*) | ภาพชัด ไม่มีขอบเพี้ยน (`stage-zone-*.jpg`) |
| ต่อสู้ธรรมดา 4 โซน + ร่ายสกิล (ไอคอนวงล้อคำสั่ง, ท่า ยามาถือดาบ) | ปกติ (`stage-battle-*`, `stage-cast-*`) |
| คัตซีนบอส (วาลดริก, โทรจัน-9, หงอคง) เต็มจอ 1672x941 | โหลดครบ ภาพไม่เพี้ยน (`stage-boss-*-card.jpg`) |
| หน้าสอบสวน + กดข้ออ้างที่ขัดแย้ง -> ท่าตกใจเฉพาะตัว 4 โซน | ท่าตกใจขึ้นถูกต้อง (`stage-trial-*-press*`) |
| ต่อสู้กับวิญญาณขัดขืนจนชนะ (th, west) -> การ์ดตกใจมุมขวาล่าง | การ์ดตกใจขึ้นถูกต้อง (`stage3-soulwin-*`) |
| ยามาฟันดาบ/ถือดาบ, rig ยามา-นิรา | ขึ้นปกติในฉากต่อสู้/เมือง (ฟันดาบเฉพาะเฟรมต่อสู้วิญญาณ: `stage3-soulswing-*`) |
| มินิเกมศาลาเอกสาร (mount `sala.js` ตรง ในหน้าเกมจริง) | หนังสือ 4 สีคมชัด ตรงกลางช่อง ไม่โดนตัดขอบ (`stage2-sala.jpg`) |
| ถอดรหัสทุกไฟล์ภาพที่ถูกบีบ 454 ไฟล์ผ่านเบราว์เซอร์จาก stage | 454/454 ถอดรหัสได้ |
- หมายเหตุ: ไม่ได้เล่นผ่านทุก event/คัตซีนของทั้ง 4 โซน — ส่วนที่ไม่ได้เปิดเองมีเทสต์ guard (เดิน URL ที่โค้ดอ้างถึงทั้งหมดเทียบ stage) คุ้มครองอยู่

## Deploy
- GitHub Actions `Deploy Pages` run **48927273510**: success (1m16s)
- Live: https://hellopae.github.io/AVEGEE/ -> `version.json` = `{"build":"bec84ef1"}` · หน้าเกมโหลดได้ที่ 390x844 และ 1280x800: 0 x 4xx, 0 รูปพัง (`live-mobile-*`, `live-desktop-*`) · มี requestfailed แค่ `intro-opening-v3.mp4` ที่ถูกยกเลิกตอนกดข้ามอินโทร (ไฟล์เปิดได้ HTTP 200 — ปกติ)

## วิธีตรวจ (Chris/Kittanate)
1. เปิด https://hellopae.github.io/AVEGEE/ (กด Ctrl/Cmd+Shift+R) แล้วดู DevTools Network ไม่มี 404
2. เล่นเข้าโซน 2-4, ต่อสู้ 1 ครั้ง, เปิดศาลสอบสวนวิญญาณแล้วกดข้ออ้างที่ขัดแย้ง (ท่าตกใจ), เปิดมินิเกมศาลาเอกสาร
3. ภาพหลักฐาน: `Output/Dale/evidence-dr1/` (JPEG)

## Rollback
- `git revert -m 1 bec84ef1` บน `/Users/agapae/agapae-work/AVEGEE` แล้ว push (แต่ stage จะกลับไปเกิน ~1 GB ทำให้ Pages ล้มอีก — ถ้าต้องถอยจริงให้ถอยเฉพาะภาพที่มีปัญหา: แก้ path ใน `scripts/deploy-exclude.txt` หรือคืนไฟล์จาก `cafabe3c` ไม่ต้อง revert ทั้งก้อน)

## Cleanup
- ลบ worktree + branch local และ remote ของ DR1b-1 (`codex/20261212T015613Z-47541174`) และ DR1b-2 (`codex/20261212T023117Z-6f6b1133`) แล้ว · ไม่แตะ worktree/branch TW1c/TW1d/TW1e/`037dee5b` หรือ TW1f
- ปิดเซิร์ฟเวอร์ 8943 ที่เปิดเอง · 8942 ยังรันอยู่
