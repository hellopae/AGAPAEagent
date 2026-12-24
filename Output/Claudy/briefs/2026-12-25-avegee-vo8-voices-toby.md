# VO8 — ใส่เสียงที่คุณเป้อัด 25 ธ.ค. (Toby) · เริ่มหลัง PX2 จบ

## บริบท
คุณเป้ 25 ธ.ค. 2569: "ผมอัดเสียงมาเพิ่มให้แล้ว .../input/boss โดยมีเสียง ว้ายของ ผู้หญิงมาใหม่ .../input/female/ว้าย2.m4a ของเดิมฟังแล้ว สาวไปหน่อย"
ไฟล์ใหม่ 85 ไฟล์ (หลัง 22 ธ.ค. 19:00) อยู่ใน `Output/Claudy/2026-12-22-avegee-voice/input/{boss,Team,Guard,Colosseum,yama,female}/` · ต้นฉบับห้ามแก้/ย้าย/เปลี่ยนชื่อ
รายการว่าใครพูดท่าไหน: `Output/Claudy/2026-12-23-avegee-fb6/voice-names-to-record.md`
Repo `/Users/agapae/agapae-work/AVEGEE` · ฐาน `claude/z4-open-floor` ล่าสุด · worktree ใหม่ `/Users/agapae/agapae-work/.toby-worktrees/vo8` branch `claude/vo8-voices`
ธรรมเนียมเดิม (22 ธ.ค.): **ชื่อบนจอต้องตรงกับที่พูด** ถ้าชื่อไฟล์ต่างจากชื่อในเกม ให้เปลี่ยนชื่อในเกมตาม

## 1. บอส → `skill-<th|en>-boss-<id>.mp3` · ★ = เปลี่ยนชื่อในเกม
| id | ไฟล์ไทย / อังกฤษ | ชื่อบนจอใหม่ |
|---|---|---|
| karmaMirror | แสงกระจกกรรม / Karma-Mirror Flash | คงเดิม |
| skyDash ★ | มุ่งสู่ฟ้า / Skyward | มุ่งสู่ฟ้า / Skyward |
| greenDragonSweep | ง้าวมังกรเขียวกวาดลาน / Green Dragon Sweep | คงเดิม |
| wrathTide ★ | คลื่นสายน้ำพิโรธ / Tide of Wrath | คลื่นสายน้ำพิโรธ / คงเดิม |
| simoCharge | ม้าสีหมอกควบทะลวง / Si Mok's Charge | คงเดิม |
| noMoreHolding ★ | ฟันเต็มแรง / Full Power | ฟันเต็มแรง / Full Power |
| ledgerTide | คลื่นบัญชีกรรม / Tide of Ledgers | คงเดิม |
| featherGale ★ | พายุขนนก / Feature Gale (ชื่อไฟล์สะกดผิด) | พายุขนนก / Feather Gale |
| serpentDeluge | มหาวารีอสรพิษ / Great Serpent Deluge | คงเดิม |
| eightFang | แปดเศียรขย้ำ / Eight-Head Maul | คงเดิม (Eight-Headed Maul) |
| eightTailSweep | แปดหางกวาดพิภพ / Eight-Tail Earthsweep | คงเดิม |
| staffSweep | กระบองกวาดสิบทิศ / Ten-Direction Sweep | คงเดิม |
| sealPress ★ | พลังแห่งตราประทับ / The Power of Seal | พลังแห่งตราประทับ / The Power of the Seal |
| threeShadows | เงาสามตน / Three Shadows | คงเดิม |
| triHowl | เสียงหอนสามเศียร / Three-Headed Howl | คงเดิม |
| tailTide | คลื่นหางอสรพิษโลก / World Serpent Tidal Lash | คงเดิม |
| lanternNight ★ | พลังแห่งโคม / The Power of Lantern | พลังแห่งโคม / The Power of the Lantern |
| scanBeam ★ | ลำแสงตรวจสิทธิ์ / Credential Beam | คงเดิม / Credential Beam |
| phishingFlood ★ | ลำแสงหลอกลวง / Scam Beam | ลำแสงหลอกลวง / Scam Beam |
| deleteRow ★ | พลังแห่งการลบ / Power of Delete | พลังแห่งการลบ / Power of Delete |
| logSweep ★ | กวาดล้างทั้งหมด / All Sweep | กวาดล้างทั้งหมด / All Sweep |

