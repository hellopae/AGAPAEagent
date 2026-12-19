# แผน feedback ฉากต่อสู้ + UI 17 ธ.ค. 2569

ฐาน: AVEGEE origin/main 5ff211ce · Claude 5h 72% (reset 15:00) · Codex ยังรันคิวท่าต่อสู้ (W1→…→DM2/DM3) ไม่แตะ
ลำดับ (ฝั่ง Claude ทีละงาน): T1 → T4 (งานเล็ก) → T2 → T3 · แต่ละงาน Toby ทำบน worktree ใหม่จาก origin/main ล่าสุด → Dale รีวิว+merge → ตรวจที่ 8942

| ใบงาน | เจ้าของ | รหัส | เนื้องาน | ใบงาน |
|---|---|---|---|---|
| T1 | Toby → Dale | UI1 | เลือดวงแหวนเขียวรอบรูปยามา/ผู้ช่วย + แถบ MP/ความอิ่มใต้รูป ในหน้าเมือง (แบบ C) | briefs/2026-12-17-avegee-t1-hud-ring-toby.md |
| T2 | Toby → Dale | FX1 · FX2a · FX2b | ลูกไฟแบบ 2 เข้าฉากต่อสู้จริง ใหญ่ขึ้น + ทำให้ท่ายามาปล่อยไฟเห็นทัน | briefs/2026-12-17-avegee-t2-fireball-fx2-toby.md |
| T3 | Toby → Dale | BT1 · BT2 · BT3 · BT4 | ขุนแผนขนาดเท่าทีม · ห้ามยืนบนรั้ว · ประสานพิพากษาท่ายามาฟัน · ศัตรูพุ่ง→ค่อยขึ้น effect โดน | briefs/2026-12-17-avegee-t3-battle-fixes-toby.md |
| T4 | Toby → Dale | WN1 | 🪷 ไม่ขึ้นบน Windows 10 → ใช้ภาพ item-lotus + สแกน emoji ใหม่ที่ Win10 ไม่มี + เทสต์กันถอย | briefs/2026-12-17-avegee-t4-windows-emoji-toby.md |
| (รอ) | Codex | FX2b | ถ้า T2 พบว่ายามาไม่มีท่าร่ายไฟในชุดรบ → ใบงานวาด cast-fire (สเปกใน fireball-fx/NOTES.md) — **ถามคุณเป้ก่อน** | — |

