# ใบงาน Codex TV6-R2: ถ่าย/ตัดต่อ Trailer V6 ให้เสร็จ (ต่อจาก TV6-R ที่หยุดที่นัวร์)

วันที่ 14 ธ.ค. 2569 · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy → คุณเป้
ฐาน: worktree นี้ (TV6-W + TV6-P2 แก้จุดเดินมากลางแล้ว — อ่าน `docs/handoffs/2026-12-14-tv6-p2.md`)

## ทำตามใบงานเดิมทั้งหมด
- **ใบงานหลัก:** `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-14-avegee-tv6-r-trailer.md` — ขอบเขต ข้อห้าม เกณฑ์รับงาน 1–5 ใช้ตามนั้นทั้งหมด
- **งานที่ TV6-R ทำไว้แล้ว** (สคริปต์ที่คัดลอกจาก V5, เฟรม, noir.py) อยู่ที่ `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261214T142314Z-e115ae11/output/trailer-v6/` — **คัดลอกทั้งโฟลเดอร์มาไว้ที่ `output/trailer-v6/` ใน worktree นี้** แล้วแก้ path ให้ชี้เกมใน worktree นี้ (ห้ามใช้เกมใน worktree เก่า เพราะยังไม่มี TV6-P2)
- อ่าน `docs/handoffs/2026-12-14-tv6-r.md` (วิธีถ่ายนัวร์และตัวเลขที่พบ)

## จุดเปลี่ยนจากใบงานหลัก
- V6-2 นัวร์: ถ่ายซ้ำฉากเดิม ต้องได้ระยะ ≥ 0 ทุกเฟรม · ถ้ายังติดลบ **หยุดและรายงาน** เหมือนเดิม
- ถ่ายทุกช็อตที่ระบุในใบงานหลักให้ครบ แล้วผลิตวิดีโอทั้ง 4 ไฟล์
