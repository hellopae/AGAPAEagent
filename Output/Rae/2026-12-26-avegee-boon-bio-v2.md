# AVEGEE — บุญ เมกุมิ บัฟเฟอร์ ตามเรื่องใหม่ (v3)

Rae · 26 ธ.ค. 2569 · ใบงาน `Output/Claudy/briefs/2026-12-26-avegee-boon-bio-v3-rae.md`
คุณเป้เลือก **"ถือศีลปฏิบัติธรรม"** แล้ว · Reese ตรวจ v2 แล้ว ส่วนที่เขียนใหม่ใน v3 ยังไม่ได้ตรวจ · ยังไม่แก้โค้ด · path ย่อ `src/` = `/Users/agapae/agapae-work/AVEGEE/src/`

แกนเรื่อง: เด็กเผ่าปีศาจ 3 คน กำพร้าจากสงครามในอดีต เจ้าแม่กวนอิมช่วยไว้ โตมาด้วยกันเหมือนพี่น้อง ถือธรรมตามท่าน ไม่ใช่พระหรือเณร · เกรซคงเดิม

หมายเหตุภาษาอังกฤษ: ในบรรดาข้อความเดิมที่แก้ เกมมีช่องอังกฤษเฉพาะใน `z4c-raw.js` เท่าที่อ่านพบ คำแปลที่เหลือเตรียมไว้ให้ใช้เมื่อเพิ่มช่องอังกฤษ

---

## 1. ประวัติใหม่ (`src/e1-content.js` บรรทัด 904, 909, 919)

| การ์ด | ไทย | English |
|---|---|---|
| `crew:boon@th` (904) | บุญเป็นเด็กเผ่าปีศาจในนรกนี้ กำพร้าเพราะสงครามในอดีต และรอดมาได้เพราะเจ้าแม่กวนอิมช่วยไว้ ด้วยความซาบซึ้งในบุญคุณ เขาจึงถือศีลปฏิบัติธรรมตามท่าน ไม่ใช่พระหรือเณร วันนี้บุญดูแลกำลังใจชาวสุวรรณภูมิ จุดธูปให้ทุกดวงที่เพิ่งจากไป และยังไม่ค่อยกล้าปฏิเสธใคร | Boon is a child of the demon people of this underworld, orphaned by a war long ago, who survived because Lady Guanyin saved him. In gratitude he keeps the precepts and practises as she taught. He is not a monk or a novice. Today Boon looks after the spirits of the people of Suvarnabhumi, lights incense for every soul newly departed, and still finds it hard to say no. |
| `crew:boon@asia` (909) | เมกุมิเป็นเด็กเผ่าปีศาจ กำพร้าจากสงครามในอดีต เจ้าแม่กวนอิมช่วยเขาไว้ เขาซาบซึ้งในบุญคุณจึงถือศีลปฏิบัติธรรมตามท่าน ไม่ใช่พระหรือเณร วันนี้เมกุมิดูแลกำลังใจชาวบูรพา ใจดีจนไม่ค่อยปฏิเสธใคร และกำลังเรียนรู้ว่าความใจดีที่ไม่มีขอบเขต บางครั้งทำให้คนอื่นเจ็บแทนตน | Megumi is a child of the demon people, orphaned by a war long ago. Lady Guanyin saved him, and in gratitude he keeps the precepts and practises as she taught. He is not a monk or a novice. Today Megumi looks after the spirits of the people of the East. He is so kind that he rarely refuses anyone, and he is learning that kindness without limits can leave others hurt in his place. |
| `crew:boon@cyberhell` (919) | บัฟเฟอร์เป็นเด็กเผ่าปีศาจ กำพร้าจากสงครามในอดีต เจ้าแม่กวนอิมช่วยเขาไว้ เขาซาบซึ้งในบุญคุณจึงถือศีลปฏิบัติธรรมตามท่าน ไม่ใช่พระหรือเณร วันนี้บัฟเฟอร์ดูแลกำลังใจชาวนรกเครือข่าย คอยรับฟังเรื่องเศร้าของคนแปลกหน้าทุกคืน และกำลังเรียนรู้ที่จะพักก่อนรับเรื่องต่อไป | Buffer is a child of the demon people, orphaned by a war long ago. Lady Guanyin saved him, and in gratitude he keeps the precepts and practises as she taught. He is not a monk or a novice. Today Buffer looks after the spirits of the people of the Network Hell, listens to strangers' sorrows every night, and is learning to rest before taking on the next one. |

---

## 2. ประโยคต่อท้ายการ์ด (`src/e1-content.js` 1067–1076, `KIN_HISTORY`)

`needs` คงเดิม · แบบยังไม่เจอไม่ใส่ชื่อ ไม่ใส่โซน

