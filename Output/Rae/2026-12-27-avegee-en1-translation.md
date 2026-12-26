# EN1-B คำแปลอังกฤษ ข้อความใน Trailer V9.7 (AVEGEE)

27 ธ.ค. 2569 · Rae · ใช้แสดงผลในโหมดอังกฤษเท่านั้น ข้อความไทยในเกมไม่เปลี่ยน

สถานะในช่องหมายเหตุ: **ใหม่** = แปลรอบนี้ · **เดิม** = มีอังกฤษในเกมอยู่แล้ว · **ซ้ำ** = ใช้คำแปลของแถวอื่น · **ไม่แปล**

## ถึง Toby (EN1-D)

- ตัวแปร `{i} {p} {na} {my}` ตัดออกจากอังกฤษทั้งหมด (K01, K02, K04, L01) ตัวแปรอื่นคงชื่อเดิม
- ชื่อลูกทีม (บุญ, ดำ, เพลิง ฯลฯ) ควรดึงผ่านตารางชื่อ ไม่ใส่ในพจนานุกรมกลาง เพราะ "บุญ" ยังแปลว่า merit และ "ดำ" แปลว่าสีดำ
- S04, S05 อย่าอ่าน `en_name` จากโค้ด ยาวเกินป้าย ให้ใช้คำในตารางนี้
- K13–K20, C16–C26, L06–L09 อ่านจากช่อง `en*` ในโค้ดได้เลย ยกเว้น L06 แก้ `any more` เป็น `anymore`
- L06, L07, L08 คงเครื่องหมายคำพูดรอบประโยคตามในโค้ด
- K01 ใช้อัญประกาศเดี่ยว ‘ ’ รอบข้อกล่าวหา เพราะปุ่มใส่ “ ” ครอบอีกชั้นอยู่แล้ว

