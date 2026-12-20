# RW2 · สำนวน "เจ็ดนางผู้หายไป" + ดาบคุซานางิ — บทเต็ม ไทย + อังกฤษ

**ผู้เขียน** Rae · 20 ธ.ค. 2569 · ร่างส่ง Reese ตรวจตำนานและภาษา (ยังไม่ผ่านผู้ตรวจ)
**ใบงาน** `Output/Claudy/briefs/2026-12-20-avegee-fb5-rw23-script-rae.md` · **โครงเรื่อง** Astra A3 (`Output/Astra/runs/20261220T122811Z-fe248cd4/report.md` ข้อ 2, 3, 5.2)
**ที่วางข้อความ** ทุกบล็อกมีป้าย "วางที่" ระบุรหัส event/notice/scene ตาม A3 (Codex ย้ายเข้า `src/z2b-orochi.js` ตามที่ A3 เสนอ)

---

## 0. อ่านก่อน — ป้ายกำกับและข้อตกลง

### 0.1 ป้ายกำกับในไฟล์นี้

| ป้าย | ความหมาย |
|---|---|
| **[ตำนาน]** | มีในต้นทางตำนานญี่ปุ่น (Kojiki / Nihon Shoki) ตามที่ A3 ตรวจเทียบไว้ |
| **[แต่งเพิ่ม]** | AVEGEE แต่งเพิ่ม ไม่ใช่ตำนานต้นทาง (ตรงกับรายการ "ส่วนที่ AVEGEE แต่งเพิ่ม" ใน A3 ข้อ 2.2 และส่วนที่ Rae เติมเอง ระบุเป็นข้อๆ ใน 0.3) |
| **[ตรวจ]** | จุดที่ขอให้ Reese ยืนยันเป็นพิเศษ |

### 0.2 ชื่อและคำอ่าน (คงที่ทั้งบท)

| ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|
| ยามาตะโนะโอโรจิ | Yamata no Orochi | 八岐大蛇 · ในบทเรียกสั้นว่า "โอโรจิ" ได้ ป้ายผู้พูดในศึกใช้ชื่อเต็ม |
| ซูซาโนโอะ | Susanoo | 須佐之男 / 素戔嗚 · [ตรวจ] การสะกดไทย |
| คุซานางิ | Kusanagi | 草薙剣 "ดาบตัดหญ้า" |
| อาเมะโนะมุราคุโมะ | Ame-no-Murakumo | ชื่อเดิมของดาบ "ดาบกลุ่มเมฆ" (Gathering Clouds) · [ตำนาน: Nihon Shoki บันทึกประกอบเท่านั้น ไม่มีใน Kojiki] |
| ดาบสิบฝ่ามือ | the ten-hand-breadth sword (Totsuka-no-tsurugi) | ดาบของซูซาโนโอะที่บิ่นตอนฟันหางกลาง · [ตำนาน] [ตรวจ] คำแปลไทย |
| คุชินาดะฮิเมะ | Kushinada-hime | ลูกสาวคนที่แปด · [ตำนาน] |
| อามาเทราสึ | Amaterasu | เทพีแห่งดวงอาทิตย์ · [ตำนาน] |
| ยาโซคิจิ | Yasokichi | ชื่อผู้ต้องหาในแฟ้มที่ Rae ตั้ง (A3 ให้ตั้งเอง) · [แต่งเพิ่ม] · ตัว "โซ" แฝงเลขแปด (八十) เป็นไข่อีสเตอร์เบาๆ ไม่ใช่คำใบ้ตรงๆ |
| ฮารุ นัตสึ อากิ ฟุยุ ฮานะ มิโดริ ชิซูกะ | Haru, Natsu, Aki, Fuyu, Hana, Midori, Shizuka | ชื่อหญิงสาวทั้งเจ็ด · [แต่งเพิ่ม] (สี่ชื่อแรกเป็นชื่อสี่ฤดู) |

ป้ายผู้พูดในบท: ไทย "ยมบาทน้อย:" · อังกฤษ "Yama:" · "นิรา:" / "Nira:" ตามบทเดิมในเกม (z2-events-text.js, z3d-raw.js)

### 0.3 ส่วนไหนเป็นตำนาน ส่วนไหนแต่งเพิ่ม

| เรื่อง | ที่มา |
|---|---|
| งูตัวเดียว แปดหัว แปดหาง ดวงตาแดงก่ำ มีตะไคร่และต้นไม้ขึ้นบนหลัง | [ตำนาน] Kojiki (A3 ตรวจแล้ว) |
| เหยื่อเป็นหญิงสาว ลูกสาวคนที่แปดคือคุชินาดะฮิเมะรอดชีวิต | [ตำนาน] |
| ซูซาโนโอะล่อด้วยสาเกแปดไหหน้าประตูแปดบาน ให้งูสอดหัวลงดื่มจนเมาแล้วฟัน | [ตำนาน] |
| ดาบอยู่ในหางกลาง ดาบของซูซาโนโอะบิ่นตอนฟันถึงหางกลาง | [ตำนาน] Kojiki (Nihon Shoki บอกเพียงว่าพบดาบในหาง) |
| ซูซาโนโอะถวายดาบแด่อามาเทราสึ | [ตำนาน] |
| ชื่อเดิมของดาบคือ "อาเมะโนะมุราคุโมะ" และชื่อ "คุซานางิ" มาทีหลัง (ในสมัยยามาโตะทาเครุ) | [ตำนาน] **เฉพาะ Nihon Shoki (บันทึกประกอบ 一書)** · Kojiki ไม่มีชื่ออาเมะโนะมุราคุโมะ และเรียกดาบว่า "คุซานางิ" ตั้งแต่ตอนพบ (เดิมเรียก "ทสึมูการิ") · Reese ตรวจแล้ว 20 ธ.ค. (ดูท้ายไฟล์) · แก้การระบุที่มาจาก "Kojiki" เป็น "Nihon Shoki" แล้ว |
| วิญญาณโอโรจิหนีลงปรโลก ปลอมตัวเป็นผู้เฝ้าท่า ซ่อนในทะเบียนผู้ตาย | [แต่งเพิ่ม] (A3) |
| กักดวงวิญญาณหญิงสาวเจ็ดคนไว้ในวงขนด | [แต่งเพิ่ม] (A3) |
| หญิงสาวเจ็ดคนจากหมู่บ้านเชิงเขา หายตัวปีละคน คืนฝนตกหนัก | [แต่งเพิ่ม] ใช้แรงบันดาลใจ "ถูกกินปีละคน" ของตำนาน แต่ไม่ใช่เจ็ดนางเดียวกับลูกสาวเจ็ดคนของตำนาน (ดูข้อ 0.4) |
| ดาบที่ยามาได้เป็น "ภาควิญญาณ/เงาวิญญาณของดาบ" ตัวจริงอยู่กับเทพี | [แต่งเพิ่ม] (A3) |
| ซูซาโนโอะอ่านทะเบียนปรโลกไม่ได้ ต้องรอผู้ถือบัญชีเปิด | **[แต่งเพิ่ม] Rae เติมเอง** เพื่ออธิบายว่าทำไมเทพตามหาไม่เจอ |
| วิญญาณโอโรจิเข้าสิง/สวมร่างผู้เฝ้าท่าตัวจริงที่ตายแล้ว | **[แต่งเพิ่ม] Rae เติมเอง** เพื่อรวม "วิญญาณหนีลงนรก" กับ "ลักพาตัวบนโลกมนุษย์เจ็ดปี" ให้เวลาไม่ชนกัน (ดูข้อ 0.4) |
| ชื่อ ยาโซคิจิ · ชื่อหญิงสาวทั้งเจ็ด · ธูปกลิ่นข้าวหมักของนิรา | **[แต่งเพิ่ม] Rae เติมเอง** |
| ผู้ต้องหา "กลัวกลิ่นสาเก" (claim 4 ข้อ 1.5) | **[แต่งเพิ่ม]** ตำนานต้นทางโอโรจิ**ชอบ**สาเกจนเมา ความกลัวกลิ่นสาเกในบทเป็นปมที่แต่งขึ้นจากเหตุที่มันถูกล่อด้วยสาเก ไม่ขัดตำนานแต่ไม่ใช่ตำนาน (Reese เติมป้ายนี้ 20 ธ.ค.) |

### 0.4 ไทม์ไลน์ที่ Rae วางเพื่อให้บทไม่ขัดกันเอง (Reese โปรดตรวจ)

1. ในตำนาน ซูซาโนโอะฟันร่างโอโรจิเสร็จนานมาแล้ว (ล่อด้วยสาเก)
2. **[แต่งเพิ่ม]** วิญญาณของมันหนีออกจากร่างก่อนสิ้นฤทธิ์ ไปสวมร่างผู้เฝ้าท่าข้ามที่เพิ่งตายที่หมู่บ้านเชิงเขา แล้วใช้ตัวตนนั้นต่ออีกเจ็ดปี ลักพาหญิงสาวปีละคนในคืนฝนหนัก (นิสัยเดิมของมัน)
3. เมื่อ "ผู้เฝ้าท่า" ถูกพบว่าเสียชีวิต วิญญาณที่ถูกส่งมาปรโลกคือเปลือกนี้ พร้อมวิญญาณหญิงสาวทั้งเจ็ดที่ถูกกักอยู่ข้างใน จึงไม่มีชื่อของพวกนางในทะเบียนมาถึง
4. ซูซาโนโอะตามกลิ่นมันมาจนสุดทางของคนเป็น แต่อ่านทะเบียนปรโลกไม่ได้ จึงรอให้ผู้ถือบัญชีเปิดโปงเอง
5. ซูซาโนโอะเล่าถึงคุชินาดะฮิเมะเพียงเพื่อโยงตำนาน โดยไม่ระบุว่าเจ็ดนางในเกมคือพี่สาวของเธอ (บท **ไม่**อ้างว่าเป็นคนเดียวกับลูกสาวเจ็ดคนในตำนาน)

