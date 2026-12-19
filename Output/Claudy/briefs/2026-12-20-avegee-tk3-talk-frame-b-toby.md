# ใบงาน Toby — TK3 เสียบกรอบคำพูดแบบ B (ประจำยาม) · 20 ธ.ค. 2569

## ที่มา
คุณเป้เลือก "ลาย B โอเคครับ" จาก 3 แบบที่ Codex วาด (ภาพเทียบ `Output/Review/talk-frame/compare.jpg`, ภาพเป้าหมาย `Output/Review/talk-frame/mock-B.jpg`)
ภาพอยู่บน branch `codex/20261219T171048Z-048048c2` (commit 402410c8, worktree `/Users/agapae/agapae-work/.codex-worktrees/20261219T171048Z-048048c2`) — ค่า slice/inset/ตัวอย่าง CSS อยู่ใน `docs/art-reviews/2026-12-20-tk3/README.md` ของ branch นั้น

## งาน
1. แตก branch `toby/tk3-frame-b` จาก main ล่าสุด (eef91df7) · นำเข้า **เฉพาะไฟล์แบบ B**: `img/ui/talk-frame-b.webp` `img/ui/talk-name-b.webp` `img/ui/talk-next-b.webp` + `art-src/talk-frame/*-b.png` + `docs/art-reviews/2026-12-20-tk3/` (README + compare + mock-B) — ไม่เอาไฟล์ A/C เข้า main
2. แก้ `src/talk-box.css` (และ `talk-box.js` ถ้าต้องเพิ่ม element ชั้นกรอบ) ให้ได้หน้าตาตาม mock-B:
   - กรอบกล่อง = `border-image` 9-slice talk-frame-b (slice 168 108 108 108 fill, width 84/54/54/54 ที่ขนาดอ้างอิง) วางเป็นชั้นหลังข้อความ ปิดเส้นทอง/เงา inset เดิม
   - ป้ายชื่อ = talk-name-b 3-slice ยืดตามความยาวชื่อ (ชื่อยาว เช่น "ยักษ์ทวารบาล", "อสูรผู้ช่วย 1", ชื่อโซน 4 ยังไม่ล้น) · ลบเพชรเดิม `::before/::after`
   - ปุ่มถัดไป = talk-next-b เป็นพื้นหลัง พื้นที่กด ≥ 84×44
   - **ขนาดกรอบต้องสเกลตามจอ** (กล่องเดิมใช้ vh/vw) — ความหนาขอบ/ป้ายต้องดูสัดส่วนเท่า mock ที่ 1920×1080 และไม่หนาเกินที่ 1280×720 / ไม่บางเกินที่ 2560×1440 (ใช้ clamp)
   - ข้อความ/ลายไม่ทับกัน · พื้นกล่องทึบ · คงระบบ typewriter, ลูกศร, ปุ่มภารกิจ, TK2 inert เดิม
   - จอแคบ 390×844 ไม่พัง (ลายย่อพอดี ไม่ล้นจอ)
3. bump `?v=` ของ talk-box.css/js · ถ้ามีระบบ preload/IMAGE_REVISIONS สำหรับ img/ui ให้ใส่ภาพใหม่ตามแบบเดิม (ไม่ preload ทั้งเกมถ้าไม่จำเป็น)
4. เทสต์: ไฟล์ภาพ B มีจริง + css อ้างถูก · `node --test tests/*.test.mjs` เขียว
5. ภาพหลักฐาน → `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/talk-frame/ingame/`: 1920×1080 คุยทัณฑ์ (เทียบ mock-B), คุยชื่อยาว 1 ภาพ, 1280×720, 2560×1440 (หรือ 1920 DPR2), 390×844
6. ไม่ merge main เอง · ไม่ deploy

## เกณฑ์รับงาน
1. ในเกมหน้าตาใกล้ mock-B (กรอบ ป้ายชื่อ ปุ่ม) 2. สเกลดีทุกขนาดจอ ชื่อยาวไม่ล้น 3. เทสต์เขียว + branch/commit + ภาพหลักฐาน

## เพิ่ม 20 ธ.ค. (คุณเป้ — ส่งให้ Toby ระหว่างทำ)
A) ซ่อน speech bubble/bark บนหัวตัวละครทุกตัวระหว่างกล่องคุยเปิด ไม่ให้ bark ใหม่โผล่ · ปิดแล้วกลับปกติ
B) รูปครึ่งตัว ฝั่งซ้ายหันขวา ฝั่งขวาหันซ้าย — `face:'L'|'R'` ต่อไฟล์ใน manifest แล้ว scaleX(-1) เมื่อไม่ตรงฝั่ง
   - R: yama ทุกไฟล์ · nira ทุกไฟล์ · kan-th/asia/cyberhell · plerng-th/asia/cyberhell · dam-th/cyberhell/west · boon-west · worker-th/asia/cyberhell
   - L: taan ทุกไฟล์ · guard ทุกไฟล์ · boon-th/asia/cyberhell · dam-asia · kan-west · plerng-west · worker-west