| บรรทัด | การ์ด / กรณี | ไทย | English |
|---|---|---|---|
| 1067 | boon@th [0] ยังไม่เจอ | ยังมีอีกสองคนอยู่แดนไกล ที่เจ้าแม่ช่วยไว้พร้อมกับเขา และโตมาด้วยกันเหมือนพี่น้อง | Two others are far away. Lady Guanyin saved them together with him, and they grew up like siblings. |
| 1068 | boon@th [1] เจอเมกุมิ | เมกุมิแห่งบูรพาคือเด็กที่เจ้าแม่ช่วยไว้พร้อมกับเขา โตมาด้วยกันเหมือนพี่น้อง และยังมีอีกคนอยู่แดนไกล | Megumi of the East is a child Lady Guanyin saved together with him. They grew up like siblings, and there is one more, far away. |
| 1069 | boon@th [2] เจอบัฟเฟอร์ | บัฟเฟอร์แห่งนรกเครือข่ายคือเด็กที่เจ้าแม่ช่วยไว้พร้อมกับเขา โตมาด้วยกันเหมือนพี่น้อง และยังมีอีกคนอยู่แดนไกล | Buffer of the Network Hell is a child Lady Guanyin saved together with him. They grew up like siblings, and there is one more, far away. |
| 1070 | boon@th [3] เจอครบ | เมกุมิแห่งบูรพาและบัฟเฟอร์แห่งนรกเครือข่าย คือเด็กที่เจ้าแม่ช่วยไว้พร้อมกับเขา ทั้งสามโตมาด้วยกันเหมือนพี่น้อง | Megumi of the East and Buffer of the Network Hell are the children Lady Guanyin saved together with him. The three grew up like siblings. |
| 1072 | boon@asia [0] | ยังมีอีกสองคนอยู่แดนไกล ที่เจ้าแม่ช่วยไว้พร้อมกับเขา และโตมาด้วยกันเหมือนพี่น้อง | Two others are far away. Lady Guanyin saved them together with him, and they grew up like siblings. |
| 1073 | boon@asia [1] เจอบุญ | บุญแห่งสุวรรณภูมิคือเด็กที่เจ้าแม่ช่วยไว้พร้อมกับเขา โตมาด้วยกันเหมือนพี่น้อง และยังมีอีกคนอยู่แดนไกล | Boon of Suvarnabhumi is a child Lady Guanyin saved together with him. They grew up like siblings, and there is one more, far away. |
| 1075 | boon@cyberhell [0] | ยังมีอีกสองคนอยู่แดนไกล ที่เจ้าแม่ช่วยไว้พร้อมกับเขา และโตมาด้วยกันเหมือนพี่น้อง | Two others are far away. Lady Guanyin saved them together with him, and they grew up like siblings. |
| 1076 | boon@cyberhell [1] เจอบุญ | บุญแห่งสุวรรณภูมิคือเด็กที่เจ้าแม่ช่วยไว้พร้อมกับเขา โตมาด้วยกันเหมือนพี่น้อง และยังมีอีกคนอยู่แดนไกล | Boon of Suvarnabhumi is a child Lady Guanyin saved together with him. They grew up like siblings, and there is one more, far away. |

---

## 3. บทคุยที่ต้องแก้ (`src/e1-content.js`)

เรื่องที่บุญไม่กล้าปฏิเสธ (แทนเรื่องเงินกองทุนค่าโลง): **วันรำลึกถึงพ่อแม่ มีคนขอธูปที่บุญเก็บไว้ บุญให้ไปจนหมดและไม่เคยบอกใคร**

