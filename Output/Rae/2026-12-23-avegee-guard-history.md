# AVEGEE GH1: ประวัติผู้พิทักษ์โซน 2–4

ใบงาน: `Output/Claudy/briefs/2026-12-23-avegee-gh1-guard-history-rae.md`
ไม่ได้แก้ไฟล์ใน repo เกม · path ของต้นทางอยู่ใต้ `~/agapae-work/.claude-worktrees/town-center/src/`

---

## ส่วน A: ใส่ในเกมได้เลย

วางที่ `e1-content.js` > `CHARACTER_HISTORY` แทนการ์ด 3 ใบเดิม (`id` คงเดิม)
ความยาวไทยประมาณ 230 / 260 / 280 ตัวอักษร (นับมือโดยประมาณ)

### A1. `guard@asia`

**title:** กวนอู
**text:**
กวนอูเฝ้าประตูบูรพาและถือหน้าที่มาก่อนความเกรงใจ แม้ยมทัตเอ่ยปากขอทางก็ยังไม่ให้ผ่าน ต่อเมื่อฟันสุดแรงแล้วเห็นว่าท่านไม่มีเจตนาร้าย เขาจึงลดง้าวยอมรับ และรับปากว่าเรียกเมื่อใดก็จะมา เขาไม่ออมมือเมื่อสู้ แต่ไม่ฟันผู้ที่ล้ม

**title (EN):** Guan Yu
**text (EN):**
Guan Yu keeps the eastern gate and puts duty before courtesy. Even when Yomathat asked for passage, he would not give it. Only after striking with all his strength and finding no ill intent in you did he lower his glaive, accept you and promise to come whenever you call. He does not hold back in a fight, but he will not strike the fallen.

| ประโยค | หลักฐาน |
|---|---|
| เฝ้าประตู หน้าที่มาก่อน ยมทัตขอทางก็ไม่ให้ | `z2-gate.js:16` (ยึดมั่นแค่หน้าที่ของตน) · `z2-gate.js:48-50` |
| ฟันแรงที่สุด ไม่เห็นเจตนาร้าย ลดง้าว ยอมรับ เรียกเมื่อใดจะมา | `z2-gate.js:59` · `:67-68` · `:73` |
| ไม่ออมมือ ไม่ฟันผู้ที่ล้ม | `z2-gate.js:25` · `:82` |

### A2. `guard@west`

**title:** แวน เฮลซิง
**text:**
แวน เฮลซิงเป็นหมอที่ตามวาลดริกมาเกือบสองร้อยปี ทั้งก่อนตายและหลังตาย เขาเคยเชื่อว่ารู้ทันทุกเสียงกล่อมจนวันที่ไม่ทัน นับแต่นั้นจึงไม่เชื่อแม้แต่ตัวเองก่อนมีหลักฐาน เมื่อท่านยืนขวางเพื่ออ่านบัญชีก่อนตัดสิน เขาจึงลดไม้เรียวแหลมลง แล้วขอเฝ้าด่านปัจฉิมให้ท่าน

**title (EN):** Van Helsing
**text (EN):**
Van Helsing is a physician who has followed Valdric for almost two hundred years, before his death and after it. He once believed he could outwit every lullaby, until the day he could not. Since then he has not trusted even himself without proof. When you stood in his way to read the ledger before judging, he lowered his stake and asked to keep the western gate for you.

| ประโยค | หลักฐาน |
|---|---|
| หมอ ตามมาสองร้อยปี ก่อนและหลังตาย | `z3c-frontier.js:82` · `:88` |
| เคยรู้ทันทุกเสียงกล่อมจนวันที่ไม่ทัน ไม่เชื่อตัวเองก่อนมีหลักฐาน | `z3c-frontier.js:165` |
| ยามายืนขวาง ลดไม้เรียว ขอเฝ้าด่าน | `z3c-frontier.js:155-158` · `:166` |

### A3. `guard@cyberhell`

