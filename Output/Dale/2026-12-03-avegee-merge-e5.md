# Dale — merge E5 ต้นไม้ชายแดน 3–4 (toby/e5) → main

**วันที่:** 3 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` · main เดิม `2c7aa526` → **ใหม่ `46e68561`** (push แล้ว ไม่ force)
**ผลรวม: PASS ตามเกณฑ์ 1–5** (มีงานเพิ่มนอกใบงาน 2 จุด ดูข้อ 3)

## URL / ยืนยันบนของจริง
- https://hellopae.github.io/AVEGEE/ · `version.json` = `{"build":"46e68561","time":"2026-12-03T05:59:46Z"}`
- ตรวจบน Pages จริง (Chromium headless): ชายแดน 3–4 กรอบ 390×844 ต้นไม้ไหว (pieces/moving ตัวอย่าง 10 ครั้ง ไหวทุกครั้ง 2–5 ต้น) · เมืองโซน 1–4 + ชายแดน 3 เส้น: ไม่มี response >=400 ไม่มี console error ไม่มีคำเตือน tree-sway
- `terrain-0-0-notrees.webp` บน Pages = 559,290 ไบต์ (ตรงกับในเครื่อง = lossy)

## 1. รีวิว diff E5 (`2c7aa526..981cf6b2`) — ผ่าน
- ไม่แตะ walk mask / สะพาน / รั้ว / อาคาร (layout เปลี่ยนแค่บรรทัด `scenery` ใน `frontier-layout-west-cyberhell.js`)
- ชิ้น `-front` สร้างด้วยสคริปต์ `scripts/art/e5-border34-trees.py` จากชิ้นเดิม: RGB = terrain notrees, alpha = alpha ชิ้นเดิมลบ silhouette สไปรต์ — ไม่มีการวาดใหม่ (ภาพซ้อนเทียบก่อน/หลังที่ต้น 8 ถูก: ต้นเดิมหาย สไปรต์วางตรงที่)
- cache id: `route-scenery` `tree-sway` `dungeon-view` (ทั้ง 2 entry) `frontier-layout-west-cyberhell` `tree-clump-stems` อยู่ใน importmap ครบ
- ไม่มีโค้ดดีบัก · สคริปต์หลักฐาน/ข้อมูล/docs อยู่ใน `scripts/` `docs/` ซึ่ง workflow Pages allowlist ไม่ deploy
- merge `--no-ff` = `6b6e8d27`

## 2. ข้อตัดสิน 1 — terrain notrees เป็น lossy (commit `5828893c`)
| | ก่อน | หลัง |
|---|---|---|
| 6 ช่อง `terrain-{0-0,0-1,0-2,1-0,1-1,1-2}-notrees.webp` | **11.02 MB** (VP8L, 1.73–1.96 MB/ช่อง) | **2.98 MB** (VP8 lossy, 0.43–0.56 MB/ช่อง) |
| ช่องเดิมแบบ lossy 6 ช่องเดียวกัน (อ้างอิง) | 3.13 MB | |

- `cwebp -q 90 -m 6` จาก PNG ที่ถอดจาก lossless (ไม่ resize ไม่ปรับสี) · ไม่รู้ q ของช่องเดิม จึงใช้ q90 ตามใบงาน — ขนาด 0.56 vs 0.60 MB ของช่อง 0-0 เดิม ใกล้กัน (q88 ได้ 0.52, q85 ได้ 0.46)
- PSNR ล้วน vs lossless: 39.0 dB (ช่อง 0-0) / 39.9 dB (ช่อง 1-2) · ตรวจด้วยตาภาพซูม 4× สองจุด (ต้น 8 ที่ลบ ช่อง 0-0 · ต้น 12 พื้นหินปูถนนข้างไฟ ช่อง 1-2): ไม่เห็นรอยบีบ/บล็อก ขอบรั้วทองคม พื้นหินปูเรียบขึ้นเล็กน้อยเฉพาะที่ซูม 4×
- ชิ้น `-front` 13 ชิ้นสร้างใหม่ด้วยสคริปต์เดิมจากพื้น lossy (ก่อนสร้างใหม่ พิกเซลที่ต่างจากพื้นเกิน 16 ระดับมี 2–5% ต่อชิ้น = ขอบตัดกันได้) รวม 403 → 383 KB · `scripts/data/e5-border34-layers.json` ไม่เปลี่ยน
- สไปรต์ `-only` คง lossless · ต้นฉบับ lossless ไม่ได้เก็บใน repo (อยู่ใน git history ที่ `6b6e8d27`)

## 3. ข้อตัดสิน 2 และ 3 (+ สาเหตุที่ต่างจากที่ใบงานคาด)

### 3a. คำเตือน `town-tree-th-v1` — รันสคริปต์แล้วไม่เปลี่ยนอะไร สาเหตุจริงอยู่ที่ `tree-sway.js` (commit `46e68561`)
- รัน `split-tree-clumps.py town-tree-th-v1` ใหม่ → ไฟล์ข้อมูลเหมือนเดิมทุกไบต์ (`source_sha1` ตรงกับภาพปัจจุบัน `39386048…`, fingerprint gap 0.65) · ภาพไม่ได้ถูกวาดใหม่หลัง E3 ตามที่เข้าใจ
- คำเตือนเกิดตอนวาดต้นไม้ขนาดเล็ก (มือถือ 390×844 / ซูมไกล): `fingerprintGap` ตาราง 16×16 บนภาพกว้าง <~40 px อ่านได้ 20+ (วัดเอง: 32 px = 21, 128 px = 4) เกินเกณฑ์ 14 → `type.state='off'` ทั้ง session ต้นไม้ที่เหลือหยุดนิ่งตลอด
- แก้บรรทัดเดียว: ตรวจ fingerprint เฉพาะภาพ ≥64×64 px (`bakePieces`) · cache id `tree-sway.js` ต่อท้าย `-fp`
- ผล: มือถือ 390×844 เมืองโซน 1–4 ไม่มีคำเตือน ต้นไหว (th: ไหว 1–4 จาก 13 ต้น) · เดสก์ท็อป 1100×700 ไหวปกติ

### 3b. 404 `img/intro-zone2.webp` / `intro-zone3.webp` — แก้แล้ว (commit `fa8dea07`)
- สาเหตุ: `openZoneArrival` ใน `src/ui.js` เรียก `artUrl('intro-zone'+n)` ซึ่งตัดสินโฟลเดอร์ตาม **โซนปัจจุบัน** ไม่ใช่โซนที่กำลังเปิดฉาก ถ้าโซนเปลี่ยนก่อนกล่องเปิด (เจอตอนกระโดดโซนเร็วกว่า 2 วินาทีในสคริปต์หลักฐาน) จะขอ `img/intro-zone2.webp` ที่ไม่เคยมี (ไฟล์จริงคือ `img/Asia/intro-zone2-asia.webp` ฯลฯ) → 404 → fallback เป็น scene
- แก้: `artUrl(..., 'png', z.k)` (พารามิเตอร์ `sourceZone` ที่มีอยู่แล้ว) · cache id `ui.js` ต่อท้าย `-e5intro` (ทั้ง importmap และ entry script)
- เล่นปกติ (ไม่รีบข้ามโซน) ไม่เคย 404 อยู่แล้ว — นี่เป็นการกันเงื่อนไขแข่งกัน ไม่ต้องวาดภาพใหม่

## 4. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs`
- รันหลังข้อตัดสิน 1–3 ครบ (HEAD `46e68561`): **tests 2742 · pass 2728 · fail 14 · cancelled 0**
- 14 ข้อที่ตก = ชื่อเหมือน `Output/Review/2026-12-03-e4/full-test-failures-14-after.txt` ทุกข้อ (diff ว่าง) → **ไม่มีข้อตกใหม่** · (รันก่อนแก้ tree-sway ก็ได้ผลเท่ากัน 2742/2728/14)
- `e5-border-trees` + `b34-redraw-art`: 10/10 ผ่าน
- เกมโหลดใน Chromium: ชายแดน 3–4 มี 8 ต้นบนจอ ไหว 12/12 ตัวอย่าง · net 4 จุด: err [] bad [] · เมือง 4 โซน + ชายแดน 3 เส้น: ไม่มี 404/error