| บรรทัด | ข้อความใหม่ | English |
|---|---|---|
| 580 (เปลี่ยนเฉพาะประโยคแรก) | บัฟเฟอร์ที่โตมากับผม อยู่ที่นรกเครือข่ายครับ | Buffer, who grew up with me, is in the Network Hell. |
| 601 | เมกุมิ: "บุญที่สุวรรณภูมิโตมากับผมครับ ท่าพนมมือเหมือนผม รอยยิ้มก็เหมือน ผมเคยให้ข้าวต้มแทนคำพูดจนไม่กล้าปฏิเสธใคร ผมไม่อยากให้บุญเดินตามรอยนี้ ฝากดอกบัวดอกนี้ไปให้เขา พร้อมคำเดียวว่า ปฏิเสธได้ ไม่ใช่ความใจร้าย" | Megumi: "Boon in Suvarnabhumi grew up with me. He presses his palms as I do, and smiles as I do. I used to hand out porridge instead of words until I could refuse no one. I do not want Boon to walk that road. Take him this lotus with one message: you may say no, and it is not unkind." |
| 604 | บุญ: "เมกุมิเคยบอกผมแล้วครับ แต่ผมยังไม่เคยกล้าทำตาม ... วันรำลึกถึงพ่อแม่ปีหนึ่ง มีคนขอธูปที่ผมเก็บไว้ ผมไม่ได้พูดคำว่าไม่ ให้ไปจนหมด ผมไม่เคยบอกใครเรื่องนี้" | Boon: "Megumi told me once, but I have never dared to do it ... One year, on the day we remember our parents, someone asked for the incense I had saved. I did not say no. I gave every stick away. I have never told anyone." |
| 605 | \*\*[ให้บุญฝากบอกเมกุมิตามตรง]\*\* → บุญฝากท่านไปบอกเมกุมิตามตรงว่า "ผมเคยให้ธูปสำหรับพ่อแม่ไปจนหมดเพราะไม่กล้าปฏิเสธ และผมยังจำเรื่องนั้นอยู่" | \*\*[Have Boon send Megumi the truth]\*\* → Boon asks you to tell Megumi: "I gave away all the incense meant for my parents because I did not dare refuse, and I still remember it." |
| 609 | (ตามตรง) เมกุมิ: "ผมรู้อยู่แล้วครับ วันที่ผมให้ข้าวต้มจนหมดหม้อ ผมก็พลาดแบบเดียวกัน เรื่องนี้เขาต้องรับไว้เอง แต่ไม่ต้องรับคนเดียว" | (truth) Megumi: "I already knew. The day I gave porridge away until the pot was empty, I made the same mistake. This is his to carry, but he need not carry it alone." |
| 610 | (ขอบคุณ) เมกุมิ: "ผมได้ยินคำขอบคุณแล้วครับ และผมรู้ว่ายังมีอีกคำที่เขายังไม่พูด ผมรอได้" | (thanks) Megumi: "I have heard his thank-you, and I know there is something he has not said yet. I can wait." |
| 614 | ให้บุญฝากบอกเมกุมิตามตรง | Have Boon send Megumi the truth |
| 704 | "ถ้าท่านเห็นเด็กหัวโล้นจุดธูปที่สุวรรณภูมิ เขาโตมากับผมเหมือนพี่น้องครับ เขาจุดธูปให้ทุกดวง ผมรับฟังทุกคน" · "เราเหนื่อยคนละแบบ แต่ไม่มีใครบอกอีกคนว่าเหนื่อย" | "If you see a bald child lighting incense in Suvarnabhumi, he grew up with me like a brother. He lights incense for every soul. I listen to everyone." · "We tire in different ways, but neither of us tells the other." |
| 708 | "ท่านเจอบัฟเฟอร์ที่นรกเครือข่ายใช่ไหมครับ เขาพักบ้างหรือยัง" · "ผมไม่เคยบอกให้เขาพักเลย ท่านช่วยบอกแทนผมได้ไหมครับ" | "You met Buffer in the Network Hell, didn't you? Has he rested at all?" · "I have never told him to rest. Could you tell him for me?" |
| 712 | "เด็กหัวโล้นที่พนมมือที่สุวรรณภูมิ ท่าเหมือนผมไหมครับ เขาโตมากับผมเอง" · "ผมสอนคำว่า ไม่ ให้เขาแล้ว เขายังไม่ยอมใช้ครับ" | "The bald child in Suvarnabhumi, does he press his palms as I do? He grew up with me." · "I taught him the word no. He still will not use it." |
| 716 | "ท่านเจอเมกุมิที่บูรพาใช่ไหมครับ เขาพูดน้อย ดูดอกบัวในมือเขาไว้ครับ" · "ท่าพนมมือของผมกับเมกุมิ เราเรียนมาจากเจ้าแม่กวนอิมครับ" | "You met Megumi in the East, didn't you? He says little. Watch the lotus in his hand." · "Megumi and I press our palms the same way. We learned it from Lady Guanyin." |
| 772 | "พี่พยาบาลฝั่งปัจฉิม ผมได้ยินว่าเธอเก็บคำฝากไว้เองมานาน ผมยังเก็บข้าวต้มไว้ให้เธอสักชามนะครับ" | "Nurse of the West, I hear you have kept other people's last words to yourself for a long time. I still have a bowl of porridge saved for you." |
| 804 | "เด็กสามคนที่โตมาด้วยกัน อยู่บูรพาคน สุวรรณภูมิคน เครือข่ายคน ข้าขายธูปให้ทั้งสามคน ไม่เคยมีใครต่อราคา" | "Three children who grew up together: one in the East, one in Suvarnabhumi, one in the Network. I sell incense to all three, and not one has ever haggled." |
| 818 (ไม่บังคับ เปลี่ยนเฉพาะประโยคนี้) | ...หลายคนที่ท่านเจอหน้าเหมือนกัน บ้างเป็นญาติกัน บ้างโตมาด้วยกัน... | ...Many faces you meet look alike. Some are family, some grew up together... |

**ตอนใส่โค้ด:** ข้อความใน `**[...]**` (605) ต้องตรงกับ `choices` (614) ทุกตัวอักษร (`side-quests.js:89-91`)

---

## 4. คดี `granarysister` เจ้าของยุ้งข้าวหมู่บ้าน

**ที่มาใหม่:** เธอเป็นมนุษย์ วางข้าวต้มที่ศาลเจ้าแม่กวนอิมท้ายหมู่บ้านทุกปี เมกุมิดูแลศาลนั้นจึงได้ยินคำขอของเธอ เย็นวันหนึ่งเขาออกไปให้เธอเห็นตัวครั้งเดียว และบอกว่าปฏิเสธได้
คงเดิม: น้ำหนักบาป/บุญ ชนิดคำให้การ รหัส ภาพ ลำดับ แก่นคดี และเจตนาที่เมกุมิไม่ขอให้ตัดสินเข้าข้าง

### `src/z2-events.js` (12 บรรทัด)

