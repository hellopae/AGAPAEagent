# ใบงาน Codex DM3: รายการไฟล์ Demo + แพ็ก Windows demo ทดสอบ · 17 ธ.ค. 2569

แผน (A6 asset manifest + ขนาด): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-17-avegee-demo-hosting-astra-plan.md` · ฐาน: DM2 (อ่าน `docs/handoffs/2026-12-17-dm2.md`)
ตัวแพ็ก Windows เดิมที่ผ่านแล้ว (WIN1): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-05-steam-offline/build-tools/build-windows.py` (Electron 45.6.1, cache `/Users/agapae/agapae-work/.win-build-cache/`) · รายงาน WIN1 `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/2026-12-17-win1-windows-test-build.md`

## ทำ
1. สคริปต์ใน repo `scripts/demo-asset-manifest.mjs` สร้าง `demo-assets.json` = ไฟล์ที่เส้นทาง demo ใช้จริง (เก็บจากการเล่นอัตโนมัติ DM2 + catalog preload + fallback) · จัด catalog demo ใหม่ (A6: `img/preload-catalog.json:23–27` มีอาวุธโซนอื่นใน shared)
2. สคริปต์แพ็ก `scripts/package-demo-windows.py` (คัดลอกแนวทาง build-windows.py) ฝัง `BUILD_TARGET=demo` และใส่เฉพาะไฟล์ใน manifest · ชื่อแอป "AVEGEE Demo"
3. รันแพ็กจริง: ส่งออกที่ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-17-windows-demo/` (โฟลเดอร์ + zip + อ่านก่อน.md ภาษาไทยแบบ WIN1)
4. ตรวจแพ็กด้วย Electron บน Mac แบบ WIN1 (ถ้าทำได้): เปิดออฟไลน์ เล่นเส้นทาง demo จนถึง Demo End **ไม่มีภาพหาย/404** (log network) · รายงานขนาดเนื้อหา/แพ็ก เทียบเป้า 350–450 MB / 730–830 MB
5. เทสต์ manifest (ทุกไฟล์มีจริง, ไม่มีไฟล์โซน 2–4 ที่ไม่จำเป็น) · เทสต์เต็ม fail 0
- ห้ามแก้ภาพ ห้าม commit zip/แพ็กเข้า repo · ไม่ merge ไม่ push · งบ ≤ 25 นาที · เขียน `docs/handoffs/2026-12-17-dm3.md` ทุกกรณี

## เกณฑ์รับงาน
1. manifest + สคริปต์แพ็กอยู่ใน repo  2. แพ็ก demo เล่นจนจบออฟไลน์ไม่มีไฟล์หาย  3. ขนาดรายงานจริง  4. เทสต์เต็ม fail 0