### 0.5 ข้อตกลงน้ำเสียง

- ยามา (ป้าย "ยมบาทน้อย") สุภาพ "ผม…ครับ" เสมอ แม้กับศัตรู **แก้จากบทตั้งต้น A3 ที่ให้ยามาพูด "ข้า"** (ขัดบทเดิมในเกม)
- นิรา "ดิฉัน…ค่ะ" · เรียกยามาว่า "ท่านคะ"
- ซูซาโนโอะ เทพโบราณ "ข้า / ท่าน" สง่า ตรง ไม่เล่นลิ้นแบบโลกิ เรียกยามาว่า "ยมบาทน้อย" หรือ "ท่าน"
- โอโรจิ "ข้า / เจ้า" และใช้ "พวกข้า" เมื่อเผลอ (จุดหลุดคำพูดตาม A3)
- ความรุนแรง: ไม่บรรยายการฆ่า ใช้ "หายไป / ไม่ถึงอีกฝั่ง / ถูกกักไว้" เหมาะเรต 13+
- รูปแบบบท: `ผู้พูด: "…"` / `บรรยาย: …` เหมือนบทในเกม ทุกหน้ามี TH และ EN

### 0.6 ค่าที่ Codex ตัดสินเอง (ไม่ใช่งานเขียน)

ค่าบาปรายข้อ (`s` / `w`) ในข้อมูลคดี ตัวเลขศึก ตัวเลขอาวุธ และรหัสภาพ ให้ยึด A3 ข้อ 2.2, 4, 5, 6 ไฟล์นี้ใส่เฉพาะข้อความ

---

## 1. ข้อมูลคดี (สำนวนไต่สวน) — `orochiman`

**วางที่** ข้อมูลคดี `OROCHI_CASE` ใน `src/z2b-orochi.js` ตามโครงเดียวกับ `RAW_LOKIPRIEST` ใน `z3d-raw.js` (`k, name, who, face, seen, hidden, merits, line, claims, secret, reward, fail`) · `kind:'twist'`, `calm:true`, `story:true`, บาปหลัก `kha` ระดับหนัก (A3) · **ไม่เฉลยว่าเป็นงูในทุกข้อความของหัวข้อนี้**

### 1.1 ชื่อ ที่มา ลักษณะ

**name** · **who** · **face**

```
TH name: ผู้เฝ้าท่าข้ามแห่งหมู่บ้านเชิงเขา
EN name: The Ferryman of the Foothill Village

TH who: คนพายเรือประจำท่าน้ำ ชื่อ "ยาโซคิจิ" ตามแฟ้ม
EN who: The ferryman of the village crossing, named "Yasokichi" in the file

TH face: ชายวัยกลางคนในเสื้อคลุมสีครามเก่าที่ชื้นอยู่เสมอ ผมเปียกหยดน้ำทั้งที่ในโถงไม่มีฝน ปกเสื้อซ้อนเป็นชั้นคล้ายเกล็ด ดวงตาแดงจาง ๆ เหมือนแสงไฟสะท้อนผิวน้ำ มือขวากำไม้พายที่ไม่มีอยู่จริงไว้ไม่ยอมปล่อย
EN face: A middle-aged man in an old indigo robe that is always damp. Water drips from his hair though there is no rain in the hall. His collar lies in overlapping layers like scales. His eyes are faintly red, like lamplight on water. His right hand grips an oar that is not there and will not let go.
```

### 1.2 สิ่งที่เห็นในแฟ้ม (`seen`)

```
seen 1
TH: ตามแฟ้ม พบเขายืนอยู่ที่ท่าน้ำในคืนที่หญิงสาวหายตัวครบทั้งเจ็ดคืน และเป็นคนสุดท้ายที่เห็นพวกนางมีชีวิต
EN: By the file, he was found standing at the crossing on all seven nights a young woman vanished, and was the last to see each of them alive.

seen 2
TH: ตามแฟ้ม พบปิ่นและเครื่องประดับผมของหญิงสาวอย่างน้อยห้าชิ้นในกระท่อมริมท่าที่เขาอาศัยอยู่
EN: By the file, at least five hairpins and hair ornaments belonging to the women were found in the hut by the crossing where he lived.
```

### 1.3 สิ่งที่ซ่อน (`hidden`) — ต้องส่องกระจกหรือซักค้านจึงเห็น

```
hidden 1
TH: รอยลากกว้างเท่าลำเรือแยกออกเป็นแปดทางจากท่าน้ำลงสู่แม่น้ำ ไม่ใช่รอยเท้าคนและไม่ใช่รอยท้องเรือ
EN: Drag marks as wide as a boat split into eight trails from the crossing down into the river. They are neither footprints nor keel marks.

hidden 2
TH: พยานเจ็ดคนให้การตรงกันว่า ทุกคืนที่มีคนหาย เมื่อตะโกนเรียกที่ท่า จะมีเสียงตอบรับพร้อมกันหลายเสียง ทั้งที่มีคนอยู่ที่ท่าเพียงคนเดียว
EN: Seven witnesses agree: on every night someone vanished, when they called out at the crossing, many voices answered at once, though only one man stood there.

hidden 3
TH: เกล็ดสีเขียวเข้มขนาดเท่าฝ่ามือติดอยู่ที่ราวสะพานท่าน้ำ ข้างรอยบากเก่าบนไม้ซึ่งเกิดจากคมดาบที่มีพลังเทพ
EN: A dark green scale the size of a palm is caught on the pier rail, beside an old gash in the wood cut by a blade with divine power.
```

### 1.4 บุญที่ผู้ต้องหาอ้าง (`merits`)

```
merit 1 (จริง · v:2 · fake:false)
TH: ช่วยพาชาวบ้านข้ามแม่น้ำในฤดูน้ำหลากทุกปีโดยไม่คิดค่าข้ามสักครั้ง
EN: Every flood season, ferried villagers across the river without ever charging a fare.

merit 2 (เท็จ · v:1 · fake:true)
TH: อ้างว่าเฝ้าท่าเพื่อปกป้องหมู่บ้านจากภัยริมน้ำมาตลอด
EN: Claims to have guarded the crossing all along to protect the village from the dangers of the river.
```

### 1.5 คำให้การ (`line` และ `claims` 4 ข้อ ตาม A3)

```
line
TH: "ข้าเป็นแค่คนพายเรือ มือที่จับไม้พายมาทั้งชีวิตจะไปทำร้ายใครเป็นที่ไหน"
EN: "I am only a ferryman. How would hands that held an oar all their lives know how to hurt anyone?"

claim 1 · deny · ปฏิเสธว่าไม่เคยพบหญิงสาวคนสุดท้าย
TH t: ข้าไม่เคยพบหญิงสาวคนสุดท้ายเลย ข้าไม่รู้จักนาง
EN t: I never met the last young woman. I did not know her.
TH reveal: ยมบาทน้อยวางปิ่นเงินจากกระท่อมลงบนแฟ้ม แล้วถามว่าทำไมปิ่นของคนที่ไม่รู้จักถึงอยู่ใกล้ที่นอนของเขา ชายผู้เฝ้าท่าเงียบไป มือที่กำไม้พายล่องหนสั่นเบา ๆ
EN reveal: Yama lays the silver hairpin from the hut on the file and asks why the hairpin of a woman he never knew lay so close to where he slept. The ferryman falls silent. The hand that grips the unseen oar trembles faintly.

claim 2 · deny · อ้างว่าพยานเข้าใจผิดเรื่องเสียงหลายเสียง (จุดหลุดคำพูด "พวกข้า")
TH t: ที่พยานบอกว่าได้ยินเสียงตอบหลายเสียง พวกเขาหูแว่วไปเอง ข้ามีเสียงเดียว
EN t: The witnesses say they heard many voices answer. They imagined it. I have only the one voice.
TH reveal: "...ก็พวกข้า— ข้าหมายถึงข้า ข้าคนเดียว ข้าคนเดียวเท่านั้น"
EN reveal: "...But we— I mean, I. Just me. I alone. Only I."

claim 3 · boast · อ้างบุญข้ามน้ำ
TH t: ท่านดูบุญของข้าด้วย ข้าพาคนข้ามน้ำมาทุกปี ไม่เคยคิดเงินสักแดง
EN t: Count my merit too: I carried people across every year and never took a coin.
merit (ผูกกับ merit 1 ข้างบน)
TH reveal: ท่านถามว่า ในบรรดาคนนับไม่ถ้วนที่เขาพาข้ามน้ำ มีหญิงสาวเจ็ดคนที่ลงเรือกับเขาแล้วไม่เคยขึ้นถึงฝั่งตรงข้ามกี่คน เขาไม่ตอบ เสียงน้ำหน้าท่าดังขึ้นเหมือนมีบางอย่างขยับอยู่ใต้ผิว
EN reveal: You ask how many of the countless people he ferried were the seven young women who stepped into his boat and never reached the far bank. He does not answer. The water at the crossing grows loud, as if something beneath the surface has shifted.

claim 4 · solid · truth:true · ยอมรับว่ากลัวกลิ่นสาเก ปฏิเสธที่จะอธิบาย
TH t: ข้ากลัวกลิ่นสาเก ได้กลิ่นทีไรก็ไม่สบายทุกที อย่าถามเลยว่าทำไม
EN t: The smell of sake makes me ill every time. Please do not ask me why.
TH reveal: นิราจุดธูปกลิ่นข้าวหมักที่ใช้ดับกลิ่นชื้นในโถงขึ้นหนึ่งดอก เขาเบือนหน้าหนีทันทีและกลั้นหายใจ ยมบาทน้อยสังเกตว่านี่เป็นข้อเดียวที่เขาพูดโดยไม่หลบสายตา
EN reveal: Nira lights a stick of rice-wine incense, the kind used to mask the damp in the hall. He turns his face away at once and holds his breath. Yama notes that this is the only claim he made without looking away.
```