**title:** WATSON-03
**text:**
WATSON-03 คือหุ่นผิวเงินเทาที่ก้าวออกมาช่วยท่านในศึกโทรจัน-9 เมื่อ HOME-67 เรียกผู้เฝ้าด่าน เขาพกแผ่นบันทึกไว้ที่แขน ตอบตามตัวอักษร และจำได้ทุกบรรทัด หลังศึกเขารับหน้าที่เฝ้านรกเครือข่ายในนามของท่าน โดยไม่ขอให้ท่านเชื่อเขาก่อนเห็นหลักฐาน ขอเพียงให้เรียกเมื่อต้องการพยานที่ไม่ลืม

**title (EN):** WATSON-03
**text (EN):**
WATSON-03 is a grey-silver robot who stepped out to help you against Trojan-9 when HOME-67 called for the Gate Guard. He carries a log-plate on his arm, answers to the letter and remembers every line. After the battle he took up the watch over the Network Hell in your name. He does not ask you to believe him before there is proof, only to call him when you need a witness who does not forget.

| ประโยค | หลักฐาน |
|---|---|
| หุ่นเงินเทา HOME-67 เรียกออกมาในศึกโทรจัน-9 | `z4c-raw.js:7-9` |
| แผ่นบันทึกที่แขน ตอบตามตัวอักษร ไม่ลืม | `z4c-raw.js:8` · `:580` |
| รับหน้าที่ในนามของยามา ไม่ขอให้เชื่อก่อนหลักฐาน พยานที่ไม่ลืม | `z4c-raw.js:29` |

### A4. ความสัมพันธ์ `guard@th` กับ `guard@cyberhell`

**ข้อเสนอ: ตัดออกทั้งคู่** จาก `KIN_HISTORY` (`e1-content.js` บรรทัด 1088–1093)
เหตุผล: บทที่อ่านไม่มีฉากหรือคำพูดใดผูกกุมภัณฑ์กับ WATSON-03 ไว้ มีแค่ว่าทั้งคู่เฝ้าประตูให้ยามา ซึ่งกวนอูและแวน เฮลซิงก็ทำเหมือนกัน

ทางสำรอง ใช้เฉพาะเมื่อคุณเป้อยากคงช่องนี้ไว้

| id | ยังไม่พบอีกฝ่าย | พบแล้ว |
|---|---|---|
| `guard@th` | เขามีเพื่อนร่วมหน้าที่เฝ้าประตูอยู่แดนไกล | เขามีเพื่อนร่วมหน้าที่ชื่อ WATSON-03 เฝ้าด่านนรกเครือข่าย |
| (EN) | He has a fellow gatekeeper somewhere far away. | His fellow gatekeeper WATSON-03 watches over the Network Hell. |
| `guard@cyberhell` | เขามีเพื่อนร่วมหน้าที่เฝ้าประตูอยู่แดนไกล | เขามีเพื่อนร่วมหน้าที่ชื่อกุมภัณฑ์ เฝ้าประตูสุวรรณภูมิ |
| (EN) | He has a fellow gatekeeper somewhere far away. | His fellow gatekeeper Kumphan keeps the gate of Suvarnabhumi. |

---

## ส่วน B: ร่างรอคุณเป้ตัดสิน (ยังไม่อนุมัติ)

### B1. บทคุยข้ามโซน (`e1-content.js` > `CROSS_ZONE_LINES`)

**`xz-guard-th-cy-f`** (WATSON-03 พูดถึงกุมภัณฑ์)
- TH: "กระผมบันทึกว่าประตูชายแดนสุวรรณภูมิมีกุมภัณฑ์เฝ้าอยู่ ท่านคุ้นเคยกับเขาใช่ไหมครับ" · "บันทึกระบุว่าเขาไม่ยอมนั่งต่อหน้าผู้ใหญ่ กระผมไม่ต้องนั่งเลยครับ แต่ยังไม่แน่ใจว่านับเป็นเรื่องเดียวกันหรือไม่"
- EN: "I have it on record that Kumphan keeps the frontier gate of Suvarnabhumi, sir. You know him well, I believe?" · "The record states that he will not sit before his elders. I never need to sit at all, sir, but I am not certain it counts as the same thing."

**`xz-guard-th-cy-b`** (กุมภัณฑ์พูดถึง WATSON-03)
- TH: "ผู้เฝ้าด่านนรกเครือข่ายน่ะ ท่านเจอแล้วใช่ไหม เจ้าหุ่นที่จดทุกอย่างลงแผ่นที่แขน" · "เขาคงไม่ได้จดว่าข้ายืนหรือนั่งหรอกนะ ... ข้าไม่ได้กังวล ข้าแค่ถาม"
- EN: "That keeper in the Network Hell. You have met him, yes? The machine who writes everything down on that plate on his arm." · "He does not write down whether I stand or sit, does he? ... I am not worried. I am only asking."

