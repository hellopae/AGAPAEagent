# FB5 — กติกากลางของทุกใบงานชุดนี้ (อ่านก่อนใบงานย่อย)

- repo AVEGEE: ทำบน **HEAD ของ worktree ที่ส่งให้** (คิวต่อกันเป็นสาย: แต่ละใบต่อจาก commit ของใบก่อน) · ฐานเริ่มคิว = main `1e36862b`
- ต้นฉบับคุณเป้ (ข้อความตรงตัว + รหัสข้อ): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-20-avegee-fb5/owner-comments.md`
- ภาพคุณเป้: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-20-avegee-fb5/input/` (map/ menu/ event/ ngiw/ · ภาพย่อ prev/ · ครอปข้อความ crop/)
- หลักฐาน: `/Users/agapae/agapae-work/AVEGEE/output/coordination/2026-12-20-fb5/<รหัสใบงาน>/` (พาธเต็ม ไม่ commit) + `NOTES.md` สรุปว่าแก้อะไร ไฟล์ไหน รหัสข้อไหนเสร็จ/ไม่เสร็จ
- ภาพใหม่เป็น **webp** เท่านั้น · ภาพที่เขียนทับชื่อเดิมต้องเพิ่ม pattern ใน `IMAGE_REVISIONS` (`src/asset-preload.js`) หรือ bump ตามแบบที่มีอยู่ · JS ที่แก้ให้ bump cache id ตามรูปแบบเดิม (เทสต์ `cb1-cache-bump` ต้องผ่าน)
- ข้อความไทยของคุณเป้ใช้ตรงตัว แก้เฉพาะคำพิมพ์ตกที่ระบุไว้ใน owner-comments · ถ้ามีบทอังกฤษคู่กัน (`T(th,en)`) ให้แปลอังกฤษใหม่ให้ความหมายตรงไทยใหม่
- เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` ต้อง fail 0 · เพิ่มเทสต์ครอบสิ่งที่แก้
- commit แยกตามรหัสข้อหรือกลุ่มเล็ก ข้อความ commit ขึ้นต้นด้วยรหัส เช่น `FB5-C1 EV6: ...`
- ห้าม: merge/push main · แตะ `output/` เข้า git · แตะงานนอกขอบเขตใบงาน · เปลี่ยนสมดุลเกมที่ใบงานไม่ได้สั่ง
- ทำไม่ครบ: commit ส่วนที่เสร็จ แล้วเขียนใน NOTES.md ว่าเหลือข้อไหน เพราะอะไร