### 1.6 ข้อความจากกระจก ผลคำตัดสิน

```
secret (ส่องกระจก)
TH: ส่องกระจกแล้ว ไม่พบเงาของชายพายเรือ พบเพียงผืนน้ำดำนิ่ง ใต้ผิวน้ำมีบางอย่างขดอยู่ใหญ่เกินกว่าจะเป็นคน และมีเสียงหญิงสาวหลายคนสะอื้นเบา ๆ อยู่ข้างใน
EN: In the mirror there is no ferryman's reflection. There is only still black water. Something coils beneath its surface, far too large to be a man, and many young women can be heard weeping softly inside it.

reward / fail (ใช้ข้อความเดียวกัน · ผู้ต้องหารับคำตัดสินแล้วยังไม่เผยร่าง)
TH: ชายผู้เฝ้าท่ารับคำตัดสินโดยไม่เถียงสักคำ ยิ้มบาง ๆ แล้วก้มมองเงาของตัวเองบนพื้นโถง เงานั้นยาวเกินกว่าที่ควรจะเป็น
EN: The ferryman accepts the verdict without a word of argument. He smiles faintly and looks down at his own shadow on the hall floor. It is longer than it should be.
```

---

## 2. ฉาก 1 · เปิดคดี — `z2-orochi-arrive` (notice)

**วางที่** notice แนะนำคดี ชื่อ `z2-orochi-arrive` (เปิดเมื่อชนะหงอคงและตัดสินครบ 8 คดี) · ใช้โครง notice เดิม `title / text / button / art / en`
**ภาพ** ใช้ภาพแฟ้มหรือภาพนิราบนแท่น (ไม่มีภาพงู ไม่มีชื่อโอโรจิ — เกณฑ์รับของ A3)

```
TH title: เจ็ดนางผู้หายไป
TH text: นิรานำแฟ้มผู้ต้องหาวางลงบนแท่นพิจารณา
นิรา: "ท่านคะ สำนวนนี้ว่าด้วยหญิงสาวเจ็ดคนจากหมู่บ้านเชิงเขาแห่งเดียวกัน หายตัวไปปีละคนติดต่อกันเจ็ดปี ทุกครั้งในคืนที่ฝนตกหนัก คนสุดท้ายที่พบพวกนางคือผู้เฝ้าท่าข้ามคนนี้ค่ะ"
นิรา: "แฟ้มยืนยันว่าทั้งเจ็ดเสียชีวิตแล้ว แต่ในทะเบียนผู้มาถึงปรโลก ดิฉันยังไม่พบชื่อของพวกนางเลยสักคนค่ะ"
TH button: เปิดแฟ้ม

EN title: The Seven Missing Women
EN text: Nira lays the suspect's file on the dais.
Nira: "Sir, this case concerns seven young women from one village at the foot of the mountain. One vanished each year for seven years running, always on a night of heavy rain. The last person to see each of them was this ferryman."
Nira: "The file confirms that all seven are dead. But in the register of arrivals in the underworld, I cannot find even one of their names."
EN button: Open the file
```

**ข้อความคั่นระหว่างไต่สวน** (เรียกจากแท่น ใช้ได้ตามความเหมาะสมของระบบ ไม่บังคับ)

```
TH (นิรา เมื่อผู้เล่นเปิดหลักฐานซ่อนครบ): นิรา: "ท่านคะ ทุกข้อเหมือนจะชี้ไปที่ท่าน้ำ แต่ไม่มีข้อไหนชี้ไปที่ตัวมนุษย์เลยค่ะ"
EN (Nira, when all hidden evidence is opened): Nira: "Sir, every item seems to point at the crossing, but not one of them points at the man himself."
```

---

## 3. ฉาก 2–3 · ไต่สวนและคำตัดสิน

ไต่สวนและตัดสินด้วยระบบเดิม (ข้อมูลคดีอยู่ข้อ 1) ข้อความตอบสนองหลังตัดสินรวมอยู่ในหน้าแรกของฉากเผยร่าง (ข้อ 4) เป็นสองเวอร์ชันเหมือนฉากหงอคง (เวอร์ชัน A ตัดสินตรงกรรม / เวอร์ชัน B ตัดสินคลาดเคลื่อน) ทั้งสองเวอร์ชันเข้าสู่ศึกเดียวกันและมีสิทธิ์รับดาบเท่ากัน

---

## 4. ฉาก 4 · เผยร่าง — `z2-orochi-reveal` (2 หน้า)

**วางที่** story `z2-orochi-reveal` · title TH "เงาที่มีแปดเศียร" / EN "The Eight-Headed Shadow"
**ภาพ** หน้า 1 = ร่างมนุษย์แตกร้าว เงาแปดสายแผ่คลุมแท่น · หน้า 2 = `img/z2-events/cut-orochi-reveal-asia.webp` (แปดหัวแปดหางเต็มร่าง แสงเจ็ดดวงถูกพันธนาการอยู่ในวงขนด)
**หลังจบหน้า 2** เข้าสู่หน้าต่อสู้ทันที (A3)

### หน้า 1 · "โซ่เส้นเดียว" / "A Single Chain" — เวอร์ชัน A (ตัดสินตรงกรรม)

```
TH:
บรรยาย: ชายผู้เฝ้าท่ายืนนิ่งนานกว่าที่ควรจะนิ่งได้ รอยยิ้มบนหน้าร้าวเป็นเส้นบางเหมือนเคลือบกระเบื้องที่แตก
ผู้เฝ้าท่า: "ท่านมองทะลุได้ลึกกว่าที่ข้าคิดไว้ ดีนัก แต่เจ้ายังคิดว่าโซ่เส้นเดียวจะล่ามพวกข้าได้อีกหรือ"
บรรยาย: เงาใต้เท้าของเขาแยกออกเป็นแปดสาย แต่ละสายยกหัวขึ้นช้า ๆ เหมือนตื่นจากหลับ น้ำที่ไม่มีที่มาซึมออกมาท่วมพื้นแท่นพิจารณา
นิรา: "ท่านคะ ถอยหลังค่ะ นั่นไม่ใช่เงาของคนค่ะ!"

EN:
Narration: The ferryman stands still for longer than anyone should be able to. The smile on his face cracks into thin lines like glaze on broken porcelain.
The Ferryman: "You see deeper than I expected. Good. But do you still think a single chain can bind us?"
Narration: The shadow beneath his feet splits into eight. Each strand lifts its head slowly, as if waking from sleep. Water with no source seeps across the floor of the dais.
Nira: "Sir, step back, please! That is not a man's shadow!"
```

### หน้า 1 · "โซ่เส้นเดียว" / "A Single Chain" — เวอร์ชัน B (ตัดสินคลาดเคลื่อน)

```
TH:
บรรยาย: ชายผู้เฝ้าท่าหัวเราะเบา ๆ ในลำคอ ไหล่สั่น รอยยิ้มบนหน้าแตกออกเป็นเส้นบางเหมือนเคลือบกระเบื้องที่ร้าว
ผู้เฝ้าท่า: "ฮ่า ๆ ๆ แม้แต่บัญชีของปรโลกยังหลอกได้ ท่านจะตัดสินพวกข้าให้ถูกได้ที่ไหน แต่ไม่เป็นไร เจ้ายังคิดว่าโซ่เส้นเดียวจะล่ามพวกข้าได้อีกหรือ"
บรรยาย: เงาใต้เท้าของเขาแยกออกเป็นแปดสาย แต่ละสายยกหัวขึ้นช้า ๆ เหมือนตื่นจากหลับ น้ำที่ไม่มีที่มาซึมออกมาท่วมพื้นแท่นพิจารณา
นิรา: "ท่านคะ ถอยหลังค่ะ นั่นไม่ใช่เงาของคนค่ะ!"

EN:
Narration: The ferryman gives a soft laugh in his throat, shoulders trembling. The smile on his face cracks into thin lines like glaze on broken porcelain.
The Ferryman: "Ha ha ha. Even the underworld's ledger can be fooled. How could you ever judge us rightly? But never mind. Do you still think a single chain can bind us?"
Narration: The shadow beneath his feet splits into eight. Each strand lifts its head slowly, as if waking from sleep. Water with no source seeps across the floor of the dais.
Nira: "Sir, step back, please! That is not a man's shadow!"
```

