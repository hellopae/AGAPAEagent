# Dashboard: เพิ่ม Dot (Cloud Watcher) — 2026-12-04

branch: `toby/dot-dashboard` (worktree `../AGAPAE-dot-dashboard`) · ยังไม่ merge main · ไม่ deploy · ไม่ได้รัน seed

## สิ่งที่ build
- การ์ด Dot ขึ้นกลุ่ม Standalone ต่อจาก Codex/Astra (ลำดับ Nick, Dale, Toby, Codex, Astra, Dot) ทั้งโหมด LIVE (Firestore ยังไม่มี doc dot -> เติมจาก SEED) และ DEMO/fallback (บล็อก Firestore)
- Drawer ของ Dot: บุคลิก/หน้าที่/ความสามารถครบ + กล่อง "ส่งงาน" ข้อความเฉพาะ Dot (ChatGPT Plus, คลาวด์, อ่านอย่างเดียว, ต้องคุณเป้อนุมัติ, รายงานทางอีเมล [DOT-]) ไม่มีคำสั่ง openai-worker และไม่พูดถึงโควตา OpenAI ของ Codex/Astra
- Office: ใช้ `office/sprites/dot.png?v=20261203` เดินที่จุด fallback เหมือน Codex/Astra (ไม่มีห้องประจำ) + คำพูดเฉพาะ Dot (desk/walk/chat/check)
- `['codex','astra']` ใน openaiWorkerCommand / การตรวจรับ / failed ไม่แตะ — Dot ไม่เข้าเงื่อนไขเหล่านี้โดยตั้งใจ
- `scripts/hook-status.mjs` ไม่ต้องแก้: MAP ไม่มี dot จึงออกที่ `if(!id)` อยู่แล้ว ไม่กระทบคนอื่น

## ไฟล์ที่แตะ
- `index.html` (SEED_AGENTS, ART, OFC_ART.sprites, OFC_THINK, `dotHandoffHTML` + เสียบใน drawer)
- `status.json` (agent `dot` ต่อท้าย -> sortOrder = 15 ตอน seed)
- `Output/Toby/2026-12-04-dashboard-dot-agent.md`

## ผลทดสอบ (รันจริง Playwright/Chromium + python http.server)
| กรณี | ผล |
|---|---|
| 1280px LIVE | 16 agents, tag LIVE, standalone = 6 ใบ รวม Dot, ไม่มี console error/pageerror |
| 390px LIVE | เหมือนกัน, drawer เปิดได้ |
| 1280 / 390 DEMO (บล็อก Firestore) | 16 agents, tag DEMO MODE, Dot อยู่ standalone (error ที่เห็นมีแต่การเชื่อม Firestore ที่ตั้งใจบล็อก) |
| 360px | scrollWidth = clientWidth = 360 ไม่มี overflow, drawer 330/330 |
| Office | sprite Dot โหลด (naturalWidth 768) เดินอยู่กับ Codex/Astra แถวแพนทรี่ |
| การ์ดอื่น | ยังครบ 15 ใบเดิม กลุ่มเดิม |
กรอบรูปการ์ด Dot ใช้ค่า ART เดียวกับ Astra (w100 t-1 f16) — หัวอยู่ในกรอบดี ไม่ชนขอบ ถ้า C17b เปลี่ยนสัดส่วนรูปค่อยปรับบรรทัด `dot:` ใน ART

## คำสั่งที่ Claudy ต้องรัน (ผมไม่ได้รันเอง)
```bash
cd "/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent"
# 0) ถ้า C17b เปลี่ยนรูป: เปลี่ยน ?v=20261203 -> ค่าใหม่ ทั้ง 3 จุด (index.html SEED img + OFC_ART sprite, status.json img)
# 1) merge  (main มี status.json แก้ค้างจาก hook — commit/stash ก่อน ไม่งั้นจะชนกับ status.json ของ branch นี้)
git merge --no-ff toby/dot-dashboard
# 2) seed เฉพาะ dot (ไม่ทับคนอื่น — สคริปต์รับ id เป็นอาร์กิวเมนต์)
node scripts/seed-firestore.mjs dot
# 3) push main = deploy GitHub Pages ตามขั้นตอนปกติ
git push origin main
# 4) ตรวจ https://hellopae.github.io/AGAPAEagent/ : การ์ด Dot ใน Standalone + Firestore agents/dot มี sortOrder 15
```
หมายเหตุ seed: doc ของ dot จะได้ `provider/execution/connection` จาก status.json (`cloud-agent`) — หน้าเว็บไม่ใช้ฟิลด์เหล่านี้ ไม่กระทบการแสดงผล · ถ้ายังไม่ seed การ์ดก็ขึ้นจาก SEED อยู่แล้ว (seed ไม่ใช่ blocker ของ deploy)

## วิธีทดสอบเอง (Kittanate)
```bash
cd "/Users/agapae/Documents/Work PAE/Claude/AGAPAE-dot-dashboard" && python3 -m http.server 8765
```
เปิด http://127.0.0.1:8765/index.html (devtools 390px) -> กรอง Standalone -> การ์ด Dot ใบสุดท้าย -> กดเปิด drawer -> เลื่อนดูกล่อง "ส่งงาน" -> เลื่อนไปผังออฟฟิศหาตัว Dot ใกล้แพนทรี่ กดตัวต้องเปิด drawer

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มี (ใช้ avatars/Dot.png และ office/sprites/dot.png ที่มีแล้ว) — ถ้าต้องการ Dot นั่งที่โต๊ะ ต้องมี `office/sprites/Dot-SIT.png` (ทำตาม scripts/fit-sit-sprite.py) + ห้องประจำใน OFC_ROOMS · ยังไม่มีสเปก ต้องให้ Vera/คุณเป้ตัดสินก่อน

## สิ่งที่ยังไม่ทำ
- ไม่ merge main, ไม่ deploy, ไม่ seed Firestore (ตามใบงาน)
- Dot ไม่มีโต๊ะ/ท่านั่ง/ท่าเดิน (fallback ยืนเหมือน Codex/Astra)
- ข้อความ drawer ของ Dot ผมร่างเองตาม scripts/DOT-AGENT.md — ถ้าต้องการสำนวนที่ Rae ตรวจ ส่งต่อได้