เปลี่ยนชื่อเฉพาะตัว `id` ห้ามเปลี่ยน · ไล่ชื่อเก่าให้ครบทุกที่ที่ผู้เล่นเห็น (`boss-skills-data.js`, `i18n.js`, `z4e-sala.js`, `z2-gate.js`, หน้าคู่มือ) เฉพาะที่หมายถึงชื่อท่า บทพูดที่บังเอิญใช้คำเดียวกันไม่แตะ · warnText/useText ที่ขัดกับชื่อใหม่ให้จดในรายงาน ไม่แต่งเอง

## 2. โคลิเซียม → `boss-colMove<n>`
4 พุ่งขวิดเขาวงกต / Labyrinth Charge · 7 ลำแสงพิฆาต / Annihilation Beam · 8 หมัดเหล็กจากฟ้า / Iron Fist from Above · 9 ค้อนฟ้าคำราม / Roaring Hammer · 10 ม่านปิดสังเวียน / Final Curtain (ชื่อในเกมตรงแล้ว)

## 3. ลูกทีม (โฟลเดอร์ Team + female) — พูดตอนภาพคั่นท่า `crew:*` ขึ้น ทุกสาขาใช้ร่วมกัน
| ท่า | ไฟล์ |
|---|---|
| taan กระบองทัณฑ์ / Penal Club · plerng เพลิงพิพากษา / Judgement Flame · dam คมดาบ / Keen Blade · kan พลังสะกดจิต / Hypnosis · boon พลังฟื้นฟู / Restoration | `Team/` |
| boon สาขาปัจฉิม (เกรซ) | `female/เกรซ - พลังฟื้นฟู` / `female/เกรซ - Restoration` แยกแบบเดียวกับ `lotusSanctuary-west` |
| nira แสงฟื้นบารมี / Light of Authority | `female/นิรา - ...` (มีภาพคั่นของตัวเอง `playNiraHealingCutscene`) |
| `eyeAwaitingPermission` (ซาโตริ) เนตรซาโตริ / Satori's Eye | `Team/` |

`Team/Hypnosis` เป็นของ kan ห้ามทับ `yama-*-hypno`

## 4. ผู้พิทักษ์ (Guard) — ตามโซนของตัวเขา (`actor.homeZone`) ตอนภาพคั่น `guard`
th กระบองพิทักษ์ / Guardian Club · asia ง้าวมังกรพิทักษ์ / Guardian Dragon Blade · west ตะเกียงล่าอสูร / Demon Hunter's Lantern · cyberhell โล่พลังงานพิทักษ์ / Guadian Energy Shield (ชื่อไฟล์สะกดผิด บนจอคง Guardian)
`gatekeeperStand` ★ พลังของผู้พิทักษ์ / Guardian Power → เปลี่ยนชื่อท่าในเกมจาก "ทวารบาลยืนรับแค้น"

## 5. ยามา
- กระจกวิเศษ / Magic Mirror: ตอนใช้กระจกวิเศษ (การ์ด `mirror`)
- สารภาพมา / Confess: ตอนใช้ตวาดข่มขู่ (การ์ด `roar`) เป็น**คำที่ยามาพูด** ชื่อปุ่ม "ตวาดข่มขู่" คงเดิม
- นาฬิกาวิเศษ / Magic Clock: ตอนใช้ `cooldownClock` ในศึก · ตรวจว่าการ์ดท่าขึ้นชื่ออะไรตอนนี้ ถ้าไม่ใช่ "นาฬิกาวิเศษ" ให้การ์ดขึ้นชื่อตามเสียง ชื่อไอเท็มที่อื่นคงเดิม แล้วจดในรายงาน