**`xz-guard-as-we-f`** (แวน เฮลซิงพูดถึงกวนอู)
- TH: "ข้าได้ยินว่าผู้เฝ้าประตูบูรพาไม่ฟันคนที่ล้ม ท่านผ่านง้าวของเขามาแล้ว เรื่องนี้จริงหรือ" · "ถ้าจริง ข้านับถือเขา ข้าเองเกือบลงมือกับคนที่วางอาวุธแล้ว ถ้าวันนั้นท่านไม่ยืนขวาง"
- EN: "I hear the keeper of the eastern gate will not strike a fallen man. You have faced his glaive. Is it true?" · "If it is, he has my respect. I nearly struck a man who had laid down his weapon, had you not stood in my way."

**`xz-guard-as-we-b`** (กวนอูพูดถึงแวน เฮลซิง)
- TH: "หมอที่เฝ้าด่านปัจฉิมผู้นั้น ข้าได้ยินว่าเขาไม่เชื่อสิ่งใดจนกว่าจะมีหลักฐาน แม้แต่ตัวเขาเอง" · "ข้าก็ตัดสินด้วยตาของข้าเอง ต่างกันที่เขาถือตะเกียง ข้าถือง้าว"
- EN: "That physician who keeps the western gate. I hear he believes nothing without proof, not even himself." · "I too judge with my own eyes. The difference is that he carries a lantern and I carry a glaive."

**`xz-mer-guard`** (พ่อค้า)
- TH: "ผู้เฝ้าด่านสี่โซน ข้าขายของลำบากทุกคน ยักษ์ไม่ยอมนั่งดูของ ท่านกวนอูข้าไม่กล้าโก่งราคา ท่านหมอพลิกดูของข้าทุกชิ้น ส่วนเจ้าหุ่นจดราคาข้าไว้ทุกครั้ง ข้าเลยขึ้นราคาไม่ได้เลย"
- EN: "Four zones, four Gate Guards, and not one easy sale. The giant will not sit down to look. With Lord Guan Yu I would not dare pad a price. The doctor turns every item over. And the machine writes my prices down each time, so I can never raise them."

### B2. เควสต์ "ประตูสองบาน" (`kinGuard`)

โครงเดิม: 3 ขั้น ของฝากคือผ้าแดง 1 ผืน 2 ทางเลือกในขั้นที่ 3 รางวัลเดิม
แกนเรื่องใหม่: WATSON-03 เพิ่งรับหน้าที่ และไม่มีข้อใดบอกว่าเมื่อไม่มีคนผ่านต้องทำอะไร จึงฝากยามาไปถามกุมภัณฑ์ ไม่มีความเป็นญาติ

**title:** ประตูสองบาน · EN: Two Gates

**ขั้น 1**
- TH: WATSON-03: "ท่านยมบาทน้อย กระผมมีรายการค้างหนึ่งข้อครับ กระผมรับหน้าที่เฝ้าด่านแล้ว แต่ไม่มีข้อใดเขียนไว้ว่า เมื่อไม่มีใครผ่านมา ผู้เฝ้าด่านต้องทำอะไร กุมภัณฑ์ที่สุวรรณภูมิเฝ้าประตูมาก่อนกระผม ขอท่านช่วยถามเขาให้ทีครับ"
- EN: WATSON-03: "Sir, I have one item still open. I have taken up the watch, but nothing written says what a keeper is to do when no one comes through. Kumphan in Suvarnabhumi has kept a gate since before I did. Would you ask him for me, sir?"

