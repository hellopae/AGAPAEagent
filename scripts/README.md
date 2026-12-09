# scripts/ — เครื่องมือหลังบ้านของ AGAPAE Agent

| ไฟล์ | ทำอะไร | ใครเรียก |
|---|---|---|
| `hook-status.mjs` | status.json + worklog.json + Firestore + git push | hook อัตโนมัติ (ดู SOP-07) |
| `hook-gate.mjs` | บังคับ fact-check gate + Definition of Done | hook อัตโนมัติ |
| `hook-skill.mjs` | ถามครั้งเดียวตอนจบเทิร์นงานใหญ่ ว่าควรเก็บวิธีทำเป็น skill ไหม (ดู skill `skill-harvest`) | hook อัตโนมัติ |
| `set-status.mjs` | ตั้งสถานะ agent ด้วยมือ | คน |
| `seed-firestore.mjs` | อัปโหลด status.json ขึ้น Firestore (ครั้งเดียวตอน setup) | คน |
| `push-daily.mjs` | สรุปข่าวรายวัน → Firestore `agents/daily` | routine |
| `push-limit.mjs` | เก็บชื่อไฟล์ไว้ให้ hook เดิมเรียกได้ ตัวสคริปต์จบทันที | hook |
| `push-science-video.mjs` | validate + ส่ง batch/สถานะ Science Video → Firestore `agents/science_video` | Claude/ChatGPT routine |
| `fetch-science-video.mjs` | อ่าน batch Science Video ปัจจุบัน เพื่อตรวจ fallback/idempotency | routine |
| `youtube-auth.mjs` | ทำ OAuth กับช่องเจ้าของโดยตรงและเก็บ token นอก Git | คนรันครั้งแรก |
| `youtube-upload.mjs` | ตรวจ approved job และอัปโหลด YouTube แบบ resumable; ค่าเริ่มต้นเป็น dry-run | M/W/F publisher |

รายละเอียด workflow และความปลอดภัยอยู่ที่ `SOP/SOP-12-science-video.md`.

---

## ยกเลิกแล้ว: build-meeting.mjs (บันทึกการประชุม)

**8 ส.ค. 2569 — Kittanate สั่งยกเลิกระบบ "ประชุม/ถกเถียง" ทั้งชุด**

โหมดที่ให้ agent ถกเถียงกันแล้วสกัดเป็นบันทึกการประชุมถูกถอดออกทั้งหมด:
`scripts/build-meeting.mjs` · `meetings.json` · แท็บ Meeting และการ์ด Meeting ใน Widgets บน `index.html`

กลับไปใช้แบบเดิม: **Claudy มอบหมายงานให้ agent ที่เหมาะสม แล้วสรุปผลงาน** ตาม `CLAUDE.md`
(ROUTING TABLE + ORCHESTRATION RULES) — ผลงานทุกชิ้นขึ้น Work Log บน dashboard เหมือนเดิมผ่าน `hook-status.mjs`

ของเก่ายังอยู่ใน git history และเอกสารงานเดิมยังอยู่ที่ `Output/<Agent>/`
doc Firestore `agents/meetings` ไม่มีอะไรอ่านแล้ว — ลบทิ้งได้เมื่อสะดวก

---

## ยกเลิกแล้ว: แอป AGAPAE Widget (macOS)

**7 ก.ย. 2569 — Kittanate สั่งลบ** เพราะไม่ได้เปิดอีกตั้งแต่ถอด Office ออก และกินพื้นที่ 4.4 GB

**9 ธ.ค. 2569** — ปิดการส่ง Claude Limit ไป Dashboard แล้ว ดู usage ผ่าน Terminal

แอปเคยเป็นแหล่งเดียวของ **ตัวเลข limit จริง** (`fiveHourPct` / `sevenDayPct` ใน `agents/claude_limit`)
และ `renderLimit()` บนเว็บเลือกใช้ตัวนี้ก่อน `pct` ของ ccusage เสมอ — ถ้าลบแอปเฉย ๆ
การ์ดจะค้างที่ตัวเลขเก่าตลอดไป จึงย้าย logic มาไว้ใน `push-limit.mjs`:

- อ่าน OAuth token สดจาก Keychain (`Claude Code-credentials`) ทุกครั้ง ไม่ cache ไม่ log ไม่เขียนไฟล์
- `GET api.anthropic.com/api/oauth/usage` + header `User-Agent: claude-code/<version>` — **ขาดไม่ได้ ไม่งั้น 429**
- endpoint นี้ไม่ official: ถ้า response เปลี่ยนโครงสร้าง หรือ token หมดอายุ → ตกไปใช้ ccusage
  **พร้อมเซ็ต `fiveHourPct`/`sevenDayPct` เป็น null** เพื่อไม่ให้หน้าเว็บยึดเลขค้าง

ซอร์สแอปเก็บไว้ที่ `Output/Dale/2026-09-07-widget-source-archive.zip` · บันทึกเต็มที่ `Output/Dale/2026-09-07-widget-retire.md`

## Routine fallback ทั้งระบบ

Claude primary เวลาเดิม → Codex local fallback ตรวจความสดก่อนทำงาน ตาม [registry](../routines/fallback.json).
[คู่มือตั้งในแอป Codex](../routines/CODEX-SETUP.md) มีข้อความสำหรับ 6 automation ใหม่และแก้ Science เป็นเสาร์ 11:00; publisher คง PAUSED.
Prompt ทั้ง 7 อยู่ใน [routines/fallback/](../routines/fallback/) และใช้ snapshot precondition ทุกครั้งที่เขียน.

- `node scripts/routine-freshness.mjs <key>` หรือ `--all`: GET เท่านั้น, stdout JSONL, exit 0 สด / 10 ค้าง / 1 error.
- `node scripts/push-science-video.mjs <file> --expect-update-time <timestamp|missing> --dry-run`: ตรวจ request โดยไม่ PATCH.
- `node --test scripts/test-routine-fallback.mjs`: ทดสอบ freshness/precondition ด้วย mock ไม่มีการเขียน Firestore จริง.