| บรรทัด | ข้อความใหม่ | English |
|---|---|---|
| 277 title | ข้าวต้มที่ศาลเจ้าแม่ | Porridge at Guanyin's Shrine |
| 277 text | วิญญาณเจ้าของยุ้งข้าวหมู่บ้านถึงคิว เธอให้ยืมข้าวทุกคนที่ขอโดยไม่เคยปฏิเสธ และวางข้าวต้มที่ศาลเจ้าแม่กวนอิมทุกปี เมกุมิผู้ดูแลศาลนั้นขอพบท่านก่อนเริ่มคดี | The spirit of the village granary keeper has reached the queue. She lent rice to all who asked and never refused, and every year she left porridge at Guanyin's shrine. Megumi, who tends that shrine, asks to see you before the hearing. |
| 279 | เมกุมิ: "ท่านครับ ผมขอพูดสั้น ๆ คนที่กำลังจะขึ้นแท่นวางข้าวต้มที่ศาลเจ้าแม่กวนอิมท้ายหมู่บ้านทุกปี ผมดูแลศาลนั้นอยู่ เลยได้ยินคำขอของเธอมาหลายปีครับ" | Megumi: "Sir, I will be brief. The one about to stand before you left porridge every year at the Guanyin shrine at the end of her village. I tend that shrine. I have heard her prayers for many years." |
| 281 | เมกุมิ: "แต่ถึงผมจะได้ยินเสียงเธอมานานแค่ไหน ผมก็ไม่ขอให้ท่านเห็นแก่ผม อยากให้ตัดสินตามความถูกต้องได้เลยครับ ผิดก็ว่าไปตามผิด ถ้ามีความดีความชอบก็ตัดสินไปตามนั้นครับ" | Megumi: "But however long I have heard her voice, I do not ask you to favour her for my sake. Please judge what is right. Where she did wrong, count it as wrong. Where she did good, count that too." |
| 283 | เมกุมิ: "เย็นวันหนึ่งตอนเธอมาวางถ้วย ผมออกไปให้เธอเห็นตัว แล้วบอกว่าปฏิเสธได้ ไม่ใช่ความใจร้าย เธอพยักหน้ารับปากผมเลย แล้วคืนนั้นก็ยังเปิดยุ้งให้คนเดิม ผมไม่ได้บอกเพื่อให้ท่านหนักมือ ผมบอกเพราะมันเป็นความจริง" | Megumi: "One evening, when she came with her bowl, I let her see me. I told her she could say no, and that it would not be unkind. She nodded and promised. That same night she opened the granary to the same man. I do not say this to make you harder on her. I say it because it is true." |
| 284 | เมกุมิ: "เธอไม่ได้อ่อนแอครับ เธอแค่ไม่รู้ว่าความใจดีมีที่สิ้นสุด ผมเองก็เพิ่งเรียนรู้เรื่องนี้ ... ช้ากว่าที่ควรมาก" | Megumi: "She was not weak. She only did not know that kindness has an end. I have only just learned it myself ... far later than I should have." |
| 285 | เมกุมิ: "ท่านตัดสินแล้ว ผมขอถามข้อเดียวครับ ก่อนเธอไปผมควรพูดอะไรกับเธอ คำสอน หรือคำขอบคุณ" | Megumi: "You have judged. One question, sir. Before she goes, what should I say to her: a lesson, or my thanks?" |
| 287 ปุ่ม | ให้เมกุมิบอกเธอว่า "ผมเรียนที่จะปฏิเสธจากเรื่องของคุณ" | Have Megumi tell her, "Your story taught me to say no." |
| 288 | เมกุมิ: "คุณครับ ผมเรียนที่จะปฏิเสธจากเรื่องของคุณ ผมจะยังให้ข้าวต่อ แต่ผมจะถามตัวเองก่อนทุกครั้งว่า ให้เพราะเขาหิว หรือให้เพราะผมไม่กล้าพูดว่าไม่" | Megumi: "Your story taught me to say no. I will go on giving rice, but each time I will first ask myself: do I give because they are hungry, or because I dare not say no?" |
| 289 | เจ้าของยุ้ง: "เจ้าพูดคำว่าไม่ได้แล้วหรือ ... ข้าฝึกมาสี่สิบปียังไม่เคยพูดสำเร็จ เจ้าพูดได้ก็ดีแล้ว" | Granary keeper: "So you can say no now? ... I practised for forty years and never managed it. I am glad you can." |
| 290 ปุ่ม | ให้เมกุมิเงียบ แล้วต้มข้าวต้มหนึ่งหม้อส่งเธอไปที่ประตู | Have Megumi stay silent, and cook a pot of porridge to see her to the door |
| 291 | บรรยาย: เมกุมิจุดเตาข้างประตู ต้มข้าวต้มใสหนึ่งหม้อโดยไม่พูดสักคำ แล้วยกถ้วยส่งให้เธอด้วยสองมือ | Narration: Megumi lights a stove beside the door, cooks a pot of plain porridge without a word, and offers her the bowl with both hands. |
| 292 (บรรทัดแรก) | เจ้าของยุ้ง: "ข้าวต้มใสถ้วยนี้ ... เหมือนถ้วยที่ข้าวางไว้ที่ศาลทุกปีเลย" | Granary keeper: "This plain porridge ... it is just like the bowls I left at the shrine every year." |
| 292 (บรรทัดสอง) | เมกุมิ: "ครับ ผมจำมาจากถ้วยของคุณ ผมพูดไม่เก่งเท่าข้าวต้มหม้อนี้หรอกครับ" | Megumi: "Yes. I learned it from your bowls. I could never say as much as this pot of porridge does." |

