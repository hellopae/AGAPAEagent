# ใบงาน Toby FX2 — ขยาย effect TsubuNova ไปท่าอื่น · 17 ธ.ค. 2569

คุณเป้ 17 ธ.ค. คืน: "Effect3 โอเคครับ ทำ effect อื่นต่อได้เลย" (ดู FX1 ผ่านทั้ง 3 ท่า: บัว · โล่หกเหลี่ยม · ผลึกน้ำแข็ง)

อ่านก่อน:
- รายงาน FX1 (โครงที่ทำแล้ว ใช้ต่อ ห้ามสร้างระบบใหม่ซ้ำ): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/2026-12-17-fx1-tsubunova.md`
- แผนท่า→effect: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-17-tsubunova-fx-map.md` · ภาพเลขกำกับ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-17-tsubunova-fx/tsubunova-72-numbered.jpg`
- zip TsubuNova v2.6.0 (MIT ตรวจแล้วใน FX1) — โหลดใหม่ลงโฟลเดอร์ว่างใน scratchpad ถ้าของเดิมหาย · ใช้แค่ PNG/JSON ห้ามรันสคริปต์ในนั้น

Repo `/Users/agapae/agapae-work/AVEGEE` · worktree ใหม่จาก **origin/main ล่าสุด** (หลัง FX1 + PF1 merge) · ห้าม merge/push main (Dale merge)

## แบ่ง 2 รอบ — ทำรอบ A ให้จบ รายงาน แล้วหยุด (Claudy สั่งรอบ B หลัง Dale merge)

### รอบ A — branch `toby/fx2a-tsubunova` worktree `.toby-worktrees/fx2a`
| กลุ่ม | ท่า (key ในแผน — หา key จริงในโค้ด) | เลข effect |
|---|---|---|
| น้ำแข็ง (ใช้ไฟล์ `icecrystal.webp` เดิม ไม่ต้องเพิ่มไฟล์) | overdueSeal · blueFlameClose (สาย frost) | 10 |
| ผนึก/วงเวทบนพื้น | sealPress · lockOn · systemRuling | 11 หรือ 22 |
| กานต์ สะกดจิต (Hypnosis) | ท่าสะกดจิตของกานต์ | 18 หรือ 68 |
| สายฟ้า | thor lightning/storm · faFuenSlash (ถ้าเป็นสายฟ้าจริง) | 9 |

### รอบ B — branch `toby/fx2b-tsubunova` (รอ Claudy สั่ง)
| กลุ่ม | ท่า | เลข |
|---|---|---|
| ไซเบอร์ โซน 4 | scanBeam · deleteRow | 43 หรือ 44 |
| ทรงกลมตาราง | revokeBolt (void/grid) · restoreBackup · karmaFracture | 45 หรือ 67 |
| น้ำ | ryujin · jormungandr · tailTide · wrathTide | 38 หรือ 42 |
| เงา/ราตรี | lupin · threeShadows · batStorm · lanternNight | 32 |
| แสงศักดิ์สิทธิ์ | lucifer wings · eirlin spears · palmFromThrone | 4 หรือ 62 |

(นอกศึก — เลเวลอัป 56/5, ประตูวาร์ป 7, แสงเหนือโซน 3 #8 — **ไม่ทำ** ในใบนี้)

## กติกา (ทั้ง 2 รอบ)
1. ใช้โครง FX1 เดิม (recipe/atlas loader/reduced motion/fallback เป็น effect เดิมถ้าโหลดไม่ทัน) · 32 เฟรม 8×4 เซลล์ 256 px webp · ≤1.2 MB ต่อไฟล์
2. **โหลดตามต้องใช้**: atlas ใหม่ต้องไม่โหลดทั้งหมดตอนเข้าเกม — โหลดเมื่อเริ่มศึกเฉพาะท่าที่ฝ่ายเรา/ศัตรูในศึกนั้นมี (หรือครั้งแรกที่ใช้ ถ้ากระตุกให้ preload ตอนเริ่มศึก) · รายงานขนาดไฟล์รวมที่เพิ่ม
3. ตัวเลือก "หรือ" ให้ลองทั้งคู่ในฉากจริงแล้วเลือกตัวที่ไม่บังตัวละคร/เลขดาเมจ บอกเหตุผลในรายงาน · ย้อมสี/ลดความสว่างให้เข้าธีมได้ (บทเรียน FX1: ซ้อนแล้วขาวจ้า ให้ลด core/flash)
4. ท่าในแผนที่หาไม่เจอในโค้ด หรือเป็นท่ากายภาพ (ฟัน พุ่ง ทุบ) → ข้าม จดในรายงาน ห้ามเดา · ห้ามใช้ effect ไฟ (23/13/46) และ sci-fi จัด (17/49/65/69)
5. ห้ามแตะดาเมจ/MP/balance/จังหวะเทิร์น · ไม่ bump cache id (CB1) · ไม่แตะ Codex worktree หรือ `~/.codex` · ปิดเซิร์ฟเวอร์ทดสอบที่เปิดเอง
6. เทสต์: ไฟล์มีจริง ขนาดในงบ key ผูกถูก โหลดเฉพาะท่าที่ใช้ · เทสต์เต็ม `node --test tests/*.test.mjs` หลังแก้ครั้งสุดท้าย
7. MIT notice เดิมครอบแล้ว (ไฟล์มาจาก zip เดียวกัน) — ตรวจว่ายังตรง

## หลักฐาน
`/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fx2a-tsubunova/` (รอบ B: `fx2b-tsubunova/`): ภาพก่อน/หลังต่อท่าในศึกจริง 1280x720 (แถวบนเดิม/แถวล่างใหม่ มี ms) · เฟรมเวลาเทียบ · ขนาดไฟล์ · commit+push repo AGAPAE Agent เป็นระยะ (hook ต้องการ git status สะอาด)

## เกณฑ์รับงาน (ต่อรอบ)
1. ท่าในตารางของรอบนั้นเห็น effect ใหม่ในศึกจริง หรือมีเหตุผลที่ข้าม
2. ไม่บังตัวละคร/เลขดาเมจ · reduced motion ทำงาน · fallback ทำงาน
3. atlas โหลดเฉพาะเมื่อต้องใช้ · ขนาดและเฟรมเวลารายงานเป็นตัวเลข
4. เทสต์เต็มผ่าน · รายงาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/2026-12-17-fx2a-tsubunova.md` (รอบ B: `...-fx2b-...`)
