# ใบงาน Dale: ตรวจ + merge FB5 รอบ 2 (Codex C4–K1 สายตรง + Toby B1) เข้า AVEGEE main

## บริบท
- main = `f79144f3` (C1–C3 แล้ว) · repo `/Users/agapae/agapae-work/AVEGEE` · 8942 เสิร์ฟ main
- **Codex สายตรง** (แต่ละ commit ต่อจากตัวก่อน): C4 4c7ddaaa → C5 071acbe5 → C6 6c4e3b7d → C7 2acec61b → C8 f4707eff → W1 16437248 → W2 7d82ffd3 → S1 4e3a3e11 → K1 7cf771f1
  - worktree สุดท้าย: `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/20261220T154534Z-500856c0`
  - worktree/หลักฐานแต่ละงาน: บรรทัด `end <งาน>` ใน `Output/Codex/runs/queue-1220-fb5.log` และ `queue-1220-fb5b.log` → `<wt>/output/coordination/2026-12-20-fb5/FB5-<รหัส>/NOTES.md` (บางงานอยู่ `output/Toby/...` ใช้ find)
  - ใบงานต้นทาง `Output/Claudy/briefs/2026-12-20-avegee-fb5-<งาน>-codex.md` · S1 ต้องเป็น **แท็บ "ของที่ระลึก" ในกระเป๋า ไม่มีชั้นวางศาลาน้ำชา**
- **Toby B1**: branch `toby/fb5-b1` (d8a14918, 47cbe756) worktree `/Users/agapae/agapae-work/.toby-worktrees/fb5-b1` · รายงาน `Output/Toby/2026-12-20-fb5-b1.md` · เทสต์ 3470/0
- **ห้ามลบ/แก้ worktree ใดๆ** (Codex กำลังทำ VO2 บน worktree ต่อจาก toby/fb5-b1 · คุณเป้ยังไม่ดูในเกม)

## งาน
1. **ตรวจหลักฐานทีละงาน** (NOTES.md + ภาพ) เทียบเกณฑ์รับงานในใบงาน — จด PASS/ปัญหาแต่ละงาน
   - ⚠️ S1 (18 นาที) และ K1 (36 นาที) เร็วผิดปกติ: ตรวจว่า**ภาพใหม่เป็นงานวาดจริง ไม่ใช่ placeholder/ภาพซ้ำ** (K1 ควร ~30 ไฟล์: โอโรจิ 8 หัว 8 หาง, ซูซาโนโอะ, คัตซีน, ดาบคุซานางิ 4 ชุด · S1 ไอคอน 7 ชิ้น) — ทำ contact sheet ภาพใหม่ทั้งหมดของ S1/K1/W1/W2/C6 ใส่โฟลเดอร์ภาพ · placeholder สีพื้น (24,14,20) / ตัว (90,66,52)(120,96,64)
   - ถ้างานไหนภาพขาด/ปลอม → **ยังรวมงานที่ผ่านได้**: merge ถึง commit สุดท้ายที่ผ่านในสาย แล้ว FIX LIST งานที่เหลือ (ไม่ cherry-pick ข้ามสาย)
2. merge สาย Codex (ถึง commit ที่ผ่าน) เข้า main ด้วย merge commit → merge `toby/fb5-b1` ต่อ (แก้ conflict ถ้ามี — ระวัง `src/ui.js`, `src/game.js`, `src/sfx.js`, `index.html` cache id: ให้ทุก tag ครบ)
3. เทสต์เต็มบนผล merge fail 0 (VO2 Codex รันอยู่ ถ้าเครื่องหนักมากรอแล้วรันใหม่ ห้ามใช้แค่ full.log เพราะผลรวมสองสายไม่เคยรันด้วยกัน)
4. เบราว์เซอร์จริงพอร์ตชั่วคราว (ไม่ใช่ 8942) ถ่าย: กระจกวิเศษมีแสง (C4) · ศัตรูไม่มีขอบขาว (C5) · คัตซีนใหม่ 2 ภาพ (C6) · เดินในดงต้นงิ้ว (C7) · หน้าต่างได้ดาบฟ้าฟื้น + หน้าอาวุธมี 3 ดาบใหม่ (W1/W2) · แท็บของที่ระลึก + ขายพ่อค้า (S1) · ฉากเผยร่างโอโรจิ + ศึก + ซูซาโนโอะ (K1) · พุ่งชนเพลิง (B1)
5. push main → 8942 เสิร์ฟ main ใหม่ (skill avegee-preview)
6. ภาพ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/fb5/merge2/` · รายงาน `Output/Dale/2026-12-21-fb5-merge2.md`: ตาราง งาน → PASS/ปัญหา · commit main · เทสต์ · walk-audit ของ C8 สรุป (ตัวละครไหนขาดท่าเดิน) · วิธีย้อนกลับ

## เกณฑ์รับงาน
PASS = merge+push ทุกงานที่ผ่าน เทสต์ fail 0 ภาพครบ · หรือ FIX LIST เรียงเลขต่องาน
