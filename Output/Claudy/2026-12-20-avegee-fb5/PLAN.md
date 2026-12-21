# แผน FB5 — feedback AVEGEE 20 ธ.ค. 2569

ฐาน: AVEGEE main `1e36862b` (3442/0) · Codex reset 100% · คุณเป้: งานส่วนใหญ่ส่ง Codex / GPT-6.3-Astra
ต้นฉบับ: `owner-comments.md` · กติกากลางทุกใบ: `briefs/2026-12-20-avegee-fb5-common.md`

## วิธีเดิน
- **Codex สายเดียว (chain)** ทีละ run ต่อ worktree กัน: C1 → C2 → C3 → C4 → C5 → C6 → C7 → C8 → W1 · โมเดล gpt-6.3-astra (ค่า config) effort high
  - สคริปต์ `Output/Codex/runs/queue-1220-fb5.sh` · log `queue-1220-fb5.log` · หยุดเองถ้า run ไม่ ready หรือ rate_limited
- **Astra A1** (อ่านอย่างเดียว) รันขนานตอนนี้ → Claudy เขียนใบงาน W1 จากผล → ต่อท้ายสาย
- **Claude**: Claudy ตรวจภาพหลักฐานทุก run · Dale รีวิว+merge ทีละช่วง (สายเป็นเส้นตรง merge commit ของขั้นที่ตรวจผ่านเข้า main ได้เลย) · ทีละ 1 งาน
- ตรวจในเกมที่ 8942 หลัง merge

| ใบงาน | เจ้าของ | รหัส | เนื้องาน | ใบงาน |
|---|---|---|---|---|
| C1 | Codex → Dale | MN1a · MN1b · EV1 · EV3 · EV4 · EV6 · EV8 · EV9a · EV13 · EV17 | แก้ข้อความ 8 ฉาก · ตัด popup PHANTOM ซ้ำ · ฉากภาพครึ่งตัวเดี่ยว → กล่องคุยใหม่ | briefs/2026-12-20-avegee-fb5-c1-story-text-talk-codex.md |
| C2 | Codex → Dale | MP1a · MP1b · MP2 · MP3 · MN2a · MN2b · MN2c · MN2d | ปุ่ม + มินิแมป/ข้อความระลอกชายแดน · กรอบวางอาคาร · คนงานสร้างเอง · หน้าโปรไฟล์พลัง · แปลงไฟล์กระจกใหม่ | briefs/2026-12-20-avegee-fb5-c2-town-ui-build-codex.md |
| C3 | Codex → Dale | EV12a · EV12b · EV15 | ลบแถบดำข้อความศึก · effect ระฆังทอง · ศึกพุ่งชนเพลิงแทรกคัตซีนยมทัต | briefs/2026-12-20-avegee-fb5-c3-battle-bar-bell-yomathat-codex.md |
| C4 | Codex → Dale | MP4a · MP4b · MP5a · MP5b · MP5c · MP5d | กระจกวิเศษใหม่ในห้อง+มินิเกม · แสงจากประตูผ่านเลนส์ · มินิเกมเต็มจอ ไม่มียามา | briefs/2026-12-20-avegee-fb5-c4-krajok-mirror-light-codex.md |
| C5 | Codex → Dale | MP1c | สแกน+ล้างขอบขาว sprite ศัตรูทั้งเกม | briefs/2026-12-20-avegee-fb5-c5-enemy-white-fringe-codex.md |
| C6 | Codex (วาด) → Dale | EV2 · EV16 | หนุมานขาขาด · แขนถือดาบยมทัต | briefs/2026-12-20-avegee-fb5-c6-cutscene-redraw-codex.md |
| C7 | Codex → Dale | NG1 | ดงต้นงิ้ว walk/layer/build/cloud | briefs/2026-12-20-avegee-fb5-c7-ngiw-walk-codex.md |
| C8 | Codex (+วาดยมทัต) → Dale | EV11a · EV11b | ยมทัตเดินลอย · ตรวจท่าเดินทุกตัว → รายการสั่งวาด | briefs/2026-12-20-avegee-fb5-c8-walk-anim-audit-codex.md |
| A1 | Astra (อ่าน) | EV9b · EV9c · EV10 | แผนดาบฟ้าฟื้น: ข้อมูล/สมดุล/เปลี่ยนดาบ/รายการภาพ/ลำดับจอ | briefs/2026-12-20-avegee-fb5-a1-fafuen-weapon-plan-astra.md |
| W1 | Codex (โค้ด+วาด) → Dale | EV9b · EV9c · EV10 | ตามแผน A1: fafuen +10% / crit +3pt · มอบทั้ง 2 คำตัดสิน + เซฟเก่าย้อนหลัง · popup ดูอาวุธ · ภาพทางเลือก B (ฟัน+ยืน+เจ็บ+ร่าย 4 ชุด) | briefs/2026-12-20-avegee-fb5-w1-fafuen-weapon-codex.md |

