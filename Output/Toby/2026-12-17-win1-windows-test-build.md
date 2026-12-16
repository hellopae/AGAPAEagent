# WIN1 — แพ็ก AVEGEE Windows (ออฟไลน์) สำหรับทดสอบบน PC จริง

สถานะ: **built + smoke test บน Mac ผ่าน · ยังไม่เคยรันบน Windows จริง** (ต้องให้คุณเป้ลองบน PC)

## สิ่งที่ build
- แพ็กจาก AVEGEE `origin/main` = `7ac52d4cb2a5ffbb395ce1693fe23e858342e18d` (หลัง Dale merge TJC2 + TR404, ยืนยันด้วย git fetch) จาก repo `/Users/agapae/agapae-work/AVEGEE` · ไม่แก้โค้ดเกม ไม่ commit/push ใน AVEGEE
- ตัวรัน Electron 45.6.1 win32-x64 (sha256 ตรง SHASUMS256.txt) + ฟอนต์ IBM Plex Sans Thai / Trirong (sha256 ตรง fonts.sha256 ครบ 8 ไฟล์) · ใช้ `build-windows.py` ของชุด 5 ธ.ค. ตรงๆ ไม่ดัดแปลง
- โฟลเดอร์: `Output/Review/2026-12-17-windows-test/AVEGEE-windows-x64/` (AVEGEE.exe อยู่ราก) · 1.3 GB · 4,160 ไฟล์
- zip: `Output/Review/2026-12-17-windows-test/AVEGEE-windows-x64-7ac52d4.zip` · **1,220,677,142 ไบต์ (1.2 GB)** · `unzip -t` ไม่มี error
- sha256 zip: `97c75ca4857a6d55e9d40565ca48d63e4724d79a8c792df59d030bb57535dd18`
- sha256 ทั้งโฟลเดอร์ (4,160 ไฟล์): `Output/Review/2026-12-17-windows-test/AVEGEE-windows-x64.sha256`
- คู่มือคุณเป้ (ไทย): `Output/Review/2026-12-17-windows-test/อ่านก่อน.md` — วิธีแตก/เปิด, SmartScreen (More info → Run anyway), เช็กลิสต์ 10 ข้อ, ให้จดสเปก PC, ส่ง error กลับ Output/Claudy/
- แคชดาวน์โหลดเก็บไว้รอบหน้า: `~/agapae-work/.win-build-cache/` (Electron win32-x64 + darwin-x64 สำหรับ smoke, SHASUMS, fonts)

## ผลตรวจบน Mac (Intel i9, Electron 45.6.1 darwin-x64 รุ่นเดียวกัน โหลด `resources/app` ของชุด Windows ตรงๆ)
| รายการ | ผล |
|---|---|
| PE format | AVEGEE.exe = PE32+ GUI x86-64 (machine 0x8664) · DLL ทุกตัว x86-64 |
| ไฟล์เกมตรง git | img 3724/3724, src 348/348, audio 3/3 ตรง commit 7ac52d4c · index.html ไม่มี Google Fonts / version-check (เหลือแค่คอมเมนต์) |
| เปิดเกม / ออฟไลน์ | หน้าต่างขึ้น `avegee://game` · ไม่มี page error · ไม่มี http error · คำขอ http/https ถูกบล็อกโดย main.cjs |
| วิดีโอเปิดเรื่อง | เล่นจริง 19.08 วิ (currentTime ไล่ตามเวลาจริง) 1300x708 แล้วขึ้นหน้าชื่อเกม · ภาพ 1-splash-video.jpg |
| ฟอนต์ไทย | โหลด IBM Plex Sans Thai 400/500/600/700 + Trirong 700 จากไฟล์ในชุด · ข้อความไทยแสดงถูกในภาพทุกใบ |
| เกมใหม่ + เดิน | เริ่ม SLOT 1 → บทนำ → โซน 1 · กด D/S ค้างแล้วตำแหน่งผู้เล่นเปลี่ยน (1922,1078 → 2216,1137) |
| เซฟข้ามการปิดโปรแกรม | กดบันทึก → ปิด → เปิดใหม่ (userData เดิม) → SLOT 1 ขึ้น "เล่นต่อ" เวลาเล่น/โซน/เงินตรง · เข้าเกมแล้วตำแหน่งเท่าเดิมเป๊ะ (2215.9758, 1137.0132) · ภาพ 3-save-resumed.jpg |
| ต่อสู้ | ศัตรู 3 ตัว สู้จนชนะ ขึ้น "เก็บไอเท็มที่ตก" · ภาพ 4-battle-win.jpg |
| ท่าไม้ตาย cutscene | ลูกไฟ (พลัง) ขึ้น cutscene เต็มจอ · ภาพ 5-ultimate-cutscene.jpg |
| เต็มจอ / ย่อ / ปรับขนาด | setFullScreen เปิด-ปิดได้ (1792x1120 / 1440x872) · ย่อ 1024x640 ใช้ได้ |
| เสียง | AudioContext state = running · **ยังไม่ได้ฟังด้วยหูจริง** |

