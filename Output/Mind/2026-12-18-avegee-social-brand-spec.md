# AVEGEE — Asset Spec ชุดภาพโปรไฟล์/แบนเนอร์โซเชียล (ให้ Codex วาด)

> ผู้ออกแบบ: Mind · 18 ธ.ค. 2569 · ใบงาน `Output/Claudy/briefs/2026-12-18-avegee-social-brand-mind.md`
> handle `avegeegame` ทุกช่อง · ข้อความบนภาพตรงกับ Bio ของ Rae (`Output/Rae/2026-12-18-avegee-social-profile.md`)
> ป้าย **[ตรวจ]** = ตัวเลขแพลตฟอร์ม/ค่าที่ผมจำได้แต่ไม่ได้ยืนยันจากหน้าจริง ให้ Claudy/คุณเป้เปิดหน้าอัปโหลดดูตัวเลขก่อนตัดไฟล์สุดท้าย

---

## 0. Asset Inventory (SOP-10 Step 0)

ดูด้วยตาแล้ว (Read ภาพจริงใน `/Users/agapae/agapae-work/AVEGEE`):

| asset | ผลที่เห็น | ใช้ทำอะไร |
|---|---|---|
| `img/ui/logo-eng.webp` 1574x719 | โลโก้ AVEGEE ตัวหนาไล่สีทอง (บนอ่อน #F3D08A ถึงกลางเข้ม #A8702C) เงาดำ #231F20 เฉียงขวาล่าง มีลายเถาเหนือคำ และบรรทัด "CEO OF HELL" พื้นโปร่งใส | วางทับด้วยโค้ดบนแบนเนอร์ + ตัดตัว "A" ทำโมโนแกรม |
| `img/ui/logo-th.webp` 1036x714 | "อเวจี" ฟอนต์หนาไล่ทองชุดเดียวกัน + CEO OF HELL | ตัวเลือกแบนเนอร์เวอร์ชันไทย (ทางเลือก) |
| `img/cover-v4.webp` 1678x937 | ฉากบัลลังก์นรก ลาวา ภูเขาไฟ ปราสาท · ยมบาทน้อย นั่งบัลลังก์ (หันหลัง), ผู้ช่วยผมเทา, ยักษ์แดงถือกระบอง, เด็กไฟ, ยักษ์เขียว, วิญญาณฟ้าใสเรียงแถวยกมือไหว้ | **style reference หลัก** ของแบนเนอร์ (ลายเส้น แสง โทนสี) |
| `img/hero-yama-rage.webp` 512x512 | ยามา SD โกรธ ผิวแดง เขาแดงสั้น 2 ข้าง มงกุฎทองยอดแหลมทรงไทย เสื้อคลุมดำขลิบทอง ซับในแดง รอบตัวมีไฟ ตัวเป็นพิกเซลอาร์ต | **character reference** (ทรงหัว/มงกุฎ/เสื้อ) |
| `img/hero-yama-cry.webp` 512x512 | ยามา SD ร้องไห้ ชุดเดียวกัน | reference เสริม (ชุด/สัดส่วน) |
| `img/hero-yama-th-atk-cutscene-v3.webp` 1672x941 | ยามาใกล้ๆ พ่นไฟ ใบหน้าชัดสุด สไตล์พิกเซลสว่างจัด | reference ใบหน้า/ดวงตา/ไฟ |
| `index.html` (token) | สี/ฟอนต์ที่เกมใช้ (ดูหัวข้อ 4) | พาเลตต์ + ฟอนต์ |

ไม่ได้ดู: `img/rooms-wide/th-*.webp` (ไม่มีเครื่องมือ list โฟลเดอร์ใน session นี้ และไม่รู้ชื่อไฟล์ตรง) — `cover-v4` คลุมฉากโซน 1 แล้ว จึงไม่ติดงาน

**ที่ยังขาด (แจ้ง Claudy):**
1. โลโก้ต้นฉบับความละเอียดสูง/เวกเตอร์ (`.svg/.ai` หรือ png ใหญ่ใน `art-src/`) — ตอนนี้มีแค่ webp 1574 px ตัว "A" สูงแค่ ~275 px; ใช้ทำโมโนแกรม 1024 ได้ที่ขยาย ~2 เท่า (ยอมรับได้) แต่ถ้ามีต้นฉบับใหญ่กว่าให้ใช้
2. ภาพยามาใบหน้า/ครึ่งตัวความละเอียดสูง (ของเดิมเป็นสไปรต์ 512 px) → ต้องให้ Codex วาดใหม่โดยอิงสไปรต์
3. ยังไม่มีหน้า Steam → แบนเนอร์ใช้ "COMING TO STEAM" ได้ ห้ามวันขาย/Wishlist

ผมไม่ได้เรียก `artifact-design` เพราะงานนี้เป็นสเปก/prompt ให้ Codex วาด ไม่ได้สร้าง visual เอง (ตามใบงาน: ไม่วาดเอง)

---

## 1. ตารางขนาดทุกช่อง

(โซเชียล = จอ ใช้ px/hex ไม่ต้อง CMYK) ทุกช่องแสดงรูปโปรไฟล์เป็น **วงกลม** → ไฟล์ส่งเป็นสี่เหลี่ยมจัตุรัสชุดเดียว

### 1.1 รูปโปรไฟล์

| ช่อง | อัปโหลดแนะนำ | แสดงจริง | หมายเหตุ |
|---|---|---|---|
| Facebook Page | 1024x1024 (ขั้นต่ำ 320) [ตรวจ] | ~170 px คอม / ~128 px มือถือ [ตรวจ] | วงกลม, ทับมุมซ้ายล่างของ cover |
| Instagram | 1024x1024 (เก็บที่ 320) [ตรวจ] | 110 px หน้าโปรไฟล์ | วงกลม · **เกณฑ์อ่านออกของงานนี้ = 110 px** |
| X | 400x400 (PNG/JPG) [ตรวจ ขนาดไฟล์ไม่เกิน ~2 MB] | ~133 px หน้าโปรไฟล์ | วงกลม (บัญชีธุรกิจ/องค์กรอาจเป็นสี่เหลี่ยมมน [ตรวจ]) ทับมุมซ้ายล่างของ header |
| TikTok | 1024x1024 (ขั้นต่ำ 200) [ตรวจ] | ~96 px | วงกลม |
| YouTube | 800x800 (แนะนำของ YouTube) [ตรวจ] | 98 px ในหน้าช่อง | วงกลม |
| Discord | 512x512 (ขั้นต่ำ 128) [ตรวจ] | 80 px ในโปรไฟล์ผู้ใช้ | วงกลม · GIF ต้อง Nitro (ไม่ใช้) |

### 1.2 แบนเนอร์/Cover

| ช่อง | อัปโหลดแนะนำ | พื้นที่ปลอดภัย / ถูกบัง | หมายเหตุ |
|---|---|---|---|
| Facebook Page cover | **1640x924 (16:9)** ไฟล์ตัดจาก master | คอมแสดง 820x312 (2.63:1) = **ตัดบน/ล่างเหลือแถบกลางสูง 624 px จาก 924** (y 150-774 ในไฟล์ 1640x924) · มือถือแสดง 640x360 (16:9) เห็นเต็ม [ตรวจ ทั้ง 2 ค่า — Meta เปลี่ยนเลย์เอาต์บ่อย; หน้า Page มีเครื่องมือเลื่อนตำแหน่ง cover ให้ปรับได้] | โปรไฟล์ทับมุมซ้ายล่าง |
| Instagram | **ไม่มี banner** | — | — |
| X header | **1500x500 (3:1)** | แสดงเต็ม 3:1 บนคอม; มือถือตัดข้างเล็กน้อย [ตรวจ] · โปรไฟล์ทับมุมซ้ายล่าง | PNG/JPG ไม่เกิน ~5 MB [ตรวจ] |
| TikTok | **ไม่มี banner** (บัญชีทั่วไป) | — | — |
| YouTube banner | **2560x1440 (16:9)** ไม่เกิน 6 MB (ใช้ JPG) [ตรวจ] | **safe area กลาง 1546x423** = มือถือเห็นแค่นี้ · แท็บเล็ต 1855x423 · คอม 2560x423 · ทีวีเห็นทั้งภาพ 2560x1440 [ตรวจ ตัวเลขทั้งชุด — เป็นค่าที่ YouTube เคยเผยแพร่ ตรวจหน้า Customization ซ้ำ] | ข้อความ/โลโก้ต้องอยู่ใน safe area ทั้งหมด |
| Discord user banner | **1200x480 (2.5:1)** (ขั้นต่ำ 600x240) [ตรวจ] | โปรไฟล์ทับมุมซ้ายล่าง; ในการ์ดเล็กแสดงแค่แถบแคบ | **ต้องมี Nitro** จึงตั้ง banner ผู้ใช้ได้ [ตรวจ — Discord เคยปรับเงื่อนไข]; ยังไม่มีเซิร์ฟเวอร์ จึงเป็นไฟล์เตรียมไว้ ยังไม่ต้องอัป |

---

## 2. ภาพโปรไฟล์ (ชุดเดียวใช้ทุกช่อง) — 2 แนวให้คุณเป้เลือก

กฎร่วม: ไฟล์ 1024x1024 สี่เหลี่ยมจัตุรัส · เนื้อหาสำคัญทั้งหมดอยู่ใน **วงกลมใน 820 px กลางภาพ** (เผื่อขอบ 10% เพราะทุกช่องครอปวงกลม) · อ่านออกที่ 110 px · พื้นใช้พาเลตต์เกม ไม่มีตัวอักษร ไม่มีโลโก้แพลตฟอร์ม

### แนว ก — "ยามา" หน้า/ไหล่บนพื้นนรก (แนะนำ)
- ยามา SD (ผิวแดง เขาแดงสั้น 2 ข้าง มงกุฎทองยอดแหลมทรงไทย ผมดำ) ครอปอกขึ้นไป หันหน้าตรงหรือเฉียงเล็กน้อย **สีหน้ามั่นใจ ยิ้มมุมปากนิดๆ** (ลุคซีอีโอชั่วคราว) ไม่ใช้หน้าโกรธ/ร้องไห้ เพราะที่ 110 px จะดูเป็นเกมสยองหรือเศร้า
- ตาใหญ่แบบอนิเมะ ตำแหน่งตา ~ y 540 ของ 1024 · หัวกว้าง ~ 55-60% ของวงกลม · ยอดมงกุฎ ≥ y 110 (ไม่ทะลุวงกลม) · ไหล่ตัดชิดขอบล่าง
- พื้นหลัง: ม่วง-ดำ (#140A0E ขอบ ไล่ไป #4A1F3D กลาง) + แสงลาวา/ประกายไฟส้มแดงด้านหลังหัว (ไม่ให้สว่างกว่าใบหน้า) → ทองของมงกุฎตัดกับพื้นมืดชัด
- เหตุผลเลือก: เป็นเกมสไตล์อนิเมะที่ใช้ตัวละคร, ใบหน้าจำง่ายกว่าตัวอักษรที่ 110 px, ตรงกับ preference คุณเป้ (อนิเมะ/เกมสไตล์)

### แนว ข — โมโนแกรม "A" จากโลโก้จริง (ใช้โค้ดทำ ไม่ต้องใช้ ImageGen)
- ตัด "A" จาก `logo-eng.webp` (ตัวเดียว รวมเงาในตัว) วางกลางพื้นไล่สีม่วง-ดำ (#4A1F3D กลาง → #140A0E ขอบ) + แสงแดงอ่อนจากด้านล่าง (#C2381F ความทึบ ~25%)
- ความสูง A ~ 540 px (55% ของภาพ, ขยาย ~2 เท่าจากต้นฉบับ ~275 px ด้วย LANCZOS) กึ่งกลางภาพ
- ตัดตัวอักษร: ใช้ connected-component ของ alpha เลือกก้อนซ้ายสุด (A) — A กับ V ห่างกันที่ขอบเฉียง ไม่ติดกัน · ตรวจตาว่าไม่เหลือเศษ V
- ข้อดี: ตรงโลโก้ 100% ปลอดภัยด้านสิทธิ์/ตัวอักษร; ข้อเสีย: ไม่มีบุคลิกตัวละคร และ A เดี่ยวอาจอ่านเป็นเกรด "A" · เหมาะเป็นไอคอนเซิร์ฟเวอร์ Discord ภายหลัง
- ขอบวงทอง (ทางเลือกทั้ง ก และ ข): วงแหวนทอง #D4A355 กว้าง 12 px รัศมีนอก 496 px จากกึ่งกลาง (อยู่ในวงกลมครอป) ใส่ด้วย Pillow ช่วยแยกจากพื้นมืด dark mode ของ X/IG

---

## 3. แบนเนอร์หลักต้นแบบ (master 3840x2160, 16:9)

ตัดเป็นทุกช่องจากไฟล์เดียว แปลงพิกัดทั้งหมดอยู่ในระบบ master 3840x2160

### 3.1 ระบบโซน

```
x:  0          760        1000                      3080     3840
y:0 +---------------------------------------------------------+
    |   ฟ้า/ภูเขาไฟ/ควัน (พื้นที่ว่างเท่านั้น)                    |
 763|          +--- YouTube safe 760..3080 x 763..1397 --------+  |
    |  ราว    | LOGO (800..1900 x 790..1292)   YAMA           |  |
    |  หิน    |  tagline (y 1318..1380)        (2150..3000)    |  |
    |  /ลาวา  |                                              |  |
1397|          +----------------------------------------------+  |
1400|##########|     พื้นหิน/ลาวา · บัลลังก์ซ้อนไกล · ผู้ช่วย    |
    |## R ####|     (ขอบขวา x>3100: ยักษ์/เด็กไฟ ล้นออก safe ได้) |
2160|##########+---------------------------------------------+
     R = x 0..1000, y 1400..2160 = โซนห้ามหน้าตัวละคร/ข้อความ (รูปโปรไฟล์ FB/X/Discord ทับ)
```

| โซน | พิกัด master | กฎ |
|---|---|---|
| YouTube safe | x 760-3080, y 763-1397 | โลโก้ + tagline + ยามา **ต้องอยู่ในนี้ทั้งหมด** |
| โซนโปรไฟล์ R | x 0-1000, y 1400-2160 | ห้ามใบหน้า/ข้อความ/ของสำคัญ — ใช้หินมืด ลาวา ควัน |
| โลโก้จริง | กล่อง x 800-1900, y 790-1292 (กว้าง 1100, สูง ~502, กึ่งกลาง x 1350) | วางด้วยโค้ด ห้าม ImageGen วาด |
| tagline | กึ่งกลาง x 1350, แถว y 1318-1380 | ฟอนต์หัวข้อ 4.2 · วางด้วยโค้ด |
| ยามา (ตัวเอก) | ตัวยืน x 2150-3000, หัวอยู่ ~ y 780-1100, เท้าที่ ~ y 1780 | หันซ้ายเข้าหาโลโก้ เล็กน้อย เฉียงสามส่วน ท่ายืนมั่นใจ (มือหนึ่งถือกระบอง/ชี้ลง) ไม่ใช่ท่าตีกัน |
| ตัวประกอบ | x > 3100 (ยักษ์แดงถือกระบอง, เด็กไฟ, ผู้ช่วยผมเทา) | ล้น safe ได้ เพราะมือถือ YouTube จะตัดทิ้ง ไม่ให้ใครแย่งสายตาจากยามา |
| พื้นที่ใต้โลโก้ | x 760-2100, y 760-1400 | **quiet zone**: มืดสุด รายละเอียดน้อย (ควันดำ/หินเรียบ/แสงลาวาเลือนราง) เพื่อให้ทองอ่านชัด |

### 3.2 พื้นหลัง/ฉาก
- ฉากเดียวกับ `cover-v4`: ท้องฟ้าแดงดำ ภูเขาไฟมีลาวาไหลกลางไกล ปราสาทนรกเล็กด้านไกล ลาวาแม่น้ำ หินดำขอบเรืองส้ม บัลลังก์ทองใหญ่เป็นเงาไกลทางซ้ายหลัง (ทำให้ฝั่งซ้ายมีเรื่องราวแต่มืดและไม่แข่งกับโลโก้)
- ตัดทิ้งจาก cover: คนแขวน/ตะแลงแกง (เสี่ยงโดนระบบกรองเนื้อหาของโซเชียล), กะโหลกเป็นกองใหญ่, วิญญาณยกมือไหว้ใกล้ขอบล่าง (ห้ามวางสัญลักษณ์เคารพ/ศาสนาในบทบาทตกแต่งใต้ข้อความ) — ถ้าอยากมีวิญญาณ ให้เป็นดวงวิญญาณฟ้าใสลอยเฉยๆ ไม่มีท่าไหว้
- ไม่มีตัวอักษร ไม่มีลายน้ำ ไม่มีโลโก้แพลตฟอร์ม

### 3.3 แปลงเป็นทุกช่อง

| ช่อง | ตัดจาก master (x0,y0,x1,y1) | ย่อเป็น | ตรวจหลังตัด |
|---|---|---|---|
| YouTube banner | ทั้งภาพ (0,0,3840,2160) | 2560x1440 JPG q90 (ต้อง ≤ 6 MB) | โลโก้+tagline+ยามาอยู่ใน safe 1546x423 กลาง |
| Facebook cover | ทั้งภาพ (0,0,3840,2160) | 1640x924 PNG หรือ JPG q92 | แถบกลาง y 150-774 เห็นโลโก้+tagline ครบ |
| X header | (0,440,3840,1720) | 1500x500 | โลโก้ไม่ชนมุมซ้ายล่างที่โปรไฟล์ทับ |
| Discord banner | (0,312,3840,1848) | 1200x480 | เหมือนด้านบน (ยังไม่อัปโหลด) |

### 3.4 ตัวแปร tagline (คุณเป้ยังไม่เคาะ → ผลิตให้เลือก)
| ตัวแปร | ข้อความใต้โลโก้ |
|---|---|
| **A** | `Hell needs a CEO. Temporarily.` |
| **B** (ไม่มี tagline) | `COMING TO STEAM` เล็กบรรทัดเดียว (ไม่มีวัน/Wishlist) — ถ้าคุณเป้ไม่อยากมีข้อความใดเลย ให้ Claudy สั่ง Codex ตั้งพารามิเตอร์ `--line none` |
| C (ทางเลือก ไทย) | `นรกต้องการ CEO... ชั่วคราว` |

โลโก้เวอร์ชันไทย (`logo-th.webp`, ขนาดกล่อง 1000 wide เพราะสัดส่วนสูงกว่า) เป็นทางเลือกเพิ่ม ยังไม่จำเป็นในรอบแรก

---

## 4. พาเลตต์สี + ฟอนต์

### 4.1 สี (hex ตัวเดียวกับเกมใน `index.html`; จอเท่านั้น)
| บทบาท | ชื่อ | hex | ใช้ |
|---|---|---|---|
| พื้น (dominant) | Ink | `#140A0E` | ขอบภาพ, พื้นโปรไฟล์ |
| พื้นรอง | Hell purple 1 / 2 | `#241129` / `#4A1F3D` | ไล่สีพื้น, ท้องฟ้า |
| อารมณ์ (accent) | Lava red / Ember | `#C2381F` / `#E04A2F` | ลาวา แสงไฟ ผิวยามา |
| ไฟ (accent) | Flame orange/yellow | `#FF8A2B` / `#FFD35A` [ตรวจ: ค่านี้ผมประมาณจากภาพ cover ไม่ใช่ token ของเกม] | ประกายไฟ |
| ข้อความ/ทอง | Gold | `#D4A355` | วงแหวน, ขอบ, ข้อความรอง |
| ทองโลโก้ | Logo gold light → deep | `#F3D08A` → `#A8702C` [ตรวจ: ให้ Codex สุ่มสีจากไฟล์โลโก้จริงด้วย Pillow] | tagline ไล่สีให้เข้ากับโลโก้ |
| เงาโลโก้ | Logo shadow | `#231F20` | เงา tagline เฉียง (4,5) px ที่ 3840 |
| ข้อความสว่าง | Parchment | `#F2E6DD` | ข้อความรองถ้าจำเป็น |
| วิญญาณ | Soul glow | `#BFE8F5` | ดวงวิญญาณ (ถ้ามี) เป็นสีเย็นเดียวในภาพ |

ตรวจ contrast คร่าวๆ: ทอง `#D4A355` บน `#140A0E` ≈ 8.5:1, `#F2E6DD` บน `#140A0E` สูงกว่า 14:1 → ผ่านทั้งคู่ · ห้ามวาง tagline บนส่วนสว่าง (ลาวา/ไฟ) — ต้องอยู่ใน quiet zone

หมายเหตุวัฒนธรรมสี: แดง-ดำ-ทอง เหมาะกับธีมนรกและไม่ขัดบริบทเฉลิมฉลอง; **ห้ามให้ตัวละครสวมชุดสีส้มจีวร (saffron) หรือทรงพระสงฆ์** — ชุดยามาคงดำ-แดง-ทองตามต้นฉบับ

### 4.2 ฟอนต์ (ข้อความที่วางด้วยโค้ด)
- tagline หลัก: **IBM Plex Sans Thai SemiBold (600)** อักษรพิมพ์ใหญ่/ผสมตามตัวแปร, letter-spacing +2% — เป็นฟอนต์ตัวหลักของเกมอยู่แล้ว มีทั้งละติน+ไทย และเป็น sans หนักเข้ากับโลโก้ · ใบอนุญาต SIL OFL (ใช้เชิงพาณิชย์ได้)
- ทางเลือก (ไม่ใช้เป็นหลัก): Trirong 700 (ฟอนต์ display ของเกม, OFL) — เป็นเซอริฟ จะไม่เข้ากับโลโก้ sans
- **ความเสี่ยงการเรนเดอร์ไทย:** Pillow ถ้าไม่มี libraqm จะวางสระ/วรรณยุกต์ไทยเพี้ยน (ลอย/ซ้อน) → ตัวแปร C ต้องเช็ค `PIL.features.check('raqm')` ก่อน ถ้า False ให้เรนเดอร์ข้อความด้วย HTML+Chromium/Playwright แล้วตัดภาพทับแทน · ตัวแปร A/B (ละตินล้วน) ไม่มีปัญหา
- หาไฟล์ฟอนต์จาก repo (grep `.ttf`) ก่อน ถ้าไม่มีให้ดาวน์โหลดจาก Google Fonts และจดใบอนุญาตไว้ในรายงาน

---

## 5. Prompt สำหรับ Codex ImageGen (อังกฤษ, ไม่มีตัวอักษรในภาพ)

กฎร่วมทุกชิ้น: ข้อห้ามที่ต้องใส่ท้าย prompt ทุกครั้ง =
`NEGATIVE: no text, no letters, no numbers, no logos, no watermark, no signature, no platform/app icons, no gibberish glyphs, no Buddha images or statues, no monks, no saffron monk robes, no real-world religious symbols, no praying/wai gesture figures, no mockery of sacred imagery, no gore, no hanging bodies, no gallows, no real people.`

### 5.1 แบนเนอร์ master (ImageGen ชิ้นที่ 1)
**แนบ reference:** `img/cover-v4.webp` (สไตล์/โทนสี/ตัวประกอบ), `img/hero-yama-rage.webp` และ `img/hero-yama-th-atk-cutscene-v3.webp` (ทรงตัวยามา)

```
Ultra-wide cinematic key art for a game social-media banner, 16:9, anime super-deformed (chibi) 2D game illustration in the exact style of the attached cover image: bold clean dark outlines, 2-3 tone cel shading with strong glowing rim light, saturated lava palette, slightly pixel-textured fine detail.
Scene: Thai-myth underworld. Black basalt cliffs with glowing orange cracks, rivers of lava, a distant volcano with a lava stream, a tiny dark gothic-Thai castle far in the distance, ember sparks floating, red-black stormy sky. A huge golden Thai-style throne appears only as a dark distant silhouette on the far left, mostly in shadow.
COMPOSITION (follow strictly, image is 16:9):
- Centre-left 35% of the image (a horizontal band around the vertical middle) is a calm QUIET ZONE: very dark smoke, smooth black rock and faint lava glow, minimal detail, lowest contrast, because a gold logo will be overlaid there later. Keep it empty.
- The hero stands right of centre, occupying roughly x=56%-78% of the width, his head at about 36%-50% of the height and feet on a rock ledge at about 82% height: YAMA, the super-deformed little demon king-in-training. EXACTLY as in the reference sprites: red skin, two short red horns, black hair, pointed ears, a tall golden Thai-style crown with a slim spire and layered gold ornament, black royal robe with gold trim and a red inner panel, bare feet. Expression: confident, slight smirk, chin up. Pose: relaxed commanding stance, one hand holding a short golden staff planted on the ground, body turned three-quarters towards the left (toward the quiet zone). Warm fire rim light on his right side.
- Far right edge (x > 80%): supporting cast partly cropped by the frame, all in the same chibi style as the cover: the big red ogre with the studded club, the little flame-haired fire child, the grey-haired assistant carrying scrolls. They must be smaller and less saturated than the hero.
- Bottom-left corner (about the left 26% width and the bottom 35% height) must contain only dark rock, lava glow and smoke: no faces, no characters, no objects of interest.
- Optional: a few glowing pale-cyan floating soul wisps (simple teardrop spirits, no hands, no faces), small, only in the sky area.
Overall mood: epic but cute, a funny underworld-corporate adventure, rated for all ages.
NEGATIVE: <rule block above>
```

**ความละเอียด [ตรวจ]:** ให้ผลิตใหญ่สุดที่ ImageGen ให้ได้ในสัดส่วน 16:9 แล้วขยายเป็น 3840x2160 ด้วย LANCZOS + unsharp เบา (+ noise ละเอียดเล็กน้อยกลบเนื้อเบลอ) · ถ้า ImageGen ให้ได้แค่ 3:2 (เช่น 1536x1024) ให้สั่ง ImageGen ขยายฉากทางซ้าย-ขวา (outpaint) ด้วยหินมืด/ลาวาให้ได้ 16:9 โดยไม่แตะ safe zone — อย่ายืดภาพ

**แผนสำรองถ้ายามาจาก ImageGen ไม่ตรงต้นฉบับ (ทรงมงกุฎ/เขา/สีผิว):** สั่งชิ้นเดียวกันแบบ "no characters, empty ledge, same composition" แล้วใช้สไปรต์จริง `img/hero-yama-*.webp` (เลือกท่าที่เหมาะ) วางทับด้วยโค้ด ขยายเป็นจำนวนเต็มเท่าด้วย NEAREST (สไปรต์พิกเซลอาร์ต) แล้วเพิ่ม glow ไฟรอบตัว — ยอมรับว่าภาพจะคมเป็นพิกเซลกว่าฉากหลัง

### 5.2 โปรไฟล์ แนว ก (ImageGen ชิ้นที่ 2)
**แนบ reference:** `img/hero-yama-rage.webp`, `img/hero-yama-cry.webp`, `img/hero-yama-th-atk-cutscene-v3.webp`

```
Square 1:1 anime chibi (super-deformed) game character portrait, bust shot (head and shoulders), in the exact same style and character design as the attached references: YAMA, little demon king-in-training. Red skin, two short red horns, black hair, pointed ears, large expressive anime eyes with amber irises, a tall golden Thai-style crown with a slim spire and layered gold ornament, black royal robe collar with gold trim and a red inner panel.
Expression: confident, a small smirk at one corner of the mouth, eyebrows slightly raised, looking straight at the viewer. Head turned very slightly to the left.
Framing: the head fills about 58% of the width of the picture, face centred at about 54% height, eyes at about 53% height, crown spire tip at least 11% below the top edge, shoulders cut by the bottom edge. Everything important must sit inside a centred circle of 80% of the image width (the image will be cropped to a circle).
Background: simple, dark: deep purple-black (#140A0E at the edges to #4A1F3D at the centre) with a soft orange-red lava glow and a few ember sparks behind his head, clearly darker than his face so the gold crown pops. No scenery, no other characters.
Style: bold clean dark outline, 2-3 tone cel shading, warm rim light from the right, slightly pixel-textured detail like the references. It must stay readable when shrunk to 110 px.
NEGATIVE: <rule block above>
```
ผลิต 2-3 ตัวเลือกให้ Claudy คัดหนึ่ง (สีหน้ายิ้มมั่นใจ/ยิ้มกว้างขึ้น/นิ่งขรึม)

### 5.3 โปรไฟล์ แนว ข
ไม่ใช้ ImageGen — ทำด้วย Pillow ตามหัวข้อ 2

---

## 6. รายการไฟล์ส่งมอบสุดท้าย + วิธีวางโลโก้จริง

โฟลเดอร์: Claudy กำหนด (ผมไม่แก้ repo AVEGEE) · รูปให้คุณเป้ดูส่งที่ `Output/Review/` ตามกติกา · ไฟล์อัปโหลดเป็น **png/jpg ไม่ใช่ webp**

| # | ไฟล์ | ขนาด | รูปแบบ | ใช้ |
|---|---|---|---|---|
| 1 | `raw/banner-bg-3840x2160.png` | 3840x2160 | PNG | ภาพพื้นไม่มีตัวอักษร (เก็บไว้ทำใหม่) |
| 2 | `raw/profile-yama-raw.png` (2-3 ตัวเลือก) | 1024x1024 | PNG | ผลดิบ ImageGen แนว ก |
| 3 | `avegee-profile-yama-1024.png` | 1024x1024 | PNG | FB/IG/TikTok/YouTube(ย่อเอง)/Discord |
| 4 | `avegee-profile-yama-400.png` | 400x400 | PNG (+ `.jpg` q92 สำรอง) | X |
| 5 | `avegee-profile-mono-1024.png` + `-400.png` | 1024 / 400 | PNG | แนว ข (ให้คุณเป้เทียบ) |
| 6 | `avegee-banner-master-A-3840x2160.png` | 3840x2160 | PNG | master + tagline A |
| 7 | `avegee-banner-master-B-3840x2160.png` | 3840x2160 | PNG | master + COMING TO STEAM |
| 8 | `avegee-fb-cover-{A,B}-1640x924.png` | 1640x924 | PNG | Facebook |
| 9 | `avegee-yt-banner-{A,B}-2560x1440.jpg` | 2560x1440 | JPG q90 ≤ 6 MB | YouTube |
| 10 | `avegee-x-header-{A,B}-1500x500.png` | 1500x500 | PNG (≤5 MB; เกินให้ JPG) | X |
| 11 | `avegee-discord-banner-{A,B}-1200x480.png` | 1200x480 | PNG | Discord (เก็บไว้ ต้อง Nitro) |
| 12 | `proof-overlay.png` | 3840x2160 | PNG | ภาพตรวจ: วาดกรอบ YT safe, โซน R, วงกลมโปรไฟล์ FB/X, แถบ crop ทุกช่อง ทับ master (ไม่อัปโหลด) |
| 13 | `proof-circle-110.png` | 330x110 | PNG | แถบเทียบโปรไฟล์ทุกแนวที่ 110 px วงกลม (ไม่อัปโหลด) |
| 14 | `build.py` + `README.md` สั้นๆ | — | — | สคริปต์ประกอบ + ฟอนต์/ใบอนุญาต/ค่าสีที่สุ่มจริง |

ตัวแปร C (ไทย) ผลิตเพิ่มเมื่อคุณเป้ขอ (ไฟล์ชื่อ `-C-`)

### วิธีวางโลโก้จริง (Pillow, ทำที่ master 3840x2160)
```python
bg   = Image.open("banner-bg-3840x2160.png").convert("RGBA")
logo = Image.open("<AVEGEE>/img/ui/logo-eng.webp").convert("RGBA")   # ตรวจ alpha ก่อน ถ้าไม่มี alpha ให้รายงาน
W    = 1100; H = round(logo.height * W / logo.width)                  # = 502
logo = logo.resize((W, H), Image.LANCZOS)                             # ย่อเท่านั้น ห้ามขยาย
glow = radial_dark_ellipse(center=(1350, 1050), rx=900, ry=420, alpha=0.45)  # สีดำ #140A0E ช่วยตัดพื้น (ทำเฉพาะถ้าพื้นไม่มืดพอ)
bg.alpha_composite(glow); bg.alpha_composite(logo, (800, 790))
# tagline: IBM Plex Sans Thai SemiBold ~60 px (auto-ลดได้ถึง 52 px จนกว้าง <= 1100), กึ่งกลาง x=1350, y~1349
# ไล่สี #F3D08A -> #C9923F แนวตั้ง + เงา #231F20 offset (4,5)  (วาดเงาก่อน เติมสีทีหลัง)
```
ห้ามบิด/ยืดโลโก้ ห้ามเติมสี/เอฟเฟกต์ใหม่บนตัวโลโก้ · ห้ามวาดตัวอักษรโลโก้ใหม่ด้วย ImageGen เด็ดขาด

ตัดแต่ละช่องตามตาราง 3.3 แล้วย่อด้วย LANCZOS · JPG ให้ `quality=90, optimize=True, subsampling=0`

### โมโนแกรม (แนว ข)
1. โหลด `logo-eng.webp` → alpha > 8 → `scipy.ndimage.label` → เลือกก้อนซ้ายสุดที่ใหญ่ที่สุด (= "A" + เงา) → ครอปตาม bbox
2. ย่อ/ขยายให้สูง 540 px (LANCZOS) วางกึ่งกลางพื้น 1024 ไล่สี (radial #4A1F3D→#140A0E) เลื่อนลงเล็กน้อยเพื่อชดเชยเงา
3. ตรวจตาไม่เหลือเศษตัว V

---

## 7. เกณฑ์ตรวจรับ (Claudy ใช้ตอนรับงาน Codex)

ตอบ PASS หรือ FIX LIST เรียงเลขตามนี้

1. ไฟล์ครบตามตารางหัวข้อ 6 ขนาดพิกเซลตรงเป๊ะ รูปแบบ png/jpg (ไม่มี webp) JPG ของ YouTube ≤ 6 MB, X ≤ 5 MB
2. **โลโก้เป็นของจริง** — เปิดเทียบกับ `logo-eng.webp` สีทอง เงา ลายเถา และตัวอักษรเหมือนต้นฉบับ ไม่เบลอ ไม่เพี้ยน ไม่ถูกยืด (ถ้า ImageGen วาดตัวอักษรโลโก้เอง = FAIL)
3. **ไม่มีตัวอักษรแปลกๆ ใน ImageGen** — ไม่มีอักขระมั่ว ลายน้ำ ไอคอนแพลตฟอร์ม; ข้อความที่มีมีแค่ tagline ที่วางด้วยโค้ด สะกดตรงเป๊ะ: `Hell needs a CEO. Temporarily.` / `COMING TO STEAM` (ห้ามวันขาย/Wishlist/เนื้อหาโรงพิมพ์)
4. **ยามาตรงต้นฉบับ** — ผิวแดง เขาสั้น 2 ข้าง มงกุฎทองยอดแหลม เสื้อดำขลิบทองซับในแดง เป็น SD/ชิบิ (หัวโตสัดส่วนเดียวกับสไปรต์) · สไตล์ตรงภาพ cover-v4
5. **วางเทียบ `proof-overlay.png`**: โลโก้ + tagline + ยามาอยู่ใน YouTube safe (760-3080 x 763-1397) ครบ · โซน R ไม่มีใบหน้า/ข้อความ/ตัวละคร
6. **ตัดครอปทุกช่องแล้วยังอ่านออก:** แถบกลาง FB (y 150-774 ของ 1640x924) เห็นโลโก้+tagline ครบ, X 1500x500 โลโก้ไม่ชนมุมโปรไฟล์ (ทดสอบวางวงกลม 134 px ที่มุมซ้ายล่าง), YT 1546x423 กลางอ่านออก
7. **โปรไฟล์อ่านออกที่ 110 px วงกลม** (`proof-circle-110.png`): เห็นมงกุฎทอง + ใบหน้า + เขา ไม่มีส่วนสำคัญถูกวงกลมตัด (ยอดมงกุฎไม่ทะลุ) · ทองตัดกับพื้นมืดชัด
8. **ความปลอดภัยเนื้อหา:** ไม่มีรูปพระ/พระสงฆ์/จีวรส้ม/สัญลักษณ์ศาสนาจริง/ท่าไหว้ · ไม่มีคนแขวน ตะแลงแกง เลือด · ไม่มีโลโก้แพลตฟอร์ม · ไม่มีอะไรของโรงพิมพ์/ชื่อจริง/อีเมล
9. contrast: tagline อยู่บนพื้นมืด อ่านชัดที่ขนาด X header (ความสูงตัวอักษร ≥ ~22 px ที่ 1500x500)
10. ตัวแปร A/B ต่างกันเฉพาะบรรทัดข้อความ ภาพเหมือนกันทุกพิกเซล · ฟอนต์ไทย (ถ้าผลิตตัวแปร C) ไม่มีสระ/วรรณยุกต์เพี้ยน
11. ไม่แตะไฟล์ใน repo AVEGEE (ผลทั้งหมดอยู่ในโฟลเดอร์ผลลัพธ์ที่กำหนด)

หมายเหตุสำหรับ Claudy: แพลตฟอร์ม Meta/TikTok/YouTube อาจติดป้าย "AI info"/ขอให้เปิดเผยภาพที่สร้างด้วย AI — ข้อความเปิดเผยเตรียมไว้แล้วในหัวข้อ 8 ของไฟล์ Rae (เป็นทางเลือกที่คุณเป้ตัดสิน)

---

## 8. สรุปสิ่งที่ยังต้องให้คนตัดสิน/ตรวจ
- คุณเป้เลือก: โปรไฟล์ ก หรือ ข · tagline A / B (ไม่มี) / C
- [ตรวจ] ตัวเลขทุกแพลตฟอร์มในหัวข้อ 1 (โดยเฉพาะ FB cover, Discord banner Nitro, ขนาดไฟล์ X) — ดูหน้าอัปโหลดจริงก่อนตัดไฟล์
- [ตรวจ] สีทองโลโก้ที่ให้ Codex สุ่มจากไฟล์จริง
- ขาด: โลโก้ต้นฉบับความละเอียดสูง/เวกเตอร์