| A2 | Astra (อ่าน) → คุณเป้เลือก | RW1 | เสนอของพิเศษให้ยามาจาก event ศัตรูโซน 2–4 (ใช้โมเดลข้อมูลเดียวกับ A1) · รัน A2 ต่อจาก A1 · ทำจริงหลังคุณเป้เลือก | briefs/2026-12-20-avegee-fb5-a2-event-rewards-plan-astra.md |
| W2 | Codex (โค้ด+วาด) → Dale | RW1 | ดาบเงาลวง (โลกิ) + ดาบแสงพิทักษ์ (ลูเมน-01) ตาม A2 · กระบองหงอคงตัดออก | briefs/2026-12-20-avegee-fb5-w2-loki-lumen-swords-codex.md |
| A3 | Astra (อ่าน) | RW2 · RW3 | แผน event โอโรจิ→ซูซาโนโอะ→ดาบคุซานางิ (โซน 2) + ระบบของที่ระลึก 7 ชิ้น (ขายพ่อค้านรก / ชั้นวางศาลาน้ำชา) | briefs/2026-12-20-avegee-fb5-a3-orochi-souvenir-plan-astra.md |
| S1 | Codex → Dale | RW3 | ของที่ระลึก 7 ชิ้น + ขายพ่อค้านรก + แท็บ "ของที่ระลึก" ในกระเป๋า (คุณเป้เปลี่ยนจากชั้นวางศาลาน้ำชา 20 ธ.ค.) | briefs/2026-12-20-avegee-fb5-s1-souvenirs-codex.md |
| R1 | Rae → Reese | RW2 · RW3 | บทคดีโอโรจิ+ซูซาโนโอะ+คุซานางิ และข้อความของที่ระลึก TH/EN ตามแผน A3 | briefs/2026-12-20-avegee-fb5-rw23-script-rae.md |
| B1 | Toby → Dale | BV1a BV1b BV2 BV3 BV4 | เสียงพากย์ศึก + ชื่อท่าประสานพิพากษา + anim ลูกไฟท่าไม้ตาย + พุ่งชนเพลิง + จังหวะโดนตี | briefs/2026-12-20-avegee-fb5-b1-battle-voice-anim-toby.md |
| K1 | Codex → Dale | RW2 | event โอโรจิ คดี 9 โซน 2 + ศึก + ดาบคุซานางิ (+11%/คริ+3) + สำนวนย้อนหลังเซฟเก่า + ภาพ 30 ไฟล์ (หลัง R1) | briefs/2026-12-20-avegee-fb5-k1-orochi-kusanagi-codex.md |
## งานค้างเก่า (จาก PLAN 17 ธ.ค. 2026-12-17-avegee-battle-fb)
| รหัส | สถานะ | เรื่อง |
|---|---|---|
| O1 | รอคุณเป้ | ตรวจในเกม TK3 (กรอบคุย B) + อัดเสียง vo-en / vo3 / vo2 (บท Output/Rae/) |
| O2 | รอคุณเป้ตัดสิน | FXO1 effect เยื้องขวาล่าง · RM1 camera.reduced · อาวุธสกินตอนร่ายยังเห็นดาบประจำชุด (เกี่ยวกับ W1 ด้วย) · LT1 เล็งตำแหน่งท่าอื่น |
| O3 | ทำตอนจะ deploy | IMG-CB ภาพ 35 ไฟล์ทับชื่อเดิมไม่มี ?v= |
| O4 | งานสุดท้าย | DM-final แพ็ก demo (memory: demo ไว้หลังสุด) |