**ขั้น 2**
- TH: กุมภัณฑ์: "เจ้าหุ่นนั่นให้มาถามข้ารึ ... ข้าไม่ใช่ครูของใครนะ (กระแอม) บอกเขาว่า ไม่มีใครผ่านก็ยังต้องเฝ้า คนที่จะมาไม่เคยบอกล่วงหน้าหรอก แล้วเอาผ้าแดงผืนนี้ไปให้ด้วย ผ้านี้อยู่กับข้ามาก่อนท่านเกิด คืนไหนเงียบนัก เขาจะได้รู้ว่ายังมีอีกคนยืนเฝ้าอยู่เหมือนกัน"
- EN: Kumphan: "The machine sent you to ask me? ... I am nobody's teacher. (clears throat) Tell him he keeps watch even when no one comes. Those who are coming never send word ahead. And take him this red cloth. It has been with me since before you were born. On a night that is too quiet, he will know someone else is standing watch as well."

**ขั้น 3** (ตัวเลือก และคำตอบของแต่ละทาง)

choices:
1. ให้เขาผูกผ้าไว้กับตัว (EN: Have him wear the cloth)
2. ให้เขาผูกผ้าไว้ที่ประตู (EN: Have him tie it to the gate)

รูปแบบสำหรับใส่ใน `dialogue[2]`

```
**[ให้เขาผูกผ้าไว้กับตัว]** → WATSON-03: "กระผมผูกที่แขนข้างแผ่นบันทึกแล้วครับ ผ้าบังตัวอักษรไปหนึ่งบรรทัด กระผมพิจารณาแล้ว ไม่ขอย้ายครับ ฝากเรียนกุมภัณฑ์ว่าได้รับแล้ว ทั้งผ้าและคำตอบ"
**[ให้เขาผูกผ้าไว้ที่ประตู]** → WATSON-03: "กระผมผูกไว้ที่ประตูด่านแล้วครับ ใครผ่านมาจะทราบว่าประตูนี้มีผู้เฝ้า และถ้าไม่มีใครผ่าน กระผมจะเป็นผู้เห็นเองครับ"
```

- EN 1: WATSON-03: "I have tied it on my arm beside the log-plate, sir. The cloth covers one line of text. I have considered this and ask not to move it. Please tell Kumphan it is received, both the cloth and the answer."
- EN 2: WATSON-03: "I have tied it to the gate, sir. Anyone who comes will know this gate is kept. And if no one comes, I shall be the one who sees it."

---

## จุดที่ไม่แน่ใจ

1. **เวลาเปิดการ์ด:** ใบงานเขียนว่า "พบหรือได้" ถ้าการ์ดเปิดตั้งแต่พบ (ก่อนชนะ) การ์ด A1–A3 จะบอกผลศึกก่อนเวลา ให้ Dale ยืนยันว่าเปิดหลังได้ผู้พิทักษ์แล้ว
2. **กวนอู (ให้คุณเป้ดู):** A1 กับบทข้ามโซนไม่ได้อ้างเหตุการณ์สามก๊ก แต่มุกพ่อค้า "ไม่กล้าโก่งราคา" พาดถึงบุคคลที่คนเคารพบูชา ถ้าไม่อยากให้มีมุกเลย ตัดประโยคนั้นได้
3. **ทิศ `-f` / `-b` ของบทข้ามโซน:** อนุมานจากคู่ทัณฑ์ (`-f` คือฝั่งโซนหลังพูดถึงฝั่งโซนหน้า) ยังไม่ได้ตรวจกับโค้ดที่เรียกใช้
4. **เงื่อนไขแสดงบทข้ามโซน:** ยังไม่ได้ตรวจ ถ้า `xz-mer-guard` ขึ้นก่อนผู้เล่นพบผู้พิทักษ์ครบ จะเผยตัวก่อนเวลา
5. **ตัด `KIN_HISTORY` 2 รายการ:** ยังไม่ได้ตรวจว่ามีเทสต์นับจำนวนรายการหรืออ้าง id นี้หรือไม่
6. **ข้อความอังกฤษของการ์ด:** `CHARACTER_HISTORY` ที่อ่านมีแต่ไทย ยังไม่ได้หาว่าฉบับอังกฤษเก็บที่ไฟล์ไหน
7. **เนื้อเรื่องที่จงใจไม่พูด:** คดีทหารหนีทัพของกวนอู คดีลูกศิษย์สามคนของแวน เฮลซิง และเรื่อง "รายงานทุกรายการ" ของ WATSON-03 (`z4c-raw.js:523` เป็นคดีที่มาทีหลังเหมือนกัน) ไม่มีในการ์ดและร่างทั้งหมด