## 5. push + ล้างสาขา
- `git fetch` ไม่มีของใหม่ใน origin/main → `git push origin HEAD:main` (`2c7aa526..46e68561`) ไม่ force · workflow Deploy Pages สำเร็จ
- ลบ worktree `/Users/agapae/agapae-work/.toby-worktrees/e5` + branch `toby/e5` (local+origin) · ลบ worktree `…/.codex-worktrees/20261203T020210Z-88e7879c` + branch `codex/20261203T020210Z-88e7879c` (local+origin; tip `93137cec` อยู่ใน main แล้ว)
- ไม่แตะ worktree/branch ของ Codex ที่กำลังรัน (`20261203T052637Z-73a406e5`, `20261203T052640Z-4abb74b6`, `20261203T054830Z-21d26b81`) · ไม่รัน `git worktree prune` · `git status` สะอาด (เหลือแค่ `?? .codex-worktrees/` ที่ไม่ได้ track มาตลอด)

## commit ที่เข้า main (ใหม่นอกเหนือ 5 ของ Toby)
`6b6e8d27` merge E5 · `5828893c` terrain lossy + front สร้างใหม่ · `fa8dea07` intro-zone 404 · `46e68561` tree-sway fingerprint

## Rollback
- ย้อนทั้งหมด: `git revert 46e68561 fa8dea07 5828893c` แล้ว `git revert -m 1 6b6e8d27` → push → Pages deploy เอง ~2 นาที
- ย้อนเฉพาะ lossy: `git checkout 6b6e8d27 -- img/frontier-route/zone3-4-v3/` (กลับ lossless 11 MB)
- ย้อนเฉพาะคำเตือน tree-sway: revert `46e68561` (ต้นไม้เล็กจะกลับไปหยุดนิ่งเมื่อ fingerprint เพี้ยน)

## วิธีเช็ค (สำหรับ QA)
เปิดเกม → ไปชายแดน 3–4 (ตะวันตก→ไซเบอร์เฮลล์) ดูต้นสน 12 ต้นไหวตามลม ไม่มีต้นซ้อน/ขอบสว่างรอบต้น · ลองกว้าง 390 px · ดู console ว่าไม่มี `tree-sway:` warning และไม่มี 404
