# RW3 · ข้อความของที่ระลึก 7 ชิ้น + UI ขาย/ซื้อคืน/ชั้นศาลาน้ำชา — ไทย + อังกฤษ

**ผู้เขียน** Rae · 20 ธ.ค. 2569 · ร่างส่ง Reese ตรวจ (ยังไม่ผ่านผู้ตรวจ)
**ใบงาน** `Output/Claudy/briefs/2026-12-20-avegee-fb5-rw23-script-rae.md` · **โครงระบบ** Astra A3 RW3 ข้อ 2, 4, 5, 6, 7, 9 (`Output/Astra/runs/20261220T122811Z-fe248cd4/report.md`) · **ร่างบทพูดตอนมอบ** A2 ข้อ 5 (`Output/Astra/runs/20261220T111718Z-188bf2b9/report.md`)
**ที่วางข้อความ** ทุกบล็อกมีป้าย "วางที่" · ข้อมูลอยู่ใน `src/keepsakes.js` (ที่ A3 เสนอเพิ่ม) · ข้อความ UI ใส่ key `keepsake.*` ใน `src/i18n.js`

---

## 0. อ่านก่อน

### 0.1 ป้ายกำกับ

| ป้าย | ความหมาย |
|---|---|
| **[ต้นฉบับเกม]** | ตรงกับวัตถุหรือเหตุการณ์ที่มีอยู่แล้วในบทเกมที่อ่านจากโค้ด |
| **[แต่งเพิ่ม]** | ของที่ระลึกและบทมอบเป็นของใหม่ที่ A2/A3 เสนอและ Rae เขียน ไม่ได้เกิดในบทเดิม (A2 ข้อ 5 ระบุว่าเป็นการแต่งเพิ่มจากเหตุการณ์ในเกม ยกเว้นกุญแจแพตช์) |
| **[ตรวจ]** | จุดที่ขอให้ Reese ยืนยัน |

ของที่ระลึกทั้งเจ็ดไม่ใช่ของจากตำนานต้นทางจริง ไม่ได้อ้างว่าตัวละครในตำนานเคยมอบวัตถุเหล่านี้ (A2 ข้อ 5)

### 0.2 ข้อค้นพบจากการอ่านบทเดิม ที่ Rae ปรับจากร่าง A2/A3

| เรื่อง | ที่พบ | วิธีที่ Rae ทำ |
|---|---|---|
| **เซอร์เบอรัสไม่พูด** | `z2b-cerberus.js` ระบุว่า "Cerberus does not speak (narration only, no quotation marks)" | ไม่เขียนบทพูดให้เซอร์เบอรัส ใช้บรรยาย + นิรา + ยมบาทน้อยแทน |
| **กุญแจแพตช์มีฉากมอบอยู่แล้ว** | `z4c-raw.js` `z4-lupin-win` หน้า 1 แพตช์พูดว่าสอดกุญแจไว้ในกระเป๋าตอนสู้ และยามาล้วงพบรหัส [PHANTOM-404] | **ไม่เพิ่มบทมอบใหม่** (กันซ้ำ) ใช้ฉากเดิมเป็นจังหวะรับของ ใส่เฉพาะหน้าต่างรับของและข้อความของ |
| **ผ้าประเจียดและกระจกเมดูซาไม่มีฉากชนะเฉพาะด่าน** | A3 ข้อ 2.1 · `z4b-colosseum.js` ด่าน 3 มี `winAdd` ของนิรา ด่าน 5 มีเพียงบทชนะทั่วไป | เขียนบรรทัดมอบให้เสียบเป็น `winAdd` ต่อท้ายบทชนะเดิมของแต่ละด่าน |
| **ตราขดอสรพิษโลก** | `z3-sev-collateral` หน้า 2 มีนิราพูดไปแล้วว่า "ท่านคะ ดิฉันขอบันทึกว่า มันเลือกเองค่ะ" ก่อนเซเวอรินกล่าวลา | เขียนฉากสั้นต่อท้ายฉากหลักประกัน ให้นิราวาดขดอสรพิษ ไม่ซ้ำบรรทัดเดิม |
| **ชื่อภาษาอังกฤษ** | ในเกมใช้ "Nai Khanom Tom", "Cerberus", "Medusa", "Patch", "Jörmungandr" (มี ö ใน `z3d-raw.js`) "HOME-67" "WATSON-03" | ใช้ตามนั้นทั้งหมด |

### 0.3 หน่วยเงิน

A3 ใช้ "เบี้ยกรรม" / "Karma Coins" แต่ A3 เองระบุว่าต้องตรวจให้ตรงศัพท์มาตรฐานใน `src/i18n.js` · Rae **ไม่ได้เปิดพบคำอังกฤษของหน่วยเงินในไฟล์ที่อ่าน** จึงใช้ตัวแปร `{coin}` ในทุกสตริงและตั้งค่าเริ่มต้นเป็น "Karma Coins" · **[ตรวจ]** Codex/Reese เทียบกับ i18n.js จริงก่อนใส่

### 0.4 น้ำเสียง

