# ใบงาน Dale — รีวิว+merge FA2b (จังหวะไม้ตาย) แล้วเสียบภาพ FA5–FA7 · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` · main 1c97e27c (รอบก่อนของ Dale) · เช็คก่อนว่าไม่มีใคร push เพิ่ม และ checkout main สะอาด (ไฟล์ค้างที่ไม่ใช่งานนี้ **อย่าแตะ** ถามก่อน) · เซิร์ฟเวอร์ 8942 เปิดอยู่ให้คุณเป้ตรวจ — ใช้ต่อได้ ห้ามปิดทิ้ง

## ขั้นตอน
1. **รีวิว `toby/fa2b-ult-timing`** (commit edec21f6, worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2b`) ตามใบงาน `Output/Claudy/briefs/2026-12-13-avegee-fa2b-foe-ult-timing-toby.md` + โน้ต `Output/Toby/2026-12-13-fa2b-foe-ult-timing.md` + ภาพ `Output/Toby/fa2b/`
   - Claudy ตัดสินจุดที่ Toby ถาม: (1) ทีมสะดุ้งตอน blow ถึงตัวจริง (`foeFlinchAt`) → **เก็บไว้** · (2) ยมทัต lunge ใต้การ์ด → ปล่อยตามเดิม · (3) ท่าหอนจอมืดทั้งจอ (`dim:true`) ทำให้เปรตโปร่งจางมาก → **ข้อเล็ก Dale แก้ได้เอง**: ไม่ dim ตัวผู้ร่าย หรือลด dim ของ `foe_wail` ให้ตัวศัตรูยังเห็นชัด (ไม่แตะ recipe อื่น) ถ้าเกิน 20 บรรทัดให้จดเป็น FIX LIST แทน
   - ผ่าน → merge no-ff · ไม่ผ่าน → FIX LIST เรียงเลข
2. **merge branch ภาพ Codex** (มีแต่ภาพ + docs/art-reviews) ตามลำดับ:
   - `codex/20261213T061620Z-f865e1cf` FA5a วิญญาณมีชื่อ 4 (นายพล เจ้าที่ดิน อุบาสิกา ดารา)
   - `codex/20261213T063635Z-b9a217cd` FA5b spirit7 บัณฑิต เงาแค้น 2 (เงาแค้นมีแค่ attack/ko)
   - `codex/20261213T065253Z-e5f7414e` FA6a หนุมาน ขุนแผน + `zone-boss-heavy`
   - `codex/20261213T070133Z-0c9ad1b9` FA6b บอสหลักไทย 4 (frontier tester hero-boss leader-possessed)
   - `codex/20261213T071117Z-fe01fba9` FA7a ปีศาจบูรพา 4
   - `codex/20261213T072428Z-b34cf18b` FA7b ปีศาจเควสต์บูรพา 4 (attack/ko)
   - ⚠️ FA5b แตกจาก main หลัง merge รอบก่อน — อาจมีภาพ FA1/FA3/FA4 ซ้ำใน diff ให้เช็คว่าไม่ทับไฟล์ที่ main มีแล้วด้วยเนื้อต่างกัน (ถ้าต่าง ใช้ของ main)
   - FA8a/FA8b กำลังรัน **ไม่ต้องรอ**
3. **ลงทะเบียน** `python3 scripts/add-foe-combat.py --check` แล้วรันจริง · นับ record ก่อน/หลัง · record เดิมไม่หาย · เช็คคีย์ใหม่: `foe:soul-{gen,lord,nun,star}:*` `foe:spirit7:*` `foe:spirit-graduate-west:*` `foe:mob-q-tale(-big):{attack,hurt,ko}` `foe:boss-{hanuman,khunphaen}-th:*` `boss:th:zone-boss:heavy` `boss:th:{boss-frontier,boss-tester,hero-boss,leader-possessed}:*` `foe:mob-{gaki,kasha,nukekubi,hitodama}-asia:*` `foe:mob-q-{debtor,collector,ashsmoke,ashsmoke-big}:*`
   - ถ้าบอส event (หนุมาน ขุนแผน) ไม่ถูกหยิบในศึกจริง (key ไม่ตรง `foeKey`) จดไว้ ไม่ต้องแก้เอง
4. เทสต์ชุดเต็มผ่าน (แนบตัวเลข) · ปรับเทสต์ที่นับจำนวน record ได้ ห้ามผ่อนเงื่อนไขอื่น
5. **ดูในเกม** (8942, 1440×900) อย่างน้อย: หนุมานหรือขุนแผน 1 ฉาก (group + heavy + ko) · ทัณฑสูร (บอสชายแดน) · ปีศาจบูรพา 1 ตัว (หอนอยู่กับที่) · เงาแค้น/ปีศาจเควสต์ 1 ตัว · ยมทัต heavy · หลักฐานลง `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge2/`
6. push main · ไม่ลบ worktree

## เกณฑ์รับงาน
1. FA2b merge (หรือ FIX LIST) · 6 branch ภาพ merge · manifest ครบข้อ 3 · record เดิมไม่หาย
2. เทสต์ผ่านทั้งหมด
3. หลักฐานในเกมข้อ 5 + รายการที่เห็นผิด
4. main push · โน้ตไทย `Output/Dale/2026-12-13-fa-merge2.md`
