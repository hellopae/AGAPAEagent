# TJ1 — บทตัดสิน + cutscene ลงทัณฑ์ โทรจัน-9 (ม้าไม้ บอสชายแดนโซน 4)

ผู้เขียน: Rae · 11 ธ.ค. 2569 · ตอบใบงาน `Output/Claudy/briefs/2026-12-11-avegee-tj1-trojan9-court-rae.md`
สถานะ: รอคุณเป้ตรวจบทก่อนวาดภาพ · ไม่ได้แก้ไฟล์ในโปรเจกต์

---

## 1. ข้อเสนอทัณฑ์

**สถานี: `lan` ลานตรากตรำ (tag `bian` เบียดเบียน) · ความแรง: 2 จาก 5 (เบา)**

เหตุผล
- ความผิดจริงของโทรจัน-9 คือ ปล่อยฝาท้องเปิดค้างจนปีศาจสี่ระลอกไหลผ่านชายแดนล่าง แล้วเลือกยืนนำทัพขวางยามาเอง ทั้งที่ประตูมีหน้าที่แค่เปิดปิด ตรงกับ `bian` ที่เกมใช้กับ "สั่งฝูงรุมเบียดเบียน" ในนรกเครือข่ายอยู่แล้ว (`DEEDS` zone cyberhell)
- ทัณฑ์แบกหินก่อกรอบประตูหลังชายแดนล่าง (ประตูที่นิราเห็นเปิดค้างหลังระลอก 1) ตรงกับตัวความผิดพอดี และม้าบรรทุกหินด้วย "ท้องที่เคยเป็นทางของปีศาจ" ได้ ภาพนี้ไม่มีในโซน 2
- ตั้งเบากว่าอากุระ (3) เพราะ WATSON-03 ยื่นหลักฐานไว้แล้วว่าฝาท้องถูกเปิดจากภายนอกด้วยรหัสที่ไม่มีเจ้าของ ("ผู้ถูกเปิดไม่ใช่ผู้เปิด") และโทรจัน-9 ยอมแพ้กับขอโทษทันที แต่ไม่ลงต่ำกว่า 2 เพราะเขาเลือกนำทัพเอง

ข้อควรรู้: นี่คือสถานีซ้ำกับโซน 2 (ลาน) บรีฟให้ซ้ำได้ถ้ามีเหตุผลแรง เหตุผลคือ tag และงานแบกซ่อมประตูตรงความผิดนี้ ส่วนสถานีอื่นไม่ตรง tag (`lokan` = อกตัญญู, `ngiw` = ผิดกาม, `dab` = ฆ่า/วจีทุจริต หนักเกินกว่า "ผู้ถูกเปิด", `krata` ซ้ำโซน 3 และหนัก) ถ้าคุณเป้ไม่อยากให้ซ้ำ ตัวสำรองที่เสียหายน้อยสุดคือ `lokan` ความแรง 2 แต่เหตุผลอ่อนกว่ามาก ผมแนะนำ `lan` 2

---

## 2. `CYBER_TRIAL` (ใส่ต่อท้าย `z4d-trojan.js` หรือไฟล์ที่ Toby เห็นว่าเหมาะ · ใช้แทน `WEST_TRIAL` ใน `bossJusticeAnswer`)

