# Dale — merge CT1 (โรงอาหารโซน 1 + ลบป้าย "จุดฝึก") เข้า AVEGEE main

วันที่ 17 ธ.ค. 2569 · ใบงาน `Output/Claudy/briefs/2026-12-17-avegee-merge-ct1.md`

## ผลลัพธ์
- **main = `2c3876d0`** "CT1: โรงอาหารโซน 1 — พื้นที่เดิน + ชั้นหน้า + ลบป้ายจุดฝึก" (merge `--no-ff` ของ `dd99b3eb` บน base main `7ac52d4c`) · push แล้ว `7ac52d4c..2c3876d0`
- เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` → **3324 pass / 0 fail** (3321 เดิม + 3 ใหม่ใน `ct1-canteen.test.mjs`)

## ข้อ 1 รีวิว diff
16 ไฟล์ตามใบงาน: `src/room.js`, `src/room-open-areas.js`, `src/ui.js`, `index.html`, ภาพ `img/rooms-wide/th-canteen-*.webp` 8 ไฟล์ (counter 1–5, front-v2, kitchen, shelf — ทุกไฟล์ .webp), เทสต์ 3 ไฟล์ (`ct1-canteen` ใหม่, `sl5-lan-room`, `fb3-t10-room-fx`), `.gitignore` (+ `/output/coordination/2026-12-17-ct1/`) · **ไม่มี output/ art-src/ docs/ ติด commit**
- โค้ด: `TH_CANTEEN_ROOM` (พื้นเดิน poly + 2 hole เคาน์เตอร์/ครัว, จุดยืน, ทางออก) · `canteenServerPoint` (คนเสิร์ฟเดินตามทางเดินลงบันได) · ชั้นลึกเคาน์เตอร์ 5 ชิ้น/ครัว/ชั้นวาง · ชั้นหน้า front-v2 · ต้นไม้ขวา clip ไม่ลงบันได, ต้นไม้ซ้ายวาดหลังรั้ว (`afterRail`) · mask เงาเมฆ `CANTEEN_TH.cloud` · ลบ `fillText('จุดฝึก')` (วงฝึกยังอยู่)
- ไม่เห็น drive-by refactor นอกขอบเขต

## ข้อ 2 conflict และวิธีแก้
| ไฟล์ | วิธี |
|---|---|
| `.gitignore` | เก็บทุกบรรทัด (tjc2, tr404 ของ main + ct1) |
| `index.html` (import map `ui.js` + `<script src=ui.js>`) | ใช้ฝั่ง main (มีแท็ก `tjc2`, `tr404`) แล้วเติม `-ct1` ต่อจาก `b9` ตำแหน่งเดียวกับที่ CT1 ใส่ · ทั้ง 2 จุด · ไม่เหลือ conflict marker |
| `src/ui.js` | auto-merge |
| เทสต์ sl5/fb3 | auto-merge ไม่ชน |

`room.js?v=` และ `room-open-areas.js?v=` ใน index.html ใช้แท็กของ CT1 ตามที่ branch แก้ (ไม่ชนกับ main)

## ข้อ 4 พรีวิว 8942 + ตรวจในเบราว์เซอร์จริง (Chromium/Playwright)
- 8942 (PID 4832) รันจาก `~/agapae-work/.preview/main` (โคลนแยก) · `git fetch <AVEGEE> main` + `checkout 2c3876d0` ไม่แตะโฟลเดอร์ Documents
- Harness: บันทึกช่อง 1 → ข้ามบทนำ → ตั้ง `G` (เหรียญ/เลเวล/บอสโซน 1/event ด่านชายแดน) → `G.build('canteen')` → ยืนที่ประตู กด E → ห้องโรงอาหาร
- ผล (ทุกข้อผ่าน, ไม่มี console/page error, ไม่มี HTTP 4xx):
  - เดินชนเคาน์เตอร์: กด ↑ ค้างจาก y=.686 หยุดที่ y=.5108 (ขอบหน้าเคาน์เตอร์) ไม่ทะลุ 4 วินาที
  - ขอบเดินซ้าย/รั้ว: walkTo ไปจุดริมรั้วได้ที่ .177,.591 และจุดหลังต้นไม้ซ้าย .42,.64 — ตัวละครถูกต้นไม้บังเมื่อเดินผ่านหลังต้น
  - ต้นไม้ขวาอยู่หลังรั้ว ไม่บังบันได เห็นบันไดชัด
  - ลงบันได: เดินถึง (.757,.739) → (.84,.895) → ถึงวงออก ห้องปิดและกลับแผนที่ (dialog ปิด, เห็นประตูโรงอาหาร)
  - จ้างพ่อครัว+คนเสิร์ฟ แล้วให้ตาณหิว (hunger=8): คนเสิร์ฟถือข้าวปั้นเดินบนทางเดินพื้นหิน ผ่านมุมล่างขวาไปลงบันได ไม่ตัดเคาน์เตอร์/รั้ว
  - เงาเมฆ: เฟรมต่างกันตามเวลา ไหลบนหลังคา/ลาน/บันได ไม่เลยออกนอกอาคาร
  - ลานตรากตรำ (สร้าง `lan` แล้วเข้า): วงฝึกอยู่ แต่ไม่มีคำว่า "จุดฝึก"
- ไม่ได้กด Space เข้าเกมแบกหินในเบราว์เซอร์ (ครอบด้วยเทสต์ `ct1-canteen` + `sl5-lan-room`) · ไม่ตรวจหน้าจอมือถือ (Steam-first)
- หลักฐาน 9 ภาพ (2.1 MB): `Output/Dale/evidence-1217c/ct1-01..09-*.jpg`

## ข้อ 5 push / deploy
- push main สำเร็จ · Deploy Pages รัน (run 49970901196 ตอนเขียนบันทึก; ก่อนหน้านี้ล้มทุกรอบเพราะเกิน 1 GB → ไม่ถือว่างานตก) · ตรวจงานที่ http://127.0.0.1:8942/

## ข้อ 6 ทำความสะอาด
- ลบ worktree `~/agapae-work/.codex-worktrees/20261216T184903Z-1e286711` (`--force` เพราะมี `output/coordination/2026-12-17-ct1/` ที่ถูก gitignore: ภาพ overlay/contact/log ของ Codex หายไปด้วยตามใบงาน) · ลบ branch local + remote `codex/20261216T184903Z-1e286711` แล้ว (ยืนยันว่า merged เข้า main ก่อนลบ)

## วิธีตรวจ (Chris/คุณเป้)
1. เปิด http://127.0.0.1:8942/ → Cmd+Shift+R → เล่นโซน 1 สร้างโรงอาหาร → เข้าไป
2. เดินขึ้นชนเคาน์เตอร์/ครัว (ต้องไม่ทะลุ) · เดินผ่านหลังต้นไม้ซ้าย (ถูกบัง) · ต้นไม้ขวาไม่บังบันได
3. จ้างคนเสิร์ฟ ให้ตัวละครหิว → คนเสิร์ฟเดินตามทางเดินลงบันได
4. เดินลงบันไดออกจากห้อง · เข้าลานตรากตรำต้องไม่มีป้าย "จุดฝึก" และ Space ตรงวงยังเข้าแบกหินได้

## Rollback
`git revert -m 1 2c3876d0` แล้ว push (ภาพ webp 8 ไฟล์จะถูกลบกับ revert) · หรือ reset main กลับ `7ac52d4c` ถ้าไม่มีงานใหม่ทับ (ต้อง force push — ถามคุณเป้ก่อน) · branch ของ Codex ถูกลบแล้ว กู้ได้จาก commit `dd99b3eb` (`git branch codex/20261216T184903Z-1e286711 dd99b3eb`)
