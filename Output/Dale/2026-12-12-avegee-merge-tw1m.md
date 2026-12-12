# Build note: AVEGEE merge TW1m (ท่าเดินข้างแบกของ 12 ชุด 4 โซน)

วันที่ 12 ธ.ค. 2569 · ใบงาน `Output/Claudy/briefs/2026-12-12-avegee-merge-tw1m.md` · repo `/Users/agapae/agapae-work/AVEGEE`

## อะไรเปลี่ยน
- merge `--no-ff` ของ `codex/20261212T133211Z-2ffcf629` (4fe88181) เข้า main เป็น commit **`e66fadb1`** (`TW1m: ...`)
- โค้ด: `drawCarrySide()` + `carrySideArt()` ใน `src/workers.js` — แถวข้างของท่าแบกของ (ข้าว/กิ่งงิ้ว/เศษดาบ) ใช้ atlas `img/workers/worker-<zone>-carry-side-v1.webp/.json` เลือกเฟรมตามระยะเดินด้วย `thaiSideWalkFrame`; ขึ้น/ลงใช้ชีต carry เดิม; ถ้า atlas ยังไม่พร้อม/ผิดรูป ใช้ชีตเดิม
- ไฟล์: atlas ใหม่ 4 โซน (+json), เทสต์ `tests/tw1m-worker-carry-side.test.mjs`, `img/preload-catalog.json` (+4), `.gitignore`, `docs/art-reviews/2026-12-12-tw1m/metrics.md`

## ทำไม
คุณเป้ผ่านต้นแบบ TW1l (12 ธ.ค.) และสั่งให้ทำครบ 12 ชุด: แขนตรงท่าเดินมือเปล่า หัวนิ่ง

## รีวิว diff (ขั้น 1) `d10cfe1e..4fe88181`
- 13 ไฟล์ ตรงขอบเขตใบงาน ไม่มี `output/` ติดมา ไม่แตะ Dam / cook / ท่าเดินมือเปล่า / ชีต carry เดิม
- เงา: `drawCarrySide` วาดวงรี `height*.22 x height*.065` ที่ `(w.x, w.y-2)` สี `rgba(14,8,18,.28)` **ตรงกับ `drawStrip` ทุกค่า** และ return ก่อนถึง `drawStrip` จึงไม่ซ้อน
- ขนาด: `size=height*set.scale`, cell 320, เท้า (160,320) ตรงกับที่ `drawWorkerPose` ใช้; scale atlas = 1 ทุกชุด ยกเว้น th ถาด (carry) = **1.041** ซึ่งตรงกับ scale แถวข้างของ `worker-th-carry-v1.json` (แถวลง 1.058 ต่างจากข้างราว 1.6% ยอมรับได้ ดูในเกมไม่เห็นกระโดด) ส่วน thorns/shards = 1 ตรงกับชีตเดิม
- เมื่อ atlas ไม่ผ่านตรวจ (cell/foot/จำนวนเฟรม/กรอบเฟรม) ไม่ถูกเปิดใช้ -> fallback ชีตเดิม

## เทสต์ (ขั้น 3)
`node --test --test-concurrency=6 tests/*.test.mjs` บน main (e66fadb1): tests 2954, pass 2954, **fail 0**

## ตรวจในเกม (ขั้น 4) `http://127.0.0.1:8942` (เซิร์ฟเวอร์เดิม cwd = AVEGEE ไม่ได้ kill)
- Playwright/Chromium สด ผ่านทางวาดจริงของเกม (scene.js -> drawWorker): จ้างอสูรผู้ช่วยในเกมจริง แล้วตรึงค่าสถานะ (x, y, cargo, meal, face, heading, walkDistance) เพื่อควบคุมเฟรม — 4 โซน x 3 ของ (ข้าว, กิ่งงิ้ว, เศษดาบ) x หันขวา/ซ้าย x 12 ก้าว + หยุด + ลง/ขึ้น สลับกลับข้าง = 12 ชุด 34 ภาพต่อชุด
- เครือข่าย: โหลด `worker-{th,asia,west,cyberhell}-carry-side-v1.webp/.json` ครบ 4 โซน, **ไม่มี 404 / console error / pageerror** (`errors: []`)
- ผลดูภาพ: ขาก้าวสลับตามระยะ ไม่ไถล ไม่กระพริบ; หยุดแล้วยืนนิ่งเฟรมแรก; เดินข้าง <-> ลง/ขึ้น เท้าอยู่ตำแหน่งเดิม ขนาดไม่กระโดด; ของที่แบกอยู่ที่แขนถูกต้องทั้งถาด/มัดหนาม/ตะกร้าเศษ
- หมายเหตุสำหรับการทดสอบ: โซน 3 ต้องตั้ง event `westHypnotized/westVampireBreach/westLoki` เป็น cleared ในหน่วยความจำ ไม่งั้นเกมซ่อนอสูรผู้ช่วยทั้งหมด (พฤติกรรมเดิม) ครั้งแรกจึงไม่เห็นตัวและไม่โหลด atlas west
- **ไม่ได้ถ่ายแยก** ท่าเดินมือเปล่า/ท่าทำงาน Dam/คนทำอาหารในเกม: diff ไม่แตะโค้ดทางนั้น (drawWorker เปลี่ยนเฉพาะกิ่ง carry แถว <2) และเทสต์เดิมผ่านครบ
- ไม่ได้ทดสอบความกว้างมือถือ (Steam first พัก UI มือถือ; งานเปลี่ยนเฉพาะ sprite)
- ภาพ: `Output/Dale/evidence-tw1m/{th,asia,west,cyberhell}-{rice,thorns,shards}.png` (แต่ละไฟล์ 9 คอลัมน์: แถว 1-2 หันขวา เดิน 12 ก้าว+หยุด+ลง/ขึ้น, ต่อด้วยหันซ้ายแบบเดียวกัน), `live-pages-cyberhell-shards.png`, `results.json` (รันหลังสุดเป็น west อย่างเดียว), `codex-notes/` (สคริปต์/log ของ Codex ไม่รวมภาพ)

