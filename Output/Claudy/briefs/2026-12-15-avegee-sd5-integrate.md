# ใบงาน Codex SD5: เสียบร่าง SD ทั้ง 4 ตัวเข้าเกม + เอียร์ลินตอนเป็นศัตรูขนาดเท่าตอนอัญเชิญ
วันที่ 15 ธ.ค. 2569 · ผู้สั่ง คุณเป้ · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy
แผน Astra `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-15-avegee-sd-plan.md` ข้อ 5, 7, 8 · ฐาน: worktree นี้ (SD1–SD4 อยู่ `art-src/sd1/` อ่าน handoff sd1–sd4)
## งาน
1. สลับร่าง SD ทุกไฟล์จาก `art-src/sd1/img/...` เข้า `img/...` (พาธเดิม) · ปรับ record (bodyHeight/anchor ถ้าต่าง) เทสต์ hash/ขนาดที่ล็อกภาพเดิม · bump cache id `sd5`
2. ภาพประกอบ: สลับ **เฉพาะ** `img/z1-events/cut-khunphaen-gift-th.webp` จาก `art-src/sd-illus/` (คุณเป้เลือกแล้ว) — ภาพประกอบอื่นใน `art-src/sd-illus/` **ห้ามสลับ** (ของเหลียนกัง เอียร์ลิน ลูแปง คุณเป้ให้คงแบบเดิม · golden-aegis/icon รอคุณเป้ตรวจ)
3. **เอียร์ลินตอนเป็นศัตรู (`boss:west:boss-tester` ทุกศึก/ทุกโหมด) ให้สูงเท่าตอนอัญเชิญ** = ความสูงยมทูตผู้ใหญ่ในทีม (กลุ่ม PG-S2) — ภาพคุณเป้ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-15-avegee-summon-scale/input/5-eirlin-enemy-vs-summon.png` (ซ้ายอัญเชิญ ขวาศัตรูใหญ่กว่า) · ตรวจระยะพุ่งของทีมเรายังถึงตัว (กติกา T3G) และไม่ทะลุ
4. ขนาดวีรชนตามกลุ่ม PG-S2 ต้องคงเดิมหลังสลับภาพ (วัดใหม่)
## ข้อห้าม: ห้ามเปลี่ยนตัวเลขเกม/จังหวะกระทบ · หลักฐาน `output/coordination/2026-12-15-sd5/` ห้าม git add ภาพ
## เกณฑ์รับงาน
1. แผ่นในสนาม ก่อน|หลัง: 4 ตัว × (อัญเชิญ ยืน/ตี/พิเศษ + ศัตรู ยืน/ตี/หมู่/หนัก/ล้ม) + ร่างบนแผนที่ (เดิน เหลียนกัง, คนงานลูแปง)
2. ตารางความสูง เอียร์ลิน ศัตรู vs อัญเชิญ (ต่าง ≤ 2 px) · เทสต์เต็มชุด 0 fail · `docs/handoffs/2026-12-15-sd5.md`
