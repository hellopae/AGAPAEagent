# ใบงาน Toby FA2f — ทีมเราที่ถูกควบคุม: ท่าตี/ล้มตัวหดเล็กกว่าภาพยืน · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` (แตก branch `toby/fa2f-controlled-crew-scale` จาก main abd3157a) · worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2f` · ห้าม merge/push main · ห้ามแก้ภาพ · 8942 ห้ามปิด · kill เฉพาะ pid ตัวเอง

## ที่มา
คุณเป้ 13 ธ.ค. ดูหลักฐาน merge7 แล้วบอก "ตัวเล็กไปจริงๆครับ แก้ดีกว่า" — `Output/Dale/fa-merge7/guard-west-1440.jpg`: แวน เฮลซิง ภาพยืน (`crew:west:guard idle`) ขนาดปกติ แต่ `attack f1/f3/f4` และ `ko` **ตัวเล็กลงชัดเจน** (ประมาณ 3/4) · เป็นงาน FA2e (crew atlas เล่นฝั่งศัตรู)

## ขอบเขต
1. หาสาเหตุ: crew atlas ถูกสเกลตามขนาดฝั่งทีมเรา (หรือ bodyHeight/cell ของ crew) แทนที่จะเทียบกับภาพยืนฝั่งศัตรูที่อยู่บนจอ (`foot.h` ใน `mountCombatSprites`) — ดู `src/combat-sprites.js`, `src/nira-foe-pose.js`, ตัวคูณขนาดฝั่งศัตรู (partyScale/foe scale/`.fig.foe` CSS)
2. แก้ให้ท่าตี/hurt/ล้มของ crew ฝั่งศัตรู **สูงเท่าภาพยืนของตัวนั้นบนจอ** (±5%) เท้าอยู่จุดเดิม · ไม่กระทบ crew ฝั่งทีมเรา และศัตรูอื่น (foe:/boss:) ที่ขนาดถูกอยู่แล้ว
3. ไล่ตรวจ **ทุกตัว** ในตาราง FA2e: Signal ระลอก 1 (5 ตัว × th/asia/west) · ด่านกลับผู้พิทักษ์ 3 โซน (ไทย กวนอู แวน เฮลซิง) · ระลอก 4 ปัจฉิม (โพเอน่า นัวร์ นิรา) · วัดสูง idle เทียบ attack/ko เป็นตัวเลขต่อจุด (ก่อน/หลัง)
4. แถม: ระหว่างนั้นดูทิศ idle แวน เฮลซิงเทียบท่าตีด้วยภาพขยาย (DPR 3) ให้ชัด ถ้าผิดแก้ `FOE_SIDE_CREW_IDLE_FACE['crew:west:guard']`
5. เทสต์ครอบ (ขนาด crew ฝั่งศัตรู = ภาพยืน) + ชุดเต็มผ่าน · หลักฐาน 1440×900 ก่อน/หลัง (แวน เฮลซิง, กวนอู, ระลอก 4, Signal 1 โซน) + ตารางตัวเลข → `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fa2f/`

## เกณฑ์รับงาน (Dale รีวิว)
1. ทุกตัวในข้อ 3 ท่าตี/ล้มสูงเท่าภาพยืน ±5% เท้าไม่ลอย/จม · 2. crew ฝั่งเรา + ศัตรูอื่นขนาดไม่เปลี่ยน · 3. เทสต์ผ่าน · 4. โน้ตไทย `Output/Toby/2026-12-13-fa2f-controlled-crew-scale.md`
