# EN1-C ตรวจคำแปลไทย→อังกฤษ ข้อความใน Trailer V9.7 (AVEGEE)

27 ธ.ค. 2569 · Reese · ตรวจรอบเดียว · ใช้คำตัดสินท้ายใบงาน (S03/N02, S04, L09) เหนือไฟล์ Rae

**ผล: FIX LIST 5 ข้อ** (ข้อ 1–3 ความหมายคลาด ต้องแก้ · ข้อ 4–5 เล็ก)

## FIX LIST

| # | id | ปัญหา | คำที่ให้ใช้แทน |
|---|---|---|---|
| 1 | EN1-P13 | "Yama turns left: {n}" อ่านได้ว่ายามาเหลือเทิร์นอีกเท่านี้ ของจริงคืออีก n เทิร์นยามาท่า Team Judgment จึงพร้อม (`src/ui.js:6341`) | `Yama turns to go: {n}` (ยาว 19 จาก 22) |
| 2 | EN1-S05 | ตกคำว่า "เกษียณ" | `Retired Teacher, Altered Ledger` (ยาว 31 จาก 32) |
| 3 | EN1-P05 | "ชั้นแรก" คือชั้นของแฟ้ม ไม่ใช่รายการลำดับที่หนึ่ง และข้อความนี้ขึ้นซ้ำทุกรายการที่เปิด (`src/game.js:1395`) "first karma entry" จึงผิด | `📂 Nira opens the first layer of karma records — {ข้อกล่าวหา}` |
| 4 | EN1-K08 | "I ask no mercy for being a woman" อ่านได้ว่าการเป็นหญิงคือความผิดที่ไม่ขอให้อภัย | `I do not ask for mercy just because I am a woman, or because people tell my story with pity. I ask only that you write the truth in the warrant.` |
| 5 | EN1-K02 | ประโยคหลังเครื่องหมาย : ไม่มีประธาน (K14, K18 มี I) | `Count my merit too: I never missed helping at a single funeral in the village.` · แม่แบบ `Count my merit too: I {บุญ อักษรแรกตัวเล็ก}.` |

## ตรวจแล้วผ่าน

- **ข้อเท็จจริงในสำนวน:** จำนวนตรงไทย (14 ตัว, สามี 2 คน, สี่สิบปี, เกือบสามสิบปี, กว่าสี่สิบตัว, สามสิบปี, สี่แสนบาท, สามบัญชี, เก้าวาระ)
- **ข้ออ้างกับสำนวน:** K01=C04, K02=C02, K05 ขัด C08 เหมือนต้นฉบับ, K06=C07, K07 ตรง C09, K09/K10 ตรง C12–C15, K13/K14 ตรง C18, K18=C24, K19 ตรง C25, K20 ขัด C26
- **เพศ:** T06 "my brother" ถูก (`src/e1-content.js:300` ระบุว่าน้องชาย) · L05 และ P02 ใช้คำกลางเพศถูกต้อง
- **L09 (ประโยคทางเลือก):** ความหมายตรงไทย
- ข้ออื่นในตารางไม่พบความหมายผิด

## ศัพท์วัฒนธรรมและชื่อเฉพาะ

| คำ | ผล | หลักฐาน |
|---|---|---|
| Wanthong / Khun Phaen / Khun Chang | ผ่าน · เลือกไม่ได้จนถูกสั่งประหารตรงเรื่อง | https://en.wikipedia.org/wiki/Khun_Chang_Khun_Phaen |
| กากิ = Gaki | ผ่าน · เป็นผีหิว (preta) ของญี่ปุ่น บทพูดในเกมเรื่องคอเล็กกินไม่ทันท้อง (`src/data.js:732`) ไม่ใช่นางกากีในวรรณคดี | https://jisho.org/search/gaki · https://en.wikipedia.org/wiki/Preta |
| เขาฮวยก๊วย = Mountain of Flowers and Fruit | ผ่าน (ชื่อนี้หายไปจาก "Old Mountain Ape" ตามที่ Claudy ตัดสิน) | https://en.wikipedia.com/wiki/Huaguoshan |
| ดงงิ้ว = Silk-Cotton Grove · ป่าดาบอสิปัตตะ = Sword Forest | ผ่าน | https://www.wisdomlib.org/buddhism/book/maha-prajnaparamita-sastra/d/doc225387.html |
| โลกันตนรก = Lokantara Hell | ผ่าน · รูปบาลีที่พบบ่อยคือ Lokantarika ส่วน Lokantara ก็มีใช้ | https://aimwell.org/DPPN/lokantaraniraya.html |
| วจีทุจริต = Harmful speech | ผ่าน · เป็นคำแปลเอาความ (ตรงตัวคือ verbal misconduct 4 อย่าง) | https://dhamma.gift/bw/an/an4.148.html |
| ผิดกาม = Sexual misconduct | ผ่าน · คำแปลมาตรฐานของศีลข้อ 3 (ไม่ได้ค้นซ้ำ) | i18n.js |
| ยมราชพี่ใหญ่ = Eldest Yama | ผ่าน · เป็นเรื่องแต่งของเกม ตรงกับ `src/data.js:2243` | โค้ด |

## ข้อสังเกต ไม่นับใน FIX LIST (Claudy เลือกเอง)

- **K13/K14** (แถวเดิม): "one / ones" ไม่มีคำให้อ้างถึง ผู้เล่นอาจอ่านว่าล่าคน · ถ้าแก้: `I never hunted a wolf that had not harmed anyone.` / `Count my merit too: I hunted only the wolves that were dangerous.`
- **C21** (แถวเดิม): "As a child, a wolf…" ตามไวยากรณ์กลายเป็นหมาป่าตอนเด็ก · ถ้าแก้: `When she was a child, a wolf…`
- **C15**: "nine terms" แต่ UI เกมแปลวาระว่า Turn (`src/i18n.js:620`) อีกจุดใช้ term (`:890`) · ถ้าจะให้ตรง UI ใช้ `Sentence: nine turns`
- **S03/N02, K11**: ลิง = monkey ไม่ใช่ ape และเกมมีท่า Monkey Army · ถ้าจะเปลี่ยน: `Old Mountain Monkey`, `Not a single monkey had sat watch over me.`
- **P12**: "Lv" ในที่นี้คือขั้นฝึก ไม่ใช่เลเวลตัวละคร
- **ถึง Toby:** {บุญ} ที่เอาไปเสียบกลางประโยค (K02) ต้องทำอักษรแรกเป็นตัวเล็ก

## ขอบเขต

ตรวจความหมายจากตารางและโค้ดใน worktree `en1` เท่านั้น ไม่ได้เปิดเกมดูข้อความล้นช่อง
