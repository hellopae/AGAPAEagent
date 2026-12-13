# ใบงาน Dale — merge รอบ 9: T11b บาลานซ์ศึก · 14 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` main 5ed62412 · เช็คว่าไม่มีใคร push เพิ่ม · ไฟล์ค้างที่ไม่ใช่งานนี้อย่าแตะ · 8942 ห้ามปิด · kill เฉพาะ pid ตัวเอง · ห้าม reset --hard · ใน Bash ใช้ `command ls`

## ที่มา
คุณเป้ดูตาราง T11b แล้วสั่ง "push ได้เลยครับ" (14 ธ.ค.) · ใบงาน+ผลตรวจ Claudy: `Output/Claudy/briefs/2026-12-13-avegee-t11b-battle-balance-codex.md` · Claudy รันเทสต์ชุดเต็มบน worktree แล้ว 3014/3014

## ขั้นตอน
1. รีวิวโค้ด `codex/20261213T163237Z-13f0a511` (00a6857b · worktree `/Users/agapae/agapae-work/.codex-worktrees/20261213T163237Z-13f0a511`) เน้น: ฟังก์ชันเลือก key รายศึกใน `src/encounter-balance.js` (devaTest/prisonBreak/zoneBoss th/signal/event-quest) ไม่ทำให้ศึกอื่นหยิบตัวคูณผิด · ตัวคูณใช้กับระลอกใหม่เท่านั้น เซฟที่กำลังสู้ไม่เปลี่ยน · `tests/balance28b.test.mjs` คืนค่า `th:prisonBreak` ใน finally ถูก
2. ผ่าน → merge no-ff (ถ้าชนกับ main ให้แก้ตาม main) · ไม่ผ่าน → FIX LIST กลับมา ห้าม merge
3. เทสต์ชุดเต็มบน main หลัง merge ผ่าน · bump แท็กแคชของไฟล์ src ที่แก้ใน index.html ตามระบบเดิม (ถ้ามีกลไก)
4. ดูในเกม (8942, 1440×900) อย่างน้อย 2 ศึก: บอสที่ยากขึ้น 1 (เช่น หนุมาน) + อรุณเดชหรือวาลดริก — เปิดได้ ไม่มี console error · ไม่ต้องเล่นให้ชนะ · หลักฐาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/merge9/`
5. push main · ไม่ลบ worktree · โน้ตไทย `Output/Dale/2026-12-14-merge9-t11b.md` · deploy: `gh run list -R hellopae/AVEGEE -w pages.yml -L 1` (ล้มเพราะขนาด → ตรวจ local พอ) · 8942 เสิร์ฟ main ล่าสุด

## เกณฑ์รับงาน
1. รีวิว PASS + merge · 2. เทสต์ชุดเต็มผ่านบน main · 3. หลักฐานในเกม · 4. push + deploy + local