บรรทัด 280, 282, 286 คงเดิม

### `src/z2-events-text.js` (3 บรรทัด)

| บรรทัด | ช่อง | ข้อความใหม่ | English |
|---|---|---|---|
| 426 | `who` | ผู้ให้ยืมข้าวโดยไม่เคยปฏิเสธใคร | A lender of rice who never refused anyone |
| 446 | `reveal` (เปลี่ยนคำเดียว) | "เด็กกำพร้าสามคนที่ศาลาวัด" เป็น "เด็กกำพร้าหลายคนที่ศาลาวัด" | "the three orphans at the temple hall" becomes "the orphans at the temple hall" |
| 448 | `claims.t` | เด็กที่ศาลเจ้าแม่เคยบอกให้ข้าหัดปฏิเสธ ข้ารับปากเขาแล้ว คืนนั้นข้าก็เปิดยุ้งให้คนเดิม ข้าละอายข้อนี้ที่สุด | The child from the shrine once told me to learn to say no. I promised him. That night I opened the granary to the same man. This shames me most of all. |

บรรทัด 433 และ 449 คงเดิม ("เคยขอให้หยุด" และ "เมกุมิมาเยี่ยม" เข้ากับที่มาใหม่) · `merits[].t` กับ `claims[].merit` ไม่ได้แตะ ยังตรงกันทุกตัวอักษร

---

## 5. ลุงของบัฟเฟอร์ (คดี `kin9`) — ร่างเสนอ **รอคุณเป้ตัดสิน**

**แนว:** เขาเป็นมนุษย์ ไม่ใช่ญาติ บัฟเฟอร์เรียกว่า "ลุง" ตามวัย รู้จักกันเพราะเขาเคยมาเล่าเรื่องให้บัฟเฟอร์ฟังผ่านจอ · ชื่อคดีไทยและหัวข้อหน้าต่าง "ลุงของบัฟเฟอร์" คงเดิม

### `src/z4c-raw.js` (4 บรรทัด)

| บรรทัด | ช่อง | ข้อความใหม่ |
|---|---|---|
| 223 | `en_name` | The Archivist Buffer Calls Uncle |
| 310 | NK9 ไทย `text` | ชายที่ยมทูตบัฟเฟอร์เรียกว่าลุง ผู้เคยเล่าเรื่องให้เขาฟังผ่านจอ มาถึงคิว บัญชีของเขามีรอยแก้จากข้างนอกเหมือนรายก่อน |
| 314 | NK9 EN `title` | The Man Buffer Calls Uncle |
| 315 | NK9 EN `text` | A man the reaper Buffer calls Uncle, who used to tell him stories through the screen, has reached the queue. His ledger bears an alteration from outside, like the one before. |

หัวไฟล์ `z4c-raw.js` ระบุว่า GENERATED ห้ามแก้ด้วยมือ ให้ Toby ดู `scripts/extract-rae-z4b.py` ก่อน ไม่ให้ถูกสร้างทับ

---

## 6. Event ใหม่ 3 ฉาก (ยังไม่ใส่เกม)

เส้นเรื่อง: ก่อนแยกกันไปคนละสาขา ทั้งสามสัญญาว่า **ถ้าได้พบกันครบอีกครั้ง จะพนมมือพร้อมกัน**
เป็นฉากคุยล้วน ไม่เพิ่มคดี ไม่เปลี่ยนลำดับ event เดิม · เงื่อนไขดูจากสถานะ เซฟที่ผ่านจุดนั้นแล้วจึงได้เล่น · บทไม่เปิดเรื่องธูป เก็บไว้ให้เควส "ท่าพนมมือเดียวกัน"

### E1 (โซน 1) ธูปที่ดับไปแล้ว / The Incense That Burned Out

- **เงื่อนไข:** มีบุญในทีม และชนะศึกชายแดน `frontierBreach` แล้ว (`z1-events.js:9`)
- **ภาพคุย:** ซ้าย `boon-th-normal` · ขวา `yama-th-normal`, `nira-th-normal`

| ไทย | English |
|---|---|
| บรรยาย: เสียงอาวุธที่ชายแดนเงียบไปแล้ว แต่บุญยังพนมมือค้างอยู่ข้างแท่นตัดสิน | Narration: The weapons at the frontier have fallen silent, but Boon still stands beside the judgment dais, palms pressed together. |
| ยมบาทน้อย: "บุญครับ ศึกจบแล้ว ธูปในมือคุณก็ดับแล้วครับ" | Yama: "Boon, the fight is over. The incense in your hands has burned out too." |
| บุญ: "ขอโทษครับ เสียงแบบนั้นทำให้ผมนึกถึงตอนเด็ก ตอนที่สงครามทำให้ผมไม่เหลือใคร" | Boon: "I am sorry. That sound takes me back to when I was small, when a war left me with no one." |
| บุญ: "เจ้าแม่กวนอิมช่วยผมไว้ครับ พร้อมกับเด็กอีกสองคน" | Boon: "Lady Guanyin saved me, together with two other children." |
| นิรา: "ดิฉันเข้าใจมาตลอดว่าคุณเป็นเณรค่ะ" | Nira: "All this time I thought you were a novice monk." |
| บุญ: "ไม่ใช่ครับ ผมเป็นเผ่าปีศาจ บวชเป็นพระเป็นเณรไม่ได้ ผมจึงถือศีลปฏิบัติธรรมตามท่าน เพราะอยากตอบแทนบุญคุณ" | Boon: "No. I am of the demon people, and we cannot be ordained as monks or novices. So I keep the precepts and practise as she taught, to repay her kindness." |
| บุญ: "ก่อนแยกกันไปคนละสาขา เราสามคนสัญญาไว้ว่า ถ้าได้พบกันครบอีกครั้ง จะพนมมือพร้อมกันครับ" | Boon: "Before we went to separate branches, the three of us promised that if we ever met again, all of us, we would press our palms together at once." |

