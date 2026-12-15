# ใบงาน Codex PG9: ท่าล้ม 5 เฟรมของทีมเรา — ไซเฟอร์ และเพื่อน

วันที่ 15 ธ.ค. 2569 · ผู้สั่ง คุณเป้ (ผ่านสไตล์ pilot PG1: "ผ่านครับ ทำต่อได้เลย") · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy
repo `/Users/agapae/agapae-work/AVEGEE` · ฐาน: worktree นี้ (ต่อจากรอบก่อนในคิว PG2–PG9)
แผน Astra `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-14-avegee-pose-gap-plan.md` ข้อ 3.2, 7.2, 8.1–8.3 (ต้นแบบแต่ละตัว), 10 · **ต้นแบบสไตล์ที่ผ่านแล้ว = PG1 ยามาไทย/นิราไทย** `img/team-combat-v1/th/yama-ko.webp`, `img/team-combat-v1/th/nira-ko.webp` + `docs/handoffs/2026-12-14-pg1.md`, `docs/handoffs/2026-12-14-pgc.md` (PG-C3 วิธีลงทะเบียน KO 5 เฟรม)

## ตัวละครรอบนี้
ไซเฟอร์ (crew:cyberhell:kan) · บัฟเฟอร์ (crew:cyberhell:boon)

## สเปก (เหมือน PG1)
- แผ่น `img/team-combat-v1/<zone>/<key>-ko.webp` 640×512 × 5 ช่อง 1 แถว · anchor [320,484] · bodyHeight = ความสูงยืนของตัวนั้น · เวลา [70,70,80,80,1000]
- ช่อง 0–3 เสียหลัก → ทรุด → ล้ม · ช่อง 4 = ท่านอนเดิมจาก `img/ko-pose-v1/<zone>/<key>.webp` จัดวางตามสเกลเกม (IoU กับภาพนอนเดิม ≥ 0.95) **แต่สีต้องต่อเนื่องกับช่อง 0–3** (ถ้าภาพนอนเดิมสีเพี้ยน ให้ปรับสี/วาดใหม่)
- ImageGen แนบภาพยืน + ชุดต่อสู้ `img/crew-combat-v1/<zone>/<key>.webp` (หรือของยามา/นิรา) + ภาพนอนเดิม ทุกครั้ง · ใบหน้า ชุด อาวุธ สีเดิม · ขนาดตัวเท่ากับท่ายืน ไม่หด/ไม่ขยายระหว่างเฟรม · ขอบใส ≥ 16 px · .webp lossless+alpha
- **ลงทะเบียนเข้าเกมในรอบนี้เลย** ตามแบบ PG-C3 (แทน record KO เดิมเฉพาะตัวที่มีชุดใหม่ · เก็บ `img/ko-pose-v1/` ไว้) · bump cache id `pg9`
**ปิดงาน:** ตรวจครบ 32 ชุดของทีมเรา (ยามา 4 นิรา 4 ยมทูต/ทวารบาล 24) ว่ามี KO 5 เฟรมลงทะเบียนแล้วทุกตัว — ทำ contact sheet รวม 32 ตัว

## ข้อห้าม
ห้ามแก้ตัวเลขเกม/ลำดับเทิร์น · ห้ามเปลี่ยนท่าอื่น · หลักฐาน `output/coordination/2026-12-15-pg9/` ห้าม git add ภาพหลักฐาน

## เกณฑ์รับงาน
1. contact sheet ทุกตัว ภาพยืนอ้างอิง + 5 ช่อง + เวลา (แบบ PG1 `docs/art-reviews/2026-12-14-pg1-pilot/contact-sheet.jpg`) + ภาพล้มในเกมจริง 0/70/140/220/300/1800 ms
2. ตัววัด: ฐานเท้าคลาด ≤ 1 px · ความสูงยืนช่อง 0 ต่างจากภาพยืน ≤ 2% · IoU ช่อง 4 กับภาพนอนเดิม
3. เทสต์ล็อก record ใหม่ · เทสต์เต็มชุด 0 fail · `docs/handoffs/2026-12-15-pg9.md`