## ข้ออ้าง/คำให้การของวิญญาณ

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-K01 | “โกงที่ดินที่ญาติยกให้วัด” หรือครับ ชื่อเป็นชื่อผมจริง แต่เรื่องที่ต่อท้ายนั่นไม่ใช่ | ‘Cheated a temple out of land a relative had donated,’ you say? The name is mine, all right. What comes after it isn't. | ใหม่ · แม่แบบ: `‘{ข้อกล่าวหา},’ you say? The name is mine, all right. What comes after it isn't.` ข้อกล่าวหาตรง C04 |
| EN1-K02 | ท่านดูบุญของผมด้วยนะครับ — ช่วยงานศพคนในหมู่บ้านไม่เคยเว้นสักงาน | Count my merit too: never missed helping at a single funeral in the village. | ใหม่ · แม่แบบ: `Count my merit too: {บุญ}.` ตรง C02 และรูปเดียวกับ K14, K18 |
| EN1-K03 | จำช่วงหัวค่ำได้ดีทีเดียว ท่านเริ่มถามจากตรงนั้นก่อนได้ไหม | The early evening I remember just fine. Could you start your questions there? | ใหม่ |
| EN1-K04 | ที่เล่าไปเมื่อครู่เป็นส่วนที่ผมจำได้ ส่วนที่เหลือ… ขอคิดก่อน | What I just told you is the part I remember. The rest… let me think. | ใหม่ |
| EN1-K05 | หม่อมฉันไม่เคยมีใจให้ใครนอกจากพี่ขุนแผนเลยเจ้าค่ะ | I have never given my heart to anyone but Khun Phaen, my lord. | ใหม่ · ขัดกับ C08 ด้วยคำว่า heart |
| EN1-K06 | ท่านดูบุญของหม่อมฉันด้วยเจ้าค่ะ หม่อมฉันซื่อสัตย์ต่อสามีทั้งสองตลอดมา | Please count my merit too, my lord. I was always faithful to both my husbands. | ใหม่ · ตรง C07 (faithful, both husbands) |
| EN1-K07 | เรื่องที่ผู้คนเดือดร้อนเพราะการแย่งชิงหม่อมฉัน หม่อมฉันรับเจ้าค่ะ ไม่ว่าหม่อมฉันตั้งใจหรือไม่ | People suffered because of the fight over me. That I accept, my lord, whether I meant it or not. | ใหม่ · ตรง C09 (the fight over) |
| EN1-K08 | หม่อมฉันไม่ขอให้ท่านเมตตาเพราะหม่อมฉันเป็นหญิง หรือเพราะผู้คนเล่าเรื่องหม่อมฉันด้วยความสงสาร ขอเพียงให้ท่านเขียนความจริงลงหมาย | I ask no mercy for being a woman, or because people tell my story with pity. I ask only that you write the truth in the warrant. | ใหม่ · หมาย = warrant ตามปุ่ม Issue warrant |
| EN1-K09 | ข้าเคยหยิบผลไม้จากสวนใต้เขาจริงท่าน ปีเดียวคือปีแล้งจัดที่ฝูงข้ากำลังจะหิวตาย แต่ข้าวางผลท้อที่ดีที่สุดไว้แทนทุกครั้ง | I did take fruit from the orchards below the mountain, my lord. Only one year, the great drought, when my troop was about to starve. But every time, I left the troop's best peach in its place. | ใหม่ · ตรง C12, C13, C15 |
| EN1-K10 | บัญชีว่าข้าลักซ้ำซาก ข้าไม่รู้ว่าซ้ำซากของท่านนับจากตรงไหน ข้านับได้แค่ปีเดียว | The ledger says I stole repeatedly. I don't know where your ‘repeatedly’ starts counting. I count only one year. | ใหม่ · ใช้ repeatedly ตรง C15 |
| EN1-K11 | ข้าจำได้แค่ว่าข้านอนหลับกลางวันอยู่หลังม่านน้ำ ตื่นมาก็ยืนอยู่หน้าศาลนี้แล้ว ไม่มีลิงตัวไหนมานั่งเฝ้าข้าเลยสักตัว | All I remember is taking a midday nap behind the waterfall. I woke up standing before this court. Not a single ape had sat watch over me. | ใหม่ · ม่านน้ำ = waterfall |
| EN1-K12 | ข้าไม่ขออะไรจากศาลนี้ ขอแค่ให้ลิงตัวเล็กในฝูงรู้ว่าข้าไม่ได้ทิ้งพวกเขาไป | I ask nothing of this court. Only let the little ones in my troop know I did not abandon them. | ใหม่ |
| EN1-K13 | ฉันไม่เคยล่าตัวที่ไม่ได้ทำร้ายใคร | I never hunted one that had not harmed anyone. | เดิม (z3d-raw) |
| EN1-K14 | ท่านดูบุญของฉันด้วย ฉันล่าแต่ตัวที่เป็นอันตราย | Count my merit too: I hunted only the ones that were dangerous. | เดิม (z3d-raw) |
| EN1-K15 | เรื่องตั้งค่าหัวและนำคนออกล่า ฉันยอมรับ ฉันเป็นคนสั่งเอง ไม่ใช่ใครอื่น | The bounty and leading the hunts, I admit. I gave the orders myself, no one else. | เดิม (z3d-raw) |
| EN1-K16 | ฉันเก็บลูกหมาป่าตัวหนึ่งไปเลี้ยงในโรงนา ฉันไม่เคยบอกใคร | I took one wolf cub and raised it in the barn. I never told anyone. | เดิม (z3d-raw) |
| EN1-K17 | ผมไม่เคยปลอมลายมือชื่อใครทั้งนั้น | I never forged anyone's signature. | เดิม (z4c-raw) |
| EN1-K18 | ท่านดูบุญของผมด้วย ผมไม่เคยเชื่อคนแปลกหน้าทางโทรศัพท์เลย | Count my merit too: I never believed a stranger on the phone. | เดิม (z4c-raw) |
| EN1-K19 | เรื่องโอนเงินสี่แสนบาทผมยอมรับ ผมกดเอง | The four hundred thousand baht, I admit. I pressed the button myself. | เดิม (z4c-raw) |
| EN1-K20 | ผมไม่เคยกู้เงินใครและไม่เคยเซ็นเอกสารอะไรเพิ่ม | I never borrowed from anyone and I never signed any further document. | เดิม (z4c-raw) |

## บันทึกสำนวน

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-C01 | เลี้ยงหมาจรมาทั้งชีวิต 14 ตัว | Raised 14 stray dogs over a lifetime | ใหม่ |
| EN1-C02 | ช่วยงานศพคนในหมู่บ้านไม่เคยเว้นสักงาน | Never missed helping at a single funeral in the village | ใหม่ |
| EN1-C03 | เมาแล้วขับ แต่รอดมาได้ทุกครั้ง | Drove drunk and got away with it every time | ใหม่ |
| EN1-C04 | โกงที่ดินที่ญาติยกให้วัด | Cheated a temple out of land a relative had donated | ใหม่ |
| EN1-C05 | ผิดกาม : มีสามี 2 คน สุดท้ายเลือกไม่ได้จนทำให้ถูกประหาร | Sexual misconduct: had 2 husbands, could not choose between them in the end, and was executed for it | ใหม่ |
| EN1-C06 | เสียสละ เพื่อลูกชายทุกอย่าง ทั้งๆที่เจอเหตุร้ายและพลัดพรากหลายครั้ง | Sacrificed everything for her son, despite repeated misfortune and separation | ใหม่ |
| EN1-C07 | ซื่อสัตย์ต่อสามีทั้งสองตลอดมา | Was always faithful to both husbands | ใหม่ |
| EN1-C08 | ใจเอนเอียงไปทั้งสองฝ่าย ไม่เลือกให้ชัดว่าจะอยู่กับใคร | Her heart leaned toward both men. She never clearly chose which one to be with | ใหม่ |
| EN1-C09 | การแย่งชิงตัวนางก่อให้เกิดความบาดหมางและเดือดร้อนหลายครั้ง | The fight over her caused bad blood and suffering many times | ใหม่ |
| EN1-C10 | ถูกบังคับให้ไปอยู่เรือนขุนช้างหลังมีข่าวว่าขุนแผนตายในศึก โดยไม่มีโอกาสเลือกด้วยตนเอง | Forced to move into Khun Chang's house after news that Khun Phaen had died in battle, with no chance to choose for herself | ใหม่ |
| EN1-C11 | ขนหงอกทั้งตัว หลังโกงเล็กน้อย นั่งยอง ๆ กอดห่อผลท้อแห้งไว้แน่น สายตาสงบ ไม่เหมือนผู้ถูกเรียกมารับโทษ | Gray from head to toe, back slightly bent, he squats hugging a bundle of dried peaches tight. His eyes are calm, not those of one called in for punishment | ใหม่ |
| EN1-C12 | พาฝูงข้ามปีแล้งจัดจนหาน้ำเจอ ไม่มีลิงตัวใดในฝูงอดตาย | Led the troop through a great drought until they found water. Not one of them starved | ใหม่ |
| EN1-C13 | ทุกครั้งที่ต้องหยิบผลไม้ในสวนชาวบ้าน วางผลท้อที่ดีที่สุดของฝูงไว้ตรงประตูสวนแทนเสมอ | Every time he had to take fruit from a villager's orchard, he left the troop's best peach at the orchard gate in its place | ใหม่ |
| EN1-C14 | ไม่เคยแย่งอาหารจากลิงตัวเล็กในฝูง | Never took food from the little ones in the troop | ใหม่ |
| EN1-C15 | ตามบัญชี ระบุว่าลักผลไม้จากสวนชาวบ้านใต้เขาซ้ำซาก กำหนดรับโทษเก้าวาระ | By the ledger, repeatedly stole fruit from villagers' orchards below the mountain. Sentence: nine terms | ใหม่ · ขึ้นต้นแบบ C25 |
| EN1-C16 | ผมขาวรวบต่ำ ผ้าคลุมศีรษะสีแดงซีดซักจนบางจนเห็นเส้นด้าย ถือตะกร้าหวายใบเก่าไว้ในอ้อมแขนทั้งที่ก้นตะกร้าว่างเปล่า | White hair tied low. A red headcloth, washed so pale and thin that the threads show through. She holds an old wicker basket in her arms though its bottom is empty. | เดิม (z3d-raw `en_face`) |
| EN1-C17 | ส่งเสบียงฤดูหนาวไปถึงบ้านหลังสุดท้ายของหมู่บ้านทุกปีไม่ขาดสี่สิบปี | For forty years, never missed a year in carrying winter provisions to the last house in the village. | เดิม (z3d-raw) |
| EN1-C18 | อ้างว่าไม่เคยล่าหมาป่าตัวใดที่ไม่ได้เข้ามาทำร้ายคน | Claims never to have hunted any wolf that had not come to harm someone. | เดิม (z3d-raw) |
| EN1-C19 | นำชาวบ้านออกล่าหมาป่าในป่าฝั่งตะวันตกเกือบสามสิบปี ล่าได้กว่าสี่สิบตัว | Led the villagers in hunting wolves in the western forest for nearly thirty years, taking more than forty. | เดิม (z3d-raw) |
| EN1-C20 | ตั้งค่าหัวหมาป่าทุกตัวที่เข้าใกล้หมู่บ้าน แม้ตัวที่เพียงหลงทาง | Set a bounty on every wolf that came near the village, even those that had only lost their way. | เดิม (z3d-raw) |
| EN1-C21 | ในวัยเด็ก หมาป่าตัวหนึ่งหลอกให้เธอเดินออกนอกทางจนไปถึงบ้านยายช้า เธอกลัวและโทษตัวเองมาตลอดชีวิต | As a child, a wolf tricked her off the path so that she reached her grandmother's house late. She was afraid, and has blamed herself all her life. | เดิม (z3d-raw) |
| EN1-C22 | ผมขาวหวีเรียบ แว่นกรอบดำ เสื้อเชิ้ตรีดเรียบแต่กระดุมเม็ดที่สองหลุด มือสั่นเล็กน้อยเวลาพูดถึงเบอร์โทรศัพท์ | White hair combed flat, black-framed glasses, a pressed shirt with the second button missing. His hand trembles slightly when he speaks of the phone number. | เดิม (z4c-raw `en_face`) |
| EN1-C23 | สอนหนังสือเด็กโดยไม่เก็บค่าเล่าเรียนจากบ้านที่ยากจนสามสิบปี | Taught children for thirty years without charging tuition to poor families. | เดิม (z4c-raw) |
| EN1-C24 | อ้างว่าไม่เคยเชื่อคนแปลกหน้าทางโทรศัพท์เลยในชีวิต | Claims never to have believed a stranger on the phone in his whole life. | เดิม (z4c-raw) |
| EN1-C25 | ตามบัญชี โอนเงินบำนาญสี่แสนบาทออกจากบัญชีตัวเองในวันเดียว ไปยังบัญชีคนแปลกหน้าสามบัญชี | By the ledger, transferred four hundred thousand baht of pension savings out of his own account in a single day, to three accounts of strangers. | เดิม (z4c-raw) |
| EN1-C26 | ตามบรรทัดที่ถูกแก้ภายหลัง ปลอมเอกสารลายมือชื่อญาติเพื่อกู้เงินเพิ่ม | By a line altered afterward, forged a relative's signature on a document to borrow more money. | เดิม (z4c-raw) |

## บันทึกสอบสวน

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-L01 | ผมคืนเขาไปหมดแล้วนะครับ | I already gave it all back, you know. | ใหม่ |
| EN1-L02 | หม่อมฉันรู้ว่าหม่อมฉันผิดเจ้าค่ะ จะให้ผิดมากหรือน้อย หม่อมฉันขอฟังจากท่าน | I know I did wrong, my lord. As for how great a wrong, I would hear it from you. | ใหม่ |
| EN1-L03 | นางนิ่งไปนาน แล้วพูดเบา ๆ ว่า "...หม่อมฉันเสียดายเรือนหลังนั้นอยู่บ้างเจ้าค่ะ ท่านถามตรง ๆ หม่อมฉันก็ไม่กล้าโกหก" | She is silent a long while, then says softly, "...Part of me hated to give up that house, my lord. You ask me directly, so I dare not lie." | ใหม่ |
| EN1-L04 | ข้าไม่ได้มาขอให้ใครช่วยหรอกท่าน แต่ข้ายังไม่ได้ลาฝูงเลย ข้านอนหลับอยู่หลังม่านน้ำแท้ ๆ | I did not come to ask for anyone's help, my lord. But I never said goodbye to my troop. I was only asleep behind the waterfall. | ใหม่ · ตรง K11 |
| EN1-L05 | ↳ เขาถอนหายใจเบา ๆ แล้วพูดเรื่องเดิมซ้ำด้วยน้ำเสียงราบเรียบ | ↳ A soft sigh, and the same words again in an even voice. | ใหม่ · เลี่ยงเพศ เพราะบรรทัดนี้ใช้กับวิญญาณอื่นได้ |
| EN1-L06 | ฉันแค่ปกป้องหมู่บ้าน ไม่มีใครในนั้นต้องกลัวป่าอีกเพราะฉัน | I only protected the village. Because of me, no one there has to fear the forest anymore. | เดิม (z3d-raw) แก้สะกดอเมริกัน anymore |
| EN1-L07 | ...ฉันตั้งค่าหัวเอง ตัวที่หลงทางเข้ามาฉันก็ยังสั่งยิง เพราะทุกครั้งที่มองตาพวกมัน ฉันเห็นหมวกสีแดงของฉันอยู่ในนั้น | ...I set the bounty myself. Even the strays that wandered in, I still ordered shot, because every time I looked into their eyes I saw my red hood in them. | เดิม (z3d-raw) |
| EN1-L08 | ผมสอนเด็กมาทั้งชีวิตว่าอย่าเชื่อเสียงที่เร่งให้รีบ แต่คืนนั้นเสียงมันเหมือนลูกสาวผมไม่มีผิด | I taught children all my life not to trust a voice that hurries you. But that night the voice was exactly my daughter's. | เดิม (z4c-raw) |
| EN1-L09 | ท่านถามว่าเมื่อครู่ท่านบอกว่าโอนเงินเพราะเสียงลูกสาว ท่านเชื่อคนแปลกหน้าแล้ว ไม่ใช่หรือ เขานิ่งไป — มีแต่เสียงที่เหมือนคนที่ท่านรัก ที่เขาเชื่อ | You ask whether, since he said he transferred the money for his daughter's voice, he did believe a stranger after all. He goes still. It was only a voice like someone he loved, that he believed. | เดิม (z4c-raw) อ่านแล้วแข็ง ทางเลือกถ้าจะแก้: "You ask: he said he sent the money because of his daughter's voice, so didn't he believe a stranger after all? He goes still. All he believed was a voice like that of someone he loved." |

## บทคุย หัวข้อภารกิจ และบทพูดลอย

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-T01 | ข้าวสารที่ขาด | The Missing Rice | ใหม่ |
| EN1-T02 | ผมไม่ได้หลับสนิทมานานแล้วครับ ไม่ได้พูดเล่นนะ เพราะเรื่องที่จะเล่านี่แหละ | I haven't slept soundly in a long time. No joke. It's because of what I'm about to tell you. | ใหม่ |
| EN1-T03 | ตรวนที่ไม่ได้ตีเอง | Shackles Forged by Another | ใหม่ |
| EN1-T04 | ท่านมาจริง ๆ ข้าตีตรวนตามหมายมาสามสิบปี ไม่เคยถามชื่อคนที่ถูกล่าม ลูกมือของข้าเคยถูกสั่งให้ตีตรวนใส่คนที่ใคร ๆ ก็รู้ว่าไม่ผิด เขารู้ว่าคนนั้นไม่ผิด แต่ก็เงียบ | You really came. For thirty years I've forged shackles by warrant and never asked a prisoner's name. My apprentice was once ordered to shackle someone everyone knew was innocent. He knew it too, and he kept quiet. | ใหม่ |
| EN1-T05 | ไฟที่ไม่มีใครขอโทษ | The Fire No One Apologized For | ใหม่ |
| EN1-T06 | ผมไม่ได้ตั้งใจให้น้องเอาอย่างครับ ตอนนั้นผมก่อไฟแรงเกินจนโรงนาข้างบ้านลุกทั้งหลัง แต่ไม่มีใครเอาผิดผม น้องเลยคิดว่าไฟไม่มีโทษ | I never meant for my brother to copy me. Back then I built a fire so big that the neighbor's whole barn went up, but no one held me to account. So he figured there's no punishment for fire. | ใหม่ |
| EN1-B01 | อย่าใส่แรงเกินนะท่าน เดี๋ยวมันไม่จำ มันแค่เกลียด | Too hard, and all they learn is hate. | ใหม่ · ตัดคำเรียก ท่าน ให้พอช่อง |
| EN1-B02 | สมัยก่อนคิวยาวกว่านี้สามเท่า | Back then, the line was triple this. | ใหม่ |
| EN1-B03 | ดิฉันไม่ออกหมายให้ถ้าเอกสารไม่ครบค่ะ | No complete file, no warrant. | ใหม่ |

## ชื่อวิญญาณ

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-S01 | เจ้าของกิจการ | Business Owner | ใหม่ |
| EN1-S02 | นางวันทอง | Wanthong | เดิม (talk-cast) |
| EN1-S03 | ลิงเฒ่าแห่งเขาฮวยก๊วย | Flower-Fruit Old Ape | ใหม่ · เกมเรียกเขานี้ว่า the Mountain of Flowers and Fruit |
| EN1-S04 | หญิงชราผู้ถูกเรียกว่าหนูน้อยหมวกแดง | Old Little Red Riding Hood | ใหม่ · `en_name` ในโค้ดยาวเกินป้าย |
| EN1-S05 | ครูเกษียณผู้ถูกเขียนบัญชีทับ | Teacher With the Altered Ledger | ใหม่ · `en_name` ในโค้ดยาวเกินป้าย |
| EN1-S06 | คนงาน | Worker | เดิม (talk-cast) |
| EN1-S07 | อดีตข้าราชการ | Former Official | ใหม่ |
| EN1-S08 | เสมียน | Clerk | ใหม่ |
| EN1-S09 | ผู้บริหาร | Executive | ใหม่ |
| EN1-S10 | หญิงชรา | Old Woman | ใหม่ |

## ชื่อตัวละคร ยมทูต บอส ศัตรู

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-N01 | ยามา | Yama | เดิม |
| EN1-N02 | ลิงเฒ่าแห่งเขาฮวยก๊วย | Flower-Fruit Old Ape | ซ้ำ S03 |
| EN1-N03 | ทัณฑ์ | Taan | เดิม |
| EN1-N04 | เพลิง | Plerng | เดิม แก้สะกดจาก Pleng ตามใบงาน |
| EN1-N05 | บุญ | Boon | เดิม |
| EN1-N06 | ดำ | Dam | เดิม |
| EN1-N07 | นิรา | Nira | เดิม |
| EN1-N08 | กานต์ | Kan | เดิม |
| EN1-N09 | โกคุ | Goku | เดิม |
| EN1-N10 | คุโร | Kuro | เดิม |
| EN1-N11 | โพเอน่า | Poena | เดิม |
| EN1-N12 | อ็อกเนียน | Ognien | เดิม |
| EN1-N13 | เกรซ | Grace | เดิม |
| EN1-N14 | นัวร์ | Noir | เดิม |
| EN1-N15 | ซิบิล | Sibyl | เดิม |
| EN1-N16 | ซิสอ็อป | Sysop | เดิม |
| EN1-N17 | เทอร์โบ | Turbo | เดิม |
| EN1-N18 | บัฟเฟอร์ | Buffer | เดิม |
| EN1-N19 | ดาร์กเน็ต | Darknet | เดิม |
| EN1-N20 | ไซเฟอร์ | Cipher | เดิม |
| EN1-N21 | ยมทัต | Yomathat | เดิม |
| EN1-N22 | เซเวอริน | Severin | เดิม |
| EN1-N23 | ยมบาทน้อย | Little Yama | เดิม |
| EN1-N24 | เหลียนกัง | Lian Gang | เดิม |
| EN1-N25 | กากิ | Gaki | ใหม่ · ตามชื่อไฟล์ mob-gaki (ผีหิวญี่ปุ่น) |
| EN1-N26 | โฮมุระ | Homura | เดิม |
| EN1-N27 | แม่ทัพปีศาจ | Demon General | ใหม่ |
| EN1-N28 | อาร์คอน-ศูนย์ | Archon-Zero | เดิม |

## หัวข้อศึก คำบรรยายบอส ชื่อท่า

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-F01 | บอสโซนสุวรรณภูมิ | Suvarnabhumi Zone Boss | ใหม่ |
| EN1-F02 | ยมราชพี่ใหญ่ · พี่ชายของยมบาทน้อย · ผู้ตรวจการสาขาสุวรรณภูมิ | Eldest Yama · Little Yama's big brother · Inspector, Suvarnabhumi Branch | ใหม่ |
| EN1-F03 | บอสโซนปัจฉิม | West Zone Boss | ใหม่ |
| EN1-F04 | บอสโซนบูรพา | East Zone Boss | ใหม่ |
| EN1-F05 | บอสนรกเครือข่าย | Cyberhell Boss | ใหม่ |
| EN1-F06 | จอมข้อมูลไซเบอร์ · ผู้ตรวจการระบบประจำนรกเครือข่าย | Cyber Data Overlord · System Inspector of Cyberhell | ใหม่ |
| EN1-F07 | ผีบุกเข้าโซน | Ghosts Storm the Zone | ใหม่ |
| EN1-F08 | บัญชาการประสานยมทูตพิพากษา | Team Judgment | เดิม (เสียง yama-en-team-name-A) สะกด Judgment |

## ชื่อห้อง โซน ระดับทัณฑ์

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-R01 | กระทะทองแดง | Cauldron | ใหม่ · ช่อง 13 ตัว ชื่อเต็ม Copper Cauldron (15) ใช้ในจุดที่กว้างพอ |
| EN1-R02 | ดงต้นงิ้ว | Silk-Cotton Grove | เดิม (BUILD_NAME_EN) |
| EN1-R03 | ป่าดาบอสิปัตตะ | Sword Forest | เดิม (BUILD_NAME_EN) |
| EN1-R04 | ลานตรากตรำ | Toil Yard | เดิม (BUILD_NAME_EN) |
| EN1-R05 | เพลิง | Plerng | ซ้ำ N04 |
| EN1-R06 | ว่ากล่าว | Reprimand | ใหม่ |
| EN1-R07 | เบา | Light | ใหม่ |
| EN1-R08 | ปานกลาง | Medium | ใหม่ |
| EN1-R09 | หนัก | Heavy | ใหม่ |
| EN1-R10 | มหันต์ | Extreme | ใหม่ |
| EN1-R11 | โซนบูรพา | The East | เดิม |
| EN1-R12 | โซนปัจฉิม | The West | เดิม |
| EN1-R13 | นรกเครือข่าย | Cyberhell | เดิม (ป้าย Trailer) · `nameEn` ใน data.js เขียน CyberHell ให้แสดงเป็น Cyberhell |
| EN1-R14 | ศาลาน้ำชา | Tea Pavilion | ใหม่ |

## ป้าย สถานะ ปุ่ม

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-U01 | มัวเมา | Intoxication | เดิม |
| EN1-U02 | ฉ้อโกง | Fraud | เดิม |
| EN1-U03 | ข้ออ้างของเขา — เลือกข้อที่ขัดกับสำนวน | Their claims — pick the one that contradicts the file | ใหม่ · ใช้กับวิญญาณทั้งชายหญิง |
| EN1-U04 | ผิดกาม | Sexual misconduct | เดิม |
| EN1-U05 | เบียดเบียน | Exploitation | เดิม |
| EN1-U06 | ฆ่า/ทำร้าย | Violence | เดิม |
| EN1-U07 | วจีทุจริต | Harmful speech | เดิม |
| EN1-U08 | ไม่ผูกกับสีวิญญาณ | Not tied to a soul color | ใหม่ |
| EN1-U09 | ว่าง | Idle | ใหม่ |
| EN1-U10 | วิญญาณสีแดง | Red souls | ใหม่ · ถ้าเจอสีม่วงนอก Trailer ใช้ Purple souls |
| EN1-U11 | วิญญาณสีเขียว | Green souls | ใหม่ |
| EN1-U12 | จัดทีมยมทูต | Manage reapers | ใหม่ |
| EN1-U13 | จัดทีม | Manage team | เดิม (team-hud.js) |
| EN1-U14 | ดูแลสำนวน | Files | ใหม่ |
| EN1-U15 | เฝ้าประตู | Gate duty | ใหม่ |
| EN1-U16 | ⚠ ท่าไม้ตาย | ⚠ Ultimate | ใหม่ |
| EN1-U17 | รับส่งวิญญาณ | Escort | ใหม่ |

## สองภาษาโดยตั้งใจ (โหมดอังกฤษเหลือครึ่งอังกฤษ)

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-Z01 | พัก / Pause | Pause | เดิม |
| EN1-Z02 | ฝึกความสามัคคี / Team rope jump | Team rope jump | เดิม |
| EN1-Z03 | กระโดด! / JUMP! | JUMP! | เดิม |
| EN1-Z04 | กระโดด / Jump | Jump | เดิม |
| EN1-Z05 | เตรียม / READY | READY | เดิม |
| EN1-Z06 | ลำดับถัดไป / Next | Next | เดิม |
| EN1-Z07 | ยามา / Yama | Yama | เดิม |

## แม่แบบประโยค

| id | ไทย | อังกฤษ | หมายเหตุ |
|---|---|---|---|
| EN1-P01 | "{คำปฏิเสธ}" — เรื่อง{ข้อกล่าวหา} | "{คำปฏิเสธ}" — Charge: {ข้อกล่าวหา} | ใหม่ |
| EN1-P02 | "{บุญ}" (เขาอ้างเอง ยังไม่มีใครยืนยัน) | "{บุญ}" (their own claim, not yet confirmed) | ใหม่ |
| EN1-P03 | นิราเปิดข้อเท็จจริงในสำนวน — {ข้อกล่าวหา} | Nira reveals from the file — {ข้อกล่าวหา} | ใหม่ |
| EN1-P04 | {ข้อความ} · บรรเทาโทษ | {ข้อความ} · Mitigating | ใหม่ |
| EN1-P05 | 📂 นิราเปิดรายการกรรมชั้นแรก — {ข้อกล่าวหา} | 📂 Nira opens the first karma entry — {ข้อกล่าวหา} | ใหม่ |
| EN1-P06 | {กรรม1} / {กรรม2} | {กรรม1} / {กรรม2} | ใหม่ · แปลเฉพาะชิ้นในตัวแปร (U01–U07) |
| EN1-P07 | โดดพร้อมกัน / In sync {a}/{b} · {s} s | In sync {a}/{b} · {s} s | เดิม (ครึ่งอังกฤษ) |
| EN1-P08 | ข้า{name} คุมทัณฑ์หนักที่นี่มานาน อย่าเพิ่งมาสอนข้า | I'm {name}. I've run heavy punishments here for ages, so don't go teaching me yet. | ใหม่ |
| EN1-P09 | รอบ {n} / Turn | Turn {n} | เดิม (ครึ่งอังกฤษ) |
| EN1-P10 | กำลังใจ {n} / {max} | Morale {n} / {max} | ใหม่ |
| EN1-P11 | {ชื่อศัตรู} {i}/{n} | {ชื่อศัตรู} {i}/{n} | ไม่แปล · เลขต่อท้ายชื่อ ชื่อแปลที่แถว N |
| EN1-P12 | กำลังใจ {n} · ฝึก {lv} | Morale {n} · Lv {lv} | ใหม่ · ย่อให้พอช่อง 20 |
| EN1-P13 | อีก {n} เทิร์นยามา | Yama turns left: {n} | ใหม่ · รูปนี้ไม่มีปัญหาเอกพจน์พหูพจน์ |