- นิรา "ดิฉัน…ค่ะ" · ยมบาทน้อย "ผม…ครับ" · WATSON-03 "กระผม…ครับ" ตามบทเดิม · ริวจิน "ข้า / เจ้า" · เมดูซา **[ตรวจ]** Rae ยังไม่ได้อ่านบทชนะด่าน 5 ในเกมเพื่อยืนยันสรรพนามของเมดูซา (ใช้ "ข้า / เจ้า" ตามร่าง A2) · นายขนมต้ม **[ตรวจ]** ยังไม่ยืนยันสรรพนามกับบทด่าน 3 ในเกม (ใช้ "ข้า / ท่าน" ตามร่าง A2)
- รูปแบบ: `ผู้พูด: "…"` / `บรรยาย: …` เหมือนบทในเกม

---

## 1. สรุปของที่ระลึก 7 ชิ้น

| # | ID | ชื่อ TH | ชื่อ EN | ผู้มอบ TH / EN | ที่ได้รับ TH / EN |
|---:|---|---|---|---|---|
| 1 | `ryujinDew` | หยดน้ำจากไข่มุกมังกร | Dew from the Dragon Pearl | ริวจิน / Ryujin | ถ้ำสายน้ำกลางชายแดน บูรพา / The Water Cave at the Frontier, Eastern Branch |
| 2 | `cerberusSeal` | ตราผ่านประตูสามเศียร | Three-Headed Gate Seal | เซอร์เบอรัส / Cerberus | ประตูปัจฉิม / The Western Gate |
| 3 | `jormCoil` | ตราขดอสรพิษโลก | World Serpent's Coil | ยอร์มุนกันดร์ (นิราบันทึก) / Jörmungandr (recorded by Nira) | ท่าเรือปัจฉิม / The Western Harbour |
| 4 | `colPrajiad` | ผ้าประเจียดจากสังเวียน | Arena Prajiad | นายขนมต้ม / Nai Khanom Tom | สังเวียนของลูซิเฟอร์ ด่าน 3 / Lucifer's Colosseum, bout 3 |
| 5 | `medusaMirror` | กระจกพกบานเล็ก | Medusa's Pocket Mirror | เมดูซา / Medusa | สังเวียนของลูซิเฟอร์ ด่าน 5 / Lucifer's Colosseum, bout 5 |
| 6 | `immutableRecord` | แผ่นบันทึกที่ลบไม่ได้ | The Immutable Record | WATSON-03 / WATSON-03 | ศาลาเก็บบันทึก โซน 4 / The Record Hall, Zone 4 |
| 7 | `patchKey` | กุญแจสำรองของจอมโจร | The Master Thief's Spare Key | แพตช์ / Patch | โซน 4 หลังจับจอมโจร / Zone 4, after the thief is caught |

[ตรวจ] "ศาลาเก็บบันทึก" / "The Record Hall" ตามชื่อในคอมเมนต์ `z4e-sala.js` และข้อความ alert (`record hall`) · "ท่าเรือปัจฉิม" / "The Western Harbour" ตามฉากเซเวอริน (ท่าเรือ pier) ถ้าชื่อสถานที่ในเกมต่างไป ให้ใช้ชื่อในเกม

---

## 2. รายชิ้น

แต่ละชิ้นมี: (ก) ข้อความของที่ระลึก ชื่อ · คำบรรยายความทรงจำ · ข้อความหน้าต่างรับของ · บันทึกสมุด (ข) บทมอบ (วางในฉากชนะ) · (ค) หมายเหตุวางที่

### 2.1 หยดน้ำจากไข่มุกมังกร — `ryujinDew` [แต่งเพิ่ม]

```
TH name: หยดน้ำจากไข่มุกมังกร
EN name: Dew from the Dragon Pearl

TH memory: หยดน้ำใสที่ริวจินแบ่งจากไข่มุกของตน เตือนใจว่าผู้ที่หยุดคลื่นได้ ไม่จำเป็นต้องทำร้ายทะเล ผู้ถือสายน้ำโกรธเพียงเพราะไม่มีใครถามก่อนเข้ามา
EN memory: A clear drop that Ryujin spared from his pearl. It reminds Yama that one who can still a wave need not hurt the sea. The keeper of the waters was angry only because no one asked before coming in.

TH window desc: ริวจินมอบหยดน้ำจากไข่มุกของเขาไว้เป็นที่ระลึกถึงวันที่คลื่นสงบลง
EN window desc: Ryujin gave you a drop from his pearl, to remember the day the waves went still.

TH journal: หยดน้ำจากไข่มุกมังกร · ริวจินฝากหยดน้ำนี้ไว้ในวันที่ยามากับมูซาชิหยุดคลื่นในถ้ำสายน้ำบูรพา
EN journal: Dew from the Dragon Pearl · Ryujin left this drop on the day Yama and Musashi stilled the waves in the Eastern water cave.
```

**บทมอบ** วางที่ท้าย `z2-ryujin-win` หลังฉากฝากไฟ ก่อนหน้าต่าง `lamp-helper-ryujin` (A3 ข้อ 4.2 ลำดับ: ฉากชนะ → ปลดผู้ช่วย → หยดน้ำ)

