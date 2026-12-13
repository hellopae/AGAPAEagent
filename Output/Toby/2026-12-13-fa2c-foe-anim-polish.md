# Toby — FA2c เก็บ 4 จุดท่าศัตรู · 13 ธ.ค. 2569

ใบงาน: `Output/Claudy/briefs/2026-12-13-avegee-fa2c-foe-anim-polish-toby.md` · repo `/Users/agapae/agapae-work/AVEGEE`
branch `toby/fa2c-foe-anim-polish` (แตกจาก main 5a75b55d) · commit `b439c6c8` · worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2c` · ไม่ merge/push

## สิ่งที่ build
1. **KO ก่อนปุ่มผลชนะ** — ปุ่ม `[data-fin]` ของศึกที่ชนะรอจน KO ของศัตรูตัวสุดท้ายล้มถึงเฟรมค้าง + พัก 400 ms (ราว 730 ms นับจาก KO เริ่ม) แล้วค่อยขึ้น · เฉพาะศัตรูที่มี KO atlas (ไม่มีภาพ = เหมือนเดิม) · ครอบทุกชนิดศึกที่ใช้ปุ่มนี้ · วิญญาณขัดขืน = เห็นท่ายอมจำนนก่อนปุ่ม "ลากเข้าสถานี"
   - ก่อนแก้ (main 8942) mob/soul: ปุ่มขึ้นพร้อม KO (0 ms) · หลังแก้: mob/soul/ขุนแผน/หนุมาน ทุกตัว 731-736 ms · 390px 732 ms
2. **ขุนแผนเล็ก** — ไม่ได้เกิดจาก FA: `KHUNPHAEN_UNITS = .965` ใน `battle-foe-size.js` มาตั้งแต่ FB3-BT2 ตามกฎคุณเป้ EV12 ("คนธรรมดา สูงเท่าบุญ/กานต์") · ไฟล์ภาพ/ขนาดไม่เปลี่ยนตั้งแต่ ed959bf0 · ท่าวาดสเกลตามภาพยืน (bodyHeight 380 ตรงตัวภาพ) จึงขนาดตรงกัน · หนุมานอยู่ tier boss 1.65 → ต่างกันตามดีไซน์ · **ไม่แก้ รอ Claudy ตัดสิน** (ถ้าอยากใหญ่ขึ้นแก้ค่าเดียว)
3. **ยมทัต heavy ค้าง** — สาเหตุ: sheet heavy มี 780 ms แต่เทิร์นของท่าที่มีป้ายข้อความยาว 2200 ms และตัวเล่นภาพค้างเฟรมสุดท้ายจนเทิร์นจบ (ไม่ใช่ duration ใน record) · แก้ที่ตัวเล่น: entry ศัตรูท่า attack/heavy/group ได้ `settle:0` → เมื่อ sheet จบกลับ idle sheet (ถ้ามี) หรือภาพยืน · ไม่แตะ manifest/ภาพ/ฝ่ายเรา · วัด: ก่อน heavy/5 ค้าง 566 → ~2100 ms · หลังกลับ idle ที่ ~700 ms
4. **404 crew-nira.webp** — ไม่พบ 404: ไฟล์มีจริง ตอบ 200 ทุกครั้งทั้ง 8942 และ worktree · ไม่แก้ path · ดู `404-check.txt` · เพิ่มเทสต์เฝ้า path

## ข้อสังเกตเรื่องทัณฑสูร (frontierBreach)
ภาพ `tanthasura-ko-end.png` ของ Dale คือหน้า **เรื่องเล่า "ยามาได้ท่าไม้ตายใหม่"** ที่เด้งตอนบอสเลือดต่ำถึงเกณฑ์ (ดีไซน์เดิม ก่อนทีมปิดฉาก) ไม่ใช่จอผลทับ KO · ในเกมจริงหลังท่าปิดฉาก KO เห็น ≥ 1.1 วินาทีก่อนปุ่มขึ้น (ทั้งก่อนและหลังแก้) · ส่วนที่ทำให้ "ปุ่มขึ้นพร้อม KO" จริงคือ mob/soul/event ทั่วไป ซึ่งแก้แล้วข้อ 1

## ไฟล์ที่แตะ
`src/ui.js` · `src/combat-sprites.js` (+9 บรรทัด) · `src/battle-ko.js` (+3 ฟังก์ชัน) · `index.html` (แท็กแคช `-fa2c` ui.js ×3, combat-sprites ×2, battle-ko) · เทสต์ใหม่ `tests/fa2c-foe-anim-polish.test.mjs` (8 ข้อ) · แก้ regex แท็กแคช `tests/fn1-border.test.mjs`, `tests/tw2-enemy-walk-vertical.test.mjs` (เพิ่ม `(?:-fa2c)?` ไม่ผ่อนเงื่อนไข)
ไม่แตะ: ภาพ, manifest, ดาเมจ/สมดุล, ฝ่ายเรา

## ผลเทสต์
- ชุดเต็ม `node --test --test-concurrency=6 tests/*.test.mjs`: **2985 ผ่าน 0 ตก** (2977 + 8 ใหม่)
- ในเกมจริง 1440x900 (Playwright, no-store server 8971) + 390x844: console error 0, HTTP>=400 0

## ภาพหลักฐาน `Output/Toby/fa2c/` (วิดีโอ 25 fps, ป้ายเวลาในภาพ)
- `ko-before-result-before-{mob,soul}.png` (main: ปุ่มขึ้นพร้อม KO) vs `ko-before-result-after-{mob,soul,khunphaenEvent}.png` (ปุ่มขึ้นที่ ~730 ms)
- `yomathat-heavy-before.png` (ค้าง heavy/5 ~1.5 วิ) vs `yomathat-heavy-after.png` (คืน idle ~700 ms)
- `khunphaen-size-1440.png`, `hanuman-size-1440.png` (ขนาดในสนาม) · `mob-win-390.png` · `404-check.txt`

## วิธีรันทดสอบเอง
```
cd /Users/agapae/agapae-work/.toby-worktrees/fa2c
python3 scripts/serve-nocache.py 8971      # ห้ามใช้ 8942
```
เปิด http://127.0.0.1:8971/index.html · สู้ผี/วิญญาณให้ชนะ → ดูศัตรูล้ม/ยอมจำนนแล้วปุ่มค่อยขึ้น · ยมทัต: รอท่า "พี่ไม่ออมมืออีกแล้ว" (เลือด <50%) ดูว่าหลังฟันคืนยืนทันที

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มี

## สิ่งที่ยังไม่ทำ / ไม่แน่ใจ
- ขนาดขุนแผน: ถ้าคุณเป้ต้องการใหญ่กว่ากฎ EV12 ต้องให้ Claudy ตัดสิน
- 404: ไม่ reproduce — ถ้า Dale เห็นอีกขอ URL เต็ม + สถานะ (อาจเป็น ERR_ABORTED จากการวาดซ้ำ ไม่ใช่ 404)
- ท่า "ฟันแล้วคืน idle" ใช้กับศัตรูทุกท่า attack/heavy/group (ไม่เฉพาะยมทัต) ตามคำสั่ง "กลับ idle หลังจบ mode" — ท่าที่เทิร์นสั้นกว่า sheet ไม่กระทบ
- เฟรมวาบสว่างของ foe_wail (ข้อ 4 ของ Dale) ไม่อยู่ในใบงาน ไม่ได้ดู
- ไม่ merge/push, ไม่ลบ worktree
