# ใบงาน Codex SD7: ใส่ภาพกุมารทอง SD 2 ภาพที่คุณเป้ผ่านแล้วเข้าเกม

วันที่ 15 ธ.ค. 2569 · ผู้สั่ง คุณเป้ ("2 รูปนี้ โอเคครับ ทำต่อได้เลย") · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy
repo `/Users/agapae/agapae-work/AVEGEE` main `86047545` (SD1–SD5 แล้ว · ภาพร่างอยู่ `art-src/sd-illus/`)

## งาน
1. สลับ `art-src/sd-illus/img/summon/cut-kuman-golden-aegis.webp` → `img/summon/cut-kuman-golden-aegis.webp` และ `art-src/sd-illus/img/summon/kuman-thong-icon.webp` → `img/summon/kuman-thong-icon.webp` (ไบต์ตรงกับภาพที่คุณเป้ผ่าน — ภาพเทียบ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-15-avegee-sd-final/6-kuman-golden-aegis-DRAFT.jpg`, `7-kuman-icon-DRAFT.jpg`)
2. `img/guide/guide-summon.webp` (ภาพคู่มือ มีไอคอนกุมารทองฝังอยู่ ดู `src/guide-pages.js`) → ถ่ายใหม่จาก UI ที่ใช้ไอคอนใหม่ ขนาดเท่าเดิม
3. revised URL / cache id `sd7` ให้ภาพทั้ง 3 ไม่ติดแคชเก่า · ปรับเทสต์ SD5 ที่ล็อกว่า "สลับแค่ภาพมอบของ" ให้รวม 2 ภาพนี้ · ภาพประกอบของเหลียนกัง เอียร์ลิน ลูแปง **ห้ามสลับ**
## เกณฑ์รับงาน
ภาพในเกมจริง: การ์ดท่าแสงทองคุ้มกาย + ไอคอนในกระเป๋าตะเกียง/รายการอัญเชิญ + หน้าคู่มือ · เทสต์เต็มชุด 0 fail · `docs/handoffs/2026-12-15-sd7.md` · หลักฐาน `output/coordination/2026-12-15-sd7/` ห้าม git add ภาพหลักฐาน