### หน้า 2 · "เงาที่มีแปดเศียร" / "The Eight-Headed Shadow"

```
TH:
บรรยาย: เสื้อคลุมสีครามหลุดเป็นผืนผ้าเปียกร่วงลงบนแท่น ร่างชายพายเรือแตกร้าวเหมือนเปลือกไข่ แล้วเงาแปดสายก็พุ่งขึ้นเป็นงูแปดเศียร ดวงตาแดงก่ำราวผลโฮซูกิสุก หางแปดเส้นฟาดกวาดพื้นโถงจนกระเบื้องแตกกระจาย ตะไคร่และกิ่งไม้เล็ก ๆ เกาะอยู่ทั่วแผ่นหลังกว้างจนเต็มโถง และในวงขนดของมันมีแสงริบหรี่เจ็ดดวงถูกรัดไว้แน่น
นิรา: "ท่านคะ ดิฉันพบชื่อของพวกนางแล้วค่ะ ทั้งเจ็ดดวงอยู่ในตัวมัน! มันกักพวกนางไว้ ไม่ให้ไปถึงทะเบียนของเรา!"
ยามาตะโนะโอโรจิ: "ผู้ถือบัญชีเอ๋ย เจ้าตัดสินเปลือกที่ข้ายืมมา ตัวข้าอยู่ตรงนี้ ข้าหิวมานานนัก แปดเศียรของข้ายังไม่เคยอิ่ม!"
ยมบาทน้อย: "คำตัดสินออกไปแล้วครับ ต่อให้ท่านมีอีกกี่เศียร ผมก็จะนำตัวท่านมารับโทษ และพาพวกนางกลับออกมาให้ได้ครับ"

EN:
Narration: The indigo robe falls from him as a sodden cloth onto the dais. The ferryman's body cracks like an eggshell, and the eight shadows surge up as eight serpent heads, their eyes red as ripe winter-cherry fruit. Eight tails lash the hall floor until the tiles shatter. Moss and small branches cling across a back so broad it fills the hall, and within the coils of its body seven faint lights are bound tight.
Nira: "Sir, I have found their names! All seven are inside it! It has been holding them back from our register!"
Yamata no Orochi: "Keeper of the ledger, you judged only the husk I borrowed. I am right here. I have been hungry for a very long time. My eight heads have never once been full!"
Yama: "The verdict has been given. However many heads you have, I will bring you to account, and I will bring them back out, please be sure of that."
```

**[ตรวจ]** "ผลโฮซูกิ" = ผลไม้ที่ Kojiki เปรียบกับดวงตาโอโรจิ (akakagachi / winter-cherry / Chinese lantern plant) · ถ้า Reese เห็นว่าผู้อ่านไทยไม่คุ้น ให้ตัดเหลือ "แดงก่ำราวผลไม้สุกแดง" ได้ · บรรยายตะไคร่/ต้นไม้บนหลังเป็น [ตำนาน]

---

## 5. ฉาก 5 · ศึกโอโรจิ — ข้อความในศึก

**วางที่** `src/z2b-orochi.js` · ตาม pattern `lines / linesEn` ของ event และ `BOSS_SKILLS.orochi` ใน `boss-skills-data.js`

### 5.1 ป้ายและบรรทัดในศึก

```
banner / title
TH: ศึกปราบยามาตะโนะโอโรจิ
EN: Battle · Yamata no Orochi

retry
TH: สู้อีกครั้ง
EN: Try again

เปิดศึก (lines.start)
TH: ยามาตะโนะโอโรจิ: "แปดเศียร แปดหาง เจ้านับทันหรือ ข้าจะกลืนบัญชีของเจ้าเสียให้หมด!"
EN: Yamata no Orochi: "Eight heads, eight tails. Can you even count them in time? I will swallow your ledger whole!"

ครึ่งเลือด (lines.half · HP เหลือราวครึ่ง · โอโรจิข่มขู่ด้วยเสียงเหยื่อ นิราชี้ให้เห็นว่าเป็นเสียงขอความช่วยเหลือ)
TH:
ยามาตะโนะโอโรจิ: "ฟังสิ ฟังเสียงของพวกนาง ทุกครั้งที่เจ้าฟันข้า พวกนางก็เจ็บด้วย หยุดมือเสียเถอะ!"
บรรยาย: เสียงหญิงสาวหลายคนดังแผ่วออกมาจากในวงขนด "...ท่านคะ... ช่วยด้วย... หนาวเหลือเกิน..."
นิรา: "ท่านคะ อย่าหยุดค่ะ! ฟังให้ดีค่ะ พวกนางไม่ได้ขอให้ท่านหยุด พวกนางกำลังขอให้ท่านช่วยเปิดทางออกค่ะ!"
ยมบาทน้อย: "ผมไม่หยุดครับ รอสักครู่นะครับ ผมจะพาพวกคุณออกไปเอง"
EN:
Yamata no Orochi: "Listen. Listen to their voices. Every time you strike me, they hurt too. Stay your hand!"
Narration: The faint voices of many young women drift out from within the coils: "...Sir... help us... it is so cold..."
Nira: "Sir, do not stop! Listen closely. They are not asking you to stop. They are asking you to open a way out for them!"
Yama: "I will not stop. Please wait a little longer. I will bring you out myself."
```

### 5.2 ท่าพิเศษสามท่า (ชื่อ คำเตือน คำใช้ท่า คำอธิบายสั้น)

**วางที่** `BOSS_SKILLS.orochi` · โครง `{ id, name, warnText, useText }` · ทุกท่ามี `warn:1` (A3 5.2) · ไอดีและกลไกตาม A3

```
eightFang · กลไก heavyHit ×1.55 · เป้าเดียว
TH name: แปดเศียรขย้ำ
EN name: Eight-Headed Maul
TH warnText: ทั้งแปดเศียรกำลังเพ่งมองเป้าหมายเดียว!
EN warnText: All eight heads are fixing on one target!
TH useText: ยามาตะโนะโอโรจิ: "ทุกเศียรของข้า เลือกเจ้าแล้ว!"
EN useText: Yamata no Orochi: "Every head of mine has chosen you!"
TH desc: ทั้งแปดเศียรพุ่งขย้ำเป้าหมายเดียวอย่างหนัก
EN desc: All eight heads lunge at a single target and strike hard.

eightTailSweep · groupHit ×0.70 · ทั้งทีม
TH name: แปดหางกวาดพิภพ
EN name: Eight-Tail Earthsweep
TH warnText: หางทั้งแปดยกสูง เตรียมกวาดทั้งทีม!
EN warnText: Eight tails rise to sweep through the whole team!
TH useText: ยามาตะโนะโอโรจิ: "ลมจากหางข้ากวาดภูเขาได้ทั้งลูก!"
EN useText: Yamata no Orochi: "The wind off my tails can sweep a mountain clean!"
TH desc: แปดหางกวาดไปทั่วสนาม โจมตีทุกคนในทีม
EN desc: Eight tails sweep across the field and strike everyone on your team.

serpentDeluge · groupHit ×0.90 · ทั้งทีม · HP ≤ 40% ใช้ครั้งเดียว
TH name: มหาวารีอสรพิษ
EN name: Great Serpent Deluge
TH warnText: สายน้ำดำกำลังรวมตัวอยู่ในปากทั้งแปด!
EN warnText: Black water gathers in all eight mouths!
TH useText: ยามาตะโนะโอโรจิ: "จงจมลงในแม่น้ำที่เคยรับพวกนางไป!"
EN useText: Yamata no Orochi: "Sink beneath the river that took them!"
TH desc: กระแสน้ำดำจากปากทั้งแปดซัดทั่วสนาม โจมตีทุกคนในทีม
EN desc: Black water pours from all eight mouths across the field and strikes everyone on your team.
```

**หมายเหตุสำหรับ Codex** ภาพคัตซีนท่า `cut-orochi-deluge-asia.webp` ใช้กับ `serpentDeluge` (A3 8.4)

---

## 6. ฉากแพ้ — `z2-orochi-lose`

**วางที่** story `z2-orochi-lose` (1 หน้า) · เกมกลับศาลาน้ำชา · event กลับเป็น `pending` · สู้ใหม่ข้ามฉากเผยร่าง (A3 5.4) · ไม่ต้องไต่สวนซ้ำ

```
TH title: โอโรจิถอยหลังม่านหมอก
TH:
บรรยาย: แปดเศียรถอยกลับไปขดตัวอยู่หลังม่านหมอกที่ลอยเข้ามาจากไหนไม่รู้ เสียงน้ำไหลเอื่อยแผ่วจนเกือบเงียบ
ยามาตะโนะโอโรจิ: "ข้ารอได้ ข้ารอมานานกว่าที่เจ้าจะนับได้เสียอีก"
นิรา: "ท่านคะ บัญชีของพวกนางยังอยู่กับดิฉันค่ะ พักให้พร้อมแล้วเราค่อยกลับมาพาพวกนางออกไปด้วยกันนะคะ"
ยมบาทน้อย: "ครับ ผมขอโทษที่ยังพาพวกนางออกมาไม่ได้ แต่ผมจะกลับมาแน่ครับ"

EN title: Orochi Withdraws Behind the Mist
EN:
Narration: The eight heads draw back to coil behind a curtain of mist that drifted in from nowhere. The sound of slow water dwindles almost to silence.
Yamata no Orochi: "I can wait. I have waited far longer than you can count."
Nira: "Sir, their names are still with me. Rest until you are ready, and then we will come back and bring them out together."
Yama: "Yes. I am sorry I could not bring them out yet. But I will be back, I promise."
```

