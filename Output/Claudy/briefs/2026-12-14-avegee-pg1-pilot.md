# ใบงาน Codex PG1 (pilot): วาดท่าต่อสู้ทีมเราและผู้ช่วย 4 ตัว

วันที่ 14 ธ.ค. 2569 · ผู้สั่ง คุณเป้ ("ทำตัวละครที่ยังไม่มีท่าโจมตี ท่าบาดเจ็บ และท่าล้มลง") · แผน Astra `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-14-avegee-pose-gap-plan.md` (อ่านข้อ 8 สเปก และข้อ 10 ความเสี่ยงก่อน) · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy แล้วคุณเป้ดู pilot
repo `/Users/agapae/agapae-work/AVEGEE` main
สไตล์: ตามชุด FA1 ที่คุณเป้ผ่านแล้ว (`/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-13-avegee-fa1*.md`) · ภาพใหม่ .webp เท่านั้น · หลักฐานเก็บ `output/coordination/2026-12-14-pg1/` ห้าม `git add` ภาพหลักฐาน
**ทำแค่งานภาพ** ไม่แก้ `src/` `tests/` manifest หลัก — record ที่เสนอเขียนไว้ใน handoff ตามข้อ "รูปแบบ record" แล้วใบงาน PG-C (รอบถัดไปต่อบน worktree นี้) เป็นคนลงทะเบียนและเสียบ · ระบบ worker จะ commit ภาพบน branch ให้เอง (ไม่ push/merge main) · เขียน `docs/handoffs/2026-12-14-pg1.md`

---
## AVEGEE PG1 — วาดท่าต่อสู้ทีมเราและผู้ช่วย 4 ตัว

**ฐานงาน** AVEGEE `main f53aad88` หรือ worktree ที่ผู้ประสานงานกำหนด

**ประเภทงาน** งานภาพและเอกสารประกอบเท่านั้น

**เป้าหมาย** ทดลองล้มแบบหลายเฟรมของทีมเรา พร้อมสร้างภาพต่อสู้ที่ขาดสำหรับกุมารทองและ HOME-67 เพื่อให้คุณเป้ตรวจสไตล์ ขนาด ทิศ และความต่อเนื่องก่อนขยายงานทั้ง 4 โซน

### ข้อกำหนด

- ใช้ ImageGen ในตัวสำหรับงานวาดตามแนวทาง AVEGEE
- แนบภาพต้นแบบจริงของตัวละครทุกครั้ง
- รักษาใบหน้า สี ชุด สัดส่วนและอุปกรณ์เดิม
- ห้ามแก้ `src/`, `tests/`, manifest หลัก และไฟล์ต้นฉบับเดิม
- ห้าม commit, push หรือ merge เอง
- บันทึกภาพใหม่และหลักฐานตามรายการด้านล่าง

### ตัวที่ 1 — ยามาไทย

ต้นแบบ

```text
img/yama-rig-v1/th-combat.webp
img/yama-sword-v3/hero-yama-th-sword.webp
img/ko-pose-v1/th/yama.webp
```

วาด `ko` 5 เฟรม เซลล์ 640×512, grid 5×1, anchor `[320,484]`

1. เสียหลักจากแรงกระทบ
2. ไหล่ตก เข่าเริ่มอ่อน
3. ทรุดลง
4. ลำตัวเอนเข้าใกล้พื้น
5. นอนหมดสติตรงกับภาพ KO เดิม

รักษาขนาดตัวตามยามาชุดไทย ชุดดาบอ้างอิงสูง 355 px ห้ามเปลี่ยนชุดระหว่างล้ม

### ตัวที่ 2 — นิราไทย

ต้นแบบ

```text
img/nira-combat/nira-th-sheet-v2.webp
img/crew-nira.webp
img/ko-pose-v1/th/nira.webp
```

วาด `ko` 5 เฟรม เซลล์ 640×512, grid 5×1, anchor `[320,484]`

นิราสะดุ้ง มือที่ถือเอกสารลดลง เข่าอ่อน ทรุด และนอนหมดสติตรงกับภาพเดิม รักษาทรงผม สีชุด และเอกสาร ไม่เพิ่มกระดาษปลิวข้ามช่อง

### ตัวที่ 3 — กุมารทอง

ต้นแบบ

```text
img/summon/kuman-thong-battle.webp
img/summon/cut-kuman-golden-aegis.webp
```

วาด 2 แผ่น

| ท่า | เฟรม | Grid | เซลล์ | Anchor |
|---|---:|---|---|---|
| attack | 6 | 3×2 | 512×512 | [256,484] |
| guard | 8 | 4×2 | 512×512 | [256,484] |

Attack ให้รวบมือ เตรียมแรง ดันฝ่ามือออกด้านหน้า และคืนท่า

