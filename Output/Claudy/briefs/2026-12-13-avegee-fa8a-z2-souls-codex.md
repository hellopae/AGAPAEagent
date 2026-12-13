# ใบงานวาด Codex FA8a — ท่าต่อสู้วิญญาณขัดขืนโซน 2 บูรพา ชุด A (5 แบบ) · 13 ธ.ค. 2569

Repo: AVEGEE (worktree ของ run นี้ แตกจาก main) · **งานวาดล้วน** ห้ามแก้ `src/` `tests/` `img/combat-animation-v1/manifest.json` · ImageGen ในตัวเท่านั้น (ห้าม Shado) · แนบภาพยืนต้นแบบทุกครั้ง · ห้าม commit/push/merge เอง

## ที่มา
คุณเป้ 13 ธ.ค. ขอท่าโจมตี ท่าไม้ตาย และท่าล้ม ให้ศัตรูครบทุกตัว · pilot FA1 คุณเป้ตรวจแล้ว "โอเค ทำต่อได้เลย" → **ทำเหมือนนักการเมืองใหญ่ (`soul-pol`) ใน FA1 ทุกอย่าง** (สเปก โครง ไฟล์ สไตล์ จังหวะ ท่ายอมจำนน)
- แบบหลัก (path เต็ม — worktree ใหม่ไม่มีไฟล์นี้):
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/img/foe-combat-v1/soul-pol/{attack,heavy,group,ko}.webp`
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/docs/art-reviews/2026-12-13-fa1-foe-anim-pilot/` (README, records.json, contact-sheet, GIF)
- ใบงาน FA1 (สเปกเต็ม): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-13-avegee-fa1-foe-anim-pilot-art-codex.md`
- แผน Astra (หัวข้อ 1.4, 3.1, 4, 7 — ระวังสลับตัว/หยิบภาพผิดรุ่น): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-13-avegee-foe-anim-plan.md`

## 5 แบบ (ใช้ภาพรุ่นตามตารางเท่านั้น — ห้ามหยิบรุ่นอื่น)
| stem (= โฟลเดอร์) | ใคร | ภาพยืน | ทิศภาพยืนดิบในสนาม |
|---|---|---|---|
| `spirit-worker-asia` | คนทำงาน | `img/Asia/spirit-worker-asia-v3.webp` | R |
| `spirit-executive-asia` | ผู้บริหาร | `img/Asia/spirit-executive-asia-v2.webp` | L |
| `spirit-officer-asia` | ข้าราชการ | `img/Asia/spirit-officer-asia-v3.webp` | R |
| `spirit-cleric-asia` | นักบวช (คดีขากลับ) | `img/Asia/spirit-cleric-asia-v3.webp` | R |
| `spirit-woman-asia` | หญิงทั่วไป | `img/Asia/spirit-woman-asia-v2.webp` | L |
R = เกมพลิกภาพยืนให้หันซ้าย · L = แสดงตามดิบ — ตรวจซ้ำด้วย `foeNeedsMirror()` (มีข้อยกเว้น v3 `V3_SOUL_FACING_RIGHT`) ใน `src/battle-facing.js` · atlas ใหม่ **วาดหันซ้ายเข้าหาทีมเรา** ในไฟล์เลย (face=1)

## แบบที่ผ่านแล้วเพิ่มเติม (ใช้ให้สม่ำเสมอ)
- วิญญาณโซน 1 ที่ Claudy ตรวจผ่านแล้ว (archetype เดียวกัน ชุดต่างโซน): `/Users/agapae/agapae-work/.codex-worktrees/20261213T055042Z-38a900c2/img/foe-combat-v1/` และ `/Users/agapae/agapae-work/.codex-worktrees/20261213T060006Z-4177a7bd/img/foe-combat-v1/` (review ใน `docs/art-reviews/2026-12-13-fa4a-z1-souls/` และ `fa4b-z1-souls/`) — **ท่าทางคล้ายของ archetype เดียวกันโซน 1 ได้ แต่หน้า/ชุด/ของในมือต้องเป็นของภาพยืนโซนบูรพาเท่านั้น** (ชุดโซน 2 ต่างจากโซน 1)
- ใส่ `contact` และ `face` ใน records.json ตามโน้ต `docs/handoffs/2026-12-13-fa2-foe-anim-wiring.md`

## ท่าต่อแบบ (เหมือน soul-pol)
attack 6 + hurt 2 (4×2) · heavy "ฟาดเฮือกสุดท้าย" 6 (3×2) · group "เสียงอาฆาตก้องศาล" 8 (4×2) · ko **ยอมจำนน ไม่ตาย** 5 (5×1, ถึงเฟรมสุดท้ายใน 300 ms)
- ท่าตีให้เข้ากับบุคลิก/ของในมือของแต่ละคน (เช่น คนทำงานเหวี่ยงแขนแรง ผู้บริหารชี้นิ้ว/ผลัก เด็กหญิงผลักเบา ๆ หญิงสูงวัยฟาดเบา ๆ) แต่ไม่โหด
- ยอมจำนน: สะดุ้ง → มือตก → ก้มหัว ลำตัวงอ หาง/ช่วงล่างลด → ทรุดต่ำ มือแนบอก → ก้มหน้ายอมจำนน ยังลืมตา · ร่างวิญญาณยังอยู่ ไม่จาง ไม่สลาย
- **ห้ามสลับตัว**: ล็อก ทรงผม อายุ เสื้อผ้า ของในมือ รูปร่าง ให้ตรงภาพยืนของตัวนั้นทุกเฟรม
- เรืองแสงติดตัวเล็กน้อยได้ · ห้ามคลื่นเสียง/FX ใหญ่ · ห้ามตัวอักษร เลือด บาดแผล

## ข้อกำหนดภาพ (เหมือน FA1)
เซลล์ 512×512 (กว้างกว่านี้ถ้าจำเป็น 576/640×512 anchor `[w/2,484]`) · ฐาน (ปลายหาง/เท้า) ที่ y=484 ทุกเฟรม · **ความสูงตัวยืนในเซลล์ ~380–400 px ใกล้ soul-pol (392)** และล็อกค่าเดียวทุก mode · ขอบโปร่งใส ≥16 px · ไม่มีเศษเฟรมข้างเคียง · WebP RGBA โปร่งใส · สไตล์ตรงภาพยืนเป๊ะ

## ไฟล์ส่ง
```
img/foe-combat-v1/<stem>/{attack,heavy,group,ko}.webp     # 5 แบบ = 20 ไฟล์
docs/art-reviews/2026-12-13-fa8a-z2-souls/
  records.json (key `foe:<stem>:<mode>`)  contact-sheet.jpg (ภาพยืนหัวแถว)  <stem>-<mode>.gif (รวม hurt)  README.md
```
ห้ามแก้ manifest

## เกณฑ์รับงาน (Claudy ตรวจ)
1. ครบ 20 ไฟล์ ชื่อ/ที่/grid/ขนาดเซลล์ตรง · RGBA โปร่งใส
2. หน้า/ชุด/ของในมือตรงภาพยืนรุ่นที่ระบุ ไม่สลับตัว · ทุกเฟรมหันซ้าย
3. ฐานที่ y=484 ±6 px · ความสูงคงที่ ±4% (ยกเว้นท่าก้ม) · ไม่ชนขอบเซลล์ (<4 px)
4. attack / heavy / group อ่านต่างกันชัด · ko ยอมจำนน ไม่ตาย
5. มี contact sheet + GIF ทุก mode + records.json + README