## อัปเดต 17 ธ.ค. (หลัง T4)
- T1 ✅ main 57b7da32 · T4 ✅ main ba82b0d9 + a036edbd (Dale จำกัดลูป balance28b) · 8942 = a036edbd · รอคุณเป้ดูดอกบัวบน PC Win10
- T2 กำลังทำ (Toby, branch toby/t2-fireball-fx2)
- งานเพิ่ม (ยังไม่ปล่อย): **FL1** `tests/balance28b.test.mjs:365` `advanceZoneEventWave()` คืน false ~5% (flake เดิมของ main) — ไล่สาเหตุหลัง T3
- T2 ✅ Toby 5b140f23 (ลูกไฟแบบ 2 ใหญ่ขึ้น + วงชาร์จ + กล้องค้างที่ยามา) → Dale กำลังรีวิว/merge
- ท่ายามา: AN03/AN10 (คิว Codex) วาด cast แล้วแต่เป็นร่ายผ่านดาบ + ไทยมีผลึกน้ำแข็งในภาพ → **YC1** ใบงาน `briefs/2026-12-17-avegee-yc1-yama-cast-fire-codex.md` (ร่ายฝ่ามือ ไม่มี FX ในภาพ 4 ชุด + palm json) คิว `Output/Codex/runs/queue-1217-yc1.py` รันต่อหลัง poses+demo
- **T2b** (หลัง YC1 ผ่าน + W chain เข้า main): Toby ผูก cast-fire เข้า R.fire (วงชาร์จที่ palm เฟรม 2, ปล่อยที่เฟรม 3)
- T2 ✅ Dale merge main 5b140f23 · 3335/3335 pass · 8942 = 5b140f23
- T3 กำลังทำ (Toby แตกจาก 5b140f23)
- งานเพิ่ม (ยังไม่ปล่อย): **CB1** ก่อนเปิด Pages deploy อีกครั้ง — bump cache id ของ battle-fx.js / battle-fx-map.js / battle-fx-tex.js / ui.js (+ไฟล์ T1/T4) และผ่อน regex `$` ในเทสต์ tv5-r1c tv6-p tv6-v tv6-w fn1-border tw2 · ทำครั้งเดียวรวม T1–T4
- **BT5** ยามาตอนร่ายลูกไฟตัวเล็กกว่าท่ายืนถือดาบ → ส่งเพิ่มเข้า T3 (Toby กำลังทำ) 18:52
- **PF1** วาดรูปโปรไฟล์ยามาใหม่ 4 โซน (ทับไฟล์เดิม hero-yama-*-profile.webp) → Codex ใบงาน `briefs/2026-12-17-avegee-pf1-yama-profile-codex.md` คิว `queue-1217-pf1.py` ต่อหลัง YC1 → Claudy ตรวจ → ให้คุณเป้ดู compare.jpg ก่อน merge
- 19:00 คุณเป้: **demo ไว้หลังสุด** — DM3 (สคริปต์ manifest+แพ็ก) รันอยู่ ปล่อยจบ · คิวต่อ: YC1 → PF1 (เริ่มเองหลัง DM3) · **DM-final** แพ็ก demo ใหม่บน main ล่าสุดหลัง T3/YC1/PF1/W1–W3 เข้า main ครบ
- คุณเป้ถามเรื่องเสียงพากย์ท่าไม้ตาย (VO) — รอคำตอบเรื่องแหล่งเสียง ก่อนเปิดงานนำร่อง VO1
- 19:30 คุณเป้ตัดสิน VO: **เสียง AI + อัดเอง** (ประหยัด) แต่กังวลงานเยอะ → **VO1 นำร่องเล็ก** หลัง T3: Rae เขียนบท 5 ประโยคยามา (สั้น ≤3 คำ) + ใบอ่านอัด → คุณเป้อัดมือถือไฟล์เดียว ~10 นาที → Toby ตัดเสียงอัตโนมัติ/ปรับดัง/m4a → ใส่ `VOICE_LINES` ใน src/sfx.js + แถบเสียงพากย์แยก/ปิดได้ · AI ใช้เฉพาะเสียงที่คุณเป้พากย์ไม่ได้ (นิรา/สัตว์) ภายหลัง · ถ้าใช้ AI ต้องแจ้งบนหน้า Steam
- 19:45 คุณเป้อนุมัติ: FX1 นำร่อง TsubuNova 3 ท่า + Rae เขียนบท VO1 · **ลำดับฝั่ง Claude:** T3 → Dale merge T3 → **Rae VO1** (`briefs/2026-12-17-avegee-vo1-yama-script-rae.md`, งานสั้น ให้คุณเป้อัดระหว่างรอ) → **Toby FX1** (`briefs/2026-12-17-avegee-fx1-tsubunova-pilot-toby.md`) → Dale merge FX1 → Toby VO1-wire (เมื่อได้ไฟล์เสียง) · ฝั่ง Codex: DM3 → YC1 → PF1 → (ท้ายสุด) DM-final

## 20:15 — สถานะ
- T3 Toby เสร็จ (toby/t3-battle-fixes 222dd843, เทสต์ 3347/0) → Dale รีวิว+merge กำลังทำ
- Codex YC1 เสร็จ 19:13 (wt 20261217T120535Z-5bb9460c) Claudy ตรวจ contact sheet ผ่าน: มือเปิดดันไฟ ดาบอีกมือ ไม่มี FX
- Codex PF1 เสร็จ 19:22 (wt 20261217T121408Z-17e6482b) Claudy ตรวจผ่าน: ยิ้ม ตาประกาย ไม่มี 知識 · รอคุณเป้ดู Output/Review/2026-12-17-yc1-pf1/ ก่อน merge
- ถัดไป: Rae VO1 หลัง Dale จบ → Toby FX1 → merge YC1/PF1 (หลังคุณเป้ OK) → T2b

