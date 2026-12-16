# AVEGEE handoff 16 ธ.ค. 2569 ~19:00 → ตรวจต่อหลัง 23:00 (Claude weekly 92%)

## คิว Codex (เดินเองทีละ run ไม่ต้องสั่ง) · log `Output/Codex/runs/queue-1216-sl5-tjc.log`
| ลำดับ | งาน | ใบงาน | สถานะตอนเขียน |
|---|---|---|---|
| 1 | SL5 ลานตรากตรำ walk/layer/build | `briefs/2026-12-16-avegee-sl5-lan-walk-codex.md` | กำลังรัน (เริ่ม 18:41) |
| 2 | TJC cutscene ประสานพิพากษา 8 ภาพ + โค้ด | `briefs/2026-12-16-avegee-tjc-ult-cutscene-codex.md` (gpt-6.3-astra high) | รอ |
| 3 | RS1 เงาเมฆตามรูปอาคาร 34 ห้อง + หิมะ/ฝน/ฟ้าผ่าเต็มฉาก | `briefs/2026-12-16-avegee-rs1-room-weather-codex.md` (astra high) | รอ (`wait-sl5tjc-then-rs1.sh`) |
| 4 | PF5 กระตุกรอบ 2: `?perf=1` + โหลดพื้นทั้งโซน + effect ความละเอียดต่ำ | `briefs/2026-12-16-avegee-pf5-codex.md` (astra high) | รอ RS1 DONE (`pf5-astra-then-codex.sh`) |
| – | Astra แผน PF5 (อ่านอย่างเดียว รันคู่ได้) | `briefs/2026-12-16-avegee-pf5-astra.md` → copy เป็น `briefs/2026-12-16-avegee-pf5-astra-plan.md` | กำลังรัน log `Output/Codex/runs/pf5-astra-1216.log` |

ถ้าเจอ `STOP rate_limited` ใน log = Codex ชนลิมิต งานถัดไปไม่เริ่ม → รันสคริปต์ที่เหลือใหม่หลัง reset (สลับ work-mode ตามกฎข้อ 9)

## หลัง 23:00 Claudy ทำ
1. อ่าน log หา worktree/commit ของแต่ละ run (`end <name>` + JSON `worktree`)
2. ตรวจเองตามเกณฑ์รับงานในใบงาน (ดูภาพ contact sheet/overlay ใน `output/coordination/2026-12-16-<sl5|tjc|rs1|pf5>/` ของ worktree)
3. ผ่าน → ใบงาน Dale merge ทีละงาน (แบบ `briefs/2026-12-12-avegee-merge-sl4.md`) · ระวัง SL5 กับ RS1 แก้ `room-open-areas.js` ไฟล์เดียวกัน → merge SL5 ก่อน
4. ส่งคุณเป้ตรวจที่ `http://127.0.0.1:8942` พร้อม branch/commit/โฟลเดอร์
5. PF5: ส่งวิธีใช้ `?perf=1` ให้คุณเป้วัดบน Brave แล้วส่ง JSON กลับ

## ตัดสินใจที่บอกคุณเป้แล้ว (เปลี่ยนได้)
- RS1 ไม่แตะห้องชงชา/โรงอาหาร · ห้องชงชาโซน 3 เป็นห้องปิด คงไม่มีหิมะ
- โหลดล่วงหน้าทีละโซน ไม่ใช่ทั้งเกม
