# รายงาน Astra SD0 — สำรวจงานวาดใหม่เป็น SD ทั้ง 4 ตัวละคร

**วันที่ 15 ธันวาคม 2569 | AVEGEE main `630635ce` | สำรวจแบบอ่านอย่างเดียว**

ตรวจสอบจากไฟล์ภาพจริง ทะเบียนแอนิเมชัน โค้ดที่เรียกภาพ เทสต์ เอกสารส่งมอบ FA/PG1 และหลักฐานการผลิต Trailer V6b รวมถึงภาพประกอบทั้งสองภาพที่คุณเป้ส่งมา

## 1. สรุปสำหรับคุณเป้และ Claudy

**เสนอให้วาดร่างตัวละครใหม่ครบทั้ง 4 ตัว โดยเริ่ม SD1 จำนวน 4 atlas พร้อมภาพยืน แล้วให้คุณเป้ตรวจสไตล์ก่อนเดินหน้ารอบต่อไป**

| ตัวละคร | ภาพร่างเดี่ยว | Atlas เดิน | Atlas ต่อสู้ | เฟรมต่อสู้ | ภาพประกอบและ UI |
|---|---:|---:|---:|---:|---:|
| เหลียนกัง | 3 | 2 | 4 | 31 | 14 |
| เอียร์ลิน | 2 | 0 | 4 | 31 | 6 |
| ลูแปง (แพตช์) | 3 | 0 | 3 | 19 | 4 |
| กุมารทอง | 2 | 0 | 2 | 14 | 4 |
| **รวม** | **10** | **2** | **13** | **95** | **28** |

รวมบัญชีที่ระบุได้ **53 พาธภาพ** แบ่งเป็นร่างตัวละคร 25 พาธ และภาพประกอบ/ภาพฝังใน UI 28 พาธ ตัวเลขนี้รวมไฟล์ซ้ำและไฟล์เก่าที่พบ แต่ไม่นับสำเนาภาพตรวจงานใน `docs/` และ `output/` เป็นงานวาดเพิ่ม

### ข้อค้นพบสำคัญ

1. **เหลียนกัง เอียร์ลิน และลูแปงใช้แผ่นต่อสู้ร่วมกันทั้งตอนเป็นศัตรูและตอนถูกอัญเชิญ** วาดใหม่ครั้งเดียวครอบคลุมทั้งสองฝั่ง
2. กุมารทองใช้แผ่นเฉพาะตัวจาก PG1 ทั้ง `attack` และ `guard` ต้องวาดใหม่ทั้งคู่ แม้เพิ่งทำเสร็จ
3. ภาพในช่องติดตั้งวีรชนของกระเป๋าตะเกียงใช้ภาพเต็มตัว `art.battle` จึงเปลี่ยนตามภาพยืน ส่วนรายการเลือกใช้ `art.icon` แยกต่างหาก
4. ลูแปงมี **ร่างปลอมเป็นคนงาน** ที่ต้องเปลี่ยนด้วย และชื่อที่แสดงในเกมปัจจุบันคือ **แพตช์ / Patch** แต่คีย์กับชื่อไฟล์ยังเป็น `lupin`
5. Trailer V6b ต้องถ่ายใหม่อย่างน้อย 3 ช็อตในฉบับเต็ม และ 1 ช็อตในฉบับสั้น ทั้ง TH/EN
6. งานแก้สัดส่วน SD กับงานปรับความสูงที่เห็นในสนามควรแยกการตัดสินใจ เพราะมีการคำนวณขนาดและระยะโจมตีอยู่แล้ว

---

# 2. บัญชีภาพร่างตัวละครที่ต้องเปลี่ยนเป็น SD

พาธทั้งหมดในส่วนนี้อ้างจากราก

`/Users/agapae/agapae-work/AVEGEE/`

### วิธีอ่านค่าที่วัด

- **BH** หมายถึง `bodyHeight` ที่ลงทะเบียนในเกม
- **Anchor** คือจุดยึดเท้าในเซลล์ หน่วยเป็นพิกเซล
- ภาพเดี่ยวไม่มี BH ใน manifest จึงรายงานความสูงของพิกเซลที่ `alpha > 40` เพิ่มให้ ตามวิธีวัดของ `src/battle-scale.js:18–43`
- สำหรับภาพยืนบนแผนที่ จุดยึดที่ระบุเป็นจุดวาดกึ่งกลางล่างของภาพตาม renderer โดยภาพในสนามต่อสู้จะวัดขอบโปร่งใสอีกครั้ง
- เลขเฟรมเริ่มจาก 0

## 2.1 เหลียนกัง — โซนบูรพา

### ภาพยืนและเดิน

| ID | พาธ | ขนาดภาพ / เฟรม | BH หรือความสูงที่วัด | Anchor | จุดใช้งาน |
|---|---|---|---|---|---|
| L01 | `img/Asia/zone-boss-asia.webp` | 512×512 · 1 | 511 px | 256,512 | แผนที่ ท่าเรือ บอส ศึกกลับมาปลดสะกด ภาพสำรองในสนาม |
| L02 | `img/Asia/Boss Zone2-asia.webp` | 512×512 · 1 | 511 px | 256,512 | สำเนาภาพบอสที่มีเทสต์บังคับให้ตรงกับ L01 |
| L03 | `img/summon/battle-liangang.webp` | 512×512 · 1 | 511 px | วัดกรอบภาพ | ยืนฝั่งเรา ช่องติดตั้งตะเกียง |
| L04 | `img/Asia/zone-boss-asia-walk-v1.webp` | 2760×700 · 4×1 เซลล์ 690×700 | 677–678 px | 345,700 | เดินด้านข้าง |
| L05 | `img/crew-walk-vertical/asia/zone-boss.webp` | 896×400 · 4×2 เซลล์ 224×200 | 187–190 px | 112,200 | เดินลงแถวบน เดินขึ้นแถวล่าง |

**หลักฐานโค้ด**

