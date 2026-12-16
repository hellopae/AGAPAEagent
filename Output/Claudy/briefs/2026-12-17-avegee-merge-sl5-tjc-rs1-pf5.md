# ใบงาน Dale: รีวิว + merge 4 run Codex (SL5 → TJC → RS1 → PF5)

## บริบท
- repo: `/Users/agapae/agapae-work/AVEGEE` main `6f6124da` · **ห้ามใช้หรือ push จาก `Documents/.../AVEGEE`**
- Claudy ตรวจหลักฐานทั้ง 4 run แล้ว ผ่านเกณฑ์รับงาน (เทสต์เต็มของแต่ละ run 0 fail)

| ลำดับ | run | branch / commit | ใบงาน |
|---|---|---|---|
| 1 | SL5 ลานตรากตรำ walk/ชั้นหน้า/สิ่งกีดขวาง | `codex/20261216T114125Z-a13b6f51` `290e6a86` | `Output/Claudy/briefs/2026-12-16-avegee-sl5-lan-walk-codex.md` |
| 2 | TJC cutscene ประสานพิพากษา (8 ภาพ) | `codex/20261216T120118Z-7f07bc0b` `2d8d900c` | `.../2026-12-16-avegee-tjc-ult-cutscene-codex.md` |
| 3 | RS1 เงาเมฆรายห้อง + หิมะ/ฝน/ฟ้าผ่าเต็มฉาก | `codex/20261216T122203Z-ce929981` `6b14d483` | `.../2026-12-16-avegee-rs1-room-weather-codex.md` |
| 4 | PF5 `?perf=1` + โหลดพื้นทั้งโซน + effect ความละเอียดต่ำ | `codex/20261216T124604Z-11dfeb0f` `fa967802` | `.../2026-12-16-avegee-pf5-codex.md` |

- worktree อยู่ที่ `/Users/agapae/agapae-work/.codex-worktrees/<run>` · ทุก run แตกจาก `6f6124da`

## จุดที่จะชนกัน (ต้องรวมทั้งสองฝั่ง ห้ามทิ้งฝั่งใด)
- `src/room-open-areas.js`: SL5 เพิ่ม override `th-lan-v2` · RS1 เพิ่ม override อีก 33 ห้อง + `station-clouds.js` → **ต้องมีครบทั้ง th-lan ของ SL5 และของ RS1** · ถ้า RS1 มีกฎ/เทสต์ที่บอกว่า `th-lan-v2` ยังใช้ WIDE ให้แก้ตามที่ SL5 ทำแล้ว
- `src/room.js`: SL5 (ลำดับวาด ลาน/ยอดไม้/ป้าย) · RS1 (4 บรรทัด) · PF5 (โหลดห้องทั้งโซน)
- `src/map-ambient.js`: RS1 (แยกแสง/ฟ้าผ่าในห้อง) · PF5 (effect ความละเอียดต่ำ)
- `index.html`: แท็ก `?v=` และ import map ของทุก run → รวมให้ครบ แท็กเดียวต่อไฟล์ ไม่ซ้ำ alias
- `.gitignore`

## ขั้นตอน
1. รีวิว diff ทีละ run เทียบใบงาน: ไม่มี `output/` ติด commit · แตะเฉพาะขอบเขตใบงาน
2. merge `--no-ff` เข้า main ตามลำดับ 1→4 ชื่อ commit ขึ้นต้น `SL5:` `TJC:` `RS1:` `PF5:` · แก้ conflict ตามหัวข้อด้านบน
3. หลัง merge ครบ รันเทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` ต้อง 0 fail
4. อัปเดตพรีวิว 8942 ให้เป็น main ใหม่ตาม skill `avegee-preview` (`~/agapae-work/.preview/main` · ห้าม kill เซิร์ฟเวอร์ที่ไม่ได้เปิดเอง) แล้วตรวจใน Brave/Chrome จริง:
   - ลานตรากตรำโซน 1: เดินชนลัง/หิน/รั้วแล้วหยุด · หลังรูปปั้นยักษ์ถูกบัง · ทางออกล่าง · เปิดวัดพละกำลัง/จุดฝึกได้ · เงาเมฆอยู่ในลาน
   - ห้องสถานีโซน 3 และ 4 อย่างละ 1 ห้อง: เงาเมฆไม่ขึ้นฟ้า/ภูเขา · หิมะ (ดูว่าเกล็ดหิมะ **ไม่เป็นสี่เหลี่ยม** — หลักฐาน RS1 ทำบน Node Canvas เห็นเป็นสี่เหลี่ยม ต้องยืนยันในเบราว์เซอร์) · ฝน + ฟ้าผ่า · หยุดเกมแล้วแสงฟ้าผ่าไม่ค้าง
   - ต่อสู้ใช้ประสานพิพากษา 1 ครั้ง (โซนไหนก็ได้): เพื่อนพุ่ง → ยามาพุ่ง → ภาพ rush → ภาพ front → คลื่นดาบ → ปุ่มรางวัลขึ้นหลังท่าจบ
   - เข้าโซนใหม่: หน้าโหลดมีแถบความคืบหน้า ไม่ค้าง · `?perf=1` แสดงกล่องวัดและกดบันทึก 30 วินาทีได้ไฟล์ JSON
   - ไม่มี 404 ใน console
   - เก็บภาพไว้ที่ `Output/Dale/evidence-1217/`
5. ผ่าน → push main แล้วดูว่า deploy Pages ผ่านไหม (deploy ล้มเพราะขนาดเว็บไม่ถือว่างานตก แค่รายงาน)
6. ลบ worktree และ branch ของ 4 run นี้ (local + remote) · **ห้ามแตะ worktree อื่น**
7. เขียน build note ไว้ที่ `Output/Dale/2026-12-17-avegee-merge-sl5-tjc-rs1-pf5.md` (commit ของแต่ละ merge, conflict ที่แก้, ผลตรวจข้อ 4)

## ข้อห้าม
- เจอปัญหาในเกม → ห้าม push ส่ง FIX LIST แทน (ระบุ run ที่เป็นต้นเหตุ)
- ไม่แก้ฟีเจอร์เพิ่มนอกจากแก้ conflict

## เกณฑ์รับงาน
ตอบ **PASS** หรือ **FIX LIST** เรียงเลขตามขั้นตอน 1–7
