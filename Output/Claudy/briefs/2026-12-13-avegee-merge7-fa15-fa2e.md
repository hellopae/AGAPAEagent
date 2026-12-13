# ใบงาน Dale — merge รอบ 7: FA2e (โค้ด Toby) + ภาพ FA15 (บอส Signal 3 ตัว) · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` main f4ca4fbe (รอบก่อนของ Dale) · เช็คว่าไม่มีใคร push เพิ่ม · ไฟล์ค้างใน checkout main ที่ไม่ใช่งานนี้ **อย่าแตะ** · เซิร์ฟเวอร์ 8942 ห้ามปิด · kill เฉพาะ pid ที่ตัวเองเปิด · ใน Bash ใช้ `command ls`

## ขั้นตอน
1. **รีวิว `toby/fa2e-controlled-crew`** (commit 724f4db5 · worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2e`) ตามใบงาน `Output/Claudy/briefs/2026-12-13-avegee-fa2e-controlled-crew-wiring-toby.md` + โน้ต `Output/Toby/2026-12-13-fa2e-controlled-crew.md` + ภาพ `Output/Toby/fa2e/`
   - จุดที่ต้องดูให้ดี: `foeIsControlled` (รวม hypno/controlled/crewK) ไม่ทำให้ศัตรูที่มี `crewK` แต่ไม่ใช่ทีมเราหยิบ key ผิด · ลุคเขียวยังผูก `hypno` อย่างเดียว · `src/nira-foe-pose.js` สร้าง record ในหน่วยความจำ ไม่ชนกับ `add-foe-combat.py` / manifest · `FOE_SIDE_CREW_IDLE_FACE` (กวนอู, แวน เฮลซิง)
   - **Claudy ตัดสินแล้ว:** `asiaGuardTest` ข้ามถูกต้อง (ศึกพิสูจน์ ไม่ใช่ถูกสะกด) ไม่ต้องแก้
   - ผ่าน → merge no-ff · ไม่ผ่าน → FIX LIST
2. merge ภาพ no-ff (ภาพ + docs/art-reviews เท่านั้น): `codex/20261213T132415Z-b11aad7e` FA15 (`img/foe-combat-v1/boss-frontier-{th,asia,west}-signal-idle/` · Claudy ตรวจภาพ PASS แล้ว)
3. `add-foe-combat.py --check` แล้วรันจริง (ไม่มี argparse — อย่าเรียก `--help`) · record ก่อน/หลัง (คาด +14 key ของ FA15) · record เดิมไม่หาย/ไม่เปลี่ยน · ศึก Signal หยิบ `foe:boss-frontier-<zone>-signal-idle` จริง
4. เทสต์ชุดเต็มผ่าน (ปรับเทสต์นับ record ได้ · N2 bleed ตก → dry-run แล้วรายงาน ห้าม --apply กับภาพ Codex เอง)
5. ดูในเกม (8942, 1440×900):
   - Signal ไทย / บูรพา / ปัจฉิม ระลอกบอส: attack · group · heavy (th/asia) · ko นอนค้าง ≥1 วิ ก่อนตัดเข้าเนื้อเรื่อง (FA2d) · ทิศไม่กระตุกตอนเริ่ม/จบท่า · **แสงตาเขียว**: ชีตเก่ามีแสงตายาวกว่าเฟรมวาดใหม่ + เกมซ้อน `.signal-controlled` — ดูว่ากระพริบ/ซ้อนเกินจนน่าเกลียดไหม (รายงานพร้อมภาพ ไม่ต้องแก้)
   - ระลอก 4 ปัจฉิม (โพเอน่า/นัวร์/นิรา/เซอร์เบอรัส): ตี + ล้ม ไม่มีเส้นสแกนเขียว · ด่านกลับกวนอู + แวน เฮลซิง: ทิศ idle ถืออาวุธมือเดียวกับท่าตี
   - หลักฐาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge7/` (เขียนให้เสร็จก่อนรายงาน)
6. push main · ไม่ลบ worktree · โน้ตไทย `Output/Dale/2026-12-13-fa-merge7.md`
7. deploy: main push แล้ว Pages deploy เอง · ตรวจ `gh run list -R hellopae/AVEGEE -w pages.yml -L 1` · ล้มเพราะขนาด → คุณเป้ตัดสินแล้ว ตรวจ local พอ
8. local: 8942 เสิร์ฟ main ล่าสุด (manifest `?v=` ใหม่ + แท็ก `-fa2e` โหลดจริง)

## เกณฑ์รับงาน
1. FA2e merge (หรือ FIX LIST) · FA15 merge · manifest ครบ · record เดิมไม่หาย
2. เทสต์ผ่าน · 3. หลักฐานในเกม + รายการที่เห็นผิด (รวมเรื่องแสงตา) · 4. push + สถานะ deploy + local ล่าสุด
