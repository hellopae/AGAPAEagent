# ใบงานวาด Codex FA9a — บอส event โซน 2 บูรพา: กวนอู หงอคง+ร่างแยก ริวจิน มูซาชิ · 13 ธ.ค. 2569

Repo: AVEGEE (worktree ของ run นี้ แตกจาก main) · **งานวาดล้วน** ห้ามแก้ `src/` `tests/` `img/combat-animation-v1/manifest.json` · ImageGen ในตัวเท่านั้น (ห้าม Shado) · แนบภาพต้นแบบทุกครั้ง · ห้าม commit/push/merge เอง

## ที่มา
คุณเป้ 13 ธ.ค. ขอท่าโจมตี ท่าไม้ตาย และท่าล้ม ให้ศัตรูครบทุกตัว · pilot FA1 ผ่าน · **คุณเป้ตัดสิน: บอสล้มคว่ำไปข้างหน้า (เข้าหาทีมเรา) แบบยมทัต FA1 — ใช้กับบอสทุกตัว**
- แบบหลักบอส (path เต็ม): `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/img/boss-combat-v1/th/zone-boss-{group,ko}.webp` + `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/docs/art-reviews/2026-12-13-fa1-foe-anim-pilot/` (README, records.json, contact-sheet)
- แบบ attack/heavy ศัตรู: `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/img/foe-combat-v1/mob-pret/{attack,heavy}.webp`
- ใบงาน FA1 (สเปกเต็ม): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-13-avegee-fa1-foe-anim-pilot-art-codex.md`
- แผน Astra (หัวข้อ 1.6, 1.7, 4, 7): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-13-avegee-foe-anim-plan.md`
- โค้ดเสียบ (Toby FA2) อ่านชื่อไฟล์ตามนี้: `img/boss-combat-v1/<zone>/<id>-{group,heavy,ko}.webp` (บอสหลักที่มี atlas เดิม) · `img/foe-combat-v1/<stem>/{attack,heavy,group,ko}.webp` (บอส event ที่ยังไม่มี atlas — stem = ชื่อไฟล์ยืนตัด `-vN`) · โน้ต: `docs/handoffs/2026-12-13-fa2-foe-anim-wiring.md` ใน branch `toby/fa2-foe-anim` (`/Users/agapae/agapae-work/.toby-worktrees/fa2/docs/handoffs/2026-12-13-fa2-foe-anim-wiring.md`) — ใส่ `contact` (index เฟรมกระทบ) และ `face` ใน records.json ตามโน้ตนั้น

## ตัวที่ทำ (ทั้งหมดยังไม่มี atlas → `img/foe-combat-v1/<stem>/{attack,heavy,group,ko}.webp` เฉพาะ mode ที่ใช้จริง)
| ตัว / stem | ภาพยืน | สกิล (ตรวจในโค้ด) | หมายเหตุ |
|---|---|---|---|
| กวนอู `boss-guanyu-asia` | `img/z2-events/boss-guanyu-asia.webp` (มี `boss-guanyu-asia-guard.webp` — ตรวจว่าศึกใช้ภาพไหน) | `guanyu`: greenDragonSweep group, oneCutNoRetreat heavy | ง้าวมังกรเขียว · เซลล์กว้าง 640 ถ้าง้าวยาว |
| หงอคง `boss-wukong-asia` | `img/z2-events/boss-wukong-asia.webp` | `wukong`: hairClones (summon — ไม่ใช่ท่าตี ข้าม หรือใช้ group ถ้าโค้ดเล่นท่าตอนเรียกร่าง), staffSweep group | กระบอง |
| ร่างแยกหงอคง `boss-wukong-clone-asia` | `img/z2-events/boss-wukong-clone-asia.webp` | ตีปกติ | attack(+hurt) + ko (ร่างแยกสลายเป็นขน/ควันได้ แต่ทรงยังเห็นในเฟรมสุดท้ายจาง ๆ) |
| ริวจิน `boss-ryujin-asia` | `img/z2-events/boss-ryujin-asia.webp` | `ryujin`: wrathTide group, cliffTail heavy | มังกร/ร่างกว้าง ใช้ 640 ถ้าจำเป็น |
| มูซาชิ `char-musashi-asia` | `img/z2-events/char-musashi-asia.webp` | ตีปกติ (ตรวจว่ามีสกิลไหม) | ดาบคู่ |
- ทุกตัว: ดูใน `src/` ว่าแพ้ได้จริงไหม (บางศึกเป็นศึกตามบท) ถ้าแพ้ไม่ได้ไม่ต้อง ko — บันทึกใน README
- ทิศ: ตรวจ `foeNeedsMirror()` (หงอคง ร่างแยก ริวจิน ภาพดิบเป็น R) → วาดหันซ้ายในไฟล์
- แบบบอสที่ Claudy ตรวจผ่านแล้ว (โซน 1, path เต็ม): `/Users/agapae/agapae-work/.codex-worktrees/20261213T065253Z-e5f7414e/docs/art-reviews/2026-12-13-fa6a-z1-event-bosses/` และ `/Users/agapae/agapae-work/.codex-worktrees/20261213T070133Z-0c9ad1b9/docs/art-reviews/2026-12-13-fa6b-z1-main-bosses/` (ภาพใน `img/` ของ worktree เดียวกัน)

