# ใบงานวาด Codex FA15 — บอสชายแดนถูก Signal ควบคุม 3 ตัว (ไทย บูรพา ปัจฉิม) · 13 ธ.ค. 2569

Repo: AVEGEE (worktree ของ run นี้ แตกจาก main f4ca4fbe) · **งานวาดล้วน** ห้ามแก้ `src/` `tests/` `img/combat-animation-v1/manifest.json` · ImageGen ในตัวเท่านั้น (ห้าม Shado) · แนบภาพต้นแบบทุกครั้ง · ห้าม commit/push/merge เอง

## ที่มา
คุณเป้ 13 ธ.ค. ขอท่าโจมตี ท่าไม้ตาย และท่าล้ม ให้ศัตรูครบทุกตัว · pilot FA1 ผ่าน · **บอสล้มคว่ำไปข้างหน้า (เข้าหาทีมเรา) แบบยมทัต FA1** · ศัตรูที่ถูกควบคุม = ko คือหมดแรงทรุดคุกเข่าแล้วล้มคว่ำ (พ้นการควบคุม ไม่ตาย)
- ชุดนี้เหลือจากแผน Astra หัวข้อ 1.7 (แถว `story-sig/...`) — บอสชายแดนไซเบอร์ทำแล้วใน FA13b ไม่ต้องทำ
- แผน Astra (หัวข้อ 1.7 "มีงานเก่าที่นำกลับมาใช้ได้", 4, 7): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-13-avegee-foe-anim-plan.md`
- ใบงาน FA1 (สเปกเต็ม): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-13-avegee-fa1-foe-anim-pilot-art-codex.md`
- แบบบอสที่ผ่านแล้ว (main มีแล้ว): `img/boss-combat-v1/th/zone-boss-{group,ko}.webp` · `img/boss-combat-v1/cyberhell/boss-frontier-{group,ko}.webp` · `img/foe-combat-v1/boss-loki-west/` · review ตัวอย่าง `docs/art-reviews/2026-12-13-fa13b-z4-main-bosses/`
- โค้ดเสียบอ่าน `img/foe-combat-v1/<stem>/{attack,heavy,group,ko}.webp` · records.json ใส่ `contact` (index เฟรมกระทบ) และ `face` แบบเดียวกับ FA13b

## ตัวที่ทำ
| key ที่เกมหยิบ | ภาพยืน (ต้นแบบหลัก) | ชีตเก่า (ใช้อ้างอิงท่า/รายละเอียด) | สกิล |
|---|---|---|---|
| `foe:boss-frontier-th-signal-idle` | `img/story-sig/boss-frontier-th-signal-idle.webp` | `art-src/story-sig-sheets/boss-frontier-th-signal-v1.webp` | G, H |
| `foe:boss-frontier-asia-signal-idle` | `img/story-sig/boss-frontier-asia-signal-idle.webp` | `art-src/story-sig-sheets/boss-frontier-asia-signal-v1.webp` | G, H |
| `foe:boss-frontier-west-signal-idle` | `img/story-sig/boss-frontier-west-signal-idle.webp` | `art-src/story-sig-sheets/boss-frontier-west-signal-v1.webp` | G, ฟื้นพลัง |

- ชีตเก่า 1152×2048 (เซลล์ 384×512 3×4) มีท่าโจมตีจริงอยู่แล้ว — **ถ้าเฟรมในชีตเก่าใช้ได้ (หน้า/ชุดตรงภาพยืน ขอบไม่ขาด ทิศถูก) ให้ตัด/ขยายมาจัดเป็น `attack` ก่อน** วาดใหม่เฉพาะที่ขาด · เขียนใน README ว่าเฟรมไหนมาจากชีตเก่า เฟรมไหนวาดใหม่
- ตรวจสกิลจริงก่อนวาด: `src/signal-arc.js` (`SIGNAL_SKILLS` → `BOSS_SKILLS` ใน `src/boss-skills-data.js`) · groupHit หรือไม้ตายเก่า → `group` · heavyHit → `heavy` · สกิลฟื้นพลังไม่ต้องมีท่าแยก (ใช้ attack/idle) · ทุกตัวแพ้ได้ (ตรวจว่าเป็นศึกชนะได้จริง) → `ko`
- ลุคถูกควบคุม (ตาเขียว เส้นสแกนเขียว) **ระบบเกมวาดทับให้เอง** (`.signal-controlled`) — ในภาพให้คงตามภาพยืน ห้ามวาดเส้นสแกนเพิ่มเอง

