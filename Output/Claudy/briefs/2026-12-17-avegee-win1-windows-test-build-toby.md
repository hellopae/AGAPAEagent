# ใบงาน Toby: WIN1 — แพ็ก AVEGEE Windows (ออฟไลน์) จาก main ล่าสุด ให้คุณเป้ก็อปไปเปิดบน PC

## บริบท
คุณเป้ 17 ธ.ค.: "ทดสอบเกมบน Windows จริง แบบ local offline ต้อง save ไฟล์ใส่ folder ให้ผมไปลองเปิดบน PC"
แผนโปรโมท (Output/Addy/2026-12-17-avegee-promo-plan.md ความเสี่ยงข้อ ค) ระบุว่ายังไม่เคยรันเกมบน Windows จริง
มีชุดเดิมแล้ว: `Output/Review/2026-12-05-steam-offline/` (สร้างจาก commit d30a28cb, Electron 45.6.1, ตรวจบน macOS เท่านั้น)
ตัวแพ็ก: `Output/Review/2026-12-05-steam-offline/build-tools/build-windows.py` + README.md ในโฟลเดอร์เดียวกัน

## ขอบเขต
1. ใช้ repo `/Users/agapae/agapae-work/AVEGEE` เท่านั้น (ห้ามใช้ Documents/.../AVEGEE) · ใช้ **commit ล่าสุดของ origin/main หลัง Dale merge TJC2+TR404** (`git fetch` แล้วใช้ `origin/main`) · ห้ามแก้โค้ดเกม ห้าม commit/push ใน AVEGEE
2. ดาวน์โหลด Electron v45.6.1 win32-x64 + SHASUMS256.txt และฟอนต์ตาม README/fonts.sha256 ไว้ใน `~/agapae-work/.win-build-cache/` (เก็บไว้ใช้รอบหน้า)
3. รัน `build-windows.py --ref <commit>` → output ที่ `Output/Review/2026-12-17-windows-test/AVEGEE-windows-x64/` (AVEGEE.exe อยู่รากโฟลเดอร์)
4. ทำไฟล์ zip ด้วย: `Output/Review/2026-12-17-windows-test/AVEGEE-windows-x64-<commit7>.zip` (ก็อปไฟล์เดียวง่ายกว่า)
5. ตรวจบน Mac: smoke test แบบเดียวกับชุด 5 ธ.ค. (Electron mac รุ่นเดียวกันโหลด resources/app ของชุดนี้ เข้าเกม เดินได้ เปิดเซฟข้ามการปิดได้) + ตรวจ PE x86-64 + sha256 ทั้งโฟลเดอร์
6. เขียน `Output/Review/2026-12-17-windows-test/อ่านก่อน.md` **ภาษาไทยสั้นๆ** ให้คุณเป้:
   - วิธีก็อป: แตก zip ทั้งโฟลเดอร์ ห้ามย้าย AVEGEE.exe ออกจากโฟลเดอร์ · เปิด AVEGEE.exe
   - ถ้าเจอหน้าจอ Windows SmartScreen "Windows protected your PC" → More info → Run anyway (ไฟล์ไม่ได้เซ็นชื่อ เป็นเรื่องปกติของบิลด์ทดสอบ)
   - **เช็กลิสต์ทดสอบ 10 ข้อ** (ติ๊กได้): เปิดเกมได้, ถอดเน็ตแล้วยังเล่นได้, ภาษาไทย/ฟอนต์ถูก, เสียงดัง, วิดีโอเปิดเรื่องเล่นได้, เดินโซน 1 + เข้าห้อง, ต่อสู้ 1 ครั้ง + ท่าไม้ตาย cutscene, เซฟ → ปิดเกม → เปิดใหม่เซฟยังอยู่, เต็มจอ/ย่อจอ, ความลื่น (กระตุกไหม) · และให้จดสเปก PC (CPU/GPU/RAM/Windows รุ่น)
   - ถ้าเปิดไม่ได้: ถ่ายภาพหน้าจอ + บอกข้อความ error ส่งกลับ Output/Claudy/
   - บอก commit ที่แพ็ก และขนาดไฟล์
7. ใส่ `Output/Review/2026-12-17-windows-test/` ใน `.gitignore` ของ AGAPAE Agent (ไฟล์ใหญ่ ห้าม commit) ยกเว้นไม่ต้อง commit อ่านก่อน.md ก็ได้ — ให้ commit สำเนา `Output/Toby/2026-12-17-win1-windows-test-build.md` (รายงาน: commit, ขนาด, ผล smoke, sha256 ของ zip)

## ข้อห้าม
- ห้าม commit ไฟล์ zip/โฟลเดอร์เกมเข้า git · ห้ามแตะ worktree CT1 ของ Codex · ห้ามอัปโหลดขึ้นที่ไหน
- ห้ามลบชุด 5 ธ.ค.

## เกณฑ์รับงาน
1. โฟลเดอร์ + zip อยู่ที่ Output/Review/2026-12-17-windows-test/ สร้างจาก origin/main หลัง merge (ระบุ commit)
2. smoke test บน Mac ผ่าน (มีภาพหลักฐาน) + PE x86-64 + sha256
3. อ่านก่อน.md ภาษาไทย มีเช็กลิสต์ 10 ข้อ + วิธีผ่าน SmartScreen
4. ไม่มีไฟล์ใหญ่เข้า git · git status สะอาด
