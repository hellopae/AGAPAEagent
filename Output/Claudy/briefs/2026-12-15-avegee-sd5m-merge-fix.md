# ใบงาน Codex SD5M: ปิดงาน merge SD5 เข้า main — เทสต์รหัสแคช 9 ข้อล้ม

วันที่ 15 ธ.ค. 2569 · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy
ฐาน: worktree นี้ = branch `merge/sd5-main` commit `36cfdf97` = merge ของ main `430dd00e` (T3G + PG-S2) กับ SD5 `cd6ece56` · Claudy แก้ conflict แล้ว:
- `src/battle-dash.js` planDash: รวม `slash` (SD5 ดาบยามาต่อเอียร์ลิน) กับ `combo`/`lift` (T3G ท่าประสาน)
- `src/ui.js` ~4936: object `ally` มีทั้ง `swordStyle, weapon` (SD5) และ `combo` (T3G)
- `index.html` 4 จุด: รวมคำต่อท้ายรหัสแคชของสองฝั่ง (HEAD ก่อน แล้วต่อคำที่ขาดจาก SD5 เช่น `-sd5`)

## ปัญหา
`node --test --test-concurrency=8 --test-reporter=spec tests/*.test.mjs` → 3260 pass / 9 fail ทั้งหมดเป็นรหัสแคช/alias ไม่ตรงกัน (ผลเต็ม `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Codex/runs/merge-sd5-fail.log`):
final-court-view (preload alias), pgc-combat:142, release canonical versions, SD5 revised URLs, skill atk preload owner, TV6-P aliases+entry, TW1 entry/alias, enemy vertical sheets preload, canteen cache name+entry

## สิ่งที่ต้องทำ
1. ทำให้ทุก alias ของโมดูลเดียวกันชี้รุ่นเดียวกัน (canonical) และ entry `ui.js` ตรงกับ import map — รวม `t3g`, `pgs2`, `sd5` ครบ · ปรับ regex ในเทสต์เก่าเฉพาะที่ล็อกคำท้ายเดิม (แบบที่ทำใน TV6) ห้ามลบเทสต์
2. ตรวจด้วยว่าโค้ดที่ Claudy รวมใน battle-dash/ui ถูก: ท่าประสาน T3G ยังถึงตัว (เทสต์ t3g ผ่าน) และยามาฟันเอียร์ลิน SD5 ถูก (sd5 ผ่าน)
3. ห้ามแก้ภาพ/ตัวเลขเกม

## เกณฑ์รับงาน
เทสต์เต็มชุด 0 fail · รายการไฟล์ที่แก้และเหตุผล 1 บรรทัด/ไฟล์ · `docs/handoffs/2026-12-15-sd5m.md`
