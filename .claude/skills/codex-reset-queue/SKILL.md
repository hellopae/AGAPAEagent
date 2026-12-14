---
name: codex-reset-queue
description: ตั้งคิวงาน Codex (openai-worker.py --write) ให้เริ่มเองตอน Codex reset — ปล่อยทีละ 2 ตามลำดับขึ้นกับกัน, หยุดเอง+สลับ work-mode เมื่อชนลิมิต ใช้เมื่อคุณเป้บอก "Codex reset ตอน X โมง" "ตั้งเวลาไว้" "ระหว่างรอ codex reset ตามพวกนี้รอ" หรือมีใบงานวาดค้างรอ Codex
---

# ตั้งคิว Codex รอ reset

## กับดัก (เคยพลาด)
- **สคริปต์คิวใน scratchpad หายเมื่อ session จบ** (run-hd-queue2.sh ของ 5 พ.ย. หายไปแล้ว ต้องเขียนใหม่ 10 พ.ย.)
  → เก็บสคริปต์ + log ที่ `Output/Codex/runs/queue-<date>.py|.log` (โฟลเดอร์นี้ gitignore → ไม่ทำให้ git สกปรก ไม่ติด DoD hook)
- ไฟล์ที่สคริปต์สร้างระหว่างทาง (เช่น ใบงานที่เติมรายชื่อ worktree) **อย่าเขียนลง `Output/Claudy/briefs/`** (tracked) → ใส่ `Output/Codex/runs/` เช่นกัน
- foreground `sleep` ถูกบล็อก และ `run_in_background` ของ Bash จะปลุก Claude ตอนจบ → ใช้ `nohup caffeinate -i python3 <script> >/dev/null 2>&1 &` (caffeinate กัน Mac หลับ แต่ปิดฝาแล้วยังหลับ — บอกคุณเป้)
- ปล่อย 2 run พร้อมกันให้เว้น ~20 วิ (run_id มาจากเวลา วินาทีเดียวกันเสี่ยงชน)
- `--write` แตก branch จาก **HEAD ของ `--project`** → ใช้ clone ที่ HEAD ตรงกับฐานในใบงาน (AVEGEE: `~/agapae-work/AVEGEE` บน main) ห้ามใช้โฟลเดอร์หลัก `Documents/Work PAE/Claude/AVEGEE` (ค้าง branch Codex app)
- ใบงานที่ต้องรู้ผลรอบก่อน (เช่น ASSEMBLE ต้องรู้ worktree ของทุก chunk) → สคริปต์อ่าน `worktree` จาก JSON ที่ worker พิมพ์ตอนจบ แล้วเขียนใบงานสำเนาใหม่ ไม่แก้ต้นฉบับ
- **`openai-worker.py --write` ตัดที่ 1800 วิ (30 นาที) ตายตัว** (บรรทัด `timeout=1800`) → งบในใบงานต้อง ≤ 25 นาที ไม่ใช่ 60 · ถ้าจบ `failed` + `TimeoutExpired` ให้เปิด worktree ดูก่อน งานมักเสร็จเกือบหมด (15 พ.ย. Z2-SHARPEN #2 วาดครบ 17 จุด มี v8 แล้ว ขาดแค่ README) → ตรวจรับจากของที่มี ไม่ต้องรันใหม่
- **Bash ที่นี่คือ zsh: `set -- $s` ไม่แยกคำ** (18 พ.ย. ได้ไฟล์ `ko-pose-1118-A th.md` คิวหาไฟล์ไม่เจอ exit 2 สองรอบ) → ใช้ `${=s}` หรือลูปแยกตัวแปร แล้ว `command ls` ดูชื่อไฟล์จริงก่อนปล่อยคิว
- **คุณเป้บอก "น่าจะ reset แล้ว" อาจหมายถึง Claude ไม่ใช่ Codex** → เช็คโควตา Codex ก่อนแตกใบงาน (ข้อ 7 ด้านล่าง) ถ้าไม่สะดวก ปล่อย run แรกเป็นตัวลอง: `rate_limited` กลับมาใน ~15 วิ ไม่เสียโควตา แล้วอ่าน "try again at …" จาก `Output/Codex/runs/<run_id>/`
- **`time.sleep(N)` ยาว ๆ ไม่นับช่วงเครื่องหลับ (macOS)** — 20 พ.ย. คิวตั้งรอ 10:38 แต่ 10:54 ยังไม่เริ่ม (เครื่องรีสตาร์ท/หลับช่วงคืน) → รอแบบเช็คนาฬิกาจริงเป็นรอบ: `while datetime.now() < START: time.sleep(60)` · และถ้าเครื่องรีสตาร์ท caffeinate + คิวหายหมด ต้องปล่อยใหม่ (เช็ค `uptime` + `pgrep -fl queue-`)
- ใบงานเก่าหลายวันก่อน: เช็คว่าฐาน (`git rev-parse origin/main`) ยังตรงกับที่ใบงานอ้าง ถ้า main ขยับ ต้องแก้ใบงานก่อนตั้งคิว

## กันวนซ้ำเผาโควตา (บทเรียน 11–12 พ.ย. 2569: V7-FLUIDS 17 รอบค้าง 14/37, WORKER-COOK 4 รอบไม่ผ่าน check — โซน 1 ที่ต้องใช้ merge ไม่ได้เริ่ม)
1. **retry สูงสุด 2 ครั้งต่องาน** ห้ามรีเซ็ตตัวนับเมื่อ "ดีขึ้นนิดหน่อย" · ไม่ผ่านครบ 2 → หยุด บันทึกสิ่งค้าง ส่งให้ Claudy ตัดสิน
2. **check อัตโนมัติ = ไฟล์ครบ + เปิดได้ + ขนาดตามสเปก** · บันทึกผลวัดคุณภาพ เช่น structure ≤4 px, รอยต่อ, ความคม, mask และความต่อเนื่องเฟรม ลง README/verification ให้ Claude/คุณเป้ตัดสิน คุณภาพไม่เพิ่มตัวนับหรือเปิดรอบใหม่
3. **ห้ามให้งานเสริมขวางงานหลัก** · เรียงงานตามสิ่งที่ต้องใช้ก่อน (เช่น พื้นโซน 1 ก่อน merge) · งานไม่ขึ้นต่อกันห้ามผูกเป็นด่าน
4. **งบต่องาน**: ImageGen ≤ N ครั้ง/เวลา ≤ 30–45 นาที ระบุในใบงาน · ใกล้หมดให้ส่งเท่าที่เสร็จ
5. **เลือกเครื่องมือให้ถูก**: ภาพที่ทำด้วยโค้ดได้ (ของเหลวไหล เมฆ effect particle UI/ไอคอน SVG) → Claude/Toby · Codex ImageGen เฉพาะภาพวาดจริง (พื้น ตัวละคร อาคาร cutscene)
6. **แก้ส่วนเล็กด้วย Claude ไม่สั่งวาดใหม่ทั้งชุด**: จุดเท้าเพี้ยน เฟรมกระโดด ขอบ alpha → Pillow/SPA แก้เอง
7. **เฝ้าโควตา**: Codex weekly ต่ำกว่า 5% → หยุดรอบโมเดลที่กำลังรัน เก็บไฟล์ที่เสร็จและบันทึกงานค้าง หยุดคิวจนกว่าจะได้รับคำสั่งให้ทำต่อ ตรวจ weekly ก่อนเริ่มงานและเป็นระยะระหว่างรันผ่าน Codex app-server `account/rateLimits/read` โดยเลือกหน้าต่าง 10,080 นาที · ตั้งแต่ 5% แต่ต่ำกว่า 15% ให้รันเฉพาะงาน critical path แล้วหยุดคิว

## ขั้นตอน
1. หาใบงานที่ค้าง: `work-mode.json` → note ล่าสุด, memory `avegee-handoff-*`, `Output/Claudy/briefs/` (หัวใบงานมักเขียน "ลำดับคิว: …")
2. ดู setting ของ run รอบก่อนจากชุดเดียวกัน: `Output/Codex/runs/<id>/status.json` (`base_commit`, `model`, `effort`)
3. เขียนสคริปต์ (ต้นแบบ: `Output/Codex/runs/queue-2026-11-10.py`):
   - รอถึงเวลา reset + 2 นาที → `set_mode('both', note)` (แก้ `work-mode.json` แล้ว `git add/commit/pull --rebase --autostash/push`)
   - `batch([...])` ทีละ ≤ 2 run (กติกา Codex ขนาน ≤ 2) → `subprocess.run(['python3','scripts/openai-worker.py','--agent','codex','--task',brief,'--project',repo,'--effort','high','--write','--run'])` แล้ว parse JSON จาก stdout (`status`, `worktree`, `result_directory`)
   - ถ้ามี `status == 'rate_limited'` → `set_mode('claude-only', …)` แล้วหยุด (exit 3) — กฎข้อ 9 ของ CLAUDE.md
   - log ทุก start/end ลง `queue-<date>.log`
4. `python3 -m py_compile` ก่อนปล่อย → ปล่อยด้วย nohup+caffeinate → เช็ค log บรรทัด "queue armed, waiting Ns" + `pgrep -fl queue-`
5. บอกคุณเป้: เวลาเริ่ม, ลำดับคิว, ที่อยู่ log, งานที่ไม่ได้ใส่คิวเพราะยังไม่มีใบงาน, อย่าปิดฝาเครื่อง
6. ตรวจรับตอนจบ: อ่าน log → แต่ละ run ใช้ขั้นรีวิว/merge ตาม `scripts/OPENAI-WORKERS.md` (ถ้า run ค้าง `running` ดู skill `codex-handoff-intake`)

## คิวต่อสายที่งานต้องพึ่งกัน (โค้ด → วาด → โค้ด → ถ่ายวิดีโอ) — 14 ธ.ค. 2569
ใช้เมื่อใบถัดไปต้องเห็นงานของใบก่อนหน้า แต่ยังไม่อยากให้ Dale merge ระหว่างทาง (ต้นแบบ `Output/Codex/runs/queue-1214-tv5.sh`)
- ใบถัดไปใช้ `--project <worktree ของ run ก่อนหน้า>` ซึ่งอ่านจาก `status.json` (`worktree`) · หา run ใหม่จากโฟลเดอร์ที่เพิ่มขึ้นใน `Output/Codex/runs/` (เทียบ `comm -13` รายการก่อน/หลัง)
- **กับดัก:** `output/` ไม่ถูก track จึงไม่ตามเข้า worktree ใหม่ ให้ทุกใบเขียนส่งต่อไว้ที่ `docs/handoffs/<date>-<code>.md` (wrapper จะ commit ให้) แล้วให้ใบถัดไปอ่านไฟล์นั้น · ไฟล์ต้นทางนอก repo (ภาพของคุณเป้ สคริปต์ trailer เก่า) ใส่เป็นพาธเต็ม
- ถ้า run ไหนจบด้วยสถานะอื่นที่ไม่ใช่ `ready_for_review` ให้หยุดทั้งสายทันที ห้ามต่อใบถัดไปบน worktree ที่ยังทำไม่เสร็จ
- สั่งเริ่มด้วย Bash `run_in_background` เพื่อให้ Claude ได้รับแจ้งเมื่อจบสาย แล้วตรวจรับครั้งเดียว: branch ของใบสุดท้ายมีงานทุกใบอยู่แล้ว Dale จึง merge แค่ branch เดียว