---

## 7. ฉาก 6 · ปลดปล่อยดวงวิญญาณทั้งเจ็ด — `z2-orochi-win` หน้า 1

**วางที่** story `z2-orochi-win` หน้า 1 · title TH "ครบเจ็ดชื่อ" / EN "Seven Names"
**ภาพ** ดวงแสงเจ็ดดวงลอยออกจากวงขนด (ไม่มีภาพความรุนแรง ตาม A3) · ใช้ภาพฉากชนะซ้ำได้

```
TH:
ยามาตะโนะโอโรจิ: "ไม่... เป็นไปไม่ได้... ข้าหนีมาไกลถึงขนาดนี้..."
บรรยาย: แปดเศียรทรุดลงทีละเศียร ขนดที่รัดอยู่คลายออกช้า ๆ แสงริบหรี่เจ็ดดวงลอยออกมา สว่างขึ้นทีละดวงจนเต็มโถง เสียงสะอื้นหายไปจนไม่เหลือแม้แต่เสียงเดียว
นิรา: "ฮารุ นัตสึ อากิ ฟุยุ ฮานะ มิโดริ ชิซูกะ ครบเจ็ดชื่อแล้วค่ะท่าน ดิฉันขอลงทะเบียนพวกนางทีละคน คราวนี้ไม่มีใครต้องรออยู่ในความมืดอีกแล้วค่ะ"
บรรยาย: ดวงแสงเจ็ดดวงหมุนวนรอบยมบาทน้อยหนึ่งรอบอย่างแผ่วเบา แล้วลอยขึ้นไปทางสถานีรับวิญญาณทีละดวง
ยมบาทน้อย: "ขอให้พวกคุณหลับสบายนะครับ"

EN:
Yamata no Orochi: "No... it cannot be... I fled so far..."
Narration: The eight heads sink down one by one. The coils that bound the lights loosen slowly. Seven faint lights drift out and brighten one after another until they fill the hall. The weeping fades until not a single sound is left.
Nira: "Haru, Natsu, Aki, Fuyu, Hana, Midori, Shizuka. Seven names, sir. I will register each of them in turn. This time no one has to wait in the dark any longer."
Narration: The seven lights circle Yama once, gently, and then drift up toward the soul station one by one.
Yama: "Please rest well."
```

**[แต่งเพิ่ม]** ชื่อทั้งเจ็ด · **ไม่เพิ่มวิญญาณเข้าคิวตัดสินจริง** (A3 ฉาก 6)

---

## 8. ฉาก 7 · ซูซาโนโอะบินลงมา — `z2-orochi-win` หน้า 2

**ภาพ** `img/z2-events/cut-susanoo-descends-asia.webp` (ซูซาโนโอะบินลงมา เห็นดวงแสงเจ็ดดวง)
title TH "ลมจากชั้นฟ้า" / EN "Wind from the Heavens"

```
TH:
บรรยาย: ลมพายุพัดเข้าโถงจนม่านกระดาษปลิวและธงตามเสาสะบัด เมฆบนเพดานแยกออกเป็นสองซีก ชายร่างสูงผมยาวในชุดขาว คราม และทอง ลงมายืนบนยอดเสาเบื้องหน้า ผ้าคลุมพลิ้วตามลม มือข้างหนึ่งจับด้ามดาบที่ปลายบิ่นเล็กน้อย
ซูซาโนโอะ: "ในที่สุดก็พบเจ้าเสียที โอโรจิ"
ซูซาโนโอะ: "ข้าซูซาโนโอะ ครั้งหนึ่งข้าเคยตั้งสาเกแปดไหไว้หน้าประตูแปดบาน ล่อให้เจ้าสอดหัวทั้งแปดลงดื่มจนเมา แล้วฟันร่างของเจ้าจนสิ้นฤทธิ์ แต่ดวงวิญญาณของเจ้าหลบหนีไปได้ ข้าตามรอยมาจนสุดทางของคนเป็น ส่วนทะเบียนปรโลกนั้นข้าอ่านไม่ได้ ต้องรอผู้ถือบัญชีเป็นผู้เปิด"
นิรา: "ท่านคือเทพซูซาโนโอะที่ตำนานเล่าว่าปราบอสรพิษแปดเศียรหรือคะ"
ซูซาโนโอะ: "ตำนานเล่าเกินบ้างขาดบ้าง แต่ส่วนที่ข้าตามมันมานานนั้นเป็นความจริง ครั้งก่อนข้าไปถึงทันช่วยได้เพียงคุชินาดะฮิเมะ ลูกสาวคนที่แปดของบ้านหนึ่ง ครั้งนี้ท่านมาถึงทัน พาเจ็ดนางกลับมาได้ครบ"
ซูซาโนโอะ: "ข้าตามจับมันมานานนัก วันนี้ท่านช่วยข้ายุติการหลบหนีของมัน และนำดวงวิญญาณทั้งเจ็ดกลับคืนมาได้ ข้าขอบใจท่าน ยมบาทน้อย"
ยมบาทน้อย: "ผมเพียงทำหน้าที่ครับ แต่ผมดีใจที่พวกนางได้กลับไปครับ"

EN:
Narration: A storm wind sweeps through the hall, blowing the paper screens loose and snapping the banners on the pillars. The clouds on the ceiling part in two. A tall man with long hair, in white, indigo and gold, lands on the top of the pillar ahead. His cloak streams in the wind and one hand rests on the hilt of a sword whose tip is slightly chipped.
Susanoo: "At last I find you, Orochi."
Susanoo: "I am Susanoo. Once I set eight jars of sake before eight gates and lured you to put all eight heads into them and drink yourself drunk, and I cut your body down until its strength was gone. But your spirit slipped away. I followed its trail to the very end of the road of the living. The registers of the underworld I cannot read. They open only to the Keeper of the Ledger."
Nira: "Are you Susanoo, the god whom legend says slew the eight-headed serpent?"
Susanoo: "The legends tell too much in places and too little in others. But the part about my hunting it all this time is true. Last time I arrived in time to save only Kushinada-hime, the eighth daughter of one household. This time you arrived in time and brought all seven back."
Susanoo: "I have hunted it for a very long time. Today you ended its flight and brought the seven souls home. I thank you, Yama."
Yama: "I only did my duty. But I am glad they can go home."
```

**[ตำนาน]** สาเกแปดไหหน้าประตูแปดบาน · ฟันจนสิ้นฤทธิ์ · คุชินาดะฮิเมะลูกสาวคนที่แปดรอดชีวิต
**[แต่งเพิ่ม]** วิญญาณหนี · ตามรอยมา · อ่านทะเบียนปรโลกไม่ได้ · "ครั้งนี้ท่านมาถึงทัน" (เปรียบเทียบสองครั้ง ไม่ได้บอกว่าเจ็ดนางคือพี่สาวของคุชินาดะฮิเมะ)
**[ตรวจ]** ในบทนี้ซูซาโนโอะไม่เอ่ยชื่อสถานที่อิซุโมะ เพื่อไม่ผูกหมู่บ้านในเกมกับสถานที่จริง ถ้า Reese เห็นควรใส่ ให้เติมได้ในประโยค "ครั้งก่อนข้าไปถึงทัน…"

---

## 9. ฉาก 8 · มอบดาบคุซานางิ — `z2-orochi-gift`

**วางที่** story `z2-orochi-gift` (1 หน้า) · title TH "คมดาบใต้เกล็ดอสรพิษ" / EN "The Blade Beneath the Scales"
**ภาพ** `img/z2-events/cut-kusanagi-gift-asia.webp` (ดึงดาบจากหางกลางและส่งมอบให้ยามา)
**หลังจบ** จ่ายดาบ (`grantWeapon`) แล้วเปิดหน้าต่าง `weapon-kusanagi-received` (ข้อ 10)

