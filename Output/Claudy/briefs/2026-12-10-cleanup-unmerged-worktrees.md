# ใบงาน Dale — ตรวจ worktree เก่าที่ยังไม่ merge (~92 GB) แล้วลบที่ไม่ใช้

## บริบท
- คุณเป้อนุมัติ 10 ธ.ค. ("ตรวจได้เลย") · รอบก่อน Dale ลบ worktree ที่ merge แล้วไปแล้ว (`Output/Dale/2026-12-09-cleanup.md`, `pending.tsv`)
- ที่อยู่: `/Users/agapae/agapae-work/.codex-worktrees/**`, `~/agapae-work/.toby-worktrees/`, `~/agapae-work/.preview/`, `git -C /Users/agapae/agapae-work/AVEGEE worktree list`
- **ห้ามแตะ:** clone ของ Codex `/Users/agapae/Documents/Work PAE/Claude/AVEGEE` และ `~/.codex/worktrees/*` (Codex app ของคุณเป้) · worktree ของ run ที่กำลังทำงาน (`pgrep -fl openai-worker` — ตอนนี้ PF2 กำลังรัน)

## เกณฑ์ตัดสินต่อ worktree
- **ลบได้:** commit ทั้งหมดอยู่ใน main แล้ว (`merge-base --is-ancestor`) หรือ งานถูกรับช่วงแบบเขียนใหม่แล้ว (ใช้ `chk` ใน skill `codex-handoff-intake` ข้อ 3 — บรรทัดสำคัญอยู่ใน main) และไม่มีไฟล์ไม่ commit ที่มีค่า
- **ถามคุณเป้:** มีงานที่ไม่อยู่ใน main และไม่มีใครรับช่วง หรือมีไฟล์ `??`/แก้ค้าง
- ลบด้วย `git worktree remove` (+ `--force` เฉพาะที่เหลือแค่ไฟล์ build/ignored) แล้ว `git branch -D` · ห้าม `rm -rf` · โฟลเดอร์ที่ไม่ใช่ worktree ใช้ `/usr/bin/trash`

## เกณฑ์รับงาน
1. ตาราง worktree ทุกอัน: path · branch · ขนาด · ตัดสิน (ลบ/ถาม) · เหตุผล → `Output/Dale/2026-12-10-cleanup-worktrees.md`
2. ลบเฉพาะกลุ่ม "ลบได้" · รายงานพื้นที่คืนรวม (`df -h /` ก่อน/หลัง)
3. กลุ่ม "ถาม" สรุป 1 บรรทัดต่ออัน ว่าเป็นงานอะไร
4. git status AGAPAE Agent สะอาด · ตอบ PASS หรือ FIX LIST สั้น ๆ