- [scene.js:711–728](src/scene.js#L711) วาดบอสเดินเข้ามาและยืนที่ท่าเรือ
- [crew-walk-assets.js:1242–1261](src/crew-walk-assets.js#L1242) กำหนดแผ่นเดินด้านข้าง 4 เฟรม
- [art.js:576–605](src/art.js#L576) และ [art.js:652–700](src/art.js#L652) กำหนดการวาด จุดเท้า และแถวเดินแนวตั้ง
- [game.js:3313–3327](src/game.js#L3313) ใช้ `sp:'zone-boss'`
- [signal-arc.js:37–46](src/signal-arc.js#L37) เหลียนกังที่ถูกสะกดกลับมาใช้ `zone-boss` และชุดสกิลเดิม
- [z2b-harbor.js:6–10](src/z2b-harbor.js#L6) ระบุภาพฝั่งอัญเชิญ

**ตรวจไฟล์จริงแล้ว** L01, L02 และ L03 มี SHA-1 ตรงกันทั้งสามไฟล์ คือ `16170fc90e82e9351e6659ac1e25acffbbe0e14e`

จึงผลิตภาพยืนหลักหนึ่งภาพแล้วส่งออกให้ครบสามพาธได้ โดยรักษาทิศและการพลิกภาพที่เกมใช้อยู่

### ชุดต่อสู้

คีย์หลัก `boss:asia:zone-boss`

| ID | พาธ | ขนาดเต็ม | กริด / เซลล์ | โหมดและเฟรม | BH | Anchor |
|---|---|---|---|---|---:|---|
| L06 | `img/boss-combat-v1/asia/zone-boss.webp` | 1152×2048 | 3×4 · 384×512 | idle 0–2, attack 3–8, hurt 9–11 | 335 | 192,484 |
| L07 | `img/boss-combat-v1/asia/zone-boss-group.webp` | 2560×1024 | 4×2 · 640×512 | group 0–7 | 335 | 320,484 |
| L08 | `img/boss-combat-v1/asia/zone-boss-heavy.webp` | 1536×1024 | 3×2 · 512×512 | heavy 0–5 | 335 | 256,484 |
| L09 | `img/boss-combat-v1/asia/zone-boss-ko.webp` | 2880×512 | 5×1 · 576×512 | ko 0–4 | 335 | 288,484 |

ทะเบียนจริง [manifest.json:1312](img/combat-animation-v1/manifest.json#L1312) และ [13214–13314](img/combat-animation-v1/manifest.json#L13214)

เมื่ออัญเชิญ เหลียนกังใช้ L06 สำหรับตีธรรมดา และ L07 สำหรับท่าตรวนกั้นแนว ส่วน L08 และ L09 เป็นท่าของฝั่งศัตรู

ข้อควรระวังเพิ่มเติมคือผู้ติดตามที่เดินทางต่อจากบูรพาเป็น **มูซาชิ** ตาม [boss-guides.js:74–87](src/boss-guides.js#L74) จึงไม่ต้องวาดชุดผู้ติดตามใหม่ให้เหลียนกัง

---

## 2.2 เอียร์ลิน — เทวดาผู้ตรวจหอกแห่งปัจฉิม

### ภาพยืนและการปรากฏบนแผนที่

| ID | พาธ | ขนาด / เฟรม | ความสูงที่วัด | Anchor | จุดใช้งาน |
|---|---|---|---:|---|---|
| E01 | `img/West/boss-tester-west.webp` | 512×512 · 1 | 512 px | 256,512 | ลงมาจากฟ้า ยืนรอทดสอบ ศัตรู ภาพคิวต่อสู้ |
| E02 | `img/summon/battle-eirlin.webp` | 512×512 · 1 | 512 px | วัดกรอบภาพ | ยืนฝั่งเราและช่องติดตั้งตะเกียง |

ทั้งสองภาพมีกรอบ alpha ตรงกัน แต่เนื้อไฟล์ต่างกัน จึงสามารถใช้ต้นแบบ SD เดียวกันได้ โดยส่งออกให้ครบสองพาธและตรวจทิศหันจริง

**ไม่พบแผ่นเดินเฉพาะของเอียร์ลิน** การลงมาจากฟ้าใช้ตำแหน่งเคลื่อนที่ของภาพยืนเดิม

หลักฐาน [deva-map.js:24–30](src/deva-map.js#L24), [scene.js:919–922](src/scene.js#L919), [data.js:2079–2081](src/data.js#L2079), [z3e-eirlin.js:8–10](src/z3e-eirlin.js#L8)

### ชุดต่อสู้

คีย์หลัก `boss:west:boss-tester`

| ID | พาธ | ขนาดเต็ม | กริด / เซลล์ | โหมดและเฟรม | BH | Anchor |
|---|---|---|---|---|---:|---|
| E03 | `img/boss-combat-v1/west/boss-tester.webp` | 1152×2048 | 3×4 · 384×512 | idle 0–2, attack 3–8, hurt 9–11 | 344 | 192,484 |
| E04 | `img/boss-combat-v1/west/boss-tester-group.webp` | 2048×1024 | 4×2 · 512×512 | group 0–7 | 344 | 256,484 |
| E05 | `img/boss-combat-v1/west/boss-tester-heavy.webp` | 1920×1024 | 3×2 · 640×512 | heavy 0–5 | 344 | 320,484 |
| E06 | `img/boss-combat-v1/west/boss-tester-ko.webp` | 2560×512 | 5×1 · 512×512 | ko 0–4 | 344 | 256,484 |

ทะเบียน [manifest.json:2194](img/combat-animation-v1/manifest.json#L2194) และ [13939–14039](img/combat-animation-v1/manifest.json#L13939)

เมื่ออัญเชิญ ใช้ E03 ตีธรรมดา และ E05 ท่าพิเศษหอก ส่วนฝนหอก E04 ใช้ฝั่งศัตรู

---

## 2.3 ลูแปง / แพตช์ — โซนนรกเครือข่าย

ชื่อที่ใช้แสดงจริงในปัจจุบันคือ `แพตช์ / Patch` ตาม [z4c-raw.js:601–606](src/z4c-raw.js#L601) ส่วนคีย์เควสต์และภาพยังใช้ `lupin` ทั้งหมด

### ภาพยืน

| ID | พาธ | ขนาด / เฟรม | ความสูงที่วัด | Anchor | จุดใช้งาน |
|---|---|---|---:|---|---|
| P01 | `img/z4-events/char-worker-lupin.webp` | 512×512 · 1 | 506 px | 256,512 | คนงานปลอมยืนข้างโรงอาหาร |
| P02 | `img/z4-events/char-lupin.webp` | 512×512 · 1 | 504 px | 256,512 | ร่างเปิดเผยตัวและศัตรูในเควสต์ |
| P03 | `img/summon/battle-lupin.webp` | 512×512 · 1 | 503 px | วัดกรอบภาพ | ร่างอัญเชิญถือหน้ากากและตั้งท่า |

สามภาพนี้เป็นคนละท่า ต้องจัดทำแยกกัน แต่ใช้ต้นแบบใบหน้าและสัดส่วนเดียวกัน

หลักฐาน [scene.js:739–743](src/scene.js#L739), [game.js:5540–5547](src/game.js#L5540), [z4f-lupin.js:10–31](src/z4f-lupin.js#L10), [data.js:2140–2144](src/data.js#L2140)

ไม่พบแผ่นเดินเฉพาะ ร่างคนงานใช้ `drawStandee` แบบยืนอยู่กับที่

### ชุดต่อสู้

คีย์หลัก `foe:char-lupin`

| ID | พาธ | ขนาดเต็ม | กริด / เซลล์ | โหมดและเฟรม | BH | Anchor |
|---|---|---|---|---|---:|---|
| P04 | `img/foe-combat-v1/char-lupin/attack.webp` | 2048×1024 | 4×2 · 512×512 | attack 0–5, hurt 6–7 | 400 | 256,484 |
| P05 | `img/foe-combat-v1/char-lupin/heavy.webp` | 1920×1024 | 3×2 · 640×512 | heavy 0–5 | 400 | 320,484 |
| P06 | `img/foe-combat-v1/char-lupin/ko.webp` | 3200×512 | 5×1 · 640×512 | ko 0–4 | 400 | 320,484 |

ทะเบียน [manifest.json:16765–16884](img/combat-animation-v1/manifest.json#L16765)

ข้อสำคัญคือ P04 มีสอง record ได้แก่ `foe:char-lupin:attack` และ `foe:char-lupin:hurt` ซึ่งอ้าง WebP เดียวกัน

ท่าพิเศษฝั่งอัญเชิญยืม **attack** ร่วมกับการโจมตีธรรมดา ส่วน `heavy` เป็นท่าขโมยจังหวะของฝั่งศัตรูตาม [z4f-lupin.js:22](src/z4f-lupin.js#L22)

---

## 2.4 กุมารทอง

### ภาพยืน

| ID | พาธ | ขนาด / เฟรม | ความสูงที่วัด | Anchor | จุดใช้งาน |
|---|---|---|---:|---|---|
| K01 | `img/summon/kuman-thong-battle.webp` | 512×512 · 1 | 498 px | วัดกรอบภาพ | ยืนฝั่งเรา ช่องติดตั้งตะเกียง |
| K02 | `img/summon/kuman-thong.webp` | 512×512 · 1 | 498 px | กึ่งกลางล่างหากนำไปใช้ | ภาพเต็มตัวเก่า ยังมีเทสต์ตรวจการมีอยู่ |

K02 มีท่ามือแตกต่างจาก K01 ไม่พบการเรียกตรงจาก `src/` ใน revision นี้ แต่ [t5-wanthong.test.mjs:91](tests/t5-wanthong.test.mjs#L91) ยังตรวจว่าต้องมีไฟล์อยู่

แนะนำทำ K02 ให้เป็น SD ด้วย เพื่อป้องกันการนำภาพเก่ากลับมาใช้ภายหลัง โดยจัดลำดับหลังภาพที่ใช้งานจริง

ไม่พบ NPC กุมารทองที่เดินบนแผนที่ หรือชุดต่อสู้ฝั่งศัตรูเฉพาะตัว

### ชุดต่อสู้ PG1

คีย์หลัก `summon:kumanthong`

| ID | พาธ | ขนาดเต็ม | กริด / เซลล์ | โหมดและเฟรม | BH | Anchor |
|---|---|---|---|---|---:|---|
| K03 | `img/summon-combat-v1/kumanthong/attack.webp` | 1536×1024 | 3×2 · 512×512 | attack 0–5 | 400 | 256,484 |
| K04 | `img/summon-combat-v1/kumanthong/guard.webp` | 2048×1024 | 4×2 · 512×512 | guard 0–7 | 400 | 256,484 |

ทะเบียน [manifest.json:19027–19097](img/combat-animation-v1/manifest.json#L19027)

หลักฐานเพิ่มเติม [PG1 pilot](docs/art-reviews/2026-12-14-pg1-pilot/README.md) และ [PG1 handoff](docs/handoffs/2026-12-14-pg1.md)

กุมารทองต้องรักษาความเป็นเด็กไว้ แม้จะปรับเป็น SD แล้ว และยังใช้สเกลตัวละครเด็ก `.80` ตามเดิมเป็นค่าเริ่มต้น

---

# 3. ภาพประกอบ การ์ด ไอคอน และภาพเนื้อเรื่อง

ภาพในส่วนนี้เป็นภาพนิ่งทั้งหมด **1 เฟรมต่อไฟล์ ไม่มี `bodyHeight` หรือจุดยึดเท้าใน combat manifest** ตัวเลขขนาดอ่านจากไฟล์จริง

ใช้สถานะดังนี้

- **เสนอคง** — คงงานภาพประกอบเดิมระหว่างทำ SD1–SD5
- **ถามคุณเป้** — เป็นภาพที่เห็นสัดส่วนเต็มตัวชัดและอาจอยู่ในความหมายของคำว่า “ทุกที่”
- **เก่า** — พบไฟล์และทางเรียกเดิม แต่มีเรื่องหรือภาพใหม่มารับหน้าที่แล้ว

## 3.1 เหลียนกัง — 14 พาธ

| พาธ | ขนาด | การปรากฏ / หลักฐาน | ข้อเสนอ |
|---|---|---|---|
| `img/Asia/Boss Zone2-asia-profile.webp` | 512×512 | ประกาศมาถึงและท่าเรือ `z2-events.js:126`, `z2b-harbor.js` | เสนอคง |
| `img/summon/icon-liangang.webp` | 512×512 | ไอคอนตะเกียง `lamp.js:72` | เสนอคง |
| `img/Asia/Boss Zone2-asia-cutscene.webp` | 1375×768 | การ์ดตุ้มตรวน `boss-skills-data.js:15,140–149`, `data.js:2167` | เสนอคง |
| `img/summon/cut-liangang-chain-line.webp` | 1672×941 | การ์ดท่าตรวนอัญเชิญ `z2b-harbor.js:9` | ถามคุณเป้ |
| `img/Asia/Intro-Boss-Zone2-asia.webp` | 1672×941 | เปิดศึก ชนะ แพ้ `z2-events.js:25,54` | ถามคุณเป้ |
| `img/z2-events/cut-lian-gift-asia.webp` | 1672×941 | มอบชุดและส่งมูซาชิ `z2b-harbor.js:48–85` | ถามคุณเป้ |
| `img/story-asia-01.webp` | 1672×941 | โจมตีทีเผลอ `story.js:37` | ถามคุณเป้ |
| `img/story-asia-02.webp` | 1672×941 | นิรารับการโจมตีแทน เห็นเหลียนกังด้านหลัง `story.js:38` | ถามคุณเป้ |
| `img/story-asia-04.webp` | 1672×941 | ยามาโจมตีกลับ `story.js:40` | ถามคุณเป้ |
| `img/z4-events/cut-asia-liangang-akura-return.webp` | 1672×941 | กลับมาปลดสะกด เปิดศึกคู่ `z4g-return.js:95–100` | ถามคุณเป้ |
| `img/z4-events/cut-asia-lucifer-eye-release.webp` | 1672×941 | ปลดสะกดสำเร็จ `z4g-return.js:101–105` | ถามคุณเป้ |
| `img/boss-guide/asia-welcome-v1.webp` | 1672×941 | ระบบผู้ติดตามเดิม `boss-guides.js:128–134` | เก่า |
| `img/boss-guide/asia-farewell-v2.webp` | 1672×941 | ฉากส่งข้ามด่านเดิม | เก่า |
| `img/boss-guide/asia-gift-v1.webp` | 1671×941 | มอบของเดิม | เก่า |

ภาพ profile กับ icon ของเหลียนกังมี SHA-1 ตรงกัน จึงสามารถใช้ภาพต้นแบบเดียวกันหากตัดสินใจเปลี่ยนในภายหลัง

สามภาพ `boss-guide/asia-*` ยังมีตัวสร้างพาธในระบบเดิม แต่เส้นเรื่องปัจจุบันมี `HARBOR_STORIES` และฉากอำลาของมูซาชิรับช่วงตาม [story.js:81](src/story.js#L81), [z2b-harbor.js](src/z2b-harbor.js) และ [z2b-cerberus.js:6–10](src/z2b-cerberus.js#L6) จึงควรตรวจการเข้าถึงจริงก่อนสั่งวาดสามภาพนี้

ตรวจภาพ `story-asia-03` และ `story-asia-05-v2` แล้วไม่เห็นเหลียนกัง จึงไม่นับเข้าคิว

## 3.2 เอียร์ลิน — 6 พาธ

| พาธ | ขนาด | การปรากฏ / หลักฐาน | ข้อเสนอ |
|---|---|---|---|
| `img/summon/icon-eirlin.webp` | 512×512 | ไอคอนและประกาศรับวีรชน `z3e-eirlin.js:10,29` | เสนอคง |
| `img/summon/cut-eirlin-spear-call.webp` | 1672×941 | การ์ดท่าพิเศษวีรชน `lamp.js:81` | ถามคุณเป้ |
| `img/deva-intro/deva-intro-west-v1.webp` | 1672×941 | ลงมาจากฟ้า เปิดศึก แพ้ ชนะหน้าแรก `story.js:11–13`, `z3e-eirlin.js:40–45` | ถามคุณเป้ |
| `img/z3-events/cut-eirlin-crate-west.webp` | 1672×941 | มอบลังหอกและฝากไฟ `z3e-eirlin.js:42` | ถามคุณเป้ |
| `img/z3-events/cut-eirlin-spearrain-west.webp` | 1672×941 | การ์ดฝนหอก `boss-skills-data.js:16,162–166` | ถามคุณเป้ |
| `img/West/boss-tester-west-cutscene-west.webp` | 512×512 | ทางเลือกภาพท่าไม้ตายเดิม `game.js:4942–4959` | ตรวจทางสำรอง |

ไฟล์สุดท้ายมีเนื้อภาพอยู่ช่วงล่างของแคนวาส โดยกรอบ alpha อยู่ที่ `[0,226,512,512]` หากวาดใหม่ต้องรักษาการจัดวางนี้จนกว่าจะตรวจตัวแสดงการ์ดจริง

ไม่พบไฟล์ `boss-tester-west-profile.webp` แยกต่างหาก ฝั่งศัตรูใช้ภาพยืนเป็นภาพประกอบคิวและภาพสำรองตาม [enemy-art.js:16–29](src/enemy-art.js#L16)

## 3.3 ลูแปง / แพตช์ — 4 พาธ

| พาธ | ขนาด | การปรากฏ / หลักฐาน | ข้อเสนอ |
|---|---|---|---|
| `img/z4-events/char-lupin-profile.webp` | 512×512 | ประกาศจบเควสต์ NQ-2 | เสนอคง |
| `img/z4-events/cut-lupin-catch.webp` | 1672×941 | ถูกจับและชนะเควสต์ ใช้ซ้ำหลายหน้า | ถามคุณเป้ |
| `img/summon/icon-lupin.webp` | 512×512 | ไอคอนตะเกียงและ NU-1 | เสนอคง |
| `img/summon/cut-lupin-mask-beat.webp` | 1672×941 | การ์ดหน้ากากพลิกจังหวะ | ถามคุณเป้ |

ระบุพาธและการใช้ครบใน [z4f-lupin.js:10–31](src/z4f-lupin.js#L10) และ [lamp.js:93](src/lamp.js#L93)

## 3.4 กุมารทอง — 4 พาธ

| พาธ | ขนาด | การปรากฏ / หลักฐาน | ข้อเสนอ |
|---|---|---|---|
| `img/summon/kuman-thong-icon.webp` | 512×512 | ไอคอนวีรชน `lamp.js:62` | เสนอคง |
| `img/summon/cut-kuman-golden-aegis.webp` | 1672×941 | การ์ดแสงทองคุ้มกาย `lamp.js:62` | ถามคุณเป้ |
| `img/z1-events/cut-khunphaen-gift-th.webp` | 1672×941 | ขุนแผนมอบกุมารทอง `z1-wanthong.js:15` | ถามคุณเป้ |
| `img/guide/guide-summon.webp` | 424×428 | ภาพหน้าจอคู่มือ มีไอคอนกุมารทองฝังในภาพ `guide-pages.js:114` | ถ่ายใหม่หากเปลี่ยนไอคอน |

ภาพ `cut-khunphaen-gift-th.webp` ควรให้คุณเป้เห็นก่อนเป็นพิเศษ เพราะขุนแผนกับยามาเป็นตัวสั้นหัวโตอยู่แล้ว แต่กุมารทองมีสัดส่วนแตกต่างกันอย่างเห็นได้ชัดในภาพเดียวกัน

---

## 3.5 ข้อเสนอเรื่องขอบเขตภาพประกอบ

จากการเปิดภาพเทียบจริง ภาพแต่ละหมวดมีแนวทางต่างกัน

| หมวด | ภาพตัวอย่างเทียบ | ข้อวินิจฉัย |
|---|---|---|
| ร่างในเกม | `hero-yama.webp`, `crew-nira.webp`, `battle-musashi.webp` | ต้องเปลี่ยนเป็น SD ให้ครบ |
| ไอคอน | `icon-hanuman.webp`, `icon-wukong.webp`, `icon-musashi.webp`, `icon-yomathat.webp` | มีทั้งภาพใบหน้า SD และเต็มตัว ใช้รูปแบบผสม |
| Portrait | `crew-nira-profile.webp`, `char-musashi-asia-profile.webp`, ภาพ profile ของบอสแต่ละโซน | การครอปและรายละเอียดต่างจาก sprite |
| การ์ดท่าพิเศษ | `cut-hanuman-beyond-clouds.webp`, `cut-musashi-two-blades.webp`, `cut-wukong-strand-barrage.webp` | มีทั้ง SD และสัดส่วนยาวขึ้นเพื่อรับท่าทางแบบภาพประกอบ |
| ฉากเนื้อเรื่อง | `story-asia-01.webp`, `cut-lian-gift-asia.webp`, `cut-khunphaen-gift-th.webp` | ตัวละครร่วมฉากจำนวนมากเป็น SD อยู่แล้ว ควรพิจารณาทีละภาพ |

**ข้อเสนอให้ Claudy ถามคุณเป้ก่อนปิดขอบเขต**

> พี่เป้คะ คำว่า “ทุกที่ที่ปรากฏตัว” ให้เปลี่ยนเฉพาะตัวที่เดิน ยืน และขยับในเกม รวมร่างในตะเกียง หรือให้เปลี่ยนภาพวาดเนื้อเรื่อง การ์ดท่าไม้ตาย และรูปโปรไฟล์ด้วยคะ? บางหมวดของตัวละครอื่นใช้ภาพประกอบสัดส่วนปกติอยู่แล้วค่ะ

ระหว่างรอคำตอบ สามารถเริ่ม SD1 ได้ เพราะร่างในเกมอยู่ในขอบเขตแน่นอน

### ภาพที่ตรวจแล้วเสนอไม่รวม

- `img/leader-asia-possessed.webp` และ `img/Asia/hero-boss-asia.webp` เป็นหัวหน้าบูรพา จ้าวเหวิน
- `img/story-sig/story-signal-asia-01.webp` และ `-02.webp` เป็นอากุระ
- `img/summon/cut-lamp-summon-{th,asia,west,cyberhell}.webp` เป็นยามาถือตะเกียง
- `img/ui/item-magic-lamp.webp`, `item-magic-lamp-lit.webp`, `cmd-summon.webp` เป็นภาพอุปกรณ์
- ภาพ `hero-yama-*-valkyrie-spear-cutscene.webp` เป็นยามาใช้ท่าหอก
- `img/weapons/weapon-cutscene-chain.webp` เป็นฉากอากุระ
- ภาพประวัติตัวละครใน [ui.js:3611–3615](src/ui.js#L3611) เป็นการ์ดข้อความ ไม่มีภาพแยก

---

# 4. สเปก SD อ้างอิงจากภาพจริง

## 4.1 วิธีวัด

เปิดภาพยืนและแยกเซลล์ท่าโจมตีจริงมาเทียบด้วยเส้นวัดในหน่วยความจำ โดยใช้ความสูงตั้งแต่ส่วนหลักของศีรษะถึงฝ่าเท้า หารด้วยความสูงจากส่วนหลักของศีรษะถึงคาง

พยายามแยกยอดมงกุฎ มวยผม หูยาว ปลายไฟ และอาวุธออกจากการประมาณรูปทรงศีรษะ

ค่าต่อไปนี้เป็น **ค่าประมาณจากจุดกายวิภาคที่อ่านด้วยสายตา** ความคลาดเคลื่อนประมาณ ±0.2–0.4 หัว โดยเฉพาะท่าก้มตัวและตัวละครที่มีเครื่องศีรษะขนาดใหญ่ ส่วนขนาด atlas และ alpha ที่รายงานก่อนหน้าเป็นค่าที่อ่านหรือคำนวณจากไฟล์โดยตรง

## 4.2 ผลวัดตัวละครอ้างอิง

หน่วยในตารางเป็นจำนวนหัวต่อความสูงทั้งตัว ยิ่งตัวเลขน้อยยิ่งมีลักษณะ SD ชัด

| ตัวละคร | ภาพยืนโดยประมาณ | ท่าโจมตีโดยประมาณ | ภาพอ้างอิง |
|---|---:|---:|---|
| ยามา | 2.3–2.5 | 2.2–2.5 | `img/hero-yama.webp`, `img/yama-sword-v3/hero-yama-th-sword.webp` เฟรม 0 |
| นิรา | 2.2–2.4 | 2.1–2.3 | `img/crew-nira.webp`, `img/nira-combat/nira-th-sheet-v2.webp` แถว attack ช่องแรก |
| ทัณฑ์ | 2.4–2.7 | 2.3–2.6 | `img/crew-taan.webp`, `img/crew-combat-v1/th/taan.webp` |
| เพลิง | 2.2–2.5 | 2.2–2.5 | `img/crew-plerng.webp`, `img/crew-combat-v1/th/plerng.webp` |
| กานต์ | 2.0–2.3 | 2.0–2.3 | `img/crew-kan.webp`, `img/crew-combat-v1/th/kan.webp` |
| บุญ | 2.1–2.3 | 2.1–2.4 | `img/crew-boon.webp`, `img/crew-combat-v1/th/boon.webp` |
| ดำ | 2.1–2.4 | 2.1–2.4 | `img/crew-dam.webp`, `img/crew-combat-v1/th/dam.webp` |
| หนุมาน | 3.7–4.2 | 3.1–3.6 | `img/summon/battle-hanuman.webp`, `img/foe-combat-v1/boss-hanuman-th/attack.webp` |
| หงอคง | 2.8–3.2 | 2.8–3.2 | `img/summon/battle-wukong.webp`, `img/foe-combat-v1/boss-wukong-asia/attack.webp` |
| มูซาชิ | 2.8–3.1 | 2.8–3.1 | `img/summon/battle-musashi.webp`, `img/foe-combat-v1/char-musashi-asia/attack.webp` |
| ยมทัต | 2.8–3.2 | 2.7–3.1 | `img/zone-boss.webp`, `img/boss-combat-v1/th/zone-boss-v2.webp` เฟรม 3 |

### ข้อสังเกต

ภาพอ้างอิงของ AVEGEE มีระดับความเป็น SD หลายแบบอยู่แล้ว

- ยามา นิรา และยมทูตอยู่ในกลุ่ม SD ชัด
- มูซาชิ หงอคง และยมทัตอยู่ในกลุ่ม SD ผู้ใหญ่
- หนุมานมีสัดส่วนยาวกว่าเพื่อน โดยเฉพาะภาพยืน จึงเหมาะเป็นต้นแบบความละเอียดและท่าทางมากกว่าต้นแบบขนาดศีรษะ

## 4.3 สัดส่วนของ 4 ตัวปัจจุบัน

| ตัวละคร | ค่าประมาณจากร่างยืน | ปัญหาที่เห็น |
|---|---:|---|
| เหลียนกัง | 3.7–4.2 หัว | ช่วงขายาว ศีรษะส่วนใบหน้าเล็กเมื่อเทียบเกราะ |
| เอียร์ลิน | 4.1–4.6 หัว | ลำตัวและขายาว หอกและโล่ดึงสายตาจากใบหน้า |
| ลูแปง | 5.0–5.6 หัว | สัดส่วนผู้ใหญ่ค่อนข้างสมจริง ขาและแขนยาว |
| กุมารทอง | 4.5–5.1 หัว | เป็นเด็กสัดส่วนสมจริง ศีรษะเล็กเมื่อยืนข้างยามา |

## 4.4 สเปก SD ที่เสนอสำหรับอนุมัติ

| ตัวละคร | เป้าหมายความสูง | สัดส่วนหัวต่อความสูง | ต้นแบบหลัก |
|---|---:|---:|---|
| เหลียนกัง | 2.7–2.9 หัว | 34–37% | ยมทัต + ทัณฑ์ |
| เอียร์ลิน | 2.6–2.8 หัว | 36–38% | นิรา + มูซาชิ |
| ลูแปง | 2.7–2.9 หัว | 34–37% | มูซาชิ + กานต์ |
| กุมารทอง | 2.2–2.4 หัว | 42–45% | ยามา + บุญ |

**แนวทางวาดร่วม**

- ขยายศีรษะและดวงตาให้เห็นอารมณ์ชัดที่ขนาดแสดงผลจริง
- ลดความยาวต้นขา หน้าแข้ง และช่วงเอว
- รักษาความกว้างไหล่ให้เหมาะกับบทบาทของแต่ละตัว
- มือ เท้า และอุปกรณ์สำคัญต้องอ่านออกเมื่อย่อภาพ
- ใช้เส้นขอบเข้มและการลงเงาแบบงานตัวละครในเกมเดิม
- รักษาความเป็นผู้ใหญ่ของสามตัวแรก และความเป็นเด็กของกุมารทอง
- วาดโครงร่างใหม่ทั้งหมด หลีกเลี่ยงการบีบความสูงของภาพเดิมจนใบหน้าและอุปกรณ์เสียทรง

---

# 5. โครงสร้างระบบที่ต้องรักษา

## 5.1 แผ่นภาพที่ใช้ร่วมกัน

จาก [summon-motion.js:8–25](src/summon-motion.js#L8), [ui.js:5442–5449](src/ui.js#L5442) และ [foe-combat.js:28–66](src/foe-combat.js#L28)

| ตัวละคร | ศัตรู | อัญเชิญตีธรรมดา | อัญเชิญใช้ท่าพิเศษ | ทิศของ atlas ตอนอัญเชิญ |
|---|---|---|---|---|
| เหลียนกัง | idle/attack/hurt/group/heavy/ko | attack | group | `face:-1` |
| เอียร์ลิน | idle/attack/hurt/group/heavy/ko | attack | heavy | `face:-1` |
| ลูแปง | attack/hurt/heavy/ko | attack | attack | `face:-1` |
| กุมารทอง | ไม่มี | attack | guard | `face:1` |

ดังนั้น 13 atlas รองรับ 14 records และ 18 รายการโหมดในทะเบียน

**ไม่ต้องเพิ่มชุด summon ใหม่ให้สามตัวแรก** และไม่ต้องสร้าง `idle`, `hurt`, `ko` ให้กุมารทองเพิ่มภายใต้ขอบเขตงานเปลี่ยนสไตล์ครั้งนี้

## 5.2 Timing ที่ต้องเก็บเดิม

| โหมด | เวลาแต่ละเฟรม (ms) | เฟรมสำคัญ |
|---|---|---|
| Boss idle | 1050, 430, 130 | วนซ้ำ |
| Boss attack | 100, 110, 100, 130, 100, 140 | ช่องโจมตีลำดับ 3 เริ่ม 310 ms |
| Boss hurt | 100, 140, 200 | 3 เฟรม |
| Lupin / Kuman attack | 100, 90, 100, 120, 100, 140 | ช่อง 3 เริ่ม 290 ms |
| Lupin hurt | 160, 260 | ช่อง 6–7 ใน P04 |
| Group | 120, 120, 110, 120, 140, 120, 110, 120 | contact 4 ที่ 470 ms |
| Heavy | 140, 140, 110, 130, 110, 150 | contact 3 ที่ 390 ms |
| KO | 70, 70, 80, 80, 1000 | ลงนอนช่อง 4 ที่ 300 ms แล้วค้าง |
| Kuman guard | 100, 100, 120, 100, 130, 280, 110, 140 | กางมือช่อง 4 ที่ 420 ms |

จังหวะที่ไม่มี `contact` กำกับในทะเบียน ใช้กฎของ [battle-fx-map.js:145–148](src/battle-fx-map.js#L145) หรือกฎเฉพาะของผู้เรียก จึงไม่ควรเพิ่มค่า contact ใหม่โดยอัตโนมัติ

## 5.3 ผลการวัดความสูงจริงของ atlas เดิม

ตรวจพิกเซล `alpha > 40` ของทุกช่องในแผ่นต่อสู้ 13 แผ่น รวม 95 ช่อง

| ตัวละคร | BH | idle | attack | พิเศษ | KO เฟรมท้าย |
|---|---:|---|---|---|---:|
| เหลียนกัง | 335 | 335–337 | 267–335 | group 295–374, heavy 287–377 | 134 |
| เอียร์ลิน | 344 | 337–344 | 226–331 | group 285–405, heavy 273–370 | 116 |
| ลูแปง | 400 | ภาพเดี่ยว | 364–400 | heavy 358–401 | 114 |
| กุมารทอง | 400 | ภาพเดี่ยว | 397–400 | guard 400–401 | — |

ตัวเลขระหว่างท่าที่ต่างกันมีทั้งผลจากการก้มตัว การย่อเข่า การเหวี่ยงอุปกรณ์ และการนอนล้ม จึงใช้กรอบ alpha ทั้งภาพอย่างเดียวตัดสินว่าร่างหดหรือขยายไม่ได้

**เกณฑ์ที่เสนอ** ให้ตรวจขนาดศีรษะ ความกว้างไหล่ และความยาวท่อนแขนในท่าที่มีมุมใกล้เคียงกันเพิ่มเติม โดยตั้งเป้าความต่างไม่เกินประมาณ 5% สำหรับท่าพร้อมและท่าคืนสู่จุดยืน พร้อมคง BH เดิมตลอดชุด

---

# 6. คิวงาน Codex ที่เสนอ

## 6.1 คิวหลัก — ร่างตัวละคร

| รอบ | งาน | Atlas | ภาพเดี่ยวที่ส่งออก | เฟรม atlas |
|---|---|---:|---:|---:|
| **SD1 Pilot** | L06, E03, P04, K03 พร้อมภาพยืน L01–03, E01–02, P02–03, K01 | 4 | 8 พาธ | 38 |
| **SD2** | L07, L08, E04, E05 ท่าพิเศษบอสบูรพาและเอียร์ลิน | 4 | — | 28 |
| **SD3** | L09, E06, P05, P06 ท่าล้มและท่าหนักลูแปง | 4 | — | 21 |
| **SD4** | K04, L04, L05 พร้อมร่างปลอม P01 และภาพเก่า K02 | 3 | 2 พาธ | 20 |
| **SD5 Integration** | ตรวจการใช้ภาพร่วม สเกล ระยะ ทิศ Cache และถ่ายหลักฐาน | 0 | — | — |
| **รวม** | ครบร่างตัวละครทั้งหมด | **15** | **10 พาธ** | **107** |

107 เฟรมประกอบด้วย 95 เฟรมต่อสู้ และ 12 เฟรมเดิน

**จุดหยุดเพื่ออนุมัติอยู่หลัง SD1** เนื่องจากถ้าคุณเป้ต้องการหัวใหญ่ขึ้นหรือขาสั้นลงอีก การแก้ต้นแบบในรอบนี้จะลดจำนวนแผ่นที่ต้องทำซ้ำ

แม้ SD1 มี 8 พาธภาพเดี่ยว แต่มีภาพยืนหลัก 5 แบบ ได้แก่ เหลียนกัง เอียร์ลิน ลูแปงสองท่า และกุมารทอง อีกสามพาธเป็นการส่งออกซ้ำจากต้นแบบที่เหมาะสม

## 6.2 คิวสำรองหากคุณเป้ให้เปลี่ยนภาพประกอบด้วย

รอบเหล่านี้แยกจาก SD1–SD5

| รอบ | ภาพที่เสนอ | จำนวนไฟล์ |
|---|---|---:|
| SD6 | ภาพประกอบเหลียนกัง Intro, Gift, Story Asia 01, 02, 04 | 5 |
| SD7 | เหลียนกังกลับมาสองภาพ การ์ดบอส การ์ดอัญเชิญ | 4 |
| SD8 | เอียร์ลิน Intro, Crate, Spear Rain, Spear Call, การ์ดเดิม | 5 |
| SD9 | ลูแปง Catch, Mask Beat และกุมารทอง Gift, Golden Aegis | 4 |
| SD10 | ไอคอนอัญเชิญทั้งสี่ และ profile เหลียนกังที่ใช้ภาพเดียวกับไอคอน | 5 |
| SD11 | Profile ลูแปง ภาพคู่มือ และภาพ boss-guide เก่าสามภาพหากยังจำเป็น | 5 |
| **รวมสูงสุด** | | **28** |

รอบ SD11 ภาพคู่มือควรถ่ายจาก UI ใหม่เมื่อแก้ภาพต้นทางแล้ว

---

# 7. ผลกระทบทางเทคนิคและบทเรียนจาก FA/PG1

## 7.1 ขนาดในสนามอาจยังดูเล็กหลังเปลี่ยน SD

หลักฐาน [character-scale.js](src/character-scale.js) กำหนดไว้ว่า

| ตัวละคร/บทบาท | สเกลก่อน fit หรือ boost |
|---|---:|
| ยามา | 0.80 |
| นิรา | 0.95 และ battle trim 0.90 |
| ผู้ใหญ่อัญเชิญทั่วไป | 1.00 |
| กุมารทอง | 0.80 |
| ผู้ติดตามยมทัต | boost 1.30 |
| หนุมานอัญเชิญ | boost 1.78 |
| ริวจินอัญเชิญ | boost 2.00 |

ส่วน [battle-foe-size.js:10–20,48–65](src/battle-foe-size.js#L10) กำหนดเหลียนกังและเอียร์ลินฝั่งศัตรูเป็นขั้น `bigBoss` 1.85 ขณะที่ `char-lupin` อยู่ในกลุ่ม `char-*` ระดับ 1.00

ด้วยเหตุนี้ ตัวละครเดียวกันจึงมีความสูงในสนามต่างกันตามบทบาทได้

**ข้อเสนอ:** SD1 ควรรักษาสเกลเดิมก่อน แล้วส่งภาพเทียบที่ขนาดแสดงผลจริงให้คุณเป้พิจารณาเรื่องความสูงอีกครั้ง เพื่อแยกผลของการเปลี่ยนสัดส่วนออกจากผลของการขยายตัวละคร

## 7.2 ท่าตีธรรมดาและท่าพิเศษใช้ทางแสดงผลต่างกัน

- การตีธรรมดาของวีรชนผ่าน DOM atlas ใน `ui.js:5442–5449`
- ท่าพิเศษใช้ canvas ผ่าน `summon-motion.js`
- ระบบคำนวณสเกลจากความสูงที่ต้องการหารด้วย `bodyHeight` ตาม [combat-sprites.js:64–67,128–143](src/combat-sprites.js#L64)

หากวาดตัวใหม่ในแผ่นสูงเพียง 300 px แต่คง BH 400 ตัวละครจะเหลือประมาณ 75% ของขนาดที่ควรเห็น

จึงต้องตรวจอย่างน้อย 5 จังหวะต่อหนึ่งตัว ได้แก่ ยืน เตรียมโจมตี กระทบ คืนท่า และยืนหลังจบการกระทำ

## 7.3 ระยะพุ่งมีค่าคงที่ที่อิงพิกเซลภาพเก่า

[battle-dash.js:17–29](src/battle-dash.js#L17) มีค่าความกว้างสูงสุดเทียบ BH ที่ใช้หยุดตัวละครก่อนชนศัตรู

| ตัวละคร | `SUMMON_REACH` ปัจจุบัน | ค่าที่วัดซ้ำจาก atlas |
|---|---:|---:|
| เหลียนกัง | .559 | .5582 |
| เอียร์ลิน | .503 | .5029 |
| ลูแปง | .580 | .5800 |
| กุมารทอง | .388 | .3875 |

ค่าที่วัดซ้ำสอดคล้องกับค่าที่ลงทะเบียนประมาณไว้

เหลียนกังยังมี

- `FOE_REACH['zone-boss-asia'] = 136/335`
- `KO_REACH['zone-boss-asia'] = 259/335`

หาก SD ใหม่ทำให้ตัวกว้างขึ้น ยื่นอุปกรณ์ไกลขึ้น หรือล้มนอนต่างตำแหน่ง ค่าเหล่านี้อาจต้องแก้ แม้ frame และ anchor จะเหมือนเดิมทุกประการ

**กำหนด SD1 ให้รักษาขอบเขตการเอื้อมเดิมเท่าที่ทำได้** หากทำแล้วท่าทางเสีย ให้รายงานค่าที่วัดใหม่เพื่อแก้ `battle-dash.js` ใน SD5

## 7.4 สีเพี้ยนในเฟรมสุดท้าย

[PG1 handoff](docs/handoffs/2026-12-14-pg1.md) ระบุว่าภาพ KO ของยามาและนิรานำเฟรมสุดท้ายจากภาพนอนเดิมมาใช้ ซึ่งต้องตรวจความต่อเนื่องของสี โดยเฉพาะนิรา

เอกสารภายนอก `Output/Claudy/2026-12-15-avegee-pose-gap-status.md` ก็ระบุว่าสีนิราเฟรมสุดท้ายซีดกว่าภาพก่อนหน้า

ข้อกำหนดสำหรับ SD รอบใหม่

- สร้างชุดสีอ้างอิงจากภาพยืน SD ที่ได้รับอนุมัติ
- วาดเฟรมสุดท้ายของ KO ด้วยสไตล์ SD ชุดเดียวกัน
- ตรวจเฟรมก่อนนอนกับเฟรมนอนค้างบนพื้นอ่อนและพื้นเข้ม
- ตรวจสีผิว เส้นผม เกราะ เสื้อ และเส้นขอบแยกจากความสว่างของเอฟเฟกต์
- หลีกเลี่ยงการนำภาพนอนเก่าคนละสัดส่วนมาปิดท้ายแอนิเมชันใหม่

## 7.5 ขอบภาพและพื้นที่โปร่งใส

ตรวจพบว่า L06 ตอนเหวี่ยงตุ้มมีพิกเซลเข้าใกล้ขอบซ้ายที่สุดเพียง **5 px** ในเซลล์กว้าง 384 px

การวาดหัวและลำตัวให้ใหญ่ขึ้นต้องจัดท่าใหม่อย่างระมัดระวัง โดยเฉพาะท่าที่อุปกรณ์ยาวหรือพุ่งออกด้านข้าง

หากจำเป็นต้องเพิ่มความกว้างเซลล์จริง ให้แก้ `frameWidth`, `anchor[0]`, ขนาดเต็มของ atlas และค่าระยะเอื้อมที่เกี่ยวข้องพร้อมกัน แล้วตรวจระบบ cache ต่อด้วย

---

# 8. เทสต์และทะเบียนที่ต้องระวัง

| หลักฐาน | สิ่งที่ล็อกหรือตรวจ | ผลต่อ SD |
|---|---|---|
| [boss-hero-art29m.test.mjs:22–39](tests/boss-hero-art29m.test.mjs#L22) | MD5 ภาพบอสสองพาธต้องตรงกัน และต้องต่างจากหัวหน้าโซน | L01 และ L02 ต้องส่งออกเหมือนกันทุกไบต์ |
| [fb3-twalk.test.mjs:9–21](tests/fb3-twalk.test.mjs#L9) | 2760×700, alpha, 4 เฟรม 690×700 | รักษา L04 |
| [crew-directional-walk.test.mjs:31–48](tests/crew-directional-walk.test.mjs#L31) | วิธีตัดแผ่นแนวตั้ง 224×200 และการเลือกแถวสำหรับ crew | ใช้เป็นหลักเทียบ L05 ควรเพิ่มการตรวจบอสโดยตรง |
| [combat-sprites.test.mjs:8–32](tests/combat-sprites.test.mjs#L8) | โหมด จำนวนเฟรม anchor และทะเบียน | รักษาโครงสร้างเดิม |
| [n2-sprite-bleed.test.mjs:14–38](tests/n2-sprite-bleed.test.mjs#L14) | RGBA ขนาดจริงตรงทะเบียนและเศษภาพข้ามช่อง | ตรวจทั้ง 13 atlas |
| [fa2-foe-combat-register.test.mjs:104–124](tests/fa2-foe-combat-register.test.mjs#L104) | จำนวน record และชุดโหมดที่ต้องมี | หลีกเลี่ยงเพิ่มหรือลบ record |
| [pgc-combat.test.mjs:25–74](tests/pgc-combat.test.mjs#L25) | ตีธรรมดา 6 เฟรม ทิศหัน เวลาและช่องกระทบท่าพิเศษ | รักษา timing และ facing |
| [pgc-combat.test.mjs:142–162](tests/pgc-combat.test.mjs#L142) | record PG1 ตรงกับไฟล์ review และ SHA-1 ของ manifest | สำคัญกับ K03/K04 |
| [fb3-t4-summon-v2.test.mjs:137–151](tests/fb3-t4-summon-v2.test.mjs#L137) | ภาพยืนอัญเชิญ ทิศหัน และระดับความสูง | ตรวจครบสี่ตัว |
| [tv6-p2.test.mjs:83–122](tests/tv6-p2.test.mjs#L83) | ช่องว่าง 8 px ของบอส รวม idle/hurt/KO จากพิกเซลจริง | เหลียนกังต้องวัดใหม่ |
| [asset-paths-runtime.test.mjs:232–252](tests/asset-paths-runtime.test.mjs#L232) | พาธและ revision ของภาพ atlas | ต้องปรับพร้อม cache revision |
| [t5-wanthong.test.mjs:91](tests/t5-wanthong.test.mjs#L91) | การมีอยู่ของไฟล์กุมารทองเก่าและใหม่ | เก็บ K02 |
| `tests/t6-harbor.test.mjs`, `tests/t7-order.test.mjs`, `tests/t8b-lupin.test.mjs`, `tests/t8c-return.test.mjs` | เหตุการณ์ การให้วีรชน และการกลับมาปลดสะกด | ตรวจเส้นเรื่องหลังรวมภาพ |

### Cache และ hash

ตรวจพบว่า manifest ปัจจุบันมี SHA-1 ส่วนต้น `7c2270cc` และถูกใช้ใน [combat-sprites.js:12](src/combat-sprites.js#L12) ผ่าน `-pgc-fc7c2270cc`

แผ่นภาพปัจจุบันใช้ revision ต่างกันตาม [asset-preload.js:133–155](src/asset-preload.js#L133)

- L06 ใช้ `tv5r2`
- กลุ่ม boss/foe อื่นในขอบเขตนี้ใช้ `dr1b2`
- K03/K04 ใช้ `pgc`

การแทนที่ WebP ชื่อเดิมเพียงอย่างเดียวมีความเสี่ยงที่ผู้เล่นเดิมจะยังเห็นภาพจาก cache

**ข้อเสนอสำหรับ SD5**

1. เพิ่ม revision สำหรับภาพ SD ที่ถูกแทนที่
2. ตรวจทางโหลดภาพที่ใช้ `revisedImageUrl()` และทางที่ใช้พาธตรง โดยเฉพาะช่องตะเกียงในกระเป๋า
3. ปรับเทสต์ที่ล็อก revision ให้สอดคล้องกับภาพใหม่
4. หากแก้ manifest ให้คำนวณ hash ใหม่และตรวจ import revision ให้ครบ
5. หากแก้ record PG1 ต้องจัดการความสัมพันธ์กับ `docs/art-reviews/2026-12-14-pg1-pilot/records.json` และเทสต์ที่เปรียบเทียบ record โดยรักษาหลักฐานงานเก่าไว้

ยังไม่พบเทสต์ที่บังคับให้ภาพ SD ใหม่ต้องมี SHA-256 เท่ากับภาพต่อสู้เก่าทั้ง 13 ไฟล์ แต่มีการตรวจความเท่ากันระหว่างไฟล์ การตรวจขนาด และ hash ของทะเบียนตามที่ระบุ

---

# 9. ผลกระทบต่อ Trailer V6b

ตรวจเทียบตารางตัดจริง บันทึกการถ่าย และตัวอย่างเฟรมจากวิดีโอ V6b

**ผลที่ระบุได้ชัดเจนคือเหลียนกังปรากฏในสามช็อตของฉบับเต็ม**

เลขช็อตด้านล่างเริ่มจาก 0 ตาม JSON และรายงาน TV6-R3

## 9.1 ฉบับเต็ม 140 วินาที TH/EN

| ช็อต | ชื่อในตารางตัด | เวลา | เฟรมที่ 24 fps | เหตุผล |
|---|---|---|---|---|
| 22 | `teamasia` | 01:06.250–01:08.750 | 1590–1649 | ทีมบูรพาต่อสู้กับเหลียนกัง |
| 27 | `guardasia` | 01:20.625–01:23.750 | 1935–2009 | กวนอูโจมตีเหลียนกัง |
| 32 | `movewukong` | 01:36.250–01:40.000 | 2310–2399 | หงอคงแยกร่างโจมตีเหลียนกัง |

รวม 225 เฟรม หรือ 9.375 วินาทีต่อภาษา

## 9.2 ฉบับสั้น 15 วินาที TH/EN

| ช็อต | ชื่อ | เวลา | เฟรม |
|---|---|---|---|
| 4 | `movewukong` | 00:06.875–00:08.750 | 165–209 |

รวม 45 เฟรม หรือ 1.875 วินาทีต่อภาษา

### หลักฐานการถ่าย

โฟลเดอร์ส่งตรวจ

`/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-14-avegee-trailer-v6/`

- `cut-list.json`
- `cut-list-15s.json`
- `V6b/identity.log`
- `V6b/compare/V6b-all-cuts.jpg`
- `V6b/AVEGEE-V6b-TH-140s.mp4`

โฟลเดอร์ผลิตที่ตรวจพบ

`/Users/agapae/agapae-work/.codex-worktrees/20261214T153450Z-7addf0a0/output/trailer-v6/`

- `capture.sh`
- `battles.py`
- `teamasia/log.json`
- `guardasia/log.json`
- `movewukong/log.json`
- `movemusashi/log.json`

บันทึกสามช็อตแรกอ้าง `img/Asia/zone-boss-asia.webp` โดยตรง และ `movemusashi` อ้าง `img/West/zone-boss-west.webp`

### ช็อตที่ไม่จำเป็นต้องถ่ายใหม่จากหลักฐานปัจจุบัน

- `spear` เป็นยามาใช้หอกวาลคีรี
- `movemusashi` ต่อสู้กับเซเวอริน
- `lampV2` เป็นภาพยามาถือตะเกียง
- `townasia`, `caseasia`, `hikeasia` ยังไม่พบร่างเหลียนกังในตัวอย่างเฟรมที่ตรวจ

**ข้อเสนอการผลิต** ให้ใช้ภาพถ่ายใหม่สามชุดเดิม `asia team`, `asia guard`, `asia wukong` และคงจังหวะตัด ป้ายภาษา กล้อง เสียง และจำนวนเฟรมเดิม โดยเฉพาะช็อตหงอคงที่ต้องรักษาการแก้ไขเรื่องร่างแยกจาก [TV6-R3](docs/handoffs/2026-12-14-tv6-r3.md)

ควรทำหลัง SD5 ยืนยันภาพรวมในสนามแล้ว เพื่อหลีกเลี่ยงการถ่ายซ้ำ

---

# 10. ร่างใบงาน Codex SD1 — พร้อมส่ง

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

# 11. ขอบเขตการตรวจและความไม่แน่นอน

### สิ่งที่ตรวจแล้วใน SD0

- ตรวจ branch และ HEAD ตรงกับ `main 630635ce90d373d9842358950214aece3721aa99`
- ค้นชื่อภาษาไทย ภาษาอังกฤษ คีย์เก่า คีย์ใหม่ และพาธที่สร้างตามโซน
- อ่านทะเบียน combat manifest จำนวน 598 records และคัดแยก 14 records ที่เกี่ยวข้อง
- เปิดภาพเดี่ยวและตรวจเซลล์ต่อสู้ครบ 95 ช่อง
- วัด alpha ของภาพยืนและแผ่นเดินทั้งสองชุด
- ตรวจ hash เพื่อแยกไฟล์ภาพซ้ำ
- เปรียบเทียบภาพยืนและตัวอย่างท่าต่อสู้ของตัวละครอ้างอิง
- เปิดภาพประกอบเหตุการณ์ เนื้อเรื่อง การ์ดตะเกียง และคู่มือที่เกี่ยวข้อง
- ตรวจตัวอย่างภาพจากวิดีโอเปิดเกมและตอนจบทั้งสี่ไฟล์
- ตรวจตารางตัด Trailer V6/V6b และตัวอย่างเฟรมจาก 43 ช็อตของฉบับเต็มภาษาไทย รวมถึงหลักฐานเปรียบเทียบช็อตหงอคงทั้งสองภาษา
- อ่านเทสต์และเอกสารส่งมอบที่เกี่ยวข้อง

### สิ่งที่ยังยืนยันไม่ได้

1. คุณเป้ต้องการให้ภาพประกอบทั้งหมดเปลี่ยนเป็น SD ด้วยหรือไม่
2. ภาพที่มีทางเรียกสำรองและภาพ boss-guide เก่ายังเข้าถึงได้จริงผ่าน save เก่าทุกประเภทหรือไม่
3. สัดส่วนศีรษะเป็นค่าประมาณจากภาพ ไม่มีข้อมูล landmark ทางกายวิภาคจากผู้วาดเดิม
4. ยังไม่ได้ตรวจทุกเฟรมของทุกวิดีโอและทุกเส้นทางการเล่น จึงไม่สามารถรับรองว่าไม่มีตัวละครปรากฏเป็นรายละเอียดเล็ก ๆ ในฉากอื่นอีก
5. ยังไม่มีภาพ SD ใหม่ให้ตรวจผลกระทบของความกว้างตัวละคร ระยะพุ่ง และการจัดวางในสนามจริง

**สถานะงาน:** รายงานสำรวจและร่างใบงาน SD1 เสร็จในขอบเขตอ่านอย่างเดียว ไม่มีการแก้ไฟล์ สร้างงานภาพใหม่ เรียกเอเจนต์อื่น เผยแพร่ หรือรันชุดทดสอบ QA

**ข้อเสนอสุดท้ายของ Astra:** เริ่ม SD1 ตามใบงานข้างต้นก่อน โดยถือ 25 พาธร่างตัวละครเป็นบัญชีงานหลัก ส่วนภาพประกอบ 28 พาธให้ Claudy ขอคำตัดสินเรื่องขอบเขตจากคุณเป้ แล้วจึงล็อกจำนวนรอบผลิตและนัดถ่าย Trailer ใหม่ครับ