Guard ให้รวบพลังที่มือ ยกแขนขึ้น กางสองฝ่ามือออกเพื่อสร้างม่านแสงทอง ค้างมือแล้วผ่อนกลับท่ายืน

รักษาผมมวย เสื้อครีม กางเกงแดง เท้าเปล่า และสัดส่วนเดิม วาดแสงติดฝ่ามือได้เล็กน้อย เอฟเฟกต์ม่านขนาดใหญ่เป็นหน้าที่ระบบเกม

ไม่ต้องวาด hurt/ko ในรอบนี้

### ตัวที่ 4 — HOME-67

ต้นแบบ

```text
img/z3-events/char-home67.webp
img/z3-events/char-home67-profile.webp
```

วาด 2 แผ่น

| ท่า | เฟรม | Grid | เซลล์ | Anchor |
|---|---:|---|---|---|
| attack + hurt | 6+2 | 4×2 | 512×512 | [256,484] |
| ko | 5 | 5×1 | 640×512 | [320,484] |

Attack เสนอให้ใช้แผ่นข้อมูลในมือเป็นจุดออกพลัง ยกแผ่นขึ้น แตะหรือชี้ไปด้านหน้า ปล่อยพลัง แล้วคืนท่า

Hurt สะดุ้งถอยและคืนตัว

KO มืออ่อน แผ่นข้อมูลลดลง เข่าทรุดและล้มหมดสติ โดยคงหมวก แว่น เสื้อคลุมม่วง และเครื่องแบบเดิม

ลักษณะการออกท่าด้วยแผ่นข้อมูลเป็นข้อเสนอจากภาพต้นแบบ ต้องตรวจร่วมกับเจตนาของตัวละครก่อนใช้เป็นมาตรฐานถาวร

### ไฟล์ส่ง

```text
img/team-combat-v1/th/yama-ko.webp
img/team-combat-v1/th/nira-ko.webp

img/summon-combat-v1/kumanthong/attack.webp
img/summon-combat-v1/kumanthong/guard.webp

img/guide-combat-v1/home67/attack.webp
img/guide-combat-v1/home67/ko.webp

docs/art-reviews/2026-12-14-pg1-pilot/
  records.json
  contact-sheet.jpg
  measurements.json
  README.md
  <character>-<mode>.gif
```

**รวม 6 atlas จำนวน 37 เฟรม**

### รูปแบบ record ที่เสนอ

```json
{
  "yama:th:ko": {
    "src": "img/team-combat-v1/th/yama-ko.webp",
    "frameWidth": 640,
    "frameHeight": 512,
    "cols": 5,
    "rows": 1,
    "anchor": [320, 484],
    "bodyHeight": 355,
    "modes": {
      "ko": {
        "frames": [0, 1, 2, 3, 4],
        "durations": [70, 70, 80, 80, 1000]
      }
    }
  }
}
```

ค่า `bodyHeight:355` เป็นตัวอย่างตามความสูงอ้างอิง ต้องแทนด้วยค่าที่วัดจริงจาก artwork ก่อนส่ง

key ที่ส่งให้ทีมโค้ดตรวจ

```text
yama:th:ko
crew:th:nira:ko
summon:kumanthong:attack
summon:kumanthong:guard
guide:home67:attack
guide:home67:hurt
guide:home67:ko
```

### เกณฑ์รับงาน PG1

- ครบ 6 atlas และ 37 เฟรม
- WebP โปร่งใสจริง ไม่มีพื้นหลัง ตัวอักษร หรือเศษเฟรมข้างเคียง
- ฝั่งเราหันขวาในทุกเฟรมที่เห็นทิศ
- ขอบโปร่งใสอย่างน้อย 16 px ทุกเซลล์
- ขนาดตัวช่วงท่ายืนและช่วงเตรียมท่าต่างกันไม่เกิน ±4%
- ฐานเท้าหรือจุดตั้งต้นของการล้มคลาดเคลื่อนไม่เกิน ±6 px
- ไม่มีการขยายขนาดตัวตามความสูงที่ลดลงตอนก้ม
- ภาพนอนยามาและนิราตรงกับต้นแบบเดิมเมื่อเทียบที่สเกลในเกม
- เฟรมสุดท้ายของ KO เข้าที่เวลา 300 ms
- Contact sheet มีภาพต้นแบบหัวแถวและเส้นอ้างอิงระดับพื้น
- GIF เล่นตาม durations จริง
- รายงานตัวเลข `bodyHeight` วิธีวัด และจุดที่ยังไม่มั่นใจ

หลังส่งภาพ ให้ทีมโค้ดเชื่อมเข้าระบบแล้วตรวจร่วมกันในสนามก่อนอนุมัติ PG2–PG9

---