```
TH:
บรรยาย: ริวจินเอียงหัวลงใกล้ผิวน้ำ ไข่มุกใต้คางเปล่งแสงนวลวาบหนึ่ง หยดน้ำใสหยดเดียวลอยขึ้นมาหยุดอยู่บนฝ่ามือยมบาทน้อย ไม่ไหลลงและไม่แห้ง
ริวจิน: "หยดน้ำนี้จากไข่มุกของข้า เก็บไว้ระลึกถึงวันที่เจ้าหยุดคลื่นโดยไม่ต้องทำร้ายทะเล"
ยมบาทน้อย: "ผมจะเก็บรักษาไว้ครับ ขอบคุณที่ให้ผมผ่านมา ครั้งหน้าผมจะขออนุญาตก่อนเข้ามาเสมอครับ"

EN:
Narration: Ryujin lowers his head close to the water. The pearl beneath his chin gives a single soft flash, and one clear drop of water rises to rest in Yama's palm. It does not fall and it does not dry.
Ryujin: "This drop is from my pearl. Keep it to remember the day you stilled the waves without hurting the sea."
Yama: "I will keep it safe. Thank you for letting me pass. Next time I will always ask permission before I come in."
```

### 2.2 ตราผ่านประตูสามเศียร — `cerberusSeal` [แต่งเพิ่ม]

```
TH name: ตราผ่านประตูสามเศียร
EN name: Three-Headed Gate Seal

TH memory: ตราโลหะที่ทั้งสามเศียรประทับรอยเขี้ยวให้พร้อมกัน เป็นหลักฐานว่าผู้พิทักษ์ประตูยอมให้ยามาผ่านด้วยความสมัครใจ ส่วนตัวเขายังคงยืนเฝ้าประตูตามหน้าที่เดิม
EN memory: A metal seal that all three heads stamped with their fangs at once, proof that the guardian let Yama pass of his own will. He himself still stands guard at the gate, as he always has.

TH window desc: เซอร์เบอรัสทั้งสามเศียรประทับตราผ่านประตูให้ท่านด้วยกัน
EN window desc: All three heads of Cerberus stamped this gate seal for you together.

TH journal: ตราผ่านประตูสามเศียร · เซอร์เบอรัสผู้พิทักษ์ประตูปัจฉิมประทับตรานี้ให้ยามา ไม่ใช่เพื่อพาเขาออกจากหน้าที่ แต่เพื่อบอกว่าท่านผ่านได้
EN journal: Three-Headed Gate Seal · Cerberus, guardian of the Western Gate, stamped this seal for Yama. Not to take him from his post, but to say that Yama may pass.
```

**บทมอบ** วางที่ท้าย `z3gate-cerberus-win` หลังฉากก้มเศียรและข้อความผ่านประตู (ลำดับ A3 4.2) · **เซอร์เบอรัสไม่พูด** ตามกติกาในโค้ด

```
TH:
บรรยาย: เศียรซ้ายและเศียรขวาก้มต่ำลง เศียรกลางคาบแผ่นโลหะเล็ก ๆ วางลงบนฝ่ามือยมบาทน้อยอย่างระมัดระวัง บนแผ่นนั้นมีรอยเขี้ยวสามรอยประทับอยู่เรียงกัน
นิรา: "ท่านคะ ทั้งสามเศียรประทับตราให้ครบแล้วค่ะ ดิฉันว่าท่านผ่านอย่างเป็นเอกฉันท์"
ยมบาทน้อย: "ขอบคุณครับ ผมจะไม่ทำให้ตรานี้เสียชื่อครับ"

EN:
Narration: The left and right heads bow low. The middle head holds a small metal plate in its jaws and sets it carefully in Yama's palm. Three fang-marks are stamped in a row on its face.
Nira: "Sir, all three heads have stamped it. I would say you passed unanimously."
Yama: "Thank you. I will not bring this seal into disrepute."
```

### 2.3 ตราขดอสรพิษโลก — `jormCoil` [แต่งเพิ่ม]

```
TH name: ตราขดอสรพิษโลก
EN name: World Serpent's Coil

TH memory: ภาพขดอสรพิษโลกที่นิราวาดไว้ในวันที่ยอร์มุนกันดร์เลือกฝากเกล็ดของตนเอง เตือนว่าไม่มีใครบังคับเขา เขาเลือกเอง
EN memory: The coil of the world-serpent that Nira drew on the day Jörmungandr chose to leave his scale. A reminder that no one forced him. He chose it himself.

TH window desc: นิราวาดขดอสรพิษโลกที่เลือกฝากเกล็ดด้วยตัวเองไว้เป็นตราบนแผ่นเล็ก
EN window desc: Nira drew the coil of the world-serpent, who chose to leave his scale of his own will, on a small plate.

TH journal: ตราขดอสรพิษโลก · นิราวาดขดของยอร์มุนกันดร์ไว้หลังเขาเลือกฝากเกล็ดเอง เพื่อให้จำได้ว่าเขาเลือกมาเอง
EN journal: World Serpent's Coil · Nira drew Jörmungandr's coil after he chose to leave his scale of his own will, so that it will be remembered that he chose it himself.
```

