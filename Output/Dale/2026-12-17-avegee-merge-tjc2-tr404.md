# Build note: AVEGEE merge TJC2 → TR404 (17 ธ.ค. 2569)

ผล: **PASS** · main หลัง merge = `7ac52d4c` · push แล้วที่ `hellopae/AVEGEE` main (`57cf377f..7ac52d4c`)

## สิ่งที่เปลี่ยน
| ลำดับ | merge commit | จาก branch (ลบแล้ว local+remote) |
|---|---|---|
| 1 TJC2 | `7a1c0aee` | `codex/20261216T173734Z-a44bf2af` (`f3a6c1c1`) |
| 2 TR404 | `7ac52d4c` | `codex/20261216T182242Z-de64ff55` (`b4211485`) |

repo: `/Users/agapae/agapae-work/AVEGEE` (ไม่แตะ `Documents/.../AVEGEE`) · ไม่แตะ worktree CT1 (`20261216T184903Z-1e286711`)

## ข้อ 1 รีวิว diff
- ไม่มี `output/` / `art-src` / `docs` ติด commit ทั้งสอง run
- TJC2: ภาพ `yama-teamJudgment-cut-01.webp` 3 ไฟล์ (asia/west/cyberhell, 1375x768 WebP) + `combat-skill-assets.js` ให้ cut-01 ของ teamJudgment ใช้ภาพโซนนั้นแทน fallback `th` + `ui.js` 1 บรรทัดใน `actorScenes` (teamJudgment ใช้โซนของการต่อสู้) + เทสต์
- TR404: `ui.js` ตั้ง `--room-image` เป็น URL เต็มด้วย `new URL(stBg(k), document.baseURI).href` (แก้ path เทียบกับ training.css) + เทสต์ใหม่ `tr404-training-background.test.mjs`
- ตรงขอบเขตใบงาน ไม่มี drive-by

## ข้อ 2 conflict ที่แก้
- `.gitignore` (ทั้งสอง merge): เก็บทุกบรรทัด `/output/coordination/...` (pf5, 2026-12-17-tjc2, 2026-12-17-tr404)
- `index.html` (ทั้งสอง merge): แท็ก `ui.js?v=` ทั้ง import map และ script tag ใช้ของ main แล้วเติม `-tjc2` ต่อจาก `tjc-` (`...questrewards-tjc-tjc2-f4a...`) และ `-tr404` ก่อน `-pf-border34` (ตำแหน่งเดียวกับที่ TR404 ใส่) ท้ายแท็กยังเป็น `...-sd5-sd7` ตามที่เทสต์บังคับ · `combat-skill-assets.js?v=` ใช้ของ TJC2 ไม่ชนกัน
- `tests/team-judgment-finish.test.mjs` รวมอัตโนมัติ ได้ทั้งเทสต์ TJC เดิมของ main และ TJC2 ใหม่ครบ (3321 เทสต์ผ่านยืนยัน)
- `src/ui.js` รวมอัตโนมัติ ไม่ชน

## ข้อ 3 เทสต์เต็ม
`node --test --test-concurrency=6 tests/*.test.mjs` → **3321 pass / 0 fail** (3319 เดิม + 2 ใหม่จาก TJC2/TR404) ใช้เวลา ~14 นาที (CT1 รันขนานทำให้ช้า)

## ข้อ 4 พรีวิว 8942 + ตรวจในเบราว์เซอร์ (Chromium ผ่าน Playwright)
- 8942 (python http.server PID 4832) รันจาก `~/agapae-work/.preview/main` ไม่ได้ kill · ดึง commit ด้วย `git fetch <path> main:refs/preview/mergetmp` + `checkout --detach` เป็น `7ac52d4c` (ลบ ref ชั่วคราวแล้ว) ไม่แตะ working tree ของ Documents
- ประสานพิพากษา: เปิดต่อสู้ในโซน th / asia / west / cyberhell → ภาพเปิดท่า cut-01 เป็นชุดของโซนนั้นทั้ง 4 โซน (ไทย=ชุดไทยพื้นลาวา · asia=ชุดกิโมโนซากุระ · west=ชุดขนสัตว์ออโรร่า · cyberhell=ชุดม่วงนีออน) · network โหลด `img/skills-v1/<zone>/yama-teamJudgment-cut-01.webp` ถูกโซน · ลำดับต่อเนื่องถูก: ภาพเปิด → เพื่อนพุ่ง/ยามาพุ่ง → rush → front → ฟัน → เมนูกลับมา
- เกมแบกหิน (ลานตรากตรำ ปุ่ม "ฝึกพละกำลัง"): overlay มีพื้นหลังลานชัดเจน · `--room-image` = `http://127.0.0.1:8942/img/rooms-wide/th-lan-v2.webp` (URL เต็ม) · ตรวจเพิ่ม asia/west/cyberhell `lan` และ cyberhell `krajok` ได้ URL เต็มและพื้นหลังโหลด · กดเริ่มได้ · **ไม่มี 404 และไม่มี console/page error**
- หลักฐาน: `Output/Dale/evidence-1217b/` (7 ไฟล์ 1.4 MB: `tjc2-opening-4zones.jpg`, `tjc2-<zone>-sequence.jpg` ×4, `tr404-th-lan-overlay.jpg`, `tr404-th-lan-after-start.jpg`)
- หมายเหตุ harness: เปิดต่อสู้ด้วย `G.zone=<zone>; G.abilities.teamJudgment=true; G.startBattle(soul); openBattle()` — ถ้าตั้ง `G.level=30` ด้วยมือจะเกิด error ใน `sideBody` (อ่าน `.name` ของ undefined) ซึ่งเกิดเหมือนกันในโซน th ที่ TJC2 ไม่แตะ จึงเป็นผลของการตั้งสเตตัสมือ ไม่ใช่ของ merge นี้ — ไม่ตั้ง level แล้ว error หาย
- ไม่ได้ตรวจหน้าจอมือถือ (ตามแนว Steam-first / UI มือถือพักไว้)

## ข้อ 5 push / deploy
push `57cf377f..7ac52d4c` main แล้ว · Deploy Pages ถ้าล้มเพราะเกิน 1 GB ไม่ถือว่างานตก (ตามที่ตกลง) · ตรวจที่ 8942

## ข้อ 6 ลบ worktree/branch
ลบ worktree + branch local + branch remote ของ 2 run แล้ว ไม่แตะ worktree อื่น (CT1 `20261216T184903Z-1e286711` ยังอยู่)

## วิธีตรวจต่อ (Chris/คุณเป้)
เปิด http://127.0.0.1:8942 กด Cmd+Shift+R · ต่อสู้โซนเอเชีย/ตะวันตก/ไซเบอร์เฮลล์ ใช้ "ประสานพิพากษา" ดูภาพเปิดท่า · ลานตรากตรำ (ไทย) ปุ่ม "ฝึกพละกำลัง" ดูพื้นหลัง

## วิธี rollback
`git revert -m 1 7ac52d4c 7a1c0aee` (เรียงจากใหม่ไปเก่า) · พรีวิว: `git -C ~/agapae-work/.preview/main checkout --detach 57cf377f`