```js
export const CYBER_TRIAL = Object.freeze({
  name:'โทรจัน-9 — แม่ทัพม้าไม้แห่งชายแดนล่าง', who:'ม้าไม้ปีศาจผู้เฝ้าประตูหลังของชายแดนนรกเครือข่าย',
  face:'ม้าไม้ตัวสูง เหล็กรัดตัวเป็นปล้อง ล้อไม้ซี่ใหญ่ ก้มหัวเล็กน้อย ฝาท้องหย่อนค้างมีแสงกะพริบข้างใน ล้อสั่นนิดเดียวเวลาถูกเอ่ยถึงมือที่เอื้อมเข้ามา',
  line:'"ข้าเป็นแค่ประตู ... ประตูไม่ได้เลือกว่าใครจะผ่าน แต่ข้าเลือกยืนขวางท่านเอง ข้ายอมรับข้อนั้น"',
  reading:'ความผิดของโทรจัน-9 คือปล่อยให้ฝาท้องเปิดค้างจนปีศาจสี่ระลอกไหลผ่านชายแดนล่างเข้ามาในโซน 4 และเลือกยืนนำทัพขวางผู้ถือบัญชีเสียเอง ทั้งที่ประตูมีหน้าที่แค่เปิดปิดตามผู้มีสิทธิ์ แต่ข้อที่ทำให้เบาลงคือฝาท้องถูกเปิดจากภายนอกด้วยรหัสสิทธิ์ที่ WATSON-03 ตรวจย้อนไม่พบเจ้าของ ผู้ถูกเปิดไม่ใช่ผู้เปิด ความดีที่นำมาหักได้ คือยอมแพ้ทันทีที่ทรุดเข่า ขอโทษที่เป็นทางให้ปีศาจ และไม่ขัดขวางการตรวจฝาท้องค่ะ',
  readingEn:'Trojan-9\'s offences are these: letting the hatch of his belly stand open until four waves of demons poured through the lower frontier into Zone 4, and choosing to lead the host against the keeper of the ledger himself, when a door has no duty but to open and close for those with the right. What lightens it is that the hatch was opened from outside with an authority code whose owner WATSON-03 could not trace. The one who was opened is not the one who opened. The good that may be set against it is that he yielded the moment he fell to his knees, apologised for being the way the demons came, and did not hinder the inspection of his hatch.',
  verdict:['ยมบาทน้อย: "ผมสั่งทัณฑ์ระดับเบาที่ลานตรากตรำครับ ให้แบกหินก่อกรอบประตูหลังชายแดนล่างที่เปิดค้าง โดยใช้ท้องที่เคยเป็นทางของปีศาจเป็นรถบรรทุกเอง ผมไม่ยกข้อที่เลือกยืนนำทัพให้ แต่เขาถูกเปิดจากข้างนอก ผมจึงไม่สั่งหนัก"',
    'โทรจัน-9: "ให้ท้องข้าบรรทุกหินแทนปีศาจ ข้ารับ ... โทษนี้ ข้ามองฝาท้องของตัวเองได้"'],
  verdictEn:['Yama: "I pass a light sentence at the exercise yard. He is to haul stone and raise the frame of the lower frontier\'s back door, which has stood open, using the belly that once served as the demons\' road as his own cart. I do not excuse his choice to lead the host. But he was opened from outside, so I will not make it heavy."',
    'Trojan-9: "Let my belly carry stone in place of demons. I accept. ... This sentence lets me look at my own hatch."'],
  en:{ name:'Trojan-9 — Wooden-Horse General of the Lower Frontier', who:'The demonic wooden horse who keeps the back door of the Network Hell frontier',
    face:'A tall wooden horse banded with iron, on great spoked wooden wheels. He stands with his head slightly bowed, the belly hatch hanging open with a light flickering inside. A wheel shivers a little whenever the hand that reached into him is mentioned.',
    line:'"I am only a door ... A door does not choose who passes. But I chose to stand in your way myself. I admit that much."' },
  station:'lan', intensity:2,
});
```

---

## 3. สามฉาก (key ตามบรรทัดฐาน `frontier-west-*` · ใส่ใน `Z4T_STORIES` หรือตารางใหม่ แล้วเพิ่ม `cyberhell` ใน `ARENA_STORIES`)

ภาพของแต่ละฉากใช้ 1 ภาพ ฉากละ 1 หน้า ลำดับคำพูดตามบทเดิม

### 3.1 `frontier-cyberhell-boss-to-dais`
title: **พาไปแท่นตัดสิน** / en: **To the Dais**

หน้า 1 — title: **ล้อของตัวเอง** / en: **On His Own Wheels**

