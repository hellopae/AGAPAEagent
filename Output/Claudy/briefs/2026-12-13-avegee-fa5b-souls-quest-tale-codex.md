# ใบงานวาด Codex FA5b — ท่าต่อสู้ spirit7 + บัณฑิต + เงาแค้นเควสต์ 2 แบบ (4 ตัว) · 13 ธ.ค. 2569

Repo: AVEGEE (worktree ของ run นี้ แตกจาก main) · **งานวาดล้วน** ห้ามแก้ `src/` `tests/` `img/combat-animation-v1/manifest.json` · ImageGen ในตัวเท่านั้น (ห้าม Shado) · แนบภาพยืนต้นแบบทุกครั้ง · ห้าม commit/push/merge เอง

## ที่มา
คุณเป้ 13 ธ.ค. ขอท่าโจมตี ท่าไม้ตาย และท่าล้ม ให้ศัตรูครบทุกตัว · pilot FA1 คุณเป้ตรวจแล้ว "โอเค ทำต่อได้เลย" → **ทำเหมือนนักการเมืองใหญ่ (`soul-pol`) ใน FA1 ทุกอย่าง** (สเปก โครง ไฟล์ สไตล์ จังหวะ ท่ายอมจำนน)
- แบบหลัก (path เต็ม — worktree ใหม่ไม่มีไฟล์นี้):
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/img/foe-combat-v1/soul-pol/{attack,heavy,group,ko}.webp`
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/docs/art-reviews/2026-12-13-fa1-foe-anim-pilot/` (README, records.json, contact-sheet, GIF)
- ใบงาน FA1 (สเปกเต็ม): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-13-avegee-fa1-foe-anim-pilot-art-codex.md`
- แผน Astra (หัวข้อ 1.4, 3.1, 4, 7 — ระวังสลับตัว/หยิบภาพผิดรุ่น): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-13-avegee-foe-anim-plan.md`

## 4 แบบ (ใช้ภาพรุ่นตามตารางเท่านั้น — ห้ามหยิบรุ่นอื่น)
| stem (= โฟลเดอร์) | ใคร | ภาพยืน | ทิศภาพยืนดิบในสนาม |
|---|---|---|---|
| `spirit7` | วิญญาณหญิงพนมมือ (เหตุการณ์หนีคุก) | `img/spirit7-v2.webp` | L |
| `spirit-graduate-west` | บัณฑิต (ใช้ภาพเดียวทุกโซน) | `img/West/spirit-graduate-west-v3.webp` | L (ตรวจข้อยกเว้น v3) |
| `mob-q-tale` | เงาแค้น (ปีศาจเควสต์โซน 1) | `img/mob-q-tale.webp` | L |
| `mob-q-tale-big` | เงาแค้นเล่าเรื่อง (ตัวใหญ่) | `img/mob-q-tale-big.webp` | L |
R = เกมพลิกภาพยืนให้หันซ้าย · L = แสดงตามดิบ — ตรวจซ้ำด้วย `foeNeedsMirror()` (มีข้อยกเว้น v3 `V3_SOUL_FACING_RIGHT`) ใน `src/battle-facing.js` · atlas ใหม่ **วาดหันซ้ายเข้าหาทีมเรา** ในไฟล์เลย (face=1)

## แบบที่ผ่านแล้วเพิ่มเติม (ดูได้ ใช้ให้สม่ำเสมอ)
- วิญญาณโซน 1 ที่ Claudy ตรวจผ่านแล้ว (FA4a/FA4b): `/Users/agapae/agapae-work/.codex-worktrees/20261213T055042Z-38a900c2/docs/art-reviews/2026-12-13-fa4a-z1-souls/` และ `/Users/agapae/agapae-work/.codex-worktrees/20261213T060006Z-4177a7bd/docs/art-reviews/2026-12-13-fa4b-z1-souls/`

## ข้อต่างของชุดนี้
- `spirit7` และ `spirit-graduate-west` = วิญญาณ ทำครบ 4 ไฟล์เหมือน soul-pol (ยอมจำนน ไม่ตาย) · spirit7 พนมมืออยู่ — ท่าตีให้เบา ผลัก/ปัดมือ ไม่โหด
- `mob-q-tale` `mob-q-tale-big` = **ปีศาจเควสต์** ระบบเควสต์ไม่มีสกิลหมู่/สกิลหนัก (แผน Astra 1.3) → ส่ง **แค่ `attack.webp` (attack 6 + hurt 2, 4×2) และ `ko.webp` (5×1)** ไม่ต้องทำ heavy/group · ko แบบปีศาจ (เหมือน FA3: ทรุด → เอน → นอนนิ่ง) เพราะยังไม่มีท่านอนเดิม ให้ออกแบบเฟรมสุดท้ายเอง · ความสูงตัวยืนตามสัดส่วนภาพยืน 512² เดิม (ไม่ต้องบีบให้เท่า 392) · ตัวใหญ่ใช้เซลล์ 576/640 ถ้าจำเป็น
- จำนวนไฟล์รวม = 4+4+2+2 = **12 ไฟล์** (แทน 16 ในข้อความด้านล่าง)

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
img/foe-combat-v1/<stem>/{attack,heavy,group,ko}.webp     # 4 แบบ = 16 ไฟล์
docs/art-reviews/2026-12-13-fa5b-souls-quest-tale/
  records.json (key `foe:<stem>:<mode>`)  contact-sheet.jpg (ภาพยืนหัวแถว)  <stem>-<mode>.gif (รวม hurt)  README.md
```
ห้ามแก้ manifest

## เกณฑ์รับงาน (Claudy ตรวจ)
1. ครบ 16 ไฟล์ ชื่อ/ที่/grid/ขนาดเซลล์ตรง · RGBA โปร่งใส
2. หน้า/ชุด/ของในมือตรงภาพยืนรุ่นที่ระบุ ไม่สลับตัว · ทุกเฟรมหันซ้าย
3. ฐานที่ y=484 ±6 px · ความสูงคงที่ ±4% (ยกเว้นท่าก้ม) · ไม่ชนขอบเซลล์ (<4 px)
4. attack / heavy / group อ่านต่างกันชัด · ko ยอมจำนน ไม่ตาย
5. มี contact sheet + GIF ทุก mode + records.json + README
