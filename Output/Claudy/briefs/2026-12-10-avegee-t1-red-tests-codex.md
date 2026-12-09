# ใบงาน Codex · T1 เคลียร์เทสต์แดงบน main (13 ข้อ)

**ผู้ทำ:** Codex (`--write`) · **วันที่:** 10 ธ.ค. 2569 · repo AVEGEE main ล่าสุด · Dale รีวิวก่อน merge

## บริบท
main `b4db1413` (หลังยกงานมินิเกม 9 ธ.ค.) มีเทสต์ตก 13 ข้อ: 5 ข้อมีมาก่อนบน `9bdc14e2` และ 8 ข้อมาจาก 6 commit ของ Codex app วันที่ 9 ธ.ค. (`e631c8cb..6f200384`) — ตรวจแล้วว่าตกเหมือนกันที่ `6f200384` ก่อนยกงานมินิเกม
1. P7 krata-qte: no Thai string literals left in code — `src/minigames/krata-qte.js` มีข้อความไทยนอกระบบแปล
2. ground set v7r … walkmask untouched (no walkmask file changed)
3. hand-over 7: every imported module has an import-map entry (`station-drills.js`, `station-mastery.js`, `town-local-atlas.js` — ตรวจว่ายังขาดไหมหลัง `b4db1413`)
4. the dev upgrade is one flag: with it off nothing upgrades
5. town vignette is pinned to the screen
6. 4. หนังสือคู่มือ: หน้านาฬิกาย้อนเวลามีรูปไอเท็ม และการ์ดยมทูตทุกคนมีรูปประจำตัวที่มีไฟล์จริง
7. M1: UI camera keeps DOM anchors and pointers aligned through town follow zoom and overview
8. N1 release entries, module aliases and direct imports use coherent versioned URLs
9. N1-root counter-scaled map buttons scale around their anchor
10. authored assets exist, history opens with full S0 and Grace is female; history is reachable from both manuals (ตกที่ `ui.includes("guide.insertAdjacentHTML('beforeend',historyHtml())")`)
11. index.html: every module this round changed carries a new ?v= in the import map
12. star badge is anchored
13. (ถ้ามี) ข้ออื่นที่ตกในรอบเต็มของคุณ

## งาน
ต่อข้อ ตัดสินว่า **บั๊กจริง** (แก้ src) หรือ **เทสต์ล้าสมัยเพราะโค้ดเปลี่ยนโดยตั้งใจ** (แก้เทสต์ให้ตรวจพฤติกรรมเดิมที่ตั้งใจ ไม่ใช่แค่ลบ assert) · ข้อที่เกี่ยวกับไฟล์ภาพ/คู่มือ ให้เปิดเกมดูว่าภาพขึ้นจริง · ข้อ 2 ถ้า walkmask เปลี่ยนโดยตั้งใจ (ป้ายแผนที่/ขอบทางเดิน 9 ธ.ค.) ให้ปรับเทสต์ให้รู้จัก mask รุ่นใหม่

## ข้อห้าม
ห้ามลบเทสต์หรือ skip · ไม่แตะงานแผนที่ชายแดน/ศึก/perf ที่ branch อื่นกำลังทำ ยกเว้นจำเป็นต่อการแก้ข้อใดข้อหนึ่ง (บอกในรายงาน)

## เกณฑ์รับงาน
ตารางทุกข้อ (บั๊ก/เทสต์ล้าสมัย · แก้อะไร) · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` **fail 0** (ถ้ามีข้อที่แก้ไม่ได้ ให้เหตุผล)

## อัปเดต 10 ธ.ค. 02:40 (Dale หลัง merge BT1-3/UI1 `e27cd778`)
main ตก **17 ข้อ**: ข้อ 1 (krata-qte) และข้อ 3 (hand-over 7) ผ่านแล้ว · เพิ่ม 7 ข้อที่ตกอยู่แล้วบน `b4db1413`: C1 imported release aliases · FB2-10/15 keeper cards · interrogation-picker handbook · N4 scene.js town flow · prison-break "three foes" · Q2 guide HTML · theme-v4 simple sentence — ใช้รายชื่อจากการรันเต็มของคุณเองเป็นหลัก