## สเปก (เหมือน FA1)
- attack 6 + hurt 2 4×2 · group 8 เฟรม 4×2 · heavy 6 เฟรม 3×2 · ko 5 เฟรม 5×1 (ถึงเฟรมสุดท้ายใน 300 ms)
- เซลล์ 512 หรือ 576/640×512 ตามความกว้างอาวุธ · anchor `[w/2,484]` · bodyHeight วัดจากภาพยืน ล็อกทุก mode · ขอบโปร่งใส ≥16 px · ไม่มีเศษเฟรมข้างเคียง
- ทิศ: วาดหันซ้ายเข้าหาทีม · ตรวจกับ `foeNeedsMirror()` / `FOE_DRAWN_FACING_RIGHT` ใน `src/battle-facing.js` ว่าภาพยืนในสนามหันทางเดียวกับท่าใหม่ (บทเรียน FA14: col-s2/s5/s10 ภาพยืนเป็นกระจกของท่า → กระตุก) · ถ้าภาพยืนหันขวาในสนาม **ให้เขียนไว้ใน README** (Dale แก้กฎทิศตอน merge) ห้ามแก้ src เอง
- ท่าไม้ตายสื่อชื่อสกิลจริง · เรืองแสงติดตัว/อาวุธได้ · ห้ามคลื่น/FX ใหญ่ล้นช่อง · ห้ามตัวอักษร เลือด บาดแผล
- ⚠️ บทเรียน FA6a: ช่องปิดล้อม (ระหว่างแขน อาวุธ ผ้าคลุม) ต้องโปร่งใสจริง ตรวจทุกเฟรมบนพื้นชมพู/มืด
- ⚠️ บทเรียน N2: ตรวจด้วย `python3 scripts/art/clean-combat-atlas-bleed.py` (dry-run) ต้องได้ `pieces 0` — ถ้ามีชิ้นที่เป็นเอฟเฟกต์ตั้งใจ ให้ระบุไฟล์+เฟรมใน README

## ไฟล์ส่ง
`img/foe-combat-v1/boss-frontier-{th,asia,west}-signal-idle/{attack,group,heavy,ko}.webp` (เฉพาะ mode ที่มีจริง) + `docs/art-reviews/2026-12-13-fa15-signal-frontier-bosses/` : records.json · contact-sheet.jpg (ภาพยืนหัวแถว) · GIF ทุก mode · README.md (ไทย: ตารางสกิล→mode, ทิศ, bodyHeight, เฟรมจากชีตเก่า/วาดใหม่, ผล bleed dry-run)

## เกณฑ์รับงาน (Claudy ตรวจ)
1. ไฟล์ครบตามตาราง mode ใน README · ชื่อ/ที่/grid ตรง · RGBA โปร่งใส
2. หน้า ชุด อาวุธ สี ตรงภาพยืน · ทิศถูก (ไม่กระตุกกับภาพยืนในสนาม)
3. ฐาน y=484 ±6 · ขนาดตัวคงที่ · ไม่ชนขอบเซลล์ · bleed dry-run สะอาด
4. ท่าไม้ตาย/ฟาดหนักสื่อสกิลจริง อ่านต่างจาก attack · ko ทรุดแล้วล้มคว่ำไปข้างหน้า ไม่มีเลือด
5. มี contact sheet + GIF + records.json + README

---
## ผลตรวจ Claudy · 13 ธ.ค.
run `20261213T132415Z-b11aad7e` · branch `codex/20261213T132415Z-b11aad7e` (a9ab84ea) · **PASS** เกณฑ์ 1–5
- 11 แผ่น (th/asia: attack group heavy ko · west: attack group ko — `sipOfNight` เป็น heal ไม่มี heavy ถูกต้อง) · ทุกตัวหันซ้าย `face:1` ไม่ต้องเพิ่มกฎพลิก · ko ทรุดแล้วคว่ำไปทางทีม · bleed dry-run 0
- ข้อสังเกต (ไม่แก้): attack ที่ตัดจากชีตเก่ามีแสงตาเขียวยาวกว่าเฟรม group/heavy ที่วาดใหม่ — ดูในเกมตอน merge
- ภาพให้คุณเป้: `Output/Review/2026-12-13-fa15-signal-bosses-contact.jpg` · รอ merge รอบ 7 พร้อม Toby FA2e
