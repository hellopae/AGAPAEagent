# ใบงาน Codex SD1 (pilot): วาด เหลียนกัง เอียร์ลิน ลูแปง กุมารทอง ใหม่เป็นแนว SD

วันที่ 15 ธ.ค. 2569 · ผู้สั่ง คุณเป้ ("4 ตัวละครนี้ ทุกที่ที่ปรากฏตัว ให้เป็นแนว SD") · แผน Astra `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-15-avegee-sd-plan.md` (อ่านข้อ 2, 4, 5, 7 ก่อน) · ผู้ทำ Codex · ผู้ตรวจ Claudy แล้วคุณเป้ผ่านสไตล์ก่อนรอบ SD2
repo `/Users/agapae/agapae-work/AVEGEE` main · **งานภาพเท่านั้น** ไม่แก้ `src/` `tests/` manifest — ระบบ worker commit ภาพบน branch ให้เอง · ภาพเดิมห้ามเขียนทับ: **ทุกพาธปลายทางที่ระบุด้านล่าง ให้บันทึกไว้ใต้ `art-src/sd1/` ด้วยพาธย่อยเดิม** (เช่น `img/summon/battle-lupin.webp` → `art-src/sd1/img/summon/battle-lupin.webp`) เพื่อให้คุณเป้ผ่านสไตล์ก่อน แล้วรอบเสียบ (SD5) เป็นคนสลับเข้า `img/` · หลักฐาน `output/coordination/2026-12-15-sd1/` · handoff `docs/handoffs/2026-12-15-sd1.md`
ภาพที่คุณเป้ใช้ชี้ปัญหา: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-15-avegee-summon-scale/input/`

---
## ใบงาน SD1 · Pilot ปรับตัวละคร 4 ตัวเป็น SD

**โครงการ:** AVEGEE  
**ฐานงาน:** `main` ตั้งแต่ `630635ce`  
**เป้าหมาย:** ให้คุณเป้ตรวจสไตล์และสัดส่วนของตัวละครจริงทั้งสี่ก่อนอนุมัติแผ่นที่เหลือ

### A. ขอบเขต

วาดร่างยืนใหม่ของเหลียนกัง เอียร์ลิน ลูแปง และกุมารทอง พร้อมแผ่นโจมตีหลักจำนวน 4 atlas รวม 38 เฟรม

ใช้ ImageGen วาดงานใหม่โดยตรงตามต้นแบบของ AVEGEE ใน workspace รักษาเอกลักษณ์ตัวละคร สี เสื้อผ้า และอุปกรณ์เดิม

รอบนี้ยังไม่เปลี่ยนภาพเนื้อเรื่อง การ์ดท่าพิเศษ ไอคอน portrait สกิล ค่าสถานะ หรือขนาดตัวละครที่ระบบกำหนด

### B. ภาพหลักฐานจากคุณเป้

เปิดดูทั้งสองภาพก่อนวาด

```text
/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-15-avegee-summon-scale/input/2-too-small-six.png
/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-15-avegee-summon-scale/input/3-kumanthong-yomathat.png
```

### C. ภาพต้นแบบสไตล์ SD สำหรับแนบ ImageGen

#### C1. ยามาและนิรา

```text
/Users/agapae/agapae-work/AVEGEE/img/hero-yama.webp
/Users/agapae/agapae-work/AVEGEE/img/yama-sword-v3/hero-yama-th-sword.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-nira.webp
/Users/agapae/agapae-work/AVEGEE/img/nira-combat/nira-th-sheet-v2.webp
```

#### C2. ยมทูต

```text
/Users/agapae/agapae-work/AVEGEE/img/crew-taan.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-combat-v1/th/taan.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-plerng.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-combat-v1/th/plerng.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-kan.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-combat-v1/th/kan.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-boon.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-combat-v1/th/boon.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-dam.webp
/Users/agapae/agapae-work/AVEGEE/img/crew-combat-v1/th/dam.webp
```

#### C3. วีรชนและยมทัต

```text
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-hanuman.webp
/Users/agapae/agapae-work/AVEGEE/img/foe-combat-v1/boss-hanuman-th/attack.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-wukong.webp
/Users/agapae/agapae-work/AVEGEE/img/foe-combat-v1/boss-wukong-asia/attack.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-musashi.webp
/Users/agapae/agapae-work/AVEGEE/img/foe-combat-v1/char-musashi-asia/attack.webp
/Users/agapae/agapae-work/AVEGEE/img/zone-boss.webp
/Users/agapae/agapae-work/AVEGEE/img/zone-boss-guide-v2.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-yomathat.webp
/Users/agapae/agapae-work/AVEGEE/img/boss-combat-v1/th/zone-boss-v2.webp
```

เลือกแนบภาพสไตล์ที่ตรงกับบทบาทแต่ละตัวครั้งละ 2–3 ตัว พร้อมภาพตัวละครเดิมและแผ่นท่าเดิม เพื่อให้ ImageGen แยกต้นแบบสัดส่วนออกจากต้นแบบเครื่องแต่งกายได้ชัดเจน

### D. งานวาดรายตัว

#### SD1-A เหลียนกัง

**ต้นแบบตัวละครและท่า**

```text
/Users/agapae/agapae-work/AVEGEE/img/Asia/zone-boss-asia.webp
/Users/agapae/agapae-work/AVEGEE/img/Asia/Boss Zone2-asia-profile.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-liangang.webp
/Users/agapae/agapae-work/AVEGEE/img/boss-combat-v1/asia/zone-boss.webp
```

ใช้ยมทัตและทัณฑ์เป็นต้นแบบ SD

รักษาหมวกจีนสีเข้ม เกราะเกล็ดสีเขียวเข้มแต่งขอบแดง สีหน้าจริงจัง ตุ้มน้ำหนักเหล็กทรงเหลี่ยมและโซ่

เป้าหมาย **2.7–2.9 หัว**

ส่งออก

```text
/Users/agapae/agapae-work/AVEGEE/img/Asia/zone-boss-asia.webp
/Users/agapae/agapae-work/AVEGEE/img/Asia/Boss Zone2-asia.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-liangang.webp
/Users/agapae/agapae-work/AVEGEE/img/boss-combat-v1/asia/zone-boss.webp
```

ภาพยืน 512×512 ให้สองพาธแรกเหมือนกันทุกไบต์ แผ่นต่อสู้ 1152×2048 กริด 3×4 เซลล์ 384×512, BH 335, anchor `[192,484]`

รักษา idle 3, attack 6, hurt 3 เฟรมตามลำดับเดิม

#### SD1-B เอียร์ลิน

**ต้นแบบตัวละครและท่า**

```text
/Users/agapae/agapae-work/AVEGEE/img/West/boss-tester-west.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/icon-eirlin.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-eirlin.webp
/Users/agapae/agapae-work/AVEGEE/img/boss-combat-v1/west/boss-tester.webp
```

ใช้นิราและมูซาชิเป็นต้นแบบ SD

รักษาผมถักสีขาว หมวกและเกราะเงิน ผ้าคลุมเขียวอมฟ้า โล่กลมสีน้ำตาล และหอกปลายเงิน ให้เห็นใบหน้าและอารมณ์ชัด

เป้าหมาย **2.6–2.8 หัว**

ส่งออก

```text
/Users/agapae/agapae-work/AVEGEE/img/West/boss-tester-west.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-eirlin.webp
/Users/agapae/agapae-work/AVEGEE/img/boss-combat-v1/west/boss-tester.webp
```

ภาพยืน 512×512 แผ่นต่อสู้ 1152×2048 กริด 3×4 เซลล์ 384×512, BH 344, anchor `[192,484]`

รักษา idle 3, attack 6, hurt 3 เฟรม และอย่าให้ปลายหอกหรือโล่ขาดขอบ

#### SD1-C ลูแปง / แพตช์

**ต้นแบบตัวละครและท่า**

```text
/Users/agapae/agapae-work/AVEGEE/img/z4-events/char-lupin.webp
/Users/agapae/agapae-work/AVEGEE/img/z4-events/char-lupin-profile.webp
/Users/agapae/agapae-work/AVEGEE/img/z4-events/char-worker-lupin.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-lupin.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/icon-lupin.webp
/Users/agapae/agapae-work/AVEGEE/img/foe-combat-v1/char-lupin/attack.webp
```

ใช้มูซาชิและกานต์เป็นต้นแบบ SD

รักษาผมดำปัดข้างประกายม่วง เสื้อคลุมยาวสีเข้ม หน้ากากโปร่งแสง และบุคลิกเจ้าเล่ห์ ลดความยาวช่วงเอวและขา ปรับใบหน้าให้อ่านออกเมื่อย่อ

เป้าหมาย **2.7–2.9 หัว**

ส่งออก

```text
/Users/agapae/agapae-work/AVEGEE/img/z4-events/char-lupin.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/battle-lupin.webp
/Users/agapae/agapae-work/AVEGEE/img/foe-combat-v1/char-lupin/attack.webp
```

ภาพเดี่ยว 512×512 ทั้งสองท่า แผ่นต่อสู้ 2048×1024 กริด 4×2 เซลล์ 512×512, BH 400, anchor `[256,484]`

รักษา attack 0–5 และ hurt 6–7 ร่างคนงานนำมาใช้อ้างอิงความต่อเนื่องก่อนวาดใน SD4

#### SD1-D กุมารทอง

**ต้นแบบตัวละครและท่า**

```text
/Users/agapae/agapae-work/AVEGEE/img/summon/kuman-thong.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/kuman-thong-battle.webp
/Users/agapae/agapae-work/AVEGEE/img/summon/kuman-thong-icon.webp
/Users/agapae/agapae-work/AVEGEE/img/summon-combat-v1/kumanthong/attack.webp
/Users/agapae/agapae-work/AVEGEE/img/summon-combat-v1/kumanthong/guard.webp
```

ใช้ยามาและบุญเป็นต้นแบบ SD

รักษาลักษณะเด็กไทยผมจุก ผูกผ้าสีแดง เสื้อสีครีม กางเกงโจงกระเบนแดง เท้าเปล่า สีหน้าใสซื่อและมีความตั้งใจ

เป้าหมาย **2.2–2.4 หัว**

ส่งออก

```text
/Users/agapae/agapae-work/AVEGEE/img/summon/kuman-thong-battle.webp
/Users/agapae/agapae-work/AVEGEE/img/summon-combat-v1/kumanthong/attack.webp
```

ภาพยืน 512×512 แผ่นต่อสู้ 1536×1024 กริด 3×2 เซลล์ 512×512, BH 400, anchor `[256,484]`

วาดหันขวาตาม PG1 เดิม ตีธรรมดา 6 เฟรม และรักษาช่องกระทบลำดับ 3

### E. Prompt กลางสำหรับ ImageGen

```text
Create a newly drawn, production-quality transparent SD character
sprite for the existing AVEGEE RPG.