ไทย
```
บรรยาย: โทรจัน-9 กลิ้งล้อไปตามถนนโลหะเปียกที่สะท้อนแสงม่วง ไม่มีโซ่ล่าม ไม่มีเชือกลาก ฝาท้องยังหย่อนค้างครึ่งหนึ่ง แสงวงจรสีม่วงแดงข้างในกะพริบเบา ๆ ยมบาทน้อยกับนิราเดินนำ WATSON-03 กับ HOME-67 เดินประกบข้างล้อสองฝั่ง คนงานของโซนออกมายืนใต้โคมสีเขียวมิ้นต์สองข้างทาง ไม่มีใครขว้างปา ไม่มีใครหลบสายตา
โทรจัน-9: "ข้า ... ขอกลิ้งไปเอง ข้าเป็นทางให้คนอื่นผ่านมานานพอแล้ว ขอให้ข้าไปถึงแท่นด้วยล้อของข้าเอง"
WATSON-03: "กระผมเสนอไว้แล้วว่าไม่ควรลงหนักครับ แต่กระผมไม่ขอให้ท่านตัดสินตามกระผม ท่านอ่านบัญชีเองก่อน"
ยมบาทน้อย: "ผมจะอ่านให้จบก่อนครับ"
```
English
```
Narration: Trojan-9 rolls along the wet metal road, violet light shimmering in the plates beneath his wheels. There are no chains on him and no rope to tow him. The hatch of his belly hangs half-lowered, the magenta circuit light inside flickering faintly. Yama and Nira walk ahead; WATSON-03 and HOME-67 walk at his wheels, one on each side. The workers of the zone have come out to stand under the mint-green lanterns along both sides of the road. Nobody throws anything. Nobody looks away.
Trojan-9: "I ... ask to roll there myself. I have been a way for others to pass long enough. Let me reach the dais on my own wheels."
WATSON-03: "I have already proposed that the sentence not be heavy, sir. But I do not ask you to judge as I propose. Read the ledger yourself first."
Yama: "I will read it to the end first."
```

### 3.2 `frontier-cyberhell-boss-punished`
title: **ลงโทษเรียบร้อย** / en: **Sentence Served**

หน้า 1 — title: **ท้องที่บรรทุกหิน** / en: **A Belly Full of Stone**

ไทย
```
บรรยาย: ที่ลานตรากตรำ ธารลาวาไหลล้อมสามด้าน โทรจัน-9 หย่อนฝาท้องลงเป็นทางลาดบนพื้นหิน ซิสอ็อป ยมทูตผู้คุมทัณฑ์ ช่วยกลิ้งหินขึ้นไปเรียงในที่ที่ปีศาจเคยยืนเป็นแถว ล้อไม้ลั่นเอี๊ยดทุกครั้งที่เขาลากของหนักออกจากลาน ไปวางที่ประตูหลังชายแดนล่างแล้ววนกลับมาเอาก้อนใหม่ แสงวงจรสีม่วงแดงในท้องวูบดับไปครั้งหนึ่ง แล้วไม่กลับมากะพริบอีกจนครบวาระ
โทรจัน-9: "หนัก ... แต่ข้ารู้ว่าข้ากำลังแบกอะไร ครั้งก่อนข้าแบกของที่ข้าไม่ได้เลือก"
นิรา: "ท่านคะ กรอบประตูหลังชายแดนล่างตั้งขึ้นครบแล้วค่ะ ดิฉันจดไว้ในแฟ้มแล้ว"
```
English
```
Narration: At the exercise yard, with rivers of lava running on three sides, Trojan-9 lowers his hatch to the stone floor as a ramp. Sysop, the reaper who keeps the sentence, helps roll stone after stone up into the place where the demons once stood in rows. His wooden wheels groan each time he drags the load out of the yard to the back door of the lower frontier, sets it down, and circles back for the next. The magenta circuit light in his belly goes out once, and does not flicker again until the sentence is done.
Trojan-9: "Heavy ... but I know what I am carrying. Last time I carried what I had not chosen."
Nira: "Sir, the frame of the lower frontier's back door now stands complete. I have noted it in the file."
```

### 3.3 `frontier-cyberhell-boss-released`
title: **ปล่อยกลับชายแดน** / en: **Returned to the Frontier**

หน้า 1 — title: **ประตูที่ร้องก่อน** / en: **The Door That Calls First**