| ทางเลือก | บทตอบ | English | รางวัล |
|---|---|---|---|
| อยู่จุดธูปเป็นเพื่อนบุญ / Stay and light incense with Boon | บรรยาย: ยมบาทน้อยจุดธูปดอกใหม่ แล้วนั่งลงข้างบุญ<br>บุญ: "มีคนอยู่ข้าง ๆ เสียงในหัวก็เบาลงครับ" | Narration: Yama lights a fresh stick and sits down beside Boon.<br>Boon: "With someone next to me, the noise in my head grows quiet." | 40 เบี้ยกรรม · EXP 30 · `tea` 1 |
| รับปากจะแวะไปหาอีกสองคน / Promise to look in on the other two | ยมบาทน้อย: "ถ้าผมไปถึงสาขาของเขา ผมจะแวะไปหาครับ"<br>บุญ: "ขอบคุณครับ แค่รู้ว่าเขาสบายดีก็พอแล้วครับ" | Yama: "When I reach their branches, I will look in on them."<br>Boon: "Thank you. Knowing they are well is enough." | 40 เบี้ยกรรม · EXP 30 · `lotus` 1 |

**ภาพ E1:** บุญ SD (ผิวเขียว) พนมมือถือธูปที่ดับแล้ว ข้างแท่นตัดสินลานโล่ง เหนือศีรษะเป็นภาพความทรงจำจาง ๆ ของเด็กปีศาจสามคนนั่งพนมมือในแสงขาว มีกลีบบัวขาว ไม่วาดสงครามและไม่วาดเจ้าแม่

### E2 (โซน 2) ปลายลาน / The Far End of the Courtyard

- **เงื่อนไข:** จบฉาก `z2-guanyin-thanks-ok` หรือ `-off` แล้ว (`z2b-guanyin.js`) · มีเมกุมิในทีม · เคยดู E1 · ฉากเดิมไม่แก้
- **ภาพคุย:** ซ้าย `boon-asia-normal` · ขวา ยามาและนิราตามชุดโซน 2 · เจ้าแม่ไม่มีบทพูด

| ภาพ | ไทย | English |
|---|---|---|
| คุย | บรรยาย: ที่ปลายลานพิพากษา แสงขาวสว่างขึ้นอีกครั้ง เจ้าแม่กวนอิมกำลังจะจากไปในแสงนั้น เมกุมิยืนกอดดอกบัวอยู่ห่าง ๆ ไม่กล้าก้าวเข้าไป | Narration: At the far end of the judgment court, the white light brightens once more. Lady Guanyin is about to depart within it. Megumi stands some way off, holding his lotus close, not daring to step nearer. |
| คุย | ยมบาทน้อย: "เมกุมิ คุณรู้จักเจ้าแม่หรือครับ" | Yama: "Megumi, do you know Lady Guanyin?" |
| คุย | เมกุมิ: "ครับ ตอนที่ผมไม่เหลือใคร ท่านช่วยผมไว้" | Megumi: "Yes. When I had no one left, she saved me." |
| คุย | เมกุมิ: "ผมอยากกราบท่านสักครั้ง แต่พอได้เห็นจริง ๆ ขาก็ไม่ยอมก้าวครับ" | Megumi: "I have wanted to bow to her, just once. But now that she is really here, my legs will not move." |
| คุย | นิรา: "ไม่ต้องเตรียมคำพูดหรอกค่ะ แค่กราบก็พอแล้ว" | Nira: "You need not prepare any words. To bow is enough." |
| คุย | ยมบาทน้อย: "ไปเถอะครับ ผมกับนิราจะรออยู่ตรงนี้" | Yama: "Go on. Nira and I will wait right here." |
| E2-A | บรรยาย: เมกุมิเดินเข้าไปช้า ๆ วางดอกบัวลงตรงหน้า คุกเข่า แล้วก้มกราบลงกับพื้น | Narration: Megumi walks forward slowly, lays the lotus down before him, kneels, and bows to the ground. |
| E2-B | บรรยาย: เจ้าแม่กวนอิมหันกลับมา ทอดตามองเด็กน้อย แล้วยิ้มให้โดยไม่เอ่ยคำใด | Narration: Lady Guanyin turns back. She looks down at the child and smiles at him, without a word. |
| E2-B | บรรยาย: เมกุมิเงยหน้าขึ้นประนมมือ ยิ้มทั้งน้ำตา กลีบบัวขาวลอยอยู่รอบตัว | Narration: Megumi raises his head and presses his palms together, smiling through his tears. White lotus petals drift around him. |
| E2-B | บรรยาย: แสงขาวค่อย ๆ จางลง | Narration: Slowly, the white light fades. |
| คุย | เมกุมิ: "เจ้าแม่ยังจำผมได้ครับ" | Megumi: "She still remembers me." |
| คุย | ยมบาทน้อย: "บุญเล่าให้ผมฟังแล้วครับ เรื่องที่พวกคุณสัญญากันไว้" | Yama: "Boon told me about the promise you made." |
| คุย | เมกุมิ: "บุญยังจำได้หรือครับ ... ผมก็จำได้ครับ เหลือบัฟเฟอร์อีกคน ก็จะได้พนมมือพร้อมกันครบสามคนครับ" | Megumi: "Boon still remembers? ... So do I. There is only Buffer left, and then all three of us can press our palms together." |