**บทมอบ** เพิ่มเป็นหน้า 3 ท้าย `z3-sev-collateral` หรือเป็นบรรทัดบรรยายก่อนหน้าต่าง (ลำดับ A3 4.2 คือหลังข้อความผู้ช่วยและ HOME-67) · ไม่ซ้ำบรรทัดนิราที่มีอยู่แล้วในหน้า 2 ("ดิฉันขอบันทึกว่า มันเลือกเองค่ะ") · **[ตรวจ]** Rae อ่านฉากหลักประกันเฉพาะหน้า 1–2 ถ้าหน้า 3 ในเกมมีเนื้อหาเพิ่ม ให้เสียบก่อนบรรทัดนี้ได้

```
TH:
บรรยาย: เมื่อเรือสินค้าไร้ธงลับออกจากท่า นิราเปิดสมุดแล้ววาดภาพขดอสรพิษขดเป็นวงกลมรอบวง ปลายหางอยู่ในปากตัวเอง ลงบนแผ่นหนังเล็ก ๆ ด้วยหมึกสีเทาน้ำเงินเท่าสีของเกล็ดเม็ดนั้น
นิรา: "ท่านคะ ดิฉันขอวาดขดของเขาไว้ในบันทึกนะคะ อย่างน้อยเราจะจำได้ว่าเขาเลือกมาเอง"
ยมบาทน้อย: "ขอบคุณครับ ภาพสวยมากครับ"

EN:
Narration: When the flagless merchant ship has slipped from the pier, Nira opens her book and draws the serpent coiled into a ring, its tail in its own mouth, on a small plate of leather, in ink the blue-grey of that single scale.
Nira: "Sir, I would like to draw his coil in the record. At least we will remember that he chose it himself."
Yama: "Thank you. It is a beautiful drawing."
```

### 2.4 ผ้าประเจียดจากสังเวียน — `colPrajiad` [แต่งเพิ่ม]

```
TH name: ผ้าประเจียดจากสังเวียน
EN name: Arena Prajiad

TH memory: ผ้าประเจียดของนายขนมต้ม มอบให้คู่ต่อสู้ผู้รู้จักให้เกียรติหลังเสียงระฆัง ฝีมือฝึกกันได้ แต่ใจที่เคารพคู่ต่อสู้นั้นหายากกว่ามาก
EN memory: Nai Khanom Tom's prajiad, the sacred armband of a Muay Thai fighter, given to an opponent who knew how to show respect after the bell. Skill can be trained, but a heart that honours its opponent is far rarer.

TH window desc: นายขนมต้มมอบผ้าประเจียดด้วยสองมือ เพื่อแสดงความเคารพ
EN window desc: Nai Khanom Tom handed you his prajiad, the Muay Thai armband, with both hands, in respect.

TH journal: ผ้าประเจียดจากสังเวียน · นายขนมต้มมอบให้ยามาหลังเสียงระฆังด่านที่ 3 ในสังเวียนของลูซิเฟอร์
EN journal: Arena Prajiad · Nai Khanom Tom gave this to Yama after the bell of bout 3 in Lucifer's Colosseum.
```

**บทมอบ** เสียบเป็น `winAdd` ต่อท้ายบรรทัดเดิมของนิราในด่าน 3 ("ขอบันทึกว่านายขนมต้มไหว้ผู้ชนะก่อนลงจากเวที") · **[ตรวจ — ละเอียดอ่อนทางวัฒนธรรม]** ผ้าประเจียดเป็นของมงคลที่นักมวยไทยพันต้นแขน ถือเป็นของสูง การยื่นให้ผู้อื่นเป็นการให้เกียรติมาก (แต่งเพิ่ม ไม่ใช่ธรรมเนียมจริง) ขอให้ Reese/Chris ตรวจว่ากิริยาและคำพูดเหมาะสม โดยเฉพาะการยื่นด้วยสองมือ

```
TH:
บรรยาย: นายขนมต้มปลดผ้าประเจียดสีแดงทองที่พันต้นแขน ยื่นให้ยมบาทน้อยด้วยสองมือ
นายขนมต้ม: "รับผ้าผืนนี้ไว้เถิดท่าน ฝีมือฝึกกันได้ แต่ใจที่เคารพคู่ต่อสู้นั้นหายาก"
ยมบาทน้อย: "ผมรับไว้ด้วยความเคารพครับ"

EN:
Narration: Nai Khanom Tom unties the red-and-gold prajiad from his upper arm and holds it out to Yama with both hands.
Nai Khanom Tom: "Take this cloth, sir. Skill can be trained, but a heart that respects its opponent is hard to find."
Yama: "I accept it with respect."
```

### 2.5 กระจกพกบานเล็ก — `medusaMirror` [แต่งเพิ่ม]