## สถานะล่าสุด (คืน 17 ธ.ค.)
- T3 merged main 222dd843 (Dale PASS 3347/0) · 8942 เสิร์ฟแล้ว
- VO1 Rae เสร็จ + Reese PASS → รอคุณเป้อัดเสียงใส่ input/vo1/ → Toby VO1-wire
- FX1 Toby เสร็จ (toby/fx1-tsubunova 60b77808, 3354/0, MIT OK) → Dale รีวิว+merge กำลังทำ · รอคุณเป้ตัดสินความสวยในเกม (น้ำแข็งนุ่ม/ขาวกว่าเดิม, โล่ทองเห็นจางเพราะโดมทองสว่าง)
- YC1/PF1 รอคุณเป้ OK ก่อน merge → แล้ว T2b
- ยังค้าง: CB1, FL1, หน้าเครดิตในเกม (ถ้าจะแสดง MIT ในเกม = Vera+Rae), DM-final ท้ายสุด
- 21:xx คุณเป้ OK PF1 (รูปโปรไฟล์ 4 โซน) → Dale merge หลัง FX1 · YC1 ไปพร้อม T2b
- คุณเป้ OK FX1 ทั้ง 3 ท่า + สั่ง "ทำ effect อื่นต่อได้เลย" → ใบงาน FX2 (รอบ A: น้ำแข็งซ้ำ/ผนึก/สะกดจิต/สายฟ้า · รอบ B: ไซเบอร์/น้ำ/เงา/แสง) · นอกศึก (เลเวลอัป วาร์ป แสงเหนือ) ยังไม่ทำ
- VO1: คุณเป้จะลองอัดเสียง
- คิว Claude: Dale FX1 (กำลังทำ) → Dale PF1 → Toby FX2a → Dale → Toby FX2b → Dale → T2b (ท่าร่ายไฟฝ่ามือ+ลูกไฟ) → VO1-wire เมื่อได้เสียง
- PF1 merged main 85b7aee4 (Dale PASS 3354/0) · FX1 merged 60b77808 · Toby FX2a เริ่มแล้ว
- FX2a Toby เสร็จ (0746421b, 3360/0): 6 ท่า · ข้าม blueFlameClose(ไฟ) faFuenSlash(ฟัน) สะกดจิต(18 บังตัว/68 ไม่ต่าง) → Dale merge กำลังทำ · ถัดไป FX2b
- FX2a merged main 0746421b (Dale PASS 3360/0) · Toby FX2b เริ่มแล้ว
- FX2b Toby เสร็จ (fee25ca5, 3366/0): 15 ท่า 6 ไฟล์ 4.55 MiB · ข้าม palmFromThrone (ท่าทุบ — รอคุณเป้ตัดสิน), karmaFracture (ฟัน) · effect บางบนท่าที่แรงอยู่แล้ว (gridviolet/tide ถอดได้) → Dale merge กำลังทำ · ถัดไป T2b
- 18 ธ.ค. FX2b merged main 163b2d9f (Dale PASS 3366/0 + แก้ notice usedFor) · Toby T2b เริ่มแล้ว

- 18 ธ.ค. T2b Toby เสร็จ branch toby/t2b-cast-fire 366ba6bd (3376/0) · ยามาร่ายท่าดันฝ่ามือ 4 ชุด ลูกไฟออกจากฝ่ามือ · เฟรม 1-4 เตี้ยกว่าท่ายืน 1-7% (ภาพวาดย่อตัว) · Dale กำลังรีวิว+merge
  - บั๊กเดิมที่พบ (ยังไม่แก้ รอคุณเป้ตัดสิน): FXO1 เอฟเฟกต์ทุกตัวเยื้องขวา-ล่างเท่าขอบ stage (~27/23 px ที่ 1280) · RM1 camera.reduced ไม่ตามการตั้งค่า reduced motion · อาวุธสกินอื่นตอนร่ายยังเห็นดาบประจำชุด
  - palmFromThrone รัศมีแสงทอง: ส่งภาพให้คุณเป้แล้ว รอตอบ
- 18 ธ.ค. T2b merged main 366ba6bd (Dale PASS 3376/0) · 8942 อัปเดตแล้ว · Toby เริ่ม FXO1 (เอฟเฟกต์เยื้องขอบ stage) ใบงาน briefs/2026-12-18-avegee-fxo1-effect-offset-toby.md
- 18 ธ.ค. คุณเป้อนุมัติ PT1 palmFromThrone รัศมีแสงทอง ("ใส่ได้เลยครับ") → รวมเป็น commit แยกใน branch FXO1
- 18 ธ.ค. FXO1+PT1 Toby เสร็จ branch toby/fxo1-offset a0457ba8 (3380/0) · เอฟเฟกต์ 6 ท่าตรงเป้า ≤0.3 px ทั้ง 1280/390 · Dale กำลังรีวิว+merge
  - ค้าง: LT1 ท่าอื่นของฝั่งเรายังเล็งตำแหน่งตอนกด (ที่ 390 ศัตรูขยับได้ ~60 px) ยังไม่ได้ตรวจ · RM1 camera.reduced
