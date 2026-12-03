# ใบงาน Toby: เพิ่ม Dot บน dashboard แบบเดียวกับ Codex (SOP-09 ข้อ 3–5, 7)

**ผู้ทำ:** Toby (คุณเป้สั่ง 4 ธ.ค. "toby ทำเลยก็ได้" — ทำคู่ขนานกับ E7 ได้) · **ทำใน worktree** `git worktree add ../AGAPAE-dot-dashboard -b toby/dot-dashboard origin/main` — **ห้าม commit บน main ตรง** (hook push main อัตโนมัติ = ขึ้นเว็บทันที) · push branch ได้ · Claudy merge + deploy เองหลังรูป C17b ผ่าน · repo: AGAPAE Agent (dashboard `index.html`)
**คุณเป้อนุมัติ 4 ธ.ค.:** "ถ้ารูป dot ได้แล้ว เอาขึ้นเว็บ https://hellopae.github.io/AGAPAEagent/ ได้เลย" → deploy ได้ทันทีหลังรูป C17b ผ่าน (ไม่ต้องถามซ้ำ)
**บริบท:** คุณเป้ 3 ธ.ค. 2569 ให้ Dot (ChatGPT Dots) เป็น agent อีกคน "เหมือน codex" · บทบาท/ขอบเขต `scripts/DOT-AGENT.md` · Claudy แก้ CLAUDE.md, claudy.md, BACKLOG.md แล้ว
Dot ไม่ถูกเรียกผ่าน Task tool → **ไม่ต้องมี** `.claude/agents/dot*.md` และไม่ใส่ hook MAP (แบบเดียวกับ Codex ที่ hook ข้าม `id === "codex"`) — ถ้าเพิ่ม `dot` เข้าเงื่อนไขข้ามใน `hook-status.mjs` ให้ตรวจว่าไม่กระทบคนอื่น

## ขอบเขต
1. `status.json` `agents[]`: `{"id":"dot","name":"Dot","role":"Cloud Watcher","pipeline":"standalone","img":"avatars/Dot.png?v=20261203","persona":"ช่างสังเกต ตื่นตลอดเวลา รายงานตามที่เห็นจริง ไม่เดา","caps":["ChatGPT Dots","อ่านอย่างเดียว","รายงานทางอีเมล"],"what":["ตรวจเกมและเว็บที่ขึ้นจริงตามเวลา","ทำงานบนคลาวด์ตอนเครื่องปิด","ส่งรายงาน [DOT-] ให้ Claudy ตรวจรับ"],"status":"idle","task":"","provider":"OpenAI","execution":"cloud-agent","connection":"manual","report":null}` · id `dot` ไม่ชนกับ doc อื่นใน collection `agents`
2. `index.html`: `SEED_AGENTS` ต่อจาก astra · ตำแหน่ง/ขนาดการ์ด (บรรทัดแบบ `codex:{w:…}`) · ส่วนที่เช็ค `['codex','astra']` ให้รวม `dot` เฉพาะที่ความหมายตรง (ข้อความโควตา OpenAI ใช้ร่วมไม่ได้ — Dot ใช้สิทธิ์ ChatGPT Plus เขียนข้อความแยก) · office sprite + คำพูด (แบบ `codex:{desk:[…]}`) — ถ้าไม่มี sprite ใช้ fallback ที่ไม่พัง
3. Firestore: seed doc `agents/dot` ด้วย `scripts/seed-firestore.mjs` (ต้องมี `sortOrder`) — ห้ามแก้มือใน console
4. Avatar `avatars/Dot.png` + `office/sprites/dot.png` **มีแล้ว** (Codex C17 merge 3 ธ.ค.) — แค่เสียบ path ใน status.json/SEED_AGENTS/office sprite map
5. bump cache/version ที่ dashboard ใช้ · ทดสอบในเครื่อง (เปิด `index.html` ผ่าน local server + Playwright/Chromium: จอคอม + 390) · **ไม่ deploy เอง** — รายงานขั้นตอน deploy ให้ Claudy · Firestore seed (ข้อ 3) ให้เตรียมคำสั่งไว้ รันหลัง Claudy merge (บอกในรายงาน)
6. รูปอาจถูกแทนด้วย C17b (path เดิม `avatars/Dot.png` `office/sprites/dot.png`) — อ้าง path ด้วย `?v=` ที่ Claudy เปลี่ยนได้ทีเดียว

## เกณฑ์รับงาน
1. การ์ด Dot ขึ้น dashboard กลุ่ม standalone ถัดจาก Codex/Astra ทั้งตอนอ่าน Firestore และตอน fallback SEED
2. การ์ดอื่นไม่หาย/ไม่ย้ายกลุ่ม · console ไม่มี error ใหม่ · มือถือ 390 ไม่พัง
3. branch `toby/dot-dashboard` push แล้ว + คำสั่ง merge/seed/deploy ที่ Claudy ต้องรัน · บันทึกผล `Output/Toby/2026-12-04-dashboard-dot-agent.md`