ภาพหลักฐาน + สคริปต์ harness: `Output/Toby/2026-12-17-win1-evidence/` (5 ภาพ ลดขนาดเหลือ 1200px + smoke-harness.cjs)

### ข้อจำกัดของ smoke test (ตรงไปตรงมา)
- ทดสอบบน macOS เท่านั้น — ตัว `AVEGEE.exe` ยังไม่เคยถูกรัน · ที่ยืนยันคือโค้ดเกม/ไฟล์/ฟอนต์/เซฟ/main.cjs ทำงานบน Electron รุ่นเดียวกัน, ไม่ใช่ว่า exe เปิดบน Windows ได้
- ตอนทดสอบต่อสู้ใช้ตัวช่วยทดสอบผ่าน `window.G` ใน harness (เสกมอนสเตอร์ใกล้ผู้เล่น, ตั้งเลเวล 5 ให้มีท่าไม้ตาย) ไม่ได้เล่นตามลำดับเนื้อเรื่องจริง · ไม่ได้แตะไฟล์เกม
- ไม่ได้ทดสอบความลื่น (fps) บน GPU ของ Windows และเสียงจริงด้วยหู
- ไม่ได้เซ็นชื่อไฟล์ → SmartScreen จะเตือน (แจ้งไว้ใน อ่านก่อน.md แล้ว)

## ไฟล์ที่แตะ
- `Output/Review/2026-12-17-windows-test/` (ใหม่ · ไม่เข้า git): AVEGEE-windows-x64/, AVEGEE-windows-x64-7ac52d4.zip, AVEGEE-windows-x64.sha256, อ่านก่อน.md
- `.gitignore` (เพิ่ม `Output/Review/2026-12-17-windows-test/`)
- `Output/Toby/2026-12-17-win1-windows-test-build.md` (ไฟล์นี้) + `Output/Toby/2026-12-17-win1-evidence/`
- `~/agapae-work/.win-build-cache/` (นอก repo)
- ไม่แตะ: repo AVEGEE, worktree CT1 ของ Codex, ชุด 5 ธ.ค.

## วิธีรัน/ทดสอบเอง (คุณเป้ / Kittanate)
1. ก็อป `Output/Review/2026-12-17-windows-test/AVEGEE-windows-x64-7ac52d4.zip` (1.2 GB) ไป PC Windows 64-bit
2. แตกทั้งหมด → เปิด `AVEGEE-windows-x64\AVEGEE.exe` (SmartScreen: More info → Run anyway)
3. ทำตามเช็กลิสต์ 10 ข้อใน `อ่านก่อน.md` + จดสเปก PC · ติดปัญหา → ภาพหน้าจอ + ข้อความ error ส่งกลับ `Output/Claudy/`
- (ตรวจ zip ไม่เพี้ยนหลังก็อป: `certutil -hashfile AVEGEE-windows-x64-7ac52d4.zip SHA256` ต้องได้ค่าเดียวกับด้านบน)

## สเปกอาร์ตที่ต้องการเพิ่ม
- ไม่มี (ถ้าจะส่ง Steam ภายหลัง: ไอคอน AVEGEE.exe ยังเป็นไอคอน Electron — ต้องมีไอคอน .ico หลายขนาดจาก Kittanate ซึ่งยังไม่อยู่ในขอบเขตใบงานนี้)

## สิ่งที่ยังไม่ทำ
- รัน exe บน Windows จริง (รอผลจากคุณเป้)
- เซ็นชื่อไฟล์ (code signing), ไอคอนแอป, ตัวติดตั้ง
- ไม่อัปโหลดที่ไหน ไม่ย่อขนาด 1.3 GB (img/ เป็น webp อยู่แล้ว บีบเพิ่มไม่ได้)