## วาดเฉพาะ mode ที่บอสใช้จริง
ตรวจสกิลแต่ละตัวใน `src/boss-skills-data.js` (`BOSS_SKILLS`) ผ่านจุดที่ศึกเรียก `bossSkillsFor(...)` / ไม้ตายแบบเก่า (`B.ultimate` ใน `src/game.js`) · มี groupHit หรือไม้ตายเก่า → วาด `group` · มี heavyHit → วาด `heavy` · บอสที่แพ้ได้ → วาด `ko` · เขียนตาราง "บอส → สกิล → mode ที่วาด" ใน README

## สเปก (เหมือน FA1)
- group 8 เฟรม 4×2 · heavy 6 เฟรม 3×2 · ko 5 เฟรม 5×1 (ถึงเฟรมสุดท้ายใน 300 ms) · attack 6 + hurt 2 4×2 (เฉพาะบอสที่ยังไม่มี atlas)
- เซลล์ 512 หรือ 576/640×512 ตามความกว้างอาวุธ · anchor `[w/2,484]` · bodyHeight **เท่าค่าเดิมใน manifest** (บอสหลัก) หรือวัดจากภาพยืน (บอส event) ล็อกทุก mode · ขอบโปร่งใส ≥16 px · ไม่มีเศษเฟรมข้างเคียง
- ทิศ: บอสหลัก หันทางเดียวกับ attack atlas เดิมของตัวนั้น · บอส event วาดหันซ้ายเข้าหาทีม (ตรวจ `foeNeedsMirror()` — ภาพยืนดิบหนุมาน/ขุนแผนเป็น R)
- ท่าไม้ตายให้สื่อชื่อสกิลจริง (เช่น `blazeBlade` ดาบเพลิงกวาด) · เรืองแสงติดตัว/อาวุธได้ · ห้ามคลื่น/FX ใหญ่ล้นช่อง · ห้ามตัวอักษร เลือด บาดแผล
- ko: บอสล้มคว่ำไปข้างหน้าสลบ (ไม่ตาย) · บอสที่ถูกสิง/ควบคุม = หมดแรงทรุดคุกเข่าแล้วล้ม (พ้นการควบคุม) ตามแผน Astra 1.6

## ไฟล์ส่ง
ภาพตามชื่อข้างบน + `docs/art-reviews/2026-12-13-fa9a-z2-event-bosses/` : records.json · contact-sheet.jpg (ภาพยืน/เฟรม idle หัวแถว) · GIF ทุก mode · README.md (ไทย: ตารางสกิล→mode, ทิศ, bodyHeight) · ห้ามแก้ manifest

## เกณฑ์รับงาน (Claudy ตรวจ)
1. ไฟล์ครบตามตาราง mode ใน README · ชื่อ/ที่/grid ตรง · RGBA โปร่งใส
2. หน้า ชุด อาวุธ สี ตรงต้นแบบ · ทิศถูก
3. ฐาน y=484 ±6 · ขนาดตัวคงที่ (bodyHeight) · ไม่ชนขอบเซลล์
4. ท่าไม้ตาย/ฟาดหนักสื่อสกิลจริง อ่านต่างจาก attack · ko ล้มคว่ำไปข้างหน้า ไม่มีเลือด
5. มี contact sheet + GIF + records.json + README
