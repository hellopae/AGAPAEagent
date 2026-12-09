# ใบงาน Dale · รีวิว + merge BT1/BT2/BT3/UI1 (Codex) → push

**ผู้ทำ:** Dale · **วันที่:** 10 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` main = `b4db1413`
branch `codex/20261209T180513Z-7376e925` HEAD `56c48eb0` (รวม commit รอบ 1 `17522633`) · worktree `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261209T180513Z-7376e925`
ใบงาน `Output/Claudy/briefs/2026-12-09-avegee-battle-ko-hover-codex.md` (+ resume) · รายงาน Codex `Output/Codex/runs/20261209T180513Z-7376e925/report.md` และ `<worktree>/output/review/2026-12-09-battle-ko-hover/report.md`
ห้ามแตะ worktree/branch ของ Codex run อื่นที่กำลังรัน (`pgrep -fl openai-worker`) · พอร์ต 8942 เสิร์ฟจาก clone main — merge แล้วเซิร์ฟเวอร์จะเห็นงานใหม่เอง ห้ามปิด

## ขั้นตอน
1. รีวิว diff `b4db1413...56c48eb0`: BT1 หนุมานฝ่ายเราหันขวา บอสหนุมานไม่เปลี่ยน · BT2 สเกล KO แวน เฮลซิง 0.95 · BT3 ภาพ KO ศัตรู **ตรวจว่าเป็นท่าล้มนอนจริงที่วาดใหม่** (เปิดภาพ webp ดู) ไม่ใช่ภาพยืนเอียง/บีบ — ถ้าเป็นแค่แปลงภาพเดิม เขียนใน FIX LIST · UI1 hover เรืองทองไม่มีพื้นน้ำตาล · `?v=` ใน import map และแท็ก `<script>`/`<link>` ตรงกัน (กับดัก 9 ธ.ค.: แท็ก entry ui.js ต้องตรง import map) · ไม่มีโค้ดดีบัก
2. **ไม่เอา log เทสต์ก้อนใหญ่เข้า main**: `output/review/2026-12-09-battle-ko-hover/tests-*.log` (หลายพันบรรทัด) — ตัดออกจาก merge (หรือ commit ลบในขั้น merge) · ภาพหลักฐานย้ายไป `AGAPAE Agent/Output/Review/2026-12-10-battle-ko-hover/` แทน
3. merge `--no-ff` ข้อความขึ้นต้น `BT1-3/UI1:` · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` 1 รอบ (รันตอนเครื่องว่าง ถ้าเกิน 40 นาทีให้ใช้ผลเทสต์เฉพาะไฟล์ที่ diff แตะ + ไฟล์ import map/cache) · เกณฑ์: **ไม่มีข้อตกใหม่** เทียบ 13 ข้อเดิมใน `Output/Claudy/briefs/2026-12-10-avegee-t1-red-tests-codex.md`
4. เปิดเกม Chromium 1600×900 จาก http://127.0.0.1:8942/ : ศึกโซน 3 มีหนุมาน (หันขวา) · ลูกทีมล้ม (แวน เฮลซิงขนาดพอดี) · ศัตรูล้มเป็นท่านอน · hover ไอคอนลูกทีม/หนังสือ/กระเป๋าในเมือง · console ไม่มี error/404 ใหม่
5. push main ตาม `docs/git-push-protocol.md` (ห้าม force) · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่ (Actions ล้มให้ `gh run rerun`)

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่านทั้ง 4 เรื่อง (BT3 ระบุว่าศัตรูกี่ตัวมีท่านอนจริง กี่ตัวยัง fallback) · 2. เทสต์ไม่มีข้อตกใหม่ · 3. ตรวจในเกมข้อ 4 พร้อมภาพ · 4. push + Pages ตรง SHA
บันทึกผล `Output/Dale/2026-12-10-avegee-merge-battle-ko-hover.md`