ไทย
```
บรรยาย: เมื่อครบวาระ ยมบาทน้อยเปิดทางให้โทรจัน-9 กลิ้งกลับลงไปชายแดนล่างเอง ประตูหลังที่เคยเปิดค้างตอนนี้มีกรอบหินตั้งเต็มแล้ว เขาถอยหลังเข้าไปยืนเป็นบานประตูในกรอบนั้น หนุนล้อด้วยหินก้อนสุดท้ายที่แบกมา แล้วยกฝาท้องขึ้นปิดจนสนิทด้วยตัวเอง ไม่มีแสงเล็ดรอดออกมาแม้เส้นเดียว
โทรจัน-9: "ข้าไม่รับรองว่าจะไม่มีใครมาเคาะอีก ท่านผู้ถือบัญชี ข้ารับรองได้อย่างเดียว ถ้ามีมือเอื้อมเข้ามาอีก ข้าจะร้องเรียกท่านก่อนจะเปิดให้ใคร"
WATSON-03: "กระผมจะบันทึกทุกครั้งที่ฝาท้องขยับครับ ไม่ใช่เพราะไม่เชื่อ แต่เพราะพยานที่ไม่ลืมไม่ควรอยู่ห่างประตู"
HOME-67: "ประตูที่บอกได้ว่ามีคนเคาะ ดีกว่าประตูที่ไม่รู้ว่าตัวเองถูกเปิดไปแล้วครับ"
ยมบาทน้อย: "ผมจะฟังเสียงเรียกครับ"
```
English
```
Narration: When the sentence is done, Yama opens the way and Trojan-9 rolls back down to the lower frontier on his own. The back door that once stood open now has a full stone frame. He backs into it and stands as the door within it, wedges his wheels with the last stone he carried, then raises the hatch of his belly and shuts it tight by himself. Not one thread of light escapes.
Trojan-9: "I cannot promise that no one will knock again, keeper of the ledger. I can promise one thing. If a hand reaches in again, I will call out to you before I open for anyone."
WATSON-03: "I will record every time the hatch moves, sir. Not because I disbelieve, but because a witness who does not forget should not stand far from the door."
HOME-67: "A door that can tell you someone knocked is better than a door that does not know it has already been opened."
Yama: "I will listen for the call."
```

Trojan-9 ไปไหนต่อ: ยืนเป็นบานประตูหลังของชายแดนล่างอย่างถาวร (ไม่ได้ออกไปดินแดนอื่น) ตรงกับที่โซน 4 ไม่มีดินแดนถัดไป และเขาไม่กลับมาเป็นศัตรู · ผมตั้งใจไม่เขียนว่า "จะไม่ถูกเปิดอีก" เพราะเรื่องหลังจากนี้ศัตรูยังเอื้อมแก้ได้ (ดู `z4-reveal`)

---

## 4. คำบรรยายภาพสำหรับ Codex (ภาพละ 1 ฉาก · 16:9 ขนาดเดียวกับ cutscene โซน 4 เดิม 1672x941)

**สไตล์ภาพ (ลายเส้น/แสง/โทน) ยึดตาม `img/z4-events/cut-wat-assist.webp`** (ภาพวาดละเอียดแนวแฟนตาซี โทนม่วงกับเขียวมิ้นต์) ไม่ใช่สไตล์พิกเซลของ `img/frontier-cyberhell-intro-v1.webp`
**แต่หน้าตาโทรจัน-9 ยึดภาพที่ศาลใช้จริง `img/CyberHell/boss-frontier-cyberhell.webp`** (Claudy ตัดสิน 11 ธ.ค. ตาม Reese ข้อ 1/5) — ม้าในภาพ assist เป็นคนละแบบ ห้ามใช้
- ยมบาทน้อย: ผิวแดง เขาสองข้าง ผมเทาเกล้า มงกุฎทอง ชุดคลุมม่วงลายตาชั่ง
- นิรา: ผิวเทาซีด หูแหลม ผมเกล้า เครื่องประดับทอง ถือสมุดหนา (แฟ้ม)
- HOME-67: ชายสูงวัย เคราเทา แว่นกลม หมวกสีน้ำเงินแบบผู้ตรวจการ เสื้อโค้ตขาวขอบฟ้าเขียว ถือแผ่นกระจกโฮโลแกรม
- WATSON-03: หุ่นตัวเล็กหัวกลม ผิวเงินขาวตัดม่วง ตาเลนส์สีฟ้าใหญ่ ถือแผ่นบันทึกเรืองเขียวมิ้นต์ (ตามภาพ ซึ่งเตี้ยกว่าที่บทเก่าเขียนว่า "สูงเพรียว" ให้ยึดภาพ)
- โทรจัน-9: ม้าไม้สีน้ำตาล **ไม่มีเขา** แผงคอเป็นสายเคเบิล เหล็กรัดตัวเป็นปล้อง ลายวงจรเรืองสีม่วงแดงตามตัว **ตาสีอำพัน** ล้อไม้ซี่ใหญ่ ฝาท้องเป็นทางลาดไม้ (ตามภาพ `img/CyberHell/boss-frontier-cyberhell.webp`)
- ซิสอ็อป (ยมทูตผู้คุมทัณฑ์ที่เกมล็อกไว้ = ทัณฑ์ในชื่อโซน 4): หน้าตาตามภาพทัณฑ์โซน CyberHell ใน `img/CyberHell/` (crew-taan-cyberhell)
- โซ่บนทางลาดคือโซ่ของตัวม้าเอง ห้ามวาดเป็นโซ่ล่ามเขา
- ปีศาจไม่ปรากฏในสามภาพนี้ (แถวปีศาจในฝาท้องเป็นภาพของศึก)

