# ใบงาน Dale — merge รอบ 8: FA2f (ขนาดท่าทีมที่ถูกควบคุม) + แก้ bodyHeight แวน เฮลซิงฝั่งทีมเรา · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` main abd3157a · เช็คว่าไม่มีใคร push เพิ่ม · ไฟล์ค้างที่ไม่ใช่งานนี้อย่าแตะ · 8942 ห้ามปิด · kill เฉพาะ pid ตัวเอง · ห้าม reset --hard · ใน Bash ใช้ `command ls`

## ที่มา
คุณเป้ดู `Output/Dale/fa-merge7/guard-west-1440.jpg` แล้วบอก "ตัวเล็กไปจริงๆครับ แก้ดีกว่า" → Toby FA2f พบสาเหตุ: record `crew:west:guard` (แวน เฮลซิง) ใน manifest ใส่ `bodyHeight` 428 แต่เฟรมแรกของแผ่น attack/hurt สูงจริง 326 px → ท่าตีหดเหลือ ~0.76 **ทั้งฝั่งศัตรูและฝั่งทีมเรา** (ฝั่งเราวัดได้ตี 0.67–0.88) · Toby แก้เฉพาะฝั่งศัตรูด้วยตาราง `FOE_SIDE_CREW_BODY_HEIGHT` ตามใบงาน
- ใบงาน/โน้ต Toby: `Output/Claudy/briefs/2026-12-13-avegee-fa2f-controlled-crew-scale-toby.md` · `Output/Toby/2026-12-13-fa2f-controlled-crew-scale.md` · ภาพ `Output/Toby/fa2f/`

## ขั้นตอน
1. รีวิว `toby/fa2f-controlled-crew-scale` (c25dba38 · worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2f`) → ผ่าน merge no-ff · ไม่ผ่าน FIX LIST
2. **Claudy ตัดสิน: แก้ต้นเหตุฝั่งทีมเราด้วย** — ใน `img/combat-animation-v1/manifest.json` record `crew:west:guard` (attack/hurt) `bodyHeight` 428 → **326** (วัดซ้ำจากแผ่นจริงก่อนแก้ ถ้าไม่ใช่ 326 ใช้ค่าที่วัดได้ วิธีเดียวกับเทสต์ FA2f)
   - **ห้ามแตะ** record ko (451 = BT2 ตั้งใจไว้ให้ฝั่งเรา) และ `crew:th:plerng` idle ฝั่งเรา
   - ตาราง `FOE_SIDE_CREW_BODY_HEIGHT` ของ Toby: เอา attack/hurt ของ `crew:west:guard` ออกถ้ากลายเป็นค่าซ้ำกับ manifest (เก็บ ko 397 และ plerng idle 293 ไว้) · ปรับเทสต์ FA2f ให้ตรง
   - bump `?v=` manifest ตามระบบเดิม
3. เทสต์ชุดเต็มผ่าน
4. ดูในเกม (8942, 1440×900) วัดตัวเลขแบบ Toby (`Output/Toby/fa2f/fa2f-measure.py`): แวน เฮลซิงฝั่งทีมเรา ตี/hurt ≈ ภาพยืน (เฟรมแรก 1.00 ±5%) · ฝั่งศัตรู (ด่านกลับปัจฉิม) ตี/ล้มยังถูก · กวนอู + ระลอก 4 ไม่เปลี่ยน · หลักฐาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge8/`
5. push main · ไม่ลบ worktree · โน้ตไทย `Output/Dale/2026-12-13-fa-merge8.md` · deploy: ตรวจ `gh run list -R hellopae/AVEGEE -w pages.yml -L 1` (ล้มเพราะขนาด → ตรวจ local พอ) · 8942 เสิร์ฟ main ล่าสุด

## เกณฑ์รับงาน
1. FA2f merge · manifest แก้เฉพาะ attack/hurt `crew:west:guard` · 2. เทสต์ผ่าน · 3. ตัวเลขในเกมก่อน/หลังทั้งสองฝั่ง · 4. push + deploy + local