```
TH name: กระจกพกบานเล็ก
EN name: Medusa's Pocket Mirror

TH memory: กระจกกรอบทองลายงูที่เมดูซามอบให้ผู้ซึ่งมองหน้าเธอได้โดยไม่หันหนี เธอบอกว่าอยากจำวันนี้ไว้
EN memory: A small gold-framed mirror with a serpent pattern, which Medusa gave to the one who could look at her without turning away. She said she wanted to remember this day.

TH window desc: เมดูซามอบกระจกพกบานเล็กให้ผู้ที่มองหน้าเธอได้โดยไม่หันหนี
EN window desc: Medusa gave you her small pocket mirror, for one who could look at her without turning away.

TH journal: กระจกพกบานเล็ก · เมดูซามอบให้ยามาหลังด่านที่ 5 ในสังเวียนของลูซิเฟอร์ วันที่มีคนมองเธอแล้วไม่หันหนี
EN journal: Medusa's Pocket Mirror · Medusa gave this to Yama after bout 5 in Lucifer's Colosseum, on the day someone looked at her and did not turn away.
```

**บทมอบ** เสียบเป็น `winAdd` ท้ายบทชนะด่าน 5 · **[ตรวจ]** สรรพนามเมดูซา (ดูข้อ 0.4)

```
TH:
บรรยาย: เมดูซาหยิบกระจกกรอบทองลายงูบานเล็กออกจากชายเสื้อ ยื่นให้ยมบาทน้อย ประกายเงินน้ำเงินในดวงตาของเธอจางลงเหลือเพียงแสงอ่อน
เมดูซา: "ข้าให้เจ้าเก็บกระจกบานนี้ไว้ ข้าอยากจำวันนี้ วันที่มีคนมองข้าแล้วไม่หันหนี"
ยมบาทน้อย: "ผมจะเก็บไว้อย่างดีครับ"

EN:
Narration: Medusa draws a small gold-framed mirror with a serpent pattern from the fold of her robe and holds it out to Yama. The silver-blue glow in her eyes dims to a soft light.
Medusa: "I give you this mirror to keep. I want to remember this day, the day someone looked at me and did not turn away."
Yama: "I will keep it well."
```

### 2.6 แผ่นบันทึกที่ลบไม่ได้ — `immutableRecord` [แต่งเพิ่ม · เป็นหลักฐานเนื้อเรื่อง]

```
TH name: แผ่นบันทึกที่ลบไม่ได้
EN name: The Immutable Record

TH memory: สำเนาคำให้การที่ WATSON-03 เก็บรักษาไว้ เพื่อไม่ให้เสียงของผู้เสียหายถูกลบอีก ต้นฉบับยังอยู่ในหอทะเบียนครบถ้วน
EN memory: A copy of the testimony that WATSON-03 preserved so that the victims' voices can never be erased again. The original remains safe in the registry.

TH window desc: WATSON-03 ทำสำเนาคำให้การไว้ให้ท่านหนึ่งชุด ต้นฉบับเก็บอยู่ในทะเบียนแล้ว
EN window desc: WATSON-03 made one copy of the testimony for you. The original is already safe in the registry.

TH journal: แผ่นบันทึกที่ลบไม่ได้ · WATSON-03 ทำสำเนาคำให้การไว้ให้ยามาหลังกู้ศาลาเก็บบันทึกกลับมา ต้นฉบับยังอยู่ในทะเบียน
EN journal: The Immutable Record · WATSON-03 made this copy of the testimony for Yama after the record hall was retaken. The original remains in the registry.
```

**บทมอบ** วางต่อท้าย `z4-sala-win` หลังข้อความเดิมเรื่องการยึดหอทะเบียน (ลำดับ A3 4.2) · **หมายเหตุหลักฐาน (A3 7.4)** การขายสำเนาไม่ลบเบาะแสและไม่เปลี่ยนผลเนื้อเรื่อง จึงมีประโยคกำกับในหน้าต่างและในข้อความยืนยันขายแล้ว (ข้อ 3.6)

```
TH:
บรรยาย: WATSON-03 ยื่นแผ่นโปร่งแสงบาง ๆ ให้ยมบาทน้อย ตัวอักษรเรืองสีฟ้าบนแผ่นเรียงเป็นคำให้การทีละบรรทัด มีตราผนึกประทับอยู่มุมล่าง
WATSON-03: "กระผมทำสำเนาไว้ให้ท่านหนึ่งชุดครับ คราวนี้จะไม่มีใครลบคำให้การของพวกเขาได้อีก ส่วนต้นฉบับกระผมเก็บไว้ในหอทะเบียนเรียบร้อยแล้วครับ"
ยมบาทน้อย: "ขอบคุณครับ ผมจะรักษาไว้ให้ดีครับ"

EN:
Narration: WATSON-03 offers Yama a thin translucent plate. Blue glowing letters run across it, line by line, in the form of testimony, with a seal pressed in the lower corner.
WATSON-03: "I have made one copy for you, sir. This time no one will be able to erase their testimony again. The original I have already filed safely in the registry."
Yama: "Thank you. I will keep it well."
```