```
TH:
บรรยาย: ซูซาโนโอะเดินไปที่หางกลางของงูยักษ์ เกล็ดตรงนั้นมีรอยร้าวเก่าลึกอยู่ เขาแหวกเกล็ดออกด้วยมือเดียว แล้วค่อย ๆ ดึงดาบเรืองแสงสีเงินอมเขียวออกจากเนื้อวิญญาณ ลมรอบตัวเขาสงบลงทันที
ซูซาโนโอะ: "ดาบที่ข้าพบในหางของมันครั้งนั้น คมของมันทำให้ดาบสิบฝ่ามือของข้าบิ่น ข้าได้ถวายเล่มนั้นแด่เทพีอามาเทราสึไปแล้ว แต่รอยของคมดาบนั้นยังฝังอยู่ในวิญญาณของงู เล่มที่ท่านเห็นนี้คือเงาวิญญาณของมัน ไม่ใช่ตัวจริงของเทพี แต่คมของมันคมจริงทุกส่วน"
ซูซาโนโอะ: "ชื่อแรกของมันคืออาเมะโนะมุราคุโมะ ดาบกลุ่มเมฆ คนรุ่นหลังจะเรียกมันว่าคุซานางิ ดาบตัดหญ้า ในปรโลกนี้ข้าขอเรียกด้วยชื่อหลัง"
ซูซาโนโอะ: "ข้าขอมอบดาบคุซานางิแห่งปรโลกเล่มนี้ให้ท่าน ยมบาทน้อย จงใช้มันตัดพันธนาการของผู้ที่ไม่มีแรงจะปลดปล่อยตนเอง"
ยมบาทน้อย: "ผมรับไว้ด้วยความเคารพครับ ผมจะจำชื่อทั้งเจ็ดไว้ ทุกครั้งที่ผมชักดาบเล่มนี้ครับ"
บรรยาย: ซูซาโนโอะยิ้มบาง ๆ ลมพายุม้วนตัวพาเขาขึ้นไปบนเมฆ ทิ้งไว้เพียงโถงที่เงียบและกลิ่นฝนจาง ๆ
นิรา: "ท่านคะ ดิฉันขอบันทึกว่านี่เป็นครั้งแรกที่ดิฉันเห็นเทพมอบของขวัญโดยไม่มีเงื่อนไขเลยค่ะ"

EN:
Narration: Susanoo walks to the middle tail of the great serpent. The scales there hold an old, deep crack. He parts them with one hand and slowly draws out a sword of silver-green light from the flesh of the spirit. The wind around him falls still at once.
Susanoo: "The blade I found in its tail that day was so keen it chipped my own ten-hand-breadth sword. I presented that one to the goddess Amaterasu long ago. But the mark of its edge still lay buried in the serpent's spirit. What you see here is its spirit-shadow, not the goddess's true blade. But its edge is keen in every part."
Susanoo: "Its first name was Ame-no-Murakumo, the Gathering Clouds Sword. In later ages men will call it Kusanagi, the Grass-Cutter. In this underworld, I ask that it be called by the later name."
Susanoo: "I give you this Kusanagi of the underworld, Yama. Use it to cut the bonds of those who have no strength to free themselves."
Yama: "I accept it with respect. I will remember the seven names every time I draw this sword."
Narration: Susanoo smiles faintly. A storm wind curls around him and bears him up into the clouds, leaving only a quiet hall and a faint smell of rain.
Nira: "Sir, I note for the record that this is the first time I have seen a god give a gift with no conditions at all."
```

**[ตำนาน]** ดาบอยู่ในหางกลาง · ดาบสิบฝ่ามือของซูซาโนโอะบิ่น · ถวายอามาเทราสึ · (ชื่อเดิมอาเมะโนะมุราคุโมะและการเปลี่ยนเป็นคุซานางิทีหลัง = **Nihon Shoki บันทึกประกอบเท่านั้น** · Kojiki เรียก "คุซานางิ" ตั้งแต่ตอนพบ)
**[แต่งเพิ่ม]** ดาบที่ยามาได้เป็น "เงาวิญญาณ" ของดาบ (ภาควิญญาณตาม A3) · การมอบให้ยามา · คำพูดของซูซาโนโอะที่ขอให้ใช้ชื่อหลังในปรโลก
**[ตรวจ]** (1) คำแปลไทย "ดาบสิบฝ่ามือ" ของ Totsuka-no-tsurugi (2) ข้อเท็จจริงเรื่องชื่อ "คุซานางิ" ตั้งทีหลังและโดยใคร บทนี้ไม่ระบุผู้ตั้ง (3) ภาษาอังกฤษ "ten-hand-breadth" ใช้ตามคำแปลมาตรฐานที่ Rae คุ้น ยังไม่ได้เทียบ Chamberlain ซ้ำ

---

## 10. หน้าต่างและข้อความระบบ — ได้รับดาบคุซานางิ

### 10.1 notice `weapon-kusanagi-received`

```
TH title: ได้รับดาบคุซานางิ
TH text: ซูซาโนโอะมอบดาบคุซานางิแห่งปรโลกให้ยมบาทน้อย เป็นเงาวิญญาณของดาบที่ฝังอยู่ในหางงูใหญ่ ฟาดแรงขึ้น 11% และ "คมวายุ" เพิ่มโอกาสฟาดคริติคอล 3 จุดเปอร์เซ็นต์ สวมได้ที่เมนูอาวุธ
TH buttons: ดูอาวุธ · รับทราบ

EN title: Kusanagi Received
EN text: Susanoo has given Yama the Kusanagi of the underworld, the spirit-shadow of the blade buried in the great serpent's tail. Normal strikes hit 11% harder, and "Wind's Edge" adds 3 percentage points to critical chance. Equip it from the weapons menu.
EN buttons: View Weapon · Got it
```

**หมายเหตุ** ตัวเลข 11% และ 3 จุด และชื่อผล "คมวายุ / Wind's Edge" มาจาก A3 ข้อ 6.1 ยังเป็นค่าตั้งต้นรอจำลองสมดุล ให้ Codex ดึงเลขจากข้อมูลอาวุธจริง อย่าเขียนตัวเลขตายตัวในสตริง (ใช้ตัวแปร `{atk}` `{crit}`)

### 10.2 แถวอาวุธในกระเป๋า

```
TH name: ดาบคุซานางิ
EN name: Kusanagi

TH how: ได้จากซูซาโนโอะ เมื่อชนะยามาตะโนะโอโรจิ (บูรพา คดีที่ 9)
EN how: Given by Susanoo after defeating Yamata no Orochi (Eastern Branch, case 9)

TH locked: ยังไม่ได้รับ ปราบยามาตะโนะโอโรจิในสาขาบูรพา
EN locked: Not yet obtained. Defeat Yamata no Orochi in the Eastern Branch.

TH effect name: คมวายุ
EN effect name: Wind's Edge
TH effect: เพิ่มโอกาสฟาดคริติคอล
EN effect: Raises critical chance.
```

### 10.3 บันทึกในสมุดนิรา (`journalNotes` ถ้าใช้)

```
TH: ดาบคุซานางิ · ซูซาโนโอะมอบเงาวิญญาณของดาบที่ฝังอยู่ในหางกลางของยามาตะโนะโอโรจิ หลังยามาปลดปล่อยดวงวิญญาณหญิงสาวทั้งเจ็ดและนำตัวมันมารับโทษ
EN: Kusanagi · Susanoo gave Yama the spirit-shadow of the blade buried in the middle tail of Yamata no Orochi, after Yama freed the seven young women's souls and brought the serpent to account.
```

---

## 11. สำนวนย้อนหลังสำหรับเซฟเก่า — โต๊ะนิรา

**วางที่** รายการสำนวนค้างที่โต๊ะนิรา (A3 ข้อ 7) · ใช้กับผู้เล่นที่ผ่านคดีที่ 9 ไปแล้วหรืออยู่โซน 3–4

```
TH title: สำนวนเจ็ดนางผู้หายไป
TH text: นิรา: "ท่านคะ ดิฉันพบแฟ้มเก่าจากสาขาบูรพาที่ยังไม่เคยถูกเปิด ว่าด้วยหญิงสาวเจ็ดคนที่หายไปจากหมู่บ้านเชิงเขา ท่านจะรับไว้พิจารณาตอนนี้หรือไม่คะ"
TH buttons: เปิดแฟ้ม · ไว้ก่อน

EN title: The Seven Missing Women
EN text: Nira: "Sir, I found an old file from the Eastern Branch that has never been opened. It concerns seven young women who vanished from a village at the foot of the mountain. Will you take it up now?"
EN buttons: Open the file · Not yet
```

**ปุ่มเริ่มศึกย้อนหลังและข้อความนำทางเมื่อเริ่มจากโซนอื่น** (ใช้แทนข้อความ "เปิดแฟ้ม" เมื่อผู้เล่นอยู่โซน 3–4)

```
TH: นิราหยิบแฟ้มจากสาขาบูรพามาวางบนโต๊ะ ผู้ต้องหาถูกเรียกข้ามมาที่นี่ผ่านทะเบียนปรโลก
EN: Nira brings the file from the Eastern Branch and sets it on the desk. The suspect has been summoned across through the underworld registry.
```

---

## 12. รายการตรวจสำหรับ Reese (สรุป)

1. ความถูกต้องตำนาน: งูแปดหัวแปดหาง · สาเกแปดไหหน้าประตูแปดบาน · ดาบอยู่หางกลาง (Kojiki) · ดาบสิบฝ่ามือบิ่น · ถวายอามาเทราสึ · ชื่อเดิมอาเมะโนะมุราคุโมะ ชื่อคุซานางิมาทีหลัง (Nihon Shoki เท่านั้น) · คุชินาดะฮิเมะเป็นลูกสาวคนที่แปด
2. การสะกดไทย: ยามาตะโนะโอโรจิ · ซูซาโนโอะ · คุซานางิ · คุชินาดะฮิเมะ · อามาเทราสึ · อาเมะโนะมุราคุโมะ
3. คำแปล "ดาบสิบฝ่ามือ" / "ten-hand-breadth sword" และ "ผลโฮซูกิ" / winter-cherry
4. ไทม์ไลน์ข้อ 0.4 (วิญญาณสวมร่างผู้เฝ้าท่า) ว่าตรรกะไม่ขัดตำนานและไม่ขัด A3
5. ส่วน [แต่งเพิ่ม] ที่ Rae เติมเอง: ซูซาโนโอะอ่านทะเบียนปรโลกไม่ได้ · วิญญาณสวมร่างผู้เฝ้าท่า · ธูปกลิ่นข้าวหมัก · ชื่อยาโซคิจิ · ชื่อหญิงสาวทั้งเจ็ด · บทเทียบ "ครั้งก่อน/ครั้งนี้" ของซูซาโนโอะ
6. ความสอดคล้อง TH/EN ทุกหน้า รวมถึงป้ายผู้พูด "ยมบาทน้อย:" / "Yama:"
7. ความรุนแรงพอดีเรต 13+ (ไม่มีบรรยายการฆ่า)
8. บทแก้จาก A3: ยามาพูด "ผม…ครับ" แทน "ข้า"