Use the attached AVEGEE characters as the visual standard for
head size, compact anatomy, expressive eyes, dark outlines,
hand-shaded pixel clusters and readable silhouette.

Preserve the target character's identity, facial features,
hair, clothing, equipment, characteristic colors and personality.

Redesign the anatomy in authentic super-deformed proportions.
Use a larger head, compact torso, short legs, short forearms,
clear hands and readable footwear. Preserve the character's
age and role.

Follow the specified head-to-total-height ratio for this character.
Exclude decorative crown tips, hair ornaments and weapon tips
when judging the anatomical ratio.

Draw every pose consistently using the same character model.
Maintain stable head size, shoulder width, costume details and
color palette across all frames.

Match the original pose sequence, facing direction, foot placement
and action timing. Keep all equipment inside the assigned cell.
Use transparent RGBA, with no background, floor, text, labels,
grid lines or baked-in cinematic effects.

The final asset must support direct replacement in the existing
AVEGEE sprite layout.
```

### F. เกณฑ์ส่งตรวจ SD1

- ส่ง WebP พร้อม alpha ครบ 8 พาธภาพเดี่ยว และ 4 atlas
- รักษาขนาด เซลล์ ลำดับเฟรม BH และ anchor เดิม
- ส่งภาพเปรียบเทียบก่อน–หลังทั้งสี่ตัวที่สเกลเดียวกัน
- ส่งภาพยืนเรียงร่วมกับยามา นิรา มูซาชิ และยมทัต
- ส่งภาพรวม 38 เฟรม โดยทำเครื่องหมายฐานเท้าและเฟรมกระทบ
- ส่ง GIF ของแต่ละโหมดตามเวลาเดิม
- ตรวจขอบบนพื้นสว่างและพื้นมืด
- รายงานความสูง alpha รายช่อง ขนาดศีรษะ และระยะเอื้อมสูงสุด
- แสดงตัวอย่างในสนามทั้งฝั่งศัตรูและฝั่งอัญเชิญตามบทบาทที่มีจริง
- ตรวจคืนท่ายืน การพลิกภาพ สีเฟรมสุดท้าย และโหมดลดการเคลื่อนไหว
- เก็บหลักฐานเสนอไว้ใน `docs/art-reviews/2026-12-15-sd1-pilot/` หรือโฟลเดอร์รอบงานที่ทีมกำหนด
- รายงานข้อแตกต่างที่ทำให้ต้องแก้ record หรือ code แยกออกมา

**หยุดหลังส่ง SD1 ให้คุณเป้ตรวจสไตล์ ก่อนเริ่ม SD2**

---

