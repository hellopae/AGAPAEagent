# ใบงาน Dale: เพิ่ม Dot บน dashboard แบบเดียวกับ Codex (SOP-09 ข้อ 3–5, 7)

**ผู้ทำ:** Dale · **คิว:** หลังงาน AVEGEE ที่ค้าง (Claude ทีละงาน) · repo: AGAPAE Agent (dashboard `index.html`)
**คุณเป้อนุมัติ 4 ธ.ค.:** "ถ้ารูป dot ได้แล้ว เอาขึ้นเว็บ https://hellopae.github.io/AGAPAEagent/ ได้เลย" → deploy ได้ทันทีหลังรูป C17b ผ่าน (ไม่ต้องถามซ้ำ)
**บริบท:** คุณเป้ 3 ธ.ค. 2569 ให้ Dot (ChatGPT Dots) เป็น agent อีกคน "เหมือน codex" · บทบาท/ขอบเขต `scripts/DOT-AGENT.md` · Claudy แก้ CLAUDE.md, claudy.md, BACKLOG.md แล้ว
Dot ไม่ถูกเรียกผ่าน Task tool → **ไม่ต้องมี** `.claude/agents/dot*.md` และไม่ใส่ hook MAP (แบบเดียวกับ Codex ที่ hook ข้าม `id === "codex"`) — ถ้าเพิ่ม `dot` เข้าเงื่อนไขข้ามใน `hook-status.mjs` ให้ตรวจว่าไม่กระทบคนอื่น

## ขอบเขต
1. `status.json` `agents[]`: `{"id":"dot","name":"Dot","role":"Cloud Watcher","pipeline":"standalone","img":"avatars/Dot.png?v=20261203","persona":"ช่างสังเกต ตื่นตลอดเวลา รายงานตามที่เห็นจริง ไม่เดา","caps":["ChatGPT Dots","อ่านอย่างเดียว","รายงานทางอีเมล"],"what":["ตรวจเกมและเว็บที่ขึ้นจริงตามเวลา","ทำงานบนคลาวด์ตอนเครื่องปิด","ส่งรายงาน [DOT-] ให้ Claudy ตรวจรับ"],"status":"idle","task":"","provider":"OpenAI","execution":"cloud-agent","connection":"manual","report":null}` · id `dot` ไม่ชนกับ doc อื่นใน collection `agents`
2. `index.html`: `SEED_AGENTS` ต่อจาก astra · ตำแหน่ง/ขนาดการ์ด (บรรทัดแบบ `codex:{w:…}`) · ส่วนที่เช็ค `['codex','astra']` ให้รวม `dot` เฉพาะที่ความหมายตรง (ข้อความโควตา OpenAI ใช้ร่วมไม่ได้ — Dot ใช้สิทธิ์ ChatGPT Plus เขียนข้อความแยก) · office sprite + คำพูด (แบบ `codex:{desk:[…]}`) — ถ้าไม่มี sprite ใช้ fallback ที่ไม่พัง
3. Firestore: seed doc `agents/dot` ด้วย `scripts/seed-firestore.mjs` (ต้องมี `sortOrder`) — ห้ามแก้มือใน console
4. Avatar `avatars/Dot.png` + `office/sprites/dot.png` **มีแล้ว** (Codex C17 merge 3 ธ.ค.) — แค่เสียบ path ใน status.json/SEED_AGENTS/office sprite map
5. bump cache/version ที่ dashboard ใช้ · deploy ตาม skill `deploy-pages`

## เกณฑ์รับงาน
1. การ์ด Dot ขึ้น dashboard กลุ่ม standalone ถัดจาก Codex/Astra ทั้งตอนอ่าน Firestore และตอน fallback SEED
2. การ์ดอื่นไม่หาย/ไม่ย้ายกลุ่ม · console ไม่มี error ใหม่ · มือถือ 390 ไม่พัง
3. Pages อัปเดตจริง (เปิดเว็บยืนยัน) · บันทึกผล `Output/Dale/2026-12-0x-dashboard-dot-agent.md`