### 2.7 กุญแจสำรองของจอมโจร — `patchKey` [ต้นฉบับเกม · มีในบทเดิมแล้ว]

```
TH name: กุญแจสำรองของจอมโจร
EN name: The Master Thief's Spare Key

TH memory: กุญแจสำรองที่แพตช์ตามหามาเพื่อเปิดบัญชีที่ถูกแก้ ปลายเรืองสีเขียวมิ้นต์ เขาเลือกส่งให้ผู้ที่อ่านบัญชีจนจบ แล้วแอบสอดไว้ในกระเป๋าของยามาระหว่างต่อสู้
EN memory: The spare key Patch came looking for, to open the tampered ledger. Its tip glows mint green. He chose to hand it to the one who reads the ledger to the end, and slipped it into Yama's pocket during the fight.

TH window desc: กุญแจสำรองที่แพตช์แอบสอดไว้ในกระเป๋าท่านระหว่างศึก หลักฐานจากกุญแจนี้บันทึกไว้เรียบร้อยแล้ว
EN window desc: The spare key Patch slipped into your pocket during the fight. The evidence it carries has been recorded.

TH journal: กุญแจสำรองของจอมโจร · แพตช์สอดกุญแจนี้ไว้ในกระเป๋ายามาระหว่างศึก เพื่อให้ผู้อ่านบัญชีจนจบเปิดบัญชีที่ถูกแก้
EN journal: The Master Thief's Spare Key · Patch slipped this key into Yama's pocket during the fight, so that the one who reads the ledger to the end could open the tampered ledger.
```

**บทมอบ** **ไม่เพิ่มบทใหม่** ใช้ `z4-lupin-win` หน้า 1 ที่แพตช์พูดว่า "กุญแจสำรองที่ข้าตามหาอยู่ในกระเป๋าเสื้อท่านแล้ว ข้าสอดไว้ตอนสู้" และยามาล้วงพบรหัส [PHANTOM-404] ให้หน้าต่างรับของเปิดต่อจากฉากนี้ตามลำดับ A3 ข้อ 4.2 ("ฉากชนะ → ข้อความจบภารกิจและปลดผู้ช่วย → กุญแจสำรอง")

**บทพูดทางเลือก** (ใช้เฉพาะถ้า Codex/คุณเป้ต้องการให้แพตช์พูดเพิ่มหลังฉากเดิม ไม่ใช่ค่าเริ่มต้น เพราะซ้ำความหมายกับบรรทัดเดิม)

```
TH: แพตช์: "ลองล้วงกระเป๋าดูอีกทีสิท่าน ข้าเป็นโจรที่บางครั้งก็แอบเอาของไปใส่ไว้ให้คนอื่น"
EN: Patch: "Try your pocket once more, sir. I am the kind of thief who now and then slips things in for other people."
```

---

## 3. ข้อความ UI กลาง

**วางที่** `src/i18n.js` ตารางไทย/อังกฤษ key `keepsake.*` (รูปแบบ key เดิม `จอ.ส่วน.ชื่อ`) · ตัวแปรในปีกกา

### 3.1 คำหลัก

| key | TH | EN |
|---|---|---|
| keepsake.title | ของที่ระลึก | Keepsakes |
| keepsake.received | ได้รับของที่ระลึก | Keepsake Received |
| keepsake.view | ดูของที่ระลึก | View Keepsakes |
| keepsake.ok | รับทราบ | Got it |
| keepsake.memory | ความทรงจำ | Memory |
| keepsake.memories | ความทรงจำทั้งหมด | Memories |
| keepsake.giver | ผู้มอบ | Given by |
| keepsake.place | สถานที่ได้รับ | Obtained at |
| keepsake.state.bag | เก็บไว้กับตัว | In Your Bag |
| keepsake.state.display | จัดแสดงแล้ว | On Display |
| keepsake.state.sold | ขายแล้ว | Sold |
| keepsake.locked | ยังไม่ได้รับ | Not Yet Obtained |
| keepsake.recorded | บันทึกความทรงจำแล้ว | Memory Recorded |
| keepsake.allCollected | สะสมครบทั้ง 7 ชิ้น | All 7 Keepsakes Collected |

### 3.2 หน้าต่างรับของ (รอบแรกที่ได้รับ)

**วางที่** notice รับของ (ต้นแบบ `openStoryNotice()` / กลีบบัวขาว A3 4.1) · ใช้กับของทั้ง 7 ชิ้น ชื่อและบรรทัดสั้นดึงจากข้อ 2 (`window desc`)

```
TH title: ได้รับของที่ระลึก
TH body: {name}
{windowDesc}
นำไปวางโชว์ที่ศาลาน้ำชา หรือขายให้พ่อค้านรกได้ ขายแล้วซื้อคืนได้ในภายหลัง
TH buttons: ดูของที่ระลึก · รับทราบ

EN title: Keepsake Received
EN body: {name}
{windowDesc}
Display it in the tea pavilion, or sell it to the underworld merchant. If you sell it, you can buy it back later.
EN buttons: View Keepsakes · Got it
```