- 18 ธ.ค. FXO1+PT1 merged main a0457ba8 (Dale PASS 3380/0) · 8942 อัปเดตแล้ว · Toby เริ่ม LT1+RM1 ใบงาน briefs/2026-12-18-avegee-lt1-rm1-toby.md
- 18 ธ.ค. LT1+RM1 Toby เสร็จ branch toby/lt1-rm1 c7c567fe (3386/0) · ice 390 จาก 61 px → 0.3 · reduced motion/ปุ่มเอฟเฟกต์กล้องตามค่าปัจจุบันแล้ว · Dale กำลังรีวิว+merge
- 18 ธ.ค. LT1+RM1 merged main c7c567fe (Dale PASS 3386/0) · 8942 อัปเดตแล้ว
  - รอคุณเป้: ดูในเกม (T2b ท่าร่าย 4 ชุด, เอฟเฟกต์ตรงเป้า, palmFromThrone แสงจ้าไหม) · อาวุธสกินตอนร่ายต้องวาดเพิ่มไหม · ไฟล์เสียงพากย์ VO1 · hypnosis ลองใหม่ไหม
  - คิวที่ทำเองได้: FL1 flake balance28b · CB1 cache bump (ทำก่อน deploy) · DM-final สุดท้าย
- 18 ธ.ค. ~04:00 คุณเป้ "ทำต่อครับ" → Toby เริ่ม FL1 (balance28b flake) ใบงาน briefs/2026-12-18-avegee-fl1-balance28b-flake-toby.md
- 18 ธ.ค. FL1 merged main da7a7298 (Dale PASS 3386/0, balance28b 20/20) · 11:05 Dale เริ่ม CB1 cache bump รวบยอด ใบงาน briefs/2026-12-18-avegee-cb1-cache-bump-dale.md (ไม่เปิด deploy)
- 18 ธ.ค. CB1 merged main 8457ec7b (Dale 3390/0, ถอย id แล้วเทสต์ตก) · อ้าง deploy ล่าสุด 430dd00e (14 ธ.ค.) · bump 20 JS + 1 CSS + manifest fetch · 8942 อัปเดต · ไม่ได้ deploy
  - ค้าง IMG-CB: ภาพ 35 ไฟล์ที่ทับชื่อเดิม (hero-yama-profile, zone-boss-*, kuman-thong*, battle-lupin…) ไม่มี ?v= → ผู้เล่นที่มี cache อาจเห็นภาพเก่า · ทำตอนจะเปิด deploy
  - คิวที่ทำเองได้หมดแล้ว · ที่เหลือรอคุณเป้ (ดูในเกม, อาวุธสกินท่าร่าย, ไฟล์เสียง VO1, hypnosis) + DM-final สุดท้าย
- 18 ธ.ค. คุณเป้: ข้อ 1-2 (ดูในเกม, อาวุธสกินท่าร่าย) จะลองเล่นเอง · ขอลิงก์บท VO1 (ส่งแล้ว) · HY1 hypnosis "ทำได้เลยครับ" → Toby เริ่ม ใบงาน briefs/2026-12-18-avegee-hy1-hypnosis-fx-toby.md
- 18 ธ.ค. HY1 Toby เสร็จ branch toby/hy1-hypnosis eb83d411 (3395/0) · เลือก #68 hypnorings 645 KB จานพื้น+ลูกเหนือหัว · เบากว่าเดิมมาก (เดิมเสาริบบิ้นใหญ่) → ส่งภาพให้คุณเป้เลือกก่อน merge
- 18 ธ.ค. คุณเป้เลือก HY1 แบบใหม่ ("ใช้แบบใหม่ที่ Toby เลือกครับ") → Dale รีวิว+merge
- 18 ธ.ค. HY1 merged main eb83d411 (Dale PASS 3395/0) · 8942 อัปเดตแล้ว · คิวที่ทำเองได้หมด รอคุณเป้ลองเล่น + ไฟล์เสียง VO1
- 18 ธ.ค. 14:34 คุณเป้ส่งภาพพื้นที่เดินอาคารโซน 1 อีก 5 ห้อง (dab krajok sawan lokan sala · ห้องละ walk/layer/build) → input Output/Claudy/2026-12-18-z1-rooms-walk/input/ (ignored) · Codex CR2 เริ่มแล้ว ใบงาน briefs/2026-12-18-avegee-cr2-z1-rooms-walk-codex.md · เหลือดงต้นงิ้ว (ngiw) ยังไม่มีภาพ