แหล่งอ้างอิงหน้าตาม้า: `img/CyberHell/boss-frontier-cyberhell.webp` และ `img/CyberHell/boss-frontier-cyberhell-cutscene-cyberhell.webp` (Claudy แก้พาธ 11 ธ.ค.)

### ภาพ 1 — พาไปแท่นตัดสิน
- ถนนโลหะเปียกที่สะท้อนแสงม่วงของชายแดนล่าง ฟ้าเมฆม่วง โคมสีเขียวมิ้นต์เรียงข้างทาง กำแพงโลหะเก่าและท่อด้านหลัง
- กลางภาพขวา โทรจัน-9 กลิ้งเข้าหาแท่น ก้มหัวเล็กน้อย ตาสีอำพันสลัว ทางลาดฝาท้องหย่อนครึ่ง โซ่ของมันห้อยหย่อน ไม่มีเชือกหรือโซ่ลากเขา แสงวงจรม่วงแดงในท้องกะพริบอ่อน ๆ
- ซ้ายหน้าภาพ ยมบาทน้อยกับนิราเดินนำ เห็นด้านหลัง/เฉียงหลัง นิราถือสมุด ยามาไม่ถืออาวุธ
- ข้างล้อซ้ายและขวา WATSON-03 ยกแผ่นบันทึกหันเข้าฝาท้อง และ HOME-67 ถือแผ่นกระจก
- สองข้างถนน คนงานโซน 4 (ชุดคนงานสีเทาถ่านมีเส้นแสงม่วงน้ำเงินตามตะเข็บ) ยืนเรียงนิ่งใต้โคม สีหน้าไม่โกรธ ไม่หลบตา
- อารมณ์: เคร่งขรึม เงียบ เหมือนขบวนเดินไปศาล แสงเย็นม่วง จุดเด่นเดียวคือแสงม่วงแดงจาง ๆ จากท้องม้า

### ภาพ 2 — ลงโทษเรียบร้อย
- ลานตรากตรำ: ลานหินเปิดด้านหน้า ล้อมสามด้านด้วยธารลาวา ลาวาส้มแดงเป็นแสงอุ่นเดียวในฉาก ที่เหลือเป็นม่วงเข้มของโซน 4
- โทรจัน-9 มองด้านข้าง ล้อจมพื้นหินเล็กน้อย ทางลาดฝาท้องหย่อนลงพื้น ในท้องมีหินเทาก้อนใหญ่เรียงเป็นแถวแทนที่ที่ปีศาจเคยยืน แสงวงจรในท้องดับสนิท ตัวไม้เป็นรอยฝุ่นและเหงื่อไอร้อน หัวก้มตั้งใจ ไม่ใช่ท่าอับอาย
- ใกล้ทางลาด ซิสอ็อป (ยมทูตผู้คุมทัณฑ์) กำลังกลิ้งหินก้อนสุดท้ายขึ้นทางลาด
- ด้านหลังขอบลาน ยมบาทน้อยยืนกอดอกนิ่ง นิราจดลงแฟ้ม WATSON-03 ยกแผ่นบันทึก HOME-67 ยืนข้างพวกเขา ตัวเล็กในภาพ
- ขอบลานมีกองหินที่เรียงไว้รอขนไปชายแดนล่าง (ประตูหลังอยู่คนละที่ ไม่ปรากฏในภาพนี้)
- อารมณ์: หนัก ร้อน เหนื่อย แต่เป็นงานที่เขายอมรับ ไม่ใช่การประจาน

