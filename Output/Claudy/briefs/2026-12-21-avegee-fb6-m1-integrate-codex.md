# ใบงาน Codex FB6-M1: รวม 5 branch (VC1 + D4 D1 D2 D3) เป็นชุดเดียว พร้อมเทสต์เต็ม

ฐาน: AVEGEE main `5ba92941` (worktree ของ run นี้) · Claude จะ fast-forward main ไปที่ commit สุดท้ายของคุณหลังตรวจ — **ห้าม push main เอง**

## branch ที่ต้อง merge (ตามลำดับนี้ ด้วย `git merge --no-ff`)
| ลำดับ | งาน | commit | ใบงาน |
|---|---|---|---|
| 1 | VC1 คัตซีนตัดสิน 8 ภาพ | db136252 (codex/20261221T073021Z-dd9f9fc9) | briefs/2026-12-21-avegee-fb5-vc1-verdict-cutscene-codex.md |
| 2 | D4 โอโรจิ/คัตซีน/ข้อความ e1–e7 | 5762982a (codex/20261221T082624Z-2cb3c5ef) | briefs/2026-12-21-avegee-fb6-d4-orochi-events-codex.md |
| 3 | D1 กล่องคุย + UI แผนที่ | a086895f (codex/20261221T085954Z-a9094788) | briefs/2026-12-21-avegee-fb6-d1-talk-ui-codex.md |
| 4 | D2 หน้าอาวุธ + ตัดขายของที่ระลึก | 3bb0706e (codex/20261221T092822Z-9342fc86) | briefs/2026-12-21-avegee-fb6-d2-menu-weapon-codex.md |
| 5 | D3 ห้อง + ท่าเดินคนงาน | 381b52ab (codex/20261221T094643Z-8c42a3e2) | briefs/2026-12-21-avegee-fb6-d3-room-anim-codex.md |
(พาธใบงานเต็ม: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/` + คอลัมน์ใบงาน)

## งาน
1. merge ตามลำดับ · conflict ส่วนใหญ่จะเป็น cache tag ใน `index.html` → **รวม token ของทั้งสองฝั่ง** (ไม่ทิ้งของใคร) และจัดตำแหน่งตามรูปแบบที่ `tests/cb1-cache-bump*.test.mjs` และเทสต์ cache อื่นต้องการ · conflict ในโค้ด → รวมพฤติกรรมทั้งสองฝั่ง อ่านใบงานของทั้งคู่ก่อนตัดสิน · จด conflict ทุกจุดและวิธีแก้ใน NOTES
2. ตรวจว่าไม่มีโฟลเดอร์ `output/`, `art-src/`, `docs/` หลุดเข้า git
3. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` บนผลรวม **fail 0** (ถ้ามีเทสต์ของสองงานขัดกัน แก้ให้ตรงพฤติกรรมที่ใบงานสั่ง)
4. เปิดเกมในเบราว์เซอร์พอร์ตชั่วคราว ตรวจเร็วว่าไม่มี console error ตอนเข้าเมือง/ศึก/หน้าสอบสวน/กล่องคุย
5. NOTES.md (`output/coordination/2026-12-21-fb6/M1/NOTES.md`): ตาราง conflict · ผลเทสต์ · **รวมรายการจาก NOTES ของทั้ง 5 งานที่ระบุว่า "ไม่แน่ใจ/อ่านไม่ออก/ต้องให้คุณเป้ตัดสิน/ยังไม่ได้ตรวจ"** (ใส่พาธ NOTES ต้นทางของแต่ละงานด้วย)

## เกณฑ์รับงาน
ผลรวม 5 งานครบใน commit เดียวต่อจาก 5ba92941 · เทสต์เต็ม fail 0 · NOTES มีรายการค้างครบ