- 18 ธ.ค. 15:40 — CR2 Codex จบ ready_for_review (run 20261218T073429Z-a7316cc8) รอ Dale รีวิวหลัง Rae · คุณเป้สร้างเพจ FB/IG เกม → ใบงาน Rae social profile
- 18 ธ.ค. 15:55 — CR2 Dale PASS merge main 8cc49fe9 (3411/0) preview ย้ายแล้ว · ภาพ Output/Review/cr2/ · ส่งภาพรวมคุณเป้
- 18 ธ.ค. — SB1 โซเชียล: Rae bio เสร็จ · Mind สเปก Output/Mind/2026-12-18-avegee-social-brand-spec.md · Codex SB1 เริ่ม (queue-1218-sb1) ผลที่ Output/Review/social/
- 18 ธ.ค. 17:40 SB1 Codex เสร็จ (wt 20261218T103150Z-7eae50a9 fc0cc443, art-src/promo/social) Claudy ตรวจ: โลโก้จริง ยามาตรง · ส่ง contact sheet คุณเป้ รอเลือกโปรไฟล์+แบนเนอร์
- 18 ธ.ค. Reese ตรวจชื่อ AVEGEE: เหลือง ไม่พบชนตรงตัว · Avici มีเกม Steam 2 เกม + TM US AVICI คลาส 9 · ฐาน TM เปิดไม่ได้ → คุณเป้ค้นเอง/ปรึกษาทนาย · คิวที่ทำเองได้หมด รอคุณเป้
- 19 ธ.ค. — SB2: คุณเป้ว่ายามาโซเชียลดูแก่นซนไป → โปรไฟล์ใช้รูปโปรไฟล์ในเกม · แบนเนอร์เปลี่ยนเป็นยืนกอดหนังสือ ส่วนอื่นคงเดิม · Codex queue-1219-sb2 (ใบงาน briefs/2026-12-19-avegee-sb2-yama-gentle-codex.md) ผลที่ Output/Review/social/compare-sb2.jpg
- 19 ธ.ค. 13:40 SB2 Codex เสร็จ (wt 20261219T063401Z-3c47688b 670e589d) Claudy ตรวจผ่าน: โปรไฟล์=รูปในเกม 2× · แบนเนอร์ยามากอดหนังสือ ส่วนอื่นเดิม · ไฟล์ใหม่ Output/Review/social/ (ของเก่า sb1-old/) รอคุณเป้ดู
- 19 ธ.ค. — คุณเป้: เสียงพากย์ยังขาดตัวละครอื่น ไทย+อังกฤษ + อยากให้ยามาพูดตอนตัดสินโทษ → Rae VO2 บทตัดสิน ไทย+อังกฤษ (briefs/2026-12-19-avegee-vo2-yama-verdict-rae.md) · VO1 ยังไม่มีไฟล์เสียงใน input/vo1/ · รอคุณเป้ตอบ: รูปใหญ่ตอนคุย (นำร่อง) / บทตัวละครอื่น
- 19 ธ.ค. — คุณเป้: รูปเก่าใช้ได้ไหม ไม่ได้ก็วาดตัวอย่าง → Claudy ลองขยายรูปเก่า 512 = พิกเซลหนาสไตล์เก่าแตก ใช้ไม่ได้ → Codex PT1 วาดตัวอย่างยามา+นิรา 2 สีหน้า + mock หน้าจอ (briefs/2026-12-19-avegee-pt1-talk-portrait-sample-codex.md) ผล Output/Review/talk-portrait/
- 19 ธ.ค. VO2 บทตัดสิน: Rae เสร็จ → Claudy ตัดกลุ่มหอส่องกรรม + Lokantara Hell → Reese FIX LIST 4 ข้อ (อังกฤษ) Claudy แก้เอง จบ · ไฟล์ Output/Rae/2026-12-19-vo2-yama-verdict-script.md · รอคุณเป้อัดใส่ input/vo2/th + en
- 19 ธ.ค. 14:40 PT1 Codex เสร็จ (wt 20261219T073424Z-aaeae699) Claudy ตรวจผ่าน: ยามา/นิรา 2 สีหน้า สไตล์ตรงแบนเนอร์ + mock 3 ภาพ · Output/Review/talk-portrait/ · รอคุณเป้ตัดสินใจทำระบบจริง
- 19 ธ.ค. PT1b เริ่ม: คุณเป้ให้ยามาตรงตัวเดิมในเกม (ผิวแดงเข้ม หน้าสุภาพ กอดหนังสือแนบอก) + ภาพตอนคุยสูงครึ่งจอ · ใบงาน briefs/2026-12-19-avegee-pt1b-talk-portrait-fix-codex.md
- 19 ธ.ค. คุณเป้: โปรไฟล์ในเกม (PF1 merged 85b7aee4) + แบนเนอร์/โปรไฟล์โซเชียล SB2 ก็เป็นยามา version ใหม่ → คิว Codex ต่อจาก PT1b: **PF1b** (โปรไฟล์ 4 โซน on-model ทับไฟล์เดิม) → **SB3** (โซเชียล ใช้โปรไฟล์ PF1b) · queue-1219-pf1b-sb3.py · PF1b ต้องให้คุณเป้ OK + Dale merge
- 19 ธ.ค. 16:37 PT1b เสร็จ (wt 20261219T093031Z-661cdea8) Claudy ตรวจผ่าน: ยามา on-model ผิวแดงเข้ม กอดหนังสือแขนไขว้ · mock สูงครึ่งจอ (นิราใน mock-room หรี่ไม่ชัด = ปรับตอนทำระบบจริง) · ส่งคุณเป้ดู
- 19 ธ.ค. 16:51 PF1b เสร็จ (wt 20261219T093748Z-cca660dc commit 33c7560a ทับ 4 ไฟล์ profile) + SB3 เสร็จ (wt 20261219T094537Z-c458bf3d commit 13d5fa44) Claudy ตรวจผ่าน: on-model ทั้งคู่ · SB2 ย้ายไป Output/Review/social/sb2-old/ · PF1b รอคุณเป้ OK → Dale merge
- 19 ธ.ค. คุณเป้: (1) โปรไฟล์ในเกม PF1b OK → Dale merge (briefs/2026-12-19-avegee-pf1b-merge-dale.md) (2) แบนเนอร์ SB3 OK แต่โปรไฟล์ชฎาสั้น → Codex **PF1c** แก้ชฎาโซน 1 (ใช้ทั้งในเกม+โซเชียล) (3) รูปตอนคุยขนาด PT1b OK "ทำต่อได้เลย" → Codex **PT2** รูปตอนคุยทีมโซน 1 (img/talk/) + Toby **TK1** ระบบคุยใหม่ · คิว Codex queue-1219-pf1c-pt2.py · คิว Claude: Dale PF1b → Toby TK1 → Dale รีวิว TK1+PT2+PF1c
- 19 ธ.ค. Dale merge PF1b → AVEGEE main 2881b9dc + cache-bust CATALOG_VERSION -pf1b b309652c (3411/0) · Toby TK1 เริ่มแล้ว
- 19 ธ.ค. 17:43 PF1c เสร็จ (wt 20261219T103601Z-61c8ae2b commit 897d576b) Claudy ตรวจผ่าน ยอดชฎาสูงแล้ว · โปรไฟล์โซเชียลคัดลอกทับ Output/Review/social/ · รอคุณเป้ OK → Dale merge **เฉพาะ** img/hero-yama-profile.webp + art-src/yama-profile-pf1b/th-1024.png (branch ฐานก่อน PF1b ชนไฟล์ไบนารี · ไม่เอา art-src/promo/social 40MB เข้า main) + bump CATALOG_VERSION -pf1c · Codex PT2 กำลังวาด
- 19 ธ.ค. 17:51 PT2 เสร็จ (wt 20261219T104335Z-3dfa83ee commit 89be1078) img/talk/ 10 ไฟล์ 640×960 · Claudy ตรวจผ่าน on-model ทุกตัว · ตอน merge: Toby TK1 แปลงยามา/นิราเองชื่อเดียวกัน → ใช้ของ PT2 หรือของ Toby อย่างใดอย่างหนึ่ง (ชนไบนารี)
- 19 ธ.ค. คุณเป้ส่งเสียง VO1 (input/vo1/Yama fight.m4a 16 ประโยค แก้บท 9 ประโยค — บันทึกท้าย Output/Rae/2026-12-17-vo1-yama-script.md) · ใบงาน Toby **VO1-wire** briefs/2026-12-19-avegee-vo1-wire-toby.md คิวหลัง TK1
- 19 ธ.ค. คุณเป้อัด fire-A ใหม่ (Fire.m4a 1.2 วิ) + VO2 หน้าสอบสวนเหลือ 4 ประโยค (Invest.m4a: ลงทัณฑ์/ประตูสวรรค์/พักคดี/ขังไว้ก่อน) → รวมในใบงาน Toby VO1-wire
- 19 ธ.ค. คุณเป้ขอบทอังกฤษชุดใหม่ (ตรงบทไทยที่อัด 16+4) → ใบงาน Rae briefs/2026-12-19-avegee-vo-en-yama-rae.md → Reese ตรวจ · คิว Claude: Toby TK1 (กำลังทำ) → Rae VO-EN → Reese → Toby VO1-wire → Dale
- 19 ธ.ค. คุณเป้ขอบทตัวละครอื่น (ท่าไม้ตาย + ฟัน/โดนตีใช้ร่วมกัน · หญิงต้องพากย์แยก) → ใบงาน Rae **VO3** briefs/2026-12-19-avegee-vo3-other-characters-rae.md ทำรอบเดียวกับ VO-EN → Reese ตรวจทั้งคู่
- 19 ธ.ค. คุณเป้: ไม่พากย์บทคุยบนแผนที่/ในอาคาร (บทเยอะ ไฟล์หนัก) — พากย์แค่ศึก + สอบสวน
- 19 ธ.ค. Toby TK1 เสร็จ (toby/tk1-talk-portrait 08d99980, 3421/0) Claudy ดูภาพ: ใช้ได้ กล่องโปร่งเห็น HUD ทะลุ → แก้ตอน merge · ตัดสิน: นิรายังเปิดโต๊ะทีม · คุณเป้: เสียงตอนคุยยังไม่ต้อง · ถัดไป Dale รีวิว+merge TK1+PT2 (briefs/2026-12-19-avegee-tk1-pt2-merge-dale.md) → Rae VO-EN+VO3 → Reese → Toby VO1-wire
- 19 ธ.ค. คุณเป้: "เพิ่มงานรูปครึ่งตัวของตัวละครต่างๆ เข้าคิว" → Codex PT3 บูรพา / PT4 ปัจฉิม / PT5 ไซเบอร์ (ยามา×2 นิรา×2 ทัณฑ์ เพลิง กานต์ บุญ ดำ ยาม คนงาน · PT3 แถมคนงานโซน 1) queue-1219-pt345.py · หลังเสร็จ: ต้องผูก worker kind → worker-<zone> ใน talk-portraits.js (งานโค้ดเล็ก รวมรอบ merge ถัดไป)
- 19 ธ.ค. คุณเป้ OK PF1c (ชฎาโซน 1) → Dale merge เฉพาะ 2 ไฟล์ + CATALOG -pf1c (briefs/2026-12-19-avegee-pf1c-merge-dale.md) คิวต่อจาก Dale TK1+PT2 · โปรไฟล์โซเชียลใช้ไฟล์ใน Output/Review/social/ (PF1c)
- 19 ธ.ค. Dale merge TK1+PT2 → AVEGEE main 62d9d7aa (3421/0) กล่องทึบแล้ว · 8942 เสิร์ฟ main · ข้อสังเกต: วง HUD ทีมโผล่ข้างรูปครึ่งตัว (ซ่อนได้ถ้าคุณเป้ต้องการ) · Dale PF1c เริ่มแล้ว
- 19 ธ.ค. 19:16 Codex PT3/PT4/PT5 เสร็จ (c0b68538 / 8ad9c026 / 7ccff6b4) Claudy ตรวจผ่าน on-model · ไฟล์ west ยามา/นิรา ~445KB ต้องบีบ · ใบงาน Dale merge briefs/2026-12-19-avegee-pt345-merge-dale.md (+ผูกรูปคนงาน) · คิว Claude: Dale PF1c (กำลังทำ) → Rae VO-EN+VO3 → Dale PT345 → Toby VO1-wire
- 19 ธ.ค. Dale PF1c merged main 58c2dfd0 (3421/0, CATALOG -pf1c) · Rae VO-EN+VO3 เริ่มแล้ว
- 19 ธ.ค. Rae VO-EN + VO3 เสร็จ → Reese FIX LIST (fire EN, เกรซหญิง, Lokantara Breaker, Karma Mirror ฯลฯ) → Rae แก้ 1 รอบ Claudy ตัดสินกลุ่มเสียง (Cypher/เมกุมิ/บัฟเฟอร์ = A · ซิบิล/นัวร์ = B · โพเอน่า = C · เกรซ = D) ปิดงาน · ส่งบทคุณเป้ · Dale PT345 merge เริ่ม
- 19 ธ.ค. Dale PT3-5 merged main e8ac57aa (3421/0) · รูปคุย 44 ไฟล์ · คนงานใช้ worker-<zone> · west บีบเหลือ ~95KB · IMAGE_REVISIONS pt345 · ข้อสังเกต: รูปยามาตอนคุยตามชุด (outfit) ไม่ตามโซน — ถามคุณเป้ · ถัดไป Toby VO1-wire
- 19 ธ.ค. Toby VO1-wire เสร็จ branch toby/vo1-wire d69af7be (3432/0) · 20 mp3 312KB · ส่งไฟล์รวม 00-all-in-order.mp3 ให้คุณเป้ฟัง · Dale รีวิว/merge briefs/2026-12-19-avegee-vo1-merge-dale.md
- 19 ธ.ค. Dale VO1 PASS merged main 87e56946 (3432/0) · hurt chance 1/3 ถูกแล้ว (sim 20-33%) · worktree Toby เก็บไว้รอคุณเป้ฟัง · คิว Claude ว่าง: รอคุณเป้ฟังเสียง + ตอบ 3 คำถาม (ชุดยามาตอนคุย outfit/zone, ซ่อนแถบทีม, banner A/B) + อัด vo-en/vo3
- 19 ธ.ค. คุณเป้ตัดสิน: (1) รูปยามาตอนคุยตามชุดที่ผู้เล่นเลือก = คงเดิม (2) รูปคุยทับแถบทีม (ไม่ซ่อน) → ใบงาน Toby TK2 briefs/2026-12-19-avegee-tk2-talk-over-hud-toby.md (3) Banner ใช้แบบ B (Output/Review/social/*-B-*)
- 19 ธ.ค. Toby TK2 0a559140 (3436/0): ชั้นถูกอยู่แล้ว ปัญหาจริง = HUD มองทะลุพื้นโปร่ง+กดทะลุได้ → inert+หรี่ team-hud · Claudy ผ่าน เก็บการหรี่ · สั่งเพิ่ม HUD ซ้ายล่างแบบเดียวกัน (รอบเดียว) → แล้ว Dale รีวิว/merge
- 19 ธ.ค. Toby TK2 รอบ 2 f5a7fc87 (3437/0) inert+หรี่ HUD ซ้ายล่างด้วย · Claudy ดูภาพผ่าน · Dale รีวิว/merge briefs/2026-12-19-avegee-tk2-merge-dale.md
- 19 ธ.ค. Dale TK2 PASS merged main a114a792 (3437/0) · worktree tk2 ลบแล้ว · คิว Claude ว่าง: รอคุณเป้ฟังเสียง VO1 + อัด vo-en/vo3
- 20 ธ.ค. คุณเป้อัดใหม่ท่อนแตก input/vo1/Rerec-1220.m4a (3 ก้อน) → Toby VO1b briefs/2026-12-20-avegee-vo1b-recut-toby.md · คุณเป้ขอกรอบคำพูดทองสวยขึ้น → Codex TK3 วาด 3 แบบให้เลือก briefs/2026-12-20-avegee-tk3-talk-frame-art-codex.md → เลือกแล้ว Toby เสียบ
- 20 ธ.ค. Toby VO1b f2c89bcc (3437/0) ก้อนตรงคุณเป้ · hurt-B ไม่ต้องเร่งแล้ว · VOICE_VER=vo1b · Dale merge
- 20 ธ.ค. Codex TK3 เสร็จ wt 20261219T171048Z-048048c2 commit 402410c8 · 3 แบบ A กนกคู่ / B ประจำยามแดงชาด / C นาคแกะสลัก · Claudy ตรวจผ่าน ส่งคุณเป้เลือก (Output/Review/talk-frame/)
- 20 ธ.ค. Dale VO1b PASS merged main eef91df7 (3437/0) · รอคุณเป้เลือกกรอบ TK3 A/B/C
- 20 ธ.ค. คุณเป้เลือกกรอบ B → Toby TK3 เสียบ briefs/2026-12-20-avegee-tk3-talk-frame-b-toby.md
- 20 ธ.ค. คุณเป้เพิ่ม: ซ่อน bubble บนหัวตอนคุย + รูปหันเข้ากลาง (Claudy จัดทิศ 36 รูป) → ส่งเข้า Toby TK3 รอบเดียวกัน
- 20 ธ.ค. Toby TK3 เสร็จ 1057fed6+97377b22 (3442/0) กรอบ B + ซ่อน bubble + flip · Claudy ดูภาพผ่าน · Dale merge briefs/2026-12-20-avegee-tk3-merge-dale.md
- 20 ธ.ค. คุณเป้ตัดสิน: ไอคอนบนแผนที่ (📜 ❗ 💬) เก็บไว้ตอนคุย ไม่ซ่อน
- 20 ธ.ค. Dale TK3 PASS merged main 1e36862b (3442/0) · worktree/branch tk3 ลบแล้ว · คิว Claude ว่าง: รอคุณเป้ตรวจในเกม + อัด vo-en/vo3
