# FB13-T2b — หน้าจัดทีม event (Codex) · ฐาน claude/en2 (รวม T1 แล้ว)
อ่าน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-27-avegee-fb13/briefs-common.md`
- **UI1** หน้าเตรียมทีมของ event ชายแดน (e9) ให้เป็นหน้าตาเดียวกับ `Team1.jpg` = หน้าจัดทีมในเกม: ใช้ `teamManageHtml`/openTeamManage ร่วมกัน อย่าทำซ้ำ · มีเพิ่ม: ชื่อ event + ระลอก, รางวัล, ปุ่ม "กลับแผนที่" และ "เริ่มสกัดปีศาจ" · แท็บคนงานไม่ต้องมีในหน้านี้ · จำนวนคนสูงสุดและทีมบังคับ (forcedTeam) คงกติกาเดิม · ใช้กับทุกโซน
- จำนวนระลอก: หน้านี้เขียน "ระลอก 1/3" แต่ในศึกเขียน "Wave 1/4" → ให้ตรงกับศึกจริง (นับระลอกบอสด้วย) ทุกโซน
- รูป: `input/prev/e9.jpg` = ของเดิม, `input/prev/Team1.jpg` = แบบที่ต้องการ · โค้ดเดิม: `openFrontier` ใน src/ui.js, `openTeamManage`, `teamManageHtml` ใน src/team-hud.js
- Toby แก้พร้อมกันใน branch อื่น: ฉากจบศึก/หน้าสรุปรางวัล (`breachFinale`, `asia-big-fire-unlock`), src/boss-justice.js, src/boss-court-view.js, src/story.js, src/proximity.js → ห้ามแก้ส่วนนั้น
- ข้อความใหม่ใส่ทั้งไทย/อังกฤษ (i18n `t()` หรือ `tx`) · ปิดหน้านี้ต้องกลับลานชายแดนตามที่ T1 ทำไว้
- sandbox เปิดเบราว์เซอร์ไม่ได้: เขียน `output/fb13/evidence-t2b/capture.py [port]` (Playwright จบใน 1 นาที) ถ่ายหน้าจัดทีม event โซน 1–4 ที่ 1440×900 และโซน 2 ที่ 390×844 กับทีมบังคับ 1 ภาพ · Claudy รันเอง