## บันทึก
- 20 ธ.ค. คุณเป้ส่ง FB5 (map1–5, menu1–2, e1–e17 ไม่มี e5/e7/e14) + ดงต้นงิ้ว 3 ภาพ → input/ (ignored) · ถอดข้อความครบใน owner-comments.md · แตก 8 ใบ Codex + 1 Astra
- 20 ธ.ค. คุณเป้เพิ่ม RW1: event ศัตรูโซนอื่นให้ของพิเศษยามาได้ → Astra A2 เสนอ (รันหลัง A1) → คุณเป้เลือก → ใบงาน Codex
- 20 ธ.ค. Astra A1 เสร็จ (Output/Astra/runs/20261220T110747Z-5539efe7/report.md) → Claudy ตัดสินตามข้อเสนอ เขียนใบงาน W1 (ต่อท้ายสายเอง) · Astra A2 เริ่ม
- 20 ธ.ค. Astra A2 เสร็จ (Output/Astra/runs/20261220T111718Z-188bf2b9/report.md): ชุดแรก โซน2 หงอคง กระบองห่วงทองจำลอง (+9%/คริ+6) · โซน3 โลกิ ดาบเงาลวง (+12%/ฟันซ้ำ 12%×15%) · โซน4 ลูเมน-01 ดาบแสงพิทักษ์ (+16%/ดูดบารมี 5% max2) · เสริม: ของสะสม 7 ชิ้น (กุญแจแพตช์ ผ้าประเจียด ตราสามเศียร …) → รอคุณเป้เลือก
- 20 ธ.ค. คุณเป้เลือก: อาวุธโลกิ+ลูเมน ✅ · กระบองหงอคง ❌ (ยามาต้องเป็นดาบ) → event ใหม่โอโรจิ+ดาบคุซานางิ · ของที่ระลึกครบ 7 + ขาย/ชั้นวางศาลาน้ำชา · Astra A3 เริ่ม · คิว Codex สาย B `queue-1220-fb5b.sh` รอสาย A จบแล้วทำ W2 → S1 → K1 (รอใบงานโผล่ ≤12 ชม./ขั้น)
- 20 ธ.ค. คุณเป้ "กันเครื่อง sleep" → caffeinate -w ผูกกับ queue fb5 (pid 12528) และ fb5b (37268)
- 20 ธ.ค. C1 ✅ ready 45c51897 · C2 ✅ ready 9f1a751b · C3 กำลังทำ — รอ Claudy ตรวจหลักฐาน → Dale merge
- 20 ธ.ค. Claudy ตรวจ C1 (ข้อความ+กล่องคุย 6 ฉาก ผ่าน · ลุงแจว/พ่อค้าควันทองยังไม่มีรูปคุย) + C2 (กรอบวางอาคาร=ฐาน, ชายแดนไม่มีป้ายระลอก ผ่าน · โปรไฟล์ยังไม่ได้ดูในเบราว์เซอร์) → Dale รีวิว+ดูเบราว์เซอร์+merge briefs/2026-12-20-avegee-fb5-c1c2-merge-dale.md
- 20 ธ.ค. Astra A3 เสร็จ (Output/Astra/runs/20261220T122811Z-fe248cd4/report.md): โอโรจิ = คดี 9 โซน 2 · วิญญาณหนีลงนรก ซูซาโนโอะตามจับ · คุซานางิ +11%/คริ+3 · ของที่ระลึกขาย 20–45 ซื้อคืน +10 · ชั้นวาง 8 ช่องศาลาน้ำชา ไม่มีโบนัส · ใบงาน Rae R1 รอ Dale จบ (Claude ทีละงาน)
- 20 ธ.ค. Dale PASS merge C1+C2 → AVEGEE main ecd48835 (3455/0 full.log Codex + 117 เทสต์บนผล merge) · 8942 เสิร์ฟ main ใหม่ · ภาพ Output/Review/fb5/c1c2/ · ข้อสังเกต: ยามาในโปรไฟล์กว้าง ~77% กรอบ (ใหญ่ขึ้น 2×) · Rae R1 เริ่ม
- 20 ธ.ค. Rae R1 เสร็จ (Output/Rae/2026-12-20-rw2-orochi-kusanagi-script.md 12 ส่วน + rw3-souvenir-text.md 7 ชิ้น) → Reese fact-check briefs/2026-12-20-avegee-fb5-rw23-factcheck-reese.md
- 20 ธ.ค. C3 ready c09279c4 · Claudy ตรวจภาพผ่าน: ข้อความบนศึกไม่มีแถบดำ (เหลือเงาอักษร) · แสงทองคุ้มกาย = โดมตอนร่าย + ไอคอนโล่เหนือหัวระหว่างมีผล + หายเมื่อหมด · EV15 หน้า3→ยามาพุ่งชนไฟ ยมทัตเหลือ 73/373→29 → หน้า4–5 → รางวัลเดิม · รอ Reese จบแล้ว Dale merge C3(+C4 ถ้าเสร็จ)
- 20 ธ.ค. Reese PASS บท RW2/RW3 (แก้เอง 5 จุด: ชื่ออาเมะโนะมุราคุโมะมาจาก Nihon Shoki ไม่ใช่ Kojiki, โฮซูกิ ฯลฯ · ประเจียดห้ามวาดบนพื้น) → เขียนใบงาน S1 + K1 แล้ว chain B จะหยิบเองหลัง W2
- 20 ธ.ค. คุณเป้เลือก: ของที่ระลึกโชว์ในแท็บกระเป๋ายามา ไม่ทำชั้นวางศาลาน้ำชา → แก้ใบงาน S1 แล้ว
- 20 ธ.ค. Dale PASS merge C3 → AVEGEE main f79144f3 · full suite 3460/0 บนผล merge · ภาพ Output/Review/fb5/c3/
- 20 ธ.ค. 23:40 คุณเป้ส่งคลิปศึก → BV1a/b BV2 BV3 BV4 → Toby B1 (branch toby/fb5-b1) briefs/2026-12-20-avegee-fb5-b1-battle-voice-anim-toby.md
- 21 ธ.ค. คุณเป้อัดเสียง: ไทย ประสานพิพากษา (→ B1 team-name) · ยามาอังกฤษ 17 · เสียงชื่อท่ายมทูต/ผู้ช่วยชาย ไทย 17 + อังกฤษ 17 → ใบงาน Toby VO2 (ต่อจาก toby/fb5-b1) briefs/2026-12-21-avegee-vo2-en-yama-helper-skill-voice-toby.md
- 21 ธ.ค. 01:35 คิว Codex A+B จบครบ ready_for_review ทั้ง 12 (C4 4c7ddaaa · C5 071acbe5 · C6 6c4e3b7d · C7 2acec61b · C8 f4707eff · W1 16437248 · W2 7d82ffd3 · S1 4e3a3e11 · K1 7cf771f1) — รอ Claudy ตรวจหลักฐาน (S1/K1 เร็วผิดสังเกต ต้องเช็คว่าภาพครบ) · caffeinate 8 ชม.
- 21 ธ.ค. Toby B1 เสร็จ (toby/fb5-b1 47cbe756, 3470/0, BV1a–BV4 ครบ, team-name ไทยใส่แล้ว) · VO2 ย้ายให้ Codex (ประหยัด Claude weekly 18%) · Dale merge2 = สาย Codex C4–K1 + B1
- 21 ธ.ค. Dale PASS merge2 → main 45dfc7e1 (b83f2afd สาย Codex C4–K1 + B1) · เทสต์เต็ม 3552/0 · ภาพ Output/Review/fb5/merge2/ · Claudy ดู K1 flow ผ่าน · K1 HP บอสจริง 475 (Codex ปรับจาก 380) · A4 (ท่าเดิน/กล่องคุยที่ขาด) คิวหลัง VO2
- 21 ธ.ค. 13:10 Codex VO2 (3264191b) + A4 (d622ed33) ready ตั้งแต่เช้า → Dale merge3 · คำถามคุณเป้: ชื่อท่าลูแปง (จอ 'หน้ากากพลิกจังหวะ' vs เสียง 'หน้ากากพิฆาต') · ชื่ออังกฤษท่ายมทูต 6 ตัวบนจอ
- 21 ธ.ค. คุณเป้ตอบ: ลูแปง → หน้ากากพิฆาต/Killer Mask · ยมทูต 6 ท่ามีชื่ออังกฤษ → ใบงาน Codex N1 รันเองเมื่อ merge3 ขึ้น main (wait-merge3-then-n1.sh)
- 21 ธ.ค. บ่าย คุณเป้: ยังไม่ได้ยินเสียงยามาฟัน/โดนตี (SF1) + ปีศาจไม่มีเสียง (SF2 เลือก CC0) → ใบงาน Toby SF1 (เริ่มหลัง Dale merge3)
- 21 ธ.ค. คุณเป้: คัตซีนตัดสิน 2 แบบ × 4 โซน (พิพากษา=ลงทัณฑ์+สวรรค์ · พักคดี+ขัง) เสียงยามาเล่นในคัตซีน → ใบงาน Codex VC1 รันเองหลัง N1 (wait-n1-then-vc1.sh)
- 21 ธ.ค. Dale PASS merge3 → main 397483f6 (A4 949dfe7f + VO2 7c0e4788) 3561/0 · ภาพ Output/Review/fb5/merge3/ · Toby SF1 เริ่ม · N1 ควรเริ่มเอง (wait-merge3-then-n1)
- 21 ธ.ค. Toby SF1 เสร็จ (b281fbcc+d50e6755, 3572/0) → Claudy merge เองด้วย Bash → main 6e22faf2 (tree = SF1 tip) · สาเหตุเครื่องคุณเป้ยังไม่ยืนยัน: แก้ช่องเสียงค้างเมื่อไฟล์ error + chance .9 + console.warn [voice] · เสียงปีศาจ CC0 20 ไฟล์ (audio/sfx/CREDITS.md)
- 21 ธ.ค. Claudy merge N1 (1245707b) เอง → main 5ba92941 · conflict cache tag index.html (ui.js คง sf1 + เติม vo2n) · เทสต์เต็ม 3574/0 · push แล้ว