### 3.3 สมุดและสถานะ

| key | TH | EN |
|---|---|---|
| keepsake.tab | ของที่ระลึก (ในสมุดนิรา) | Keepsakes (in Nira's journal) |
| keepsake.noteSold | ของชิ้นนี้อยู่กับพ่อค้า ซื้อคืนได้ที่ร้านพ่อค้านรกในราคา {buyback} {coin} | The merchant is holding this keepsake. You can buy it back at the underworld merchant for {buyback} {coin}. |
| keepsake.noteLocked | ยังไม่เคยได้รับ ติดตามเรื่องราวต่อไปเพื่อพบ | Not yet obtained. Keep following the story to find it. |
| keepsake.empty | ยังไม่มีของที่ระลึก | No keepsakes yet. |

### 3.4 ชั้นวางที่ศาลาน้ำชา

| key | TH | EN |
|---|---|---|
| keepsake.shelf.title | ชั้นของที่ระลึก | Keepsake Shelf |
| keepsake.shelf.count | {n}/7 ชิ้น | {n}/7 |
| keepsake.shelf.hotspot | ชั้นของที่ระลึก | Keepsake Shelf |
| keepsake.shelf.button | ของที่ระลึก | Keepsakes |
| keepsake.shelf.emptySlot | ช่องว่าง | Empty slot |
| keepsake.shelf.place | วางบนชั้น | Place on Shelf |
| keepsake.shelf.return | เก็บกลับ | Return to Bag |
| keepsake.shelf.move | ย้ายตำแหน่ง | Move |
| keepsake.shelf.pick | เลือกช่องว่าง | Choose an Empty Slot |
| keepsake.shelf.restBlock | ขณะทีมกำลังพักฟื้น ยังจัดชั้นไม่ได้ | The shelf cannot be rearranged while the team is resting. |
| keepsake.shelf.noneInBag | ไม่มีของที่ระลึกในกระเป๋าให้วาง | You have no keepsakes in your bag to place. |

### 3.5 พ่อค้านรก — ขายและซื้อคืน

**วางที่** หน้าร้านพ่อค้า `openMerchant()` หัวข้อย่อยใหม่ "ของที่ระลึก" (A3 5.2) · ไม่มีปุ่ม "ขายทั้งหมด" สำหรับของสะสม

| key | TH | EN |
|---|---|---|
| keepsake.merchant.section | ของที่ระลึก | Keepsakes |
| keepsake.merchant.sellTab | ขายให้พ่อค้า | Sell to Merchant |
| keepsake.merchant.buybackTab | ซื้อคืน | Buy Back |
| keepsake.merchant.sellPrice | ราคาขาย {sell} {coin} | Sell price: {sell} {coin} |
| keepsake.merchant.buybackPrice | ราคาซื้อคืน {buyback} {coin} | Buy-back price: {buyback} {coin} |
| keepsake.merchant.emptySell | ไม่มีของที่ระลึกให้ขายในตอนนี้ | You have no keepsakes to sell right now. |
| keepsake.merchant.emptyBuyback | ไม่มีของที่ขายไว้ให้ซื้อคืน | You have nothing to buy back. |
| keepsake.merchant.sold | ขาย {name} แล้ว ได้รับ {sell} {coin} | Sold {name} for {sell} {coin}. |
| keepsake.merchant.boughtBack | ซื้อ {name} คืนแล้ว | Bought {name} back. |
| keepsake.merchant.noCoin | {coin}ไม่เพียงพอ | Not enough {coin}. |
| keepsake.merchant.onShelf | กรุณาเก็บของจากชั้นลงกระเป๋าก่อนขาย | Return this keepsake to your bag before selling it. |
| keepsake.sell | ขาย | Sell |
| keepsake.back | กลับ | Back |
| keepsake.keep | เก็บไว้ก่อน | Keep It |
| keepsake.confirmSell | ยืนยันการขาย | Confirm Sale |
| keepsake.buyback | ซื้อคืน | Buy Back |

หมายเหตุ TH ของ `noCoin`: "เบี้ยกรรมไม่เพียงพอ" ถ้า `{coin}` = "เบี้ยกรรม" (ไม่ต้องมีช่องว่างหน้าคำเมื่อต่อท้ายตัวแปรในภาษาไทย)

### 3.6 ยืนยันการขายสองชั้น (A3 5.4)

**ชั้นที่ 1 · เลือกขาย**

```
TH:
{name}
ราคาขาย {sell} {coin}
ราคาซื้อคืน {buyback} {coin}
[ขาย] [กลับ]

EN:
{name}
Sell price: {sell} {coin}
Buy-back price: {buyback} {coin}
[Sell] [Back]
```

**ชั้นที่ 2 · ยืนยันการขายของเนื้อเรื่อง** (ปุ่มเริ่มต้นเมื่อกด Enter = "เก็บไว้ก่อน")

```
TH:
ของที่ระลึกชิ้นนี้ได้รับจาก {giver} เพียงครั้งเดียว
หากขายแล้ว ท่านซื้อคืนได้ในราคา {buyback} {coin} และบันทึกความทรงจำจะยังคงอยู่ แต่จะวางที่ศาลาน้ำชาไม่ได้จนกว่าจะซื้อคืน
[เก็บไว้ก่อน] [ยืนยันขาย {sell} {coin}]

EN:
You received this keepsake from {giver} only once.
If you sell it, you can buy it back for {buyback} {coin}, and its memory will remain in your journal. You cannot place it on the shelf again until you buy it back.
[Keep It] [Confirm Sale: {sell} {coin}]
```

**ประโยคเพิ่มสำหรับของที่เป็นหลักฐาน** (`immutableRecord` และ `patchKey` เท่านั้น · A3 7.4) ต่อท้ายข้อความชั้นที่ 2 และหน้าต่างรับของ

```
TH: หลักฐานสำคัญของเรื่องนี้ได้รับการบันทึกไว้ในทะเบียนเรียบร้อยแล้ว การขายของชิ้นนี้ไม่ลบเบาะแสและไม่เปลี่ยนผลของเนื้อเรื่อง
EN: The important evidence in this matter has already been recorded in the registry. Selling this keepsake will not erase any clue or change the story's outcome.
```

**ตัวแปร `{giver}` รายชิ้น**

| ID | {giver} TH | {giver} EN |
|---|---|---|
| ryujinDew | ริวจิน | Ryujin |
| cerberusSeal | เซอร์เบอรัส | Cerberus |
| jormCoil | ยอร์มุนกันดร์ | Jörmungandr |
| colPrajiad | นายขนมต้ม | Nai Khanom Tom |
| medusaMirror | เมดูซา | Medusa |
| immutableRecord | WATSON-03 | WATSON-03 |
| patchKey | แพตช์ | Patch |

### 3.7 เซฟเก่า · มอบย้อนหลัง (A3 ข้อ 9)

```
TH title: ของที่ระลึกจากการเดินทางที่ผ่านมา
TH text: นิราพบของที่ท่านได้รับจากผู้คนระหว่างทาง {n} ชิ้น และบันทึกไว้ในสมุดเรียบร้อยแล้ว
TH buttons: ดูของที่ระลึก · รับทราบ

EN title: Keepsakes from the Road So Far
EN text: Nira has found {n} keepsakes you received from people along the way, and has recorded them in the journal.
EN buttons: View Keepsakes · Got it
```

### 3.8 ฉากพิเศษเมื่อสะสมครบ 7 ชิ้น (A3 6.6 · ไม่มีโบนัสสถานะ)

**วางที่** บทพูดนิราครั้งเดียว เมื่อกดเปิดชั้นหรือสมุดหลังได้ครบ 7 ชิ้น (นับสถานะ `bag` `display` `sold` ที่เคยได้รับ)

```
TH title: สะสมครบทั้ง 7 ชิ้น
TH text: นิรา: "ท่านคะ พอมองของทั้งเจ็ดชิ้นนี้ด้วยกัน ดิฉันเพิ่งรู้ว่าเราได้พบผู้คนมากมายเพียงใดระหว่างทางค่ะ"

EN title: All 7 Keepsakes Collected
EN text: Nira: "Sir, looking at all seven of these together, I have only now realised how many people we have met along the way."
```

---

## 4. รายการตรวจสำหรับ Reese (สรุป)

1. **ความต่อเนื่องกับบทเดิม** เซอร์เบอรัสไม่พูด (ข้อ 2.2) · กุญแจแพตช์ไม่เพิ่มบทใหม่ (ข้อ 2.7) · ตราขดอสรพิษไม่ซ้ำบรรทัดนิราหน้า 2 (ข้อ 2.3) · นายขนมต้มด่าน 3 ต่อจาก `winAdd` เดิม (ข้อ 2.4)
2. **สรรพนามและน้ำเสียง** เมดูซา นายขนมต้ม ยังไม่ได้เทียบกับบทชนะด่าน 5 และด่าน 3 ในเกมโดยตรง
3. **วัฒนธรรมไทย** ผ้าประเจียด: คำอธิบายภาษาอังกฤษ "the sacred armband of a Muay Thai fighter" · กิริยายื่นด้วยสองมือ · ส่วนที่แต่งเพิ่มว่ามอบให้คู่ต่อสู้
4. **หน่วยเงินอังกฤษ** `{coin}` ตรงกับ i18n.js หรือไม่ (ข้อ 0.3)
5. **ชื่อสถานที่ EN** "ศาลาเก็บบันทึก / The Record Hall" "ท่าเรือปัจฉิม / The Western Harbour" "ถ้ำสายน้ำกลางชายแดน / The Water Cave at the Frontier" (ข้อ 1)
6. **ประโยคหลักฐาน** ข้อ 3.6 สำหรับ `immutableRecord` / `patchKey` สอดคล้อง A3 7.4
7. **ความสอดคล้อง TH/EN** ทุกบล็อก รวมถึงตัวแปร `{giver}` `{buyback}` `{sell}` `{coin}` `{n}` `{name}` `{windowDesc}` อยู่ครบทั้งสองภาษา
