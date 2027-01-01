# TESTS77 — FIX LIST (Codex รอบแก้ 1 รอบ)
ฐาน: branch `codex/20270101T113558Z-193faa45` (4bfcc9eb) · งานเดิมผ่าน 4,716/4,716 แต่ **ย้อนของที่คุณเป้สั่งไว้** กลับไปตามเทสต์เก่า
หลักฐานคำสั่งเจ้าของ (ชนะเทสต์เก่าเสมอ): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-27-avegee-codexapp-owner-orders.md`

## คืนโค้ดใน `src/` เป็นแบบ e6a09b52 แล้วปรับเทสต์ให้ตรวจคำสั่งใหม่แทน
1. `src/asipatta-swords.js` ดาบกลางปักทุกโซน ไม่ใช่เฉพาะ th (คำสั่งรูป e9 รอบ 2) → เทสต์ asipatta-l4a
2. `src/data.js` STATION_FLIP.asia = tea, dab, lokan, tarang (e2, e14 รอบ 2) → 30d, e1-building-flip, n3b
3. `src/town-asia-n3.js` บ้านช่อง 7 = x 2331 w 229 และ `src/town-layout.js` flip เฉพาะ i===7 (e17 รอบ 2 "หมุนอาคารและขยายอาคาร") → n3b, z2-code
4. `src/town-asia-n3.js` ASIA_FB11_GONE 6 ต้น รวม asia-tree-19, asia-n3-tree-38 (e6, e8 รอบ 2) → z2-code
5. `src/crew-power-ui.js` ชื่อ "ท่อนไม้พิฆาต" / "Crushing Log" ของดำโซนเอเชีย และ `src/ui.js` ปิดเสียงเดิมของท่านี้ (v3 รอบ 1 คุณเป้จะพากย์ใหม่ เสียงเดิมพูดชื่อเก่า) → ta4, vo8-names-voice
6. `src/crew-presence.js` ซ่อนนิราบนแผนที่ระหว่างพัก และ `src/scene.js` ตัด restCount ออก (e31 รอบ 1: นิราอยู่ในศาลาน้ำชา ยามาไปปลุก ไม่นับ 3 สำนวน) → e6-name-labels
7. `src/story.js` ฉาก asia หน้า 4 ใช้ `img/z2-events/lian-defeat.webp` และไม่มีหน้า 5 (214b1a60 ทำตามรอบ 1) → ลงทะเบียน lian-defeat ใน preload/การครอปให้ครบแทนการเปลี่ยนภาพ → 30a, story-art (27 หน้า)
8. `src/asset-preload.js` alias ของ **พ่อซาโตริเท่านั้น** ให้ครอบ `-cry-v1` / `-scared-v1` ด้วยเหมือนเดิม (ภาพท่าเก่าหัวโตคือภาพที่คุณเป้ตีว่า "อัตราส่วนผิด" e4 รอบ 1) → soul-poses

## คงไว้ตามที่แก้แล้ว
- alias พ่อกวนอิมเหลือเฉพาะภาพยืน/โปรไฟล์ · เหลียงกังบนเวทีใช้ `battle-liangang.webp` เต็มตัว · บทโซน 4 ตามสคริปต์ Z4H · เทสต์ ข ทั้งหมด · บัญชี EN2

## เกณฑ์รับงาน
- `git diff e6a09b52 -- src` เหลือเฉพาะข้อ "คงไว้" + การลงทะเบียน lian-defeat
- เทสต์ที่แก้ต้องตรวจค่าตามคำสั่งใหม่จริง และใส่คอมเมนต์อ้างรูป/รอบ · ปรับแถว ก ใน `docs/handoffs/2027-01-01-tests77.md` ให้ตรง
- รัน EN2 extract + build ท้ายสุด · รันไฟล์ที่เกี่ยวแล้วทั้งชุด 1 รอบ `--test-concurrency=4`
- ห้ามแตะ `src/frontier-layers.js`, `src/dungeon-view.js`, `src/frontier.js`, `src/route-scenery.js` · ห้ามแก้ภาพ/เสียง · ห้าม deploy