## 6. เสียงร้องผู้หญิง ว้าย! / เฮียะ!
คุณเป้ 25 ธ.ค.: "เสียงผู้หญิง ว้าย! และ เฮียะ! ฟังแล้ว AI พูดมาไม่ไหว ครับ ตัดออก แทนด้วยเสียงอื่นดีกว่า"
- **ว้าย!** (`crew-female-th-hurt-A`) → แทนด้วย `female/ว้าย2.m4a` ที่คุณเป้อัด (เสียงจริงราว 0.12–0.52 วิ)
- **เฮียะ!** (`crew-female-th-attack-A`) → เอาออก เหลือ ฮึบ! ย่าห์! ฮ่าห์! · โค้ดต้องไม่เรียก take A ที่ไม่มีแล้ว (ไม่มี 404 ไม่มีจังหวะเงียบ)
- แก้ `scripts/vo4-female-cut.py` ตาม ไม่งั้นรันซ้ำแล้วของเก่ากลับมา
- หาว่ามีที่อื่นใช้สองเสียงนี้อีกไหม (ไฟล์สำเนา ชื่ออื่น ตัวละครอื่น)
- อังกฤษ Hyah! / Aah! ยังไม่แก้ แต่ใส่ในหน้าฟังเสียง ข้าง ว้าย เดิม/ใหม่ และเทคผู้หญิงที่เหลือทุกตัว ให้คุณเป้ตัดสิน

## วิธีทำ
- สคริปต์ `scripts/vo8-names-cut.py` แบบเดียวกับ `vo5-yama-boss-cut.py` ใช้ `vo4.cut` (−19 dB ชื่อท่า, −20 dB เสียงร้อง) · เลือกช่วงตัดจากรูปคลื่นรายไฟล์ เก็บพยัญชนะเบาหัวท้าย (เผื่อหัว ~.04–.08 วิ ท้าย ~.08–.12 วิ) ไม่มีเสียงกดปุ่มติดมา · ต้นฉบับบางไฟล์พีคชน 0 dB (Final Curtain, หมัดเหล็กจากฟ้า, Feature Gale, แปดเศียรขย้ำ, แสงกระจกกรรม) จดว่าไฟล์ไหนฟังแตก
- เสียงโหลดตอนเข้าศึก/เปิดหน้าสอบสวนเหมือนเดิม ไม่โหลดตอนเริ่มเกม · ท่าเดียวพูดครั้งเดียว ไม่ซ้อนกับ `bossMoveVoice`/`BOSS_ULTIMATE_VOICE` · บัมป์ `VOICE_VER`

## ข้อห้าม
ไม่แตะดาเมจ สมดุล จังหวะเทิร์น ภาพ · ไม่ merge ไม่ push · ไม่แตะ worktree อื่น · ไม่ใช้พอร์ต 8942

## เกณฑ์รับงาน
1. ตาราง 85 ไฟล์ครบทุกไฟล์: ต้นฉบับ → ไฟล์เกม → ท่า/ใครพูด → ช่วงตัด ความยาว ระดับเสียง พีค ไม่มีไฟล์ตกหล่น
2. เทสต์: ทุก id ใน `SKILL_VOICE` มีไฟล์จริงสองภาษา · ท่าของแต่ละตัวเรียกไฟล์ถูกตัว (เกรซ ≠ บุญ, ผู้พิทักษ์ 4 โซน) · ชื่อเก่าไม่เหลือบนจอ
3. ในเบราว์เซอร์จริง: ใช้ท่าตัวแทนแต่ละกลุ่ม (บอส โคลิเซียม ลูกทีม นิรา เกรซ ผู้พิทักษ์ กระจก ตวาด นาฬิกา) แล้วจับว่าไฟล์ที่ถูกต้องเล่นครั้งเดียว ไม่มี 404
4. เทสต์เต็ม `node --test tests/*.test.mjs` หลัง commit สุดท้าย รายงานจำนวนจริง
5. หน้าฟังเสียง `Output/Review/2026-12-25-voices/index.html` กดฟังได้ทุกไฟล์ที่ตัดแล้ว แยกกลุ่ม ไทย/อังกฤษ และเทียบ ว้าย เดิม/ใหม่ · รายงาน `Output/Toby/2026-12-25-vo8-voices.md`