### ภาพ 3 — ปล่อยกลับชายแดน
- ประตูหลังชายแดนล่างยามฟ้าม่วงเริ่มจาง มีกรอบหินใหม่ตั้งเต็ม โคมสีเขียวมิ้นต์ดวงเดียวบนหัวกรอบเพิ่งจุดติด
- โทรจัน-9 ถอยท้ายเข้ากรอบ ยืนเป็นบานประตู ล้อหนุนด้วยหินก้อนสุดท้าย (ก้อนเดียว ตามบท) ฝาท้องปิดสนิท ไม่มีแสงเล็ดรอด ตาสีอำพันนิ่ง หัวยกขึ้นเล็กน้อยเป็นครั้งแรก มองมาทางยมบาทน้อย
- ด้านซ้ายของภาพ ยมบาทน้อย นิรา HOME-67 และ WATSON-03 ยืนหันครึ่งตัวเข้าหาประตู WATSON-03 ยกแผ่นบันทึกที่มีบรรทัดใหม่เรืองอยู่
- นอกกรอบด้านหลังเป็นทางเดินมืดสงบ ไม่มีแสงเขียวรบกวน
- อารมณ์: เงียบ โล่งอกเล็ก ๆ ตั้งมั่น แสงม่วงอ่อนลงนิดเดียว จุดอบอุ่นเดียวคือโคมบนกรอบประตู

---

## 5. สิ่งที่ Toby/Claudy ต้องต่อเอง (นอกขอบเขตบท)

- `boss-justice.js` ตอนนี้ `arenaDocket` รับแค่ `th/asia/west` และ `ARENA_STORIES` ไม่มี `cyberhell` ต้องเพิ่ม `cyberhell:{ toDais:'frontier-cyberhell-boss-to-dais', punished:'frontier-cyberhell-boss-punished', released:'frontier-cyberhell-boss-released' }` แล้วให้ `bossJusticeAnswer` ใช้ `CYBER_TRIAL` และ `queueBossJustice` ตั้ง `wanted` เป็น `lan` เมื่อโซนเป็น `cyberhell`
- ป้าย "ระดับเบา" ในคำตัดสินใช้กับความแรง 2 ให้ Toby ตรวจว่า UI ใช้คำเรียกระดับ 2 แบบเดียวกันหรือไม่ (บทโซน 2 ใช้ "ปานกลาง" = 3, โซน 3 ใช้ "หนัก" = 4)

## 6. จุดที่ Claudy/คุณเป้ควรยืนยัน

1. `HOME-67` บทเดิมในคอมเมนต์ `data.js` ว่าเขากลับท่าเรือหลังศึกจบ แต่ใบงานบอกว่ายังเดินกับทีม ผมใส่เขาตามใบงาน ถ้าในเกมเขากลับท่าเรือไปแล้ว ให้ตัดบรรทัด HOME-67 ในฉาก 3.3 และคำว่า "HOME-67 กับ" ในฉาก 3.1 ออก ฉากยังอ่านได้ครบ
2. ผมเดาความหมาย tag จากชื่อใน `SINS` (`bian` = เบียดเบียน) ไม่ใช่คำศัพท์ศาสนา จึงไม่มีรายการให้ Chris ตรวจศัพท์พุทธเพิ่ม ฉากทัณฑ์ไม่มีพิธีกรรมจริงอยู่ในบท
3. ผมไม่ได้เพิ่มว่าโทรจัน-9 "รู้ตัวว่ามือเอื้อมเข้ามา" เกินกว่าที่เขาพูดเองในฉาก `z4-wat-join` ("มีคนเอื้อมมือเข้ามาในท้องข้า") เพื่อไม่ให้ชนเหตุการณ์เดิม
4. ผมไม่ได้อ่าน `BOSS_NAMES.cyberhell.frontier` ใน `data.js` (ไม่มีเครื่องมือค้นไฟล์ในรอบนี้) ชื่อใน `CYBER_TRIAL.name` เป็น "โทรจัน-9 — แม่ทัพม้าไม้แห่งชายแดนล่าง" ถ้าเกมมีชื่อมาตรฐานอื่นให้ใช้ตามนั้น


---
_Claudy 11 ธ.ค. 2569: แก้ตาม Reese FIX LIST ข้อ 1–5 (`Output/Reese/2026-12-11-avegee-trojan9-court-factcheck.md`) + ปรับสีแสง/ตาม้าให้ตรงภาพยืนในเกม · ไม่ส่งตรวจซ้ำตามกติกา build_


> Claudy 11 ธ.ค. 2569: แก้ชื่อผู้คุม "ทาน" (Claudy สะกดผิดตอนแก้ FIX LIST) → "ซิสอ็อป" / "Sysop" ตามที่คุณเป้ตัดสิน — ลูกทีม taan ใช้ชื่อโซน 4 ว่าซิสอ็อป (data.js `names.cyberhell`)
