# ใบงาน Dale — merge รอบ 3: FA2c (โค้ด) + ภาพ FA8–FA10 · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` main 5a75b55d (รอบก่อนของ Dale) · เช็คว่าไม่มีใคร push เพิ่ม · ไฟล์ค้างใน checkout main ที่ไม่ใช่งานนี้ **อย่าแตะ** · เซิร์ฟเวอร์ 8942 ห้ามปิด · kill เฉพาะ pid ที่ตัวเองเปิด ห้าม pkill แบบกว้าง · ใน Bash ใช้ `command ls`

## ขั้นตอน
1. **รีวิว `toby/fa2c-foe-anim-polish`** (commit b439c6c8, worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2c`) ตามใบงาน `Output/Claudy/briefs/2026-12-13-avegee-fa2c-foe-anim-polish-toby.md` + โน้ต `Output/Toby/2026-12-13-fa2c-foe-anim-polish.md` + ภาพ `Output/Toby/fa2c/`
   - Claudy ตัดสินแล้ว: ขุนแผนขนาดเดิม (`KHUNPHAEN_UNITS=.965` ตามกฎ EV12 คนธรรมดา) **ไม่แก้** · 404 นิรา Toby หาไม่เจอ ปิดไว้
   - ระวังข้อ 3: ศัตรูทุกตัวกลับ idle เมื่อ sheet attack/heavy/group จบ — เช็คว่าไม่ทำให้ท่ามีการ์ด (FA2b ยมทัต) หรือ hurt/ko ผิดจังหวะ
   - ผ่าน → merge no-ff · ไม่ผ่าน → FIX LIST เรียงเลข
2. **merge branch ภาพ Codex** (ภาพ + docs/art-reviews เท่านั้น) ตามลำดับ:
   - `codex/20261213T073523Z-a247ba68` FA8a วิญญาณบูรพา 5 (worker executive officer cleric woman)
   - `codex/20261213T075021Z-b35408fc` FA8b วิญญาณบูรพา 4 (clerk girl business elder-woman)
   - `codex/20261213T080553Z-1fec578d` FA9a กวนอู หงอคง+ร่างแยก ริวจิน มูซาชิ
   - `codex/20261213T081925Z-3abb5f56` FA9b บอสหลัก asia (zone-boss frontier tester hero-boss leader-possessed)
   - `codex/20261213T083132Z-575feab4` FA10a โครงกระดูก เงาผ้าก๊อซ 2 วิญญาณผู้บัญชาการ
   - `codex/20261213T084228Z-de48d070` FA10b วิญญาณปัจฉิม 4 (worker executive officer woman)
   - `codex/20261213T085244Z-1ffb81a2` FA10c วิญญาณปัจฉิม 4 (clerk girl business elder-woman)
   - เช็คว่าไม่ทับไฟล์ที่ main มีแล้วด้วยเนื้อต่าง (ถ้าต่าง ใช้ของ main) · FA11 กำลังรัน **ไม่ต้องรอ**
3. **ลงทะเบียน** `python3 scripts/add-foe-combat.py --check` แล้วรันจริง · นับ record ก่อน/หลัง · record เดิมไม่หาย · เช็คคีย์ใหม่ครบ: `foe:spirit-{worker,executive,officer,cleric,woman,clerk,girl,business,elder-woman}-asia:*` `foe:spirit-{worker,executive,officer,woman,clerk,girl,business,elder-woman}-west:*` `foe:boss-{guanyu,wukong,wukong-clone,ryujin}-asia:*` `foe:char-musashi-asia:*` `boss:asia:{zone-boss,boss-frontier,boss-tester,hero-boss,leader-possessed}:*` `foe:mob-skeleton-west:*` `foe:mob-q-gauze(-big):*` `foe:soul-commander-asia:*`
   - กวนอูมีภาพ `boss-guanyu-asia-guard.webp` ด้วย — ดูว่าศึกจริงใช้ภาพไหน key ตรงไหม · มูซาชิ/หงอคง/ริวจิน ถูกหยิบในศึกจริงไหม (key ตรง `foeKey`) ไม่ตรงจดไว้ ไม่ต้องแก้เอง
4. เทสต์ชุดเต็มผ่าน (แนบตัวเลข) · ปรับเทสต์ที่นับจำนวน record ได้ ห้ามผ่อนเงื่อนไขอื่น
5. **ดูในเกม** (8942, 1440×900): กวนอู (group+heavy+ko) · บอสโซนบูรพา 1 ศึก (group+ko) · วิญญาณบูรพา/ปัจฉิม 1 ตัว (ยอมจำนนก่อนจอผล) · โครงกระดูก (หอนอยู่กับที่) · ยมทัต heavy (กลับ idle ไม่ค้าง) + blazeBlade (ยังเห็นหลังการ์ด) · หลักฐานลง `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge3/` (เขียนให้เสร็จก่อนรายงาน)
6. push main · ไม่ลบ worktree

## เกณฑ์รับงาน
1. FA2c merge (หรือ FIX LIST) · 7 branch ภาพ merge · manifest ครบข้อ 3 · record เดิมไม่หาย
2. เทสต์ผ่านทั้งหมด
3. หลักฐานในเกมข้อ 5 + รายการที่เห็นผิด
4. main push · โน้ตไทย `Output/Dale/2026-12-13-fa-merge3.md`