| ทางเลือก | บทตอบ | English | รางวัล |
|---|---|---|---|
| ให้เมกุมิถือกลีบบัวขาวสักครู่ / Let Megumi hold the white petal | บรรยาย: ยมบาทน้อยหยิบกลีบบัวขาวที่เก็บไว้ วางลงบนสองมือเล็ก ๆ<br>เมกุมิ: "หอมเหมือนเมื่อครู่เลยครับ ... ขอคืนท่านครับ กลีบนี้เป็นของคนที่ตั้งใจชั่งให้ตรง" | Narration: Yama takes out the white petal he has kept and places it in two small hands.<br>Megumi: "It smells just as it did a moment ago ... I give it back to you. It belongs to the one who meant to weigh it true." | 40 เบี้ยกรรม · EXP 30 · `lotus` 1 |
| นั่งพักเป็นเพื่อนเมกุมิ / Sit a while with Megumi | บรรยาย: ยมบาทน้อยกับนิรานั่งลงข้างเมกุมิกลางลาน ไม่มีใครเร่ง<br>เมกุมิ: "ครั้งนี้มีคนรออยู่ข้างหลัง ผมเลยกล้าเดินเข้าไปครับ" | Narration: Yama and Nira sit down beside Megumi in the courtyard. No one hurries him.<br>Megumi: "This time someone was waiting behind me. That is why I dared to go." | 40 เบี้ยกรรม · EXP 30 · `holyWater` 1 |

ของที่ระลึกกลีบบัวยังอยู่กับผู้เล่นทั้งสองทาง
**ภาพ E2-A:** เมกุมิก้มกราบ ดอกบัววางข้างหน้า เจ้าแม่ยืนหันข้างเล็กน้อย กำลังจะไปในแสงขาว ยามาและนิราประนมมืออยู่ด้านหลัง
**ภาพ E2-B:** เจ้าแม่หันมายิ้มให้ เมกุมิเงยหน้าประนมมือ ยิ้มทั้งน้ำตา กลีบบัวขาวลอย

### E3 (โซน 4) ครบสามคน / All Three

- **เงื่อนไข:** ตัดสินคดี `kin9` แล้ว (`z4c-cases.js:15`) · จบ `kinBoonGrand` และ `kinBoonCousin` (`side-quests.js:21-22`) · เคยดู E1 และ E2 · โซน 1–2 ไม่ได้ถูกยึดอยู่ (`seized.js:7-9`) ถ้าถูกยึดให้รอจนปลดปล่อย
- **ภาพคุย:** ซ้าย `boon-cyberhell-normal` · ขวา `boon-th-normal`, `boon-asia-normal` (ผ่านจอ) และยามา

| ไทย | English |
|---|---|
| บรรยาย: ข้างแท่นตัดสิน บัฟเฟอร์เปิดจอรับฟังของเขาขึ้นมา คืนนี้เขาไม่ได้เปิดรอคนแปลกหน้า | Narration: Beside the judgment dais, Buffer opens his listening screen. Tonight he is not waiting for a stranger. |
| บัฟเฟอร์: "ลุงเคยถามผมผ่านจอครับ ว่า 'แล้วเรื่องของหนูเอง มีใครฟังบ้างไหม' ตอนนั้นผมตอบไม่ได้" (รอตัดสินตามข้อ 5) | Buffer: "My uncle once asked me through the screen, 'And your own story? Does anyone listen to it?' I had no answer then." |
| บัฟเฟอร์: "ผมฟังคนอื่นได้ทุกคืน แต่ไม่เคยกล้าติดต่อบุญกับเมกุมิ กลัวว่าพอได้ยินเสียงแล้ว จะรู้ว่าตัวเองคิดถึงแค่ไหน" | Buffer: "I can listen to others every night, but I never dared call Boon and Megumi. I was afraid that hearing them would show me how much I missed them." |
| ยมบาทน้อย: "คืนนี้ผมนั่งเป็นเพื่อนได้ครับ" | Yama: "I can sit with you tonight." |
| บรรยาย: จอสว่างขึ้นสองช่อง | Narration: Two windows light up on the screen. |
| บุญ: "บัฟเฟอร์ ได้พักบ้างหรือยัง" | Boon: "Buffer, have you been resting at all?" |
| เมกุมิ: "กินข้าวหรือยัง ผมต้มข้าวต้มไว้หม้อหนึ่ง ส่งทางจอไม่ได้ ต้องมากินเองนะ" | Megumi: "Have you eaten? I made a pot of porridge. It will not go through a screen, so you will have to come and eat it yourself." |
| บรรยาย: เด็กทั้งสามพนมมือขึ้นพร้อมกัน ท่าเดียวกันทุกคน | Narration: The three children raise their palms together, each in the very same way. |