## Deploy (ขั้น 5)
- push `d10cfe1e..e66fadb1` main (ไม่ force)
- GitHub Actions Deploy Pages run id **48985583418** success
- https://hellopae.github.io/AVEGEE/version.json -> `{"build":"e66fadb1","time":"2026-12-12T14:28:56.689Z"}`
- atlas บนเว็บขนาดตรงกับในเครื่อง (th 425316, asia 356272, west 400548, cyberhell 271630 B)
- ตรวจซ้ำบนเว็บจริงด้วย Playwright (cyberhell, 3 ของ): โหลด carry-side ครบ ไม่มี error

## เก็บกวาด worktree (ขั้น 6)
ลบด้วย `git worktree remove` (ไม่ใช้ --force) ลำดับชั้นในสุดก่อน + `git branch -D` local ทั้งหมด (ทุก branch มี remote ตรง SHA เดียวกัน ไม่มีคอมมิตที่หายไป):
| ชุด | run | tip |
|---|---|---|
| TW1c | cae8dafe | 6828cc95 |
| TW1d | 9b57339e | 371bffb1 |
| TW1e | 6b533401 | 86dfaaa0 |
| TW1f | b494148e | 7f30514a |
| TW1g | 79647a0a | 3f084829 |
| TW1i | 56a43715 | 7f7dfe33 |
| TW1j | 4ba64c72 | 65d94d30 |
| TW1k | c962309e | 33cad2e4 |
| TW1l | d28ebf1f | a351d85b |
| TW1m | 2ffcf629 | 4fe88181 (merge แล้ว, ลบ remote ด้วย) |

branch remote ของ TW1c-TW1l ยังอยู่ครบ
**TW1h = run `5604ca1f`** (อ่านจาก task.md: "ใบงาน Codex TW1h") — ใบงานสั่งห้ามแตะ 5604ca1f ด้วย และมีไฟล์ tracked แก้ค้าง 32 ไฟล์ จึง **ไม่ลบ** (ขัดกันในใบงานเอง: ให้ลบ TW1h แต่ห้ามแตะ 5604ca1f)

### worktree ที่ไม่ได้แตะ (รายงานสถานะ)
| run | branch/commit ล่าสุด | ของค้าง | สถานะ run |
|---|---|---|---|
| 037dee5b | `codex/20261211T150850Z-037dee5b` bbe1da64 (remote ตรง) | ไม่มี | ready_for_review |
| 85e928d4 (TW3d รอบแรก) | `codex/20261212T063504Z-85e928d4` 7acc46bc (ไม่มี remote) | tracked แก้ค้าง 1 ไฟล์ (`.gitignore`) | running |
| 5604ca1f (TW1h) | `codex/20261212T050625Z-5604ca1f` 3f084829 (ไม่มี remote) | tracked แก้ค้าง 32 ไฟล์ + untracked 4 | running |

ทั้งสามยังเหลือ worktree + branch local

## Rollback
`cd /Users/agapae/agapae-work/AVEGEE && git revert -m 1 e66fadb1` แล้ว `npm run build` + push -> Pages deploy ใหม่ (โค้ดจะกลับไปใช้ชีต carry เดิม) · กู้ branch TW1m: `git branch codex/20261212T133211Z-2ffcf629 4fe88181` · กู้ branch TW1c-l จาก `origin/codex/...`

## ขั้นตอนตรวจให้ Chris
1. เปิด https://hellopae.github.io/AVEGEE/ (Cmd+Shift+R), เช็ก `version.json` = e66fadb1
2. จ้างอสูรผู้ช่วย ให้แบกข้าว/กิ่งงิ้ว/เศษดาบ เดินด้านข้างซ้าย/ขวา ในโซน 1-4: ขาก้าวตามระยะ ไม่ไถล หัวนิ่ง หยุดแล้วยืนนิ่ง
3. ตอนเปลี่ยนไปเดินขึ้น/ลง ขนาดตัวไม่กระโดด
4. ท่ามือเปล่า ท่าทำงาน Dam และคนทำอาหารเหมือนเดิม