---

## Reese fact-check 20 ธ.ค.

**ครอบคลุม** ไฟล์นี้ (RW2) และ `Output/Rae/2026-12-20-rw3-souvenir-text.md` (RW3) · โหมด `build` รอบเดียว · ไม่ตรวจตัวเลขเกม/ค่าสมดุล

### Verdict: ✅ PASS (หลังแก้เองแล้ว 5 จุดในไฟล์นี้) · มีข้อติดตามไม่บล็อก 4 ข้อ ท้ายหัวข้อ

### A. Claim inventory — RW2 (ตำนาน)

| # | Claim | ผล | แหล่ง / หมายเหตุ |
|---|---|---|---|
| 1 | งูแปดหัวแปดหาง | ✅ VERIFIED | Kojiki + Nihon Shoki · [Wikipedia: Yamata no Orochi](https://en.wikipedia.org/wiki/Yamata_no_Orochi) |
| 2 | ลูกสาวแปดคน ถูกกินปีละคน เหลือคุชินาดะฮิเมะ (คนที่แปด/คนสุดท้าย) | ✅ VERIFIED | ทั้ง Kojiki และ Nihon Shoki (แหล่งเดียวกับข้อ 1) · [Wikipedia: Kushinadahime](https://en.wikipedia.org/wiki/Kushinadahime) |
| 3 | สาเกแปดไห ประตูแปดบาน ให้งูสอดหัวลงดื่ม | ✅ VERIFIED | Kojiki: รั้วแปดประตู วางถังสาเกที่ทุกประตู · Nihon Shoki ฉบับ 1: ตู้แปดตู้ ถังละหนึ่ง (ต่างรายละเอียด ไม่ขัดกัน) |
| 4 | ดวงตาแดงเทียบ akakagachi (winter-cherry) | ✅ VERIFIED | Kojiki "akakagachi" · NS ฉบับ 1 "ground cherries" ศัพท์เดียวกัน · อ่านญี่ปุ่นปัจจุบันคือ ほおずき (hōzuki) · ไทยปรับเป็น "โฮซูกิ" แล้ว |
| 5 | ตะไคร่ + ซีดาร์/ไซเปรสบนหลัง | ✅ VERIFIED | Kojiki "moss, cypress and cedar" · NS "firs and cypresses" (ที่มาข้อ 1) |
| 6 | ดาบอยู่ "หางกลาง" และดาบซูซาโนโอะบิ่นตอนฟันหางกลาง | ✅ VERIFIED | Kojiki: ฟันหางกลาง คมดาบหัก (snapped) · NS ฉบับ 1: คมบิ่นเล็กน้อย → บทใช้ "บิ่น" ตาม NS · ไม่ขัด (แหล่งข้อ 1) |
| 7 | ซูซาโนโอะถวายดาบแด่อามาเทราสึ | ✅ VERIFIED | Kojiki (NS บางฉบับส่งผ่านเทพองค์อื่น) · [Wikipedia: Kusanagi](https://en.wikipedia.org/wiki/Kusanagi_no_Tsurugi) |
| 8 | ชื่อเดิม "อาเมะโนะมุราคุโมะ" ชื่อ "คุซานางิ" มาทีหลัง | ✅ VERIFIED (เฉพาะ NS) / ❌ INCORRECT ในส่วนที่ระบุว่ามาจาก Kojiki | **Kojiki** เรียกดาบว่า "ทสึมูการิ (都牟刈) → คุซานางิ (草那藝之大刀)" ตั้งแต่ตอนพบ ไม่มีชื่ออาเมะโนะมุราคุโมะ · **Nihon Shoki** บันทึกประกอบ (一書) ว่า "ชื่อเดิม 天叢雲剣 ... ถึงสมัยเจ้าชายยามาโตะทาเครุ จึงเปลี่ยนเป็น 草薙剣" · ผู้ตั้ง = เล่าแบบไม่ระบุตัว/ผูกกับเหตุการณ์ยามาโตะทาเครุ · [ja.wikipedia: 草薙剣](https://ja.wikipedia.org/wiki/草薙剣) · [en.wikipedia: Kusanagi](https://en.wikipedia.org/wiki/Kusanagi_no_Tsurugi) · **แก้แล้ว:** ป้ายใน 0.2, 0.3, ฉาก 9, ข้อ 12 เปลี่ยนเป็น "Nihon Shoki เท่านั้น" · เนื้อบทที่ซูซาโนโอะเอ่ย "ชื่อแรก…คนรุ่นหลังจะเรียก…" ไม่ผิด (ไม่ระบุผู้ตั้ง) จึงคงไว้ |
| 9 | ดาบสิบฝ่ามือ = Totsuka-no-tsurugi (十拳剣) | ✅ VERIFIED (คำแปลยอมรับได้) | 拳/握 = ความกว้างกำปั้น/มือ · Kojiki "sword ten hand spans long" · NS "Ten-Span Sword" · "ten-hand-breadth" เป็นคำแปลตรงตัวที่ใช้ได้ ไม่ใช่ชื่อมาตรฐานตายตัว (Chamberlain ใช้ "ten-grasp" ยืนยันไม่ได้จากแหล่งที่เปิดได้) · ไทย "สิบฝ่ามือ" สื่อ hand-breadth ได้ · ข้อแนะนำไม่บล็อก: ครั้งแรกที่ใช้ใน EN ให้ใส่ "(Totsuka-no-tsurugi)" ตามวงเล็บ · [Wikipedia: Yamata no Orochi](https://en.wikipedia.org/wiki/Yamata_no_Orochi) |
| 10 | ซูซาโนโอะอยู่ฝั่งปรโลก/ตามจับวิญญาณงู, อ่านทะเบียนไม่ได้, วิญญาณสวมร่างผู้เฝ้าท่า, ชื่อ ยาโซคิจิ/หญิงเจ็ดคน, ดาบ "เงาวิญญาณ" | 💬 [แต่งเพิ่ม] ติดป้ายชัดแล้ว | ไม่ขัดตำนานหลัก: ตำนานจบที่งูถูกฟัน ไม่ได้ระบุชะตาวิญญาณ · เจ็ดนางในเกมแยกจากลูกสาวเจ็ดคนในตำนานชัดเจน (0.4 ข้อ 5) |
| 11 | "กลัวกลิ่นสาเก" (claim 4) | 💬 [แต่งเพิ่ม] | ตำนาน: งูชอบสาเก (ถูกล่อด้วยสาเก) · ความกลัวเป็นปมต่อยอด ไม่ขัด · **แก้แล้ว:** เพิ่มป้ายใน 0.3 (Rae ไม่ได้ป้าย) |
| 12 | คำสะกดไทย 5 ชื่อ | ✅ VERIFIED | หัวข้อ th.wikipedia ใช้ "ยามาตะ โนะ โอโรจิ" · ซูซาโนโอะ/คุซานางิ ตรงกับแหล่งไทยที่พบ · อามาเทราสึ/คุชินาดะฮิเมะ/อาเมะโนะมุราคุโมะ เป็นการถอดเสียงที่ถูกต้อง ภาษาไทยมีหลายรูป (เช่น อามาเตระสุ) ให้ยึดรูปนี้ทั้งเกม · [th.wikipedia](https://th.wikipedia.org/wiki/%E0%B8%A2%E0%B8%B2%E0%B8%A1%E0%B8%B2%E0%B8%95%E0%B8%B0_%E0%B9%82%E0%B8%99%E0%B8%B0_%E0%B9%82%E0%B8%AD%E0%B9%82%E0%B8%A3%E0%B8%88%E0%B8%B4) |
| 13 | ตัวเขียนญี่ปุ่นใน 0.2 (須佐之男 / 素戔嗚, 八岐大蛇, 草薙剣) | ✅ VERIFIED | Kojiki เขียน 八俣遠呂智, NS เขียน 八岐大蛇 · ใช้ได้ |

### B. Claim inventory — RW3 (ตำนานที่ใช้กับของที่ระลึก)

| # | Claim | ผล | หมายเหตุ |
|---|---|---|---|
| 14 | เซอร์เบอรัส = สุนัขหลายเศียรเฝ้าประตูยมโลกกรีก (ในเกมสามเศียร) | ✅ VERIFIED | [WorldHistory: Cerberus](https://www.worldhistory.org/Cerberus) · [Wikipedia: Cerberus](https://en.wikipedia.org/wiki/Cerberus) · ตำราบางเล่มต่างเรื่องจำนวนหัว แต่ "สามเศียร" เป็นแบบทั่วไป |
| 15 | ริวจิน = เทพมังกรแห่งทะเล, คุมคลื่น/น้ำขึ้นลง | ✅ VERIFIED / 💬 | ริวจิน/โอวาตะสึมิ คุมทะเล · ของวิเศษคือ "อัญมณีขึ้น-ลงน้ำ" (kanju/manju) ที่มอบให้โฮโอริ ไม่ใช่ "ไข่มุกใต้คาง" · "ไข่มุกมังกร" = ภาพลักษณ์มังกรเอเชียตะวันออก · ใน RW3 ถือเป็นของแต่งเพิ่ม (0.1 ระบุแล้ว) ไม่ผิด · [Wikipedia: Tide jewels](https://www.wikipedia.org/wiki/Tide_jewels) · [Wikipedia: Ryūjin](https://wikipedia.com/wiki/Ry%C5%ABjin) |
| 16 | เมดูซา = กอร์กอน, สายตาทำให้กลายเป็นหิน, ใช้เงากระจก/โล่สะท้อนปราบ | ✅ VERIFIED | [Wikipedia: Medusa](https://en.wikipedia.org/wiki/Medusa) · ข้อสังเกต: ภาพ "โล่เงาสะท้อน" เป็นรายละเอียดยุคหลัง ไม่ได้ใช้เป็นข้อเท็จจริงใน RW3 |
| 17 | ยอร์มุนกันดร์ = งูโลก ขดล้อมมิดการ์ด คาบหางตัวเอง | ✅ VERIFIED | Prose Edda (Gylfaginning) · [WorldHistory: Jormungandr](https://www.worldhistory.org/Jormungandr/) · [Wikipedia: Jörmungandr](https://Www.wikipedia.org/wiki/Jormungand) · ตรงกับภาพ "ปลายหางอยู่ในปากตัวเอง" |
| 18 | ผ้าประเจียด = ผ้าพันต้นแขนนักมวยไทย เสริมโชค/ปกป้อง | ✅ VERIFIED | [Wikipedia: Pra Jiad](https://en.wikipedia.org/wiki/Pra_Jiad) · ที่มาจากผ้าที่ทหารได้จากแม่ไปรบ · ความเชื่อว่าควรอยู่ที่สูง ห้ามข้าม/ทำตก เป็นแหล่งรอง (ไม่พบแหล่งไทยเต็ม) |
| 19 | "sacred armband" (EN ข้อ 2.4) | ⚠️ → 💬 | คำว่า sacred ไม่ปรากฏในบทความ Wikipedia ที่เปิด (ใช้ "luck/protection") แต่ความเชื่อขลัง/ศักดิ์สิทธิ์ของประเจียดมีในแหล่งไทยที่ค้นพบ · ยอมรับได้ · ถ้าต้องการปลอดภัยที่สุดใช้ "protective armband" |
| 20 | ชื่อเกม/สถานที่ (ท่าเรือปัจฉิม, ศาลาเก็บบันทึก ฯลฯ), สรรพนามเมดูซา/นายขนมต้ม, "เซอร์เบอรัสไม่พูดตามโค้ด", กุญแจแพตช์มีฉากแล้ว | ⚠️ UNVERIFIED (ข้อเท็จจริงในโค้ดเกม ไม่ใช่เรื่องภายนอก) | Reese ไม่มีเครื่องมืออ่านโค้ดรอบนี้ · Rae ระบุเองว่ายังไม่ได้เทียบ · ให้ Codex ยืนยันกับ `z2b-cerberus.js`, `z4c-raw.js`, `z4b-colosseum.js`, `z3d-raw.js` ก่อนใส่ |
| 21 | หน่วยเงินอังกฤษ "Karma Coins" ผ่านตัวแปร `{coin}` | ⚠️ UNVERIFIED | ต้องเทียบ `src/i18n.js` จริง (Rae/A3 ระบุไว้แล้ว) · ใช้ตัวแปรจึงไม่ปล่อยค่าผิดลงสตริง |

### C. ผ้าประเจียด (ข้อ 4 ที่ Rae ขอ) — ความเหมาะสมทางวัฒนธรรม

- **ผ่านโดยมีเงื่อนไข** · ประเจียดเป็นของขลัง/เสริมโชค ผูกกับผู้ที่ทำพิธี/ครอบครัว/ครู · การมอบให้คู่ต่อสู้ไม่ใช่ธรรมเนียมจริง (RW3 ระบุเป็น [แต่งเพิ่ม] แล้ว) แต่ไม่ดูหมิ่น: เป็นการแสดงความเคารพ และการยื่นของสำคัญด้วยสองมือสอดคล้องมารยาทไทย
- **เงื่อนไขสำหรับภาพ/เอฟเฟกต์ (ส่ง Codex/ผู้วาด):** ห้ามวาด/แสดงผ้าประเจียดวางบนพื้น ถูกเหยียบ ข้ามผ่าน หรือถืออยู่ต่ำกว่าเอว · แสดงให้ถือระดับอก/สูงเหนือเอว · ในไอคอนของที่ระลึกและบนชั้นศาลาควรวางบนชั้นสูง ไม่ใช่พื้น · ไม่ผูกกับตัวละครที่ไม่ใช่นักสู้ในฉากตลก
- **ข้อควรระวัง:** ผ้าที่ศักดิ์สิทธิ์ที่สุดของมวยไทยคือ "มงคล" (headband) ไม่ใช่ประเจียด · ฉากขายของที่ระลึกชิ้นนี้ให้พ่อค้า (RW3 ข้อ 3.5) เป็นกลไกเกม ไม่ผิด แต่ถ้ากังวลความเหมาะสมให้ใช้ข้อความขายกลางๆ ไม่ล้อเลียนของขลัง (ปัจจุบันข้อความเป็นกลาง ผ่าน)
- ประเด็นศาสนา/ความเชื่ออื่น: บทใช้ซูซาโนโอะ/อามาเทราสึเป็นเทพชินโต แต่ไม่มีการล้อเลียนหรือบิดเบือนหลักศาสนา · ไม่พบเนื้อหาละเอียดอ่อนเกินเรต 13+ · ไม่มีการใช้ชื่อสถานที่จริงของหมู่บ้าน (ตั้งใจแล้ว)

### D. แก้เองในไฟล์นี้ (ข้อเล็ก)

1. 0.2 แถวอาเมะโนะมุราคุโมะ: เปลี่ยนป้าย `[ตำนาน]` เป็น `[ตำนาน: Nihon Shoki บันทึกประกอบเท่านั้น ไม่มีใน Kojiki]`
2. 0.3 แถวชื่อเดิม/ชื่อคุซานางิ: แก้ที่มาจาก "Kojiki" เป็น "Nihon Shoki เท่านั้น" และเพิ่มข้อเท็จจริงว่า Kojiki เรียก "คุซานางิ" ตั้งแต่ตอนพบ
3. 0.3 เพิ่มแถว "ผู้ต้องหากลัวกลิ่นสาเก" เป็น [แต่งเพิ่ม]
4. ฉาก 9 บรรทัดป้าย [ตำนาน] และข้อ 12 ข้อ 1: ระบุ "Nihon Shoki เท่านั้น" สำหรับชื่อเดิม/ชื่อใหม่ของดาบ
5. สะกด "โฮโอซึกิ" → "โฮซูกิ" (ฉาก 4 หน้า 2, [ตรวจ] ท้ายฉากเดียวกัน, ข้อ 12 ข้อ 3)

### E. ข้อติดตามไม่บล็อก (ไม่ต้องตรวจซ้ำ)

1. (Rae/Codex) EN แรกสุดของ "ten-hand-breadth sword" ใส่ "(Totsuka-no-tsurugi)" ต่อท้ายครั้งเดียว
2. (Codex) ยืนยันข้อเท็จจริงในโค้ดเกม: ข้อ 20 และ `{coin}` ข้อ 21 ก่อนผูกข้อความ
3. (Codex/ผู้วาด) ปฏิบัติตามเงื่อนไขภาพประเจียดในข้อ C
4. (Rae, ถ้าต้องการ) ฉาก 8 ซูซาโนโอะพูดเทียบ "คุชินาดะฮิเมะลูกสาวคนที่แปดของบ้านหนึ่ง" กับ "เจ็ดนาง" อาจทำให้ผู้เล่นบางคนอ่านว่าเป็นครอบครัวเดียวกัน · เจตนาไม่ใช่ (0.4 ข้อ 5) จึงไม่บล็อก

### F. คุณภาพแหล่ง

- แหล่งหลักเป็น Wikipedia (EN/JA/TH) ซึ่งสรุปจาก Kojiki/Nihon Shoki · ข้อความต้นฉบับ Kojiki (sacred-texts) เปิดไม่ได้ (HTTP 403) จึงยืนยันชื่อดาบผ่าน ja.wikipedia ที่ยกข้อความต้นฉบับ (「是者草那藝之大刀也」และ 一書 ของ NS) · ถ้าจะตีพิมพ์เชิงวิชาการ ควรเทียบข้อความต้นฉบับ/คำแปลมาตรฐานอีกครั้ง
- ความเชื่อเรื่องประเจียดมาจากแหล่งรอง/มิเรอร์ Wikipedia เป็นหลัก ไม่มีแหล่งไทยทางการเต็ม