| ทางเลือก | บทตอบ | English | รางวัล |
|---|---|---|---|
| ให้คุยกันจนธูปหมดดอก / Let them talk until the incense burns down | บรรยาย: ธูปสั้นลงทีละนิด ไม่มีใครรีบปิดจอ<br>บัฟเฟอร์: "คืนนี้ผมได้เป็นคนเล่าบ้างแล้วครับ" | Narration: The incense grows shorter, and no one hurries to close the screen.<br>Buffer: "Tonight I finally got to be the one telling." | 60 เบี้ยกรรม · EXP 30 · `tea` 2 |
| ให้นัดคุยกันอีกทุกสิบวาระ / Have them set a time every ten terms | บัฟเฟอร์: "ผมจะจดไว้ครับ ถึงเวลานั้นผมจะปิดรับเรื่อง แล้วเปิดให้สองคนนี้"<br>บุญ: "ครั้งนี้ผมจะไม่ให้เวลานั้นกับใครครับ" | Buffer: "I will note it down. When the time comes, I will close the listening room and open it for these two."<br>Boon: "That is one hour I will not give away to anyone." | 60 เบี้ยกรรม · EXP 30 · `lotus` 2 |

**ภาพ E3:** บัฟเฟอร์ SD พนมมือข้างแท่นตัดสินลานโล่ง มีจอแสงลอยสองบาน เห็นบุญและเมกุมิพนมมือท่าเดียวกัน

**รวมภาพใหม่ 4 ภาพ:** E1, E2-A, E2-B, E3

**การเรียงกับเควสเดิม:** E1 → E2 → `kinBoonGrand` / `kinBoonCousin` (ฝากของผ่านยามา) → E3 (ได้คุยกันเอง) · `sqBoon` เป็นอิสระ

---

## จำนวนบรรทัดโค้ดที่ต้องแก้ (ไม่นับ event ใหม่)

| ไฟล์ | จำนวน | บรรทัด |
|---|---|---|
| `src/e1-content.js` | 25 (บังคับ 24) | ประวัติ 904, 909, 919 · การ์ด 1067–1070, 1072, 1073, 1075, 1076 · บทคุย 580, 601, 604, 605, 609, 610, 614, 704, 708, 712, 716, 772, 804, 818 (ไม่บังคับ) |
| `src/z2-events.js` | 12 | 277, 279, 281, 283, 284, 285, 287–292 |
| `src/z2-events-text.js` | 3 | 426, 446, 448 |
| `src/z4c-raw.js` | 4 (รอตัดสิน) | 223, 310, 314, 315 |

---

## จุดที่ไม่แน่ใจ

1. **เรื่องแต่งที่เพิ่มใหม่ (คุณเป้ตัดสิน):** เมกุมิดูแลศาลเจ้าแม่กวนอิมในหมู่บ้านมนุษย์ และให้คนเป็นเห็นตัวได้ครั้งหนึ่ง
2. **ลุงของบัฟเฟอร์ยังไม่ตัดสิน** ถ้าไม่เอาแนวนี้ บรรทัดที่สองของ E3 ใช้แทนได้: "เมื่อคืนมีคนถามผมว่า 'แล้วเรื่องของหนูเอง มีใครฟังบ้างไหม' ผมตอบไม่ได้"
3. ข้าวต้มใสที่ศาลเจ้าแม่กวนอิม และฉากกราบแล้วเจ้าแม่ยิ้ม ยังไม่มีผู้ตรวจด้านวัฒนธรรมดูฉบับ v3
4. ยังไม่ได้ค้นทั้งโค้ด ก่อนใส่เกมให้ Toby ค้น "พี่สาว" "เมกุมิ" "หลาน" "ลูกพี่ลูกน้อง" และคำแปลอังกฤษที่อาจอยู่ไฟล์อื่น
5. `z2-events-text.js:442` ยังมีคำว่า "ญาติที่ป่วย" เป็นญาติของผู้ยืมข้าว ไม่เกี่ยวกับเมกุมิ จึงคงไว้
6. E3 บุญกับเมกุมิคุยผ่านจอ ไม่ได้ยืนในฉากหลังจริง ต่างจากกติกาฉากคุย ขอเป็นข้อยกเว้น
7. ประวัติใหม่ไม่มีงานเดิมของทั้งสาม (ช่วยงานศพ ดูแลผู้ป่วย ดูแลกลุ่มพูดคุย) แล้ว เหลือแค่นิสัยเดิม
8. ยังไม่ได้ยืนยันว่ามีรูปคุยของยามา/นิราโซน 2 และ 4
