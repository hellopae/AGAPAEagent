# ใบงาน Dale: TJ3 แก้ชื่อผู้คุมในฉากลงทัณฑ์โทรจัน-9 เป็น "ซิสอ็อป"

**เจ้าของ:** Dale · **ผู้สั่ง:** Claudy · 11 ธ.ค. 2569

## บริบท
- คุณเป้ตัดสินในแชทหลักว่า "ใช้ "ซิสอ็อป" ได้เลยครับ"
- ฉาก `frontier-cyberhell-boss-punished` เขียนชื่อผู้คุมว่า "ทาน" ซึ่ง Claudy สะกดผิด ชื่อที่ถูกในโซน 4 คือ ซิสอ็อป / Sysop
  - ลูกทีม `taan` ใช้ชื่อตามโซน ดูได้จาก `data.js` `names.cyberhell`
- ภาพ cutscene ไม่ต้องแก้

## ขอบเขต
แก้ไฟล์เดียวคือ `src/z4d-trojan.js`
- บรรทัด 47: เปลี่ยน `ทาน ยมทูตผู้คุมทัณฑ์` เป็น `ซิสอ็อป ยมทูตผู้คุมทัณฑ์`
- บรรทัด 51: เปลี่ยน `Taan, the reaper who keeps the sentence` เป็น `Sysop, the reaper who keeps the sentence`

ข้อความอื่นห้ามเปลี่ยน ต้นฉบับบทที่แก้แล้วอยู่ที่ `Output/Rae/2026-12-11-avegee-trojan9-court.md`

## ขั้นตอน
1. ทำงานใน `/Users/agapae/agapae-work/AVEGEE` เริ่มจาก main ที่ `git status -sb` ต้องตรงกับ origin
   - ห้ามใช้ `Documents/Work PAE/Claude/AVEGEE`
2. แก้ทั้ง 2 บรรทัด แล้วค้นด้วย grep ว่าใน `src/` และ `tests/` ไม่มี "ทาน ยมทูต" หรือ "Taan, the reaper" เหลืออยู่
3. รันเทสต์เต็มชุด ต้อง fail 0
4. commit ชื่อ "TJ3: Trojan-9 punish warden name → Sysop" แล้ว push เข้า main ตาม `docs/git-push-protocol.md`
5. ทุกเว็บที่ตรวจงาน ไม่ต้องรอ Pages (คุณเป้ตัดสินแล้วว่าตรวจบนเครื่องแทน)
   - เซิร์ฟเวอร์ 8942 (PID 97260) เสิร์ฟจากโฟลเดอร์นี้อยู่แล้ว ห้ามปิด
   - curl `src/z4d-trojan.js` จาก http://127.0.0.1:8942 ต้องเจอคำว่า "ซิสอ็อป"
6. เขียน build note สั้นๆ ที่ `Output/Dale/2026-12-11-avegee-tj3-sysop.md` แล้ว commit+push ใน AGAPAE Agent จน git status สะอาด

## เกณฑ์รับงาน
1. แก้ครบทั้ง 2 บรรทัด และไม่มีการเปลี่ยนอย่างอื่น
2. เทสต์ fail 0
3. push เข้า main แล้ว พร้อมแจ้ง commit hash
4. เซิร์ฟเวอร์ 8942 เสิร์ฟข้อความใหม่
