# ใบงาน Toby BN1: ใส่เรื่องใหม่ของบุญ เมกุมิ บัฟเฟอร์ เข้าเกม
26 ธ.ค. 2569 · worktree ใหม่ `/Users/agapae/agapae-work/.toby-worktrees/bn1` branch `claude/bn1-boon` จาก AVEGEE main `49aa39f1` · **ห้าม merge/push main** (push branch ได้) · ห้ามแตะ worktree อื่น

บทต้นฉบับ (ใช้ตามตัวอักษร): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Rae/2026-12-26-avegee-boon-bio-v2.md`

## ทำ
1. **ประวัติ + ประโยคต่อท้ายการ์ด + บทที่แก้** ตามตารางในไฟล์ (e1-content, z2-events, z2-events-text, z4c-raw) · เลขบรรทัดอ้าง `49aa39f1` · แก้บรรทัดไม่บังคับ 818 ด้วย
   - ข้อความใน `**[...]**` ต้องตรงกับ `choices` และ `merits[].t` ตรงกับ `claims[].merit`
   - `z4c-raw.js` เป็นไฟล์ GENERATED: ดู `scripts/extract-rae-z4b.py` แล้วเลือกวิธีที่รันสคริปต์ซ้ำแล้วไม่ถูกทับ
2. **ค้นทั้ง `src/`** (ไทย+อังกฤษ): พี่สาวของเมกุมิ, ตา/หลาน/ลูกพี่ลูกน้องของสามคนนี้, บทเมกุมิที่ใช้ "ข้า", Boon's/Megumi's/Buffer's + grandfather/cousin/sister/uncle, monk/novice, ค่าโลง · แก้เฉพาะที่ขัดเรื่องใหม่ จดรายการที่แก้นอกตาราง อย่าแตะญาติของตัวละครอื่น
3. **event ใหม่ E1 E2 E3** ใช้ระบบฉากคุย/cutscene/รางวัลที่มีอยู่ ไทย+อังกฤษ
   - เงื่อนไขตามบท เล่นครั้งเดียว ไม่แทรกกลาง event อื่น · เซฟเก่าที่ผ่านจุดนั้นแล้วต้องได้เล่น · **ห้ามตัด ย้าย หรือสลับ event เดิม**
   - E2 ต่อจากฉาก `z2-guanyin-thanks-*` โดยไม่แก้ฉากเดิม · ลำดับ: คุย → ภาพ A กราบ → ภาพ B เจ้าแม่ยิ้ม → คุย → ทางเลือก
   - ฉากคุยใช้รูปใหญ่ซ้ายขวา คนที่คุยยืนในฉากหลังด้วย · E3 บุญกับเมกุมิอยู่ในจอ (ข้อยกเว้น) ใช้ภาพ E3 เป็นฉากหลังได้
4. **ภาพ** (Codex กำลังวาดบน branch `codex/<run>` ใบงาน `2026-12-26-avegee-boon-events-art-codex.md`): `img/z2-events/cut-megumi-bow-asia.webp`, `img/z2-events/cut-guanyin-smile-asia.webp`, `img/z1-events/cut-boon-incense-th.webp`, `img/z4-events/cut-buffer-three-cyberhell.webp` · ระหว่างรอ อ้างชื่อไฟล์ไว้และใช้ fallback เดิมของระบบ · ห้ามวาดเอง · Claudy จะเอาภาพมาใส่ branch นี้ทีหลัง

## เทสต์
- เขียนเทสต์ใหม่: เงื่อนไข E1–E3 (เกิด/ไม่เกิด/เล่นซ้ำไม่ได้/เซฟเก่า/ไม่มีตัวละครในทีม/โซนถูกยึด), ลำดับกราบก่อนยิ้ม, รางวัลได้ครั้งเดียว, ไม่เหลือคำญาติเดิม
- แก้เทสต์เดิมเฉพาะที่ล็อกข้อความเก่า (`q2-history`, `t8b-kin`, `e1-signal-quests`, `quest-rewards`, `z2-events-order`) จดเหตุผลทีละจุด
- รันทั้งชุด รายงานจำนวนผ่าน/ตกตามจริง
- เปิดเกมจริงในเบราว์เซอร์ (พอร์ตของตัวเอง ห้ามยุ่ง 8942) ถ่ายภาพ E1–E3 หน้าประวัติ 3 คน และคดีเจ้าของยุ้งข้าว ที่จอคอม · เก็บ `Output/Review/2026-12-26-boon-story/`

## ส่งงาน
commit บน branch, push branch, โน้ต `Output/Toby/2026-12-26-avegee-bn1.md` (สิ่งที่แก้ ผลเทสต์ วิธีเปิดดูแต่ละ event จุดที่ไม่แน่ใจ)
