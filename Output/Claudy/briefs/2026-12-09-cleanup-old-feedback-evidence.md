# ใบงาน Dale · ล้างไฟล์ feedback และภาพตัวอย่างงานเก่าที่จบแล้ว (ทั้งฝั่ง Claude และ Codex)

**ผู้ทำ:** Dale · **วันที่:** 9–10 ธ.ค. 2569 · ใช้ `/usr/bin/trash` (ย้ายลงถังขยะ กู้คืนได้) **ห้ามใช้ `rm -rf`**
คุณเป้ 9 ธ.ค.: "ไฟล์ comment และตัวอย่างงานเก่าๆ ที่แก้งานเสร็จแล้ว สามารถลบออกได้นะครับ จะได้ประหยัดพื้นที่ แต่ให้เช็คอีกทีว่า ไฟล์ที่ลบไม่ได้ใช้แล้ว จริงๆ" · "ทั้งของ codex และ claude"

## ขนาดตอนนี้
| ที่ | ขนาด |
|---|---|
| `/Users/agapae/agapae-work/.toby-worktrees` | 32 GB |
| Codex clone `/Users/agapae/Documents/Work PAE/Claude/AVEGEE/output` (coordination 6.5 GB) | 39 GB |
| `AGAPAE Agent/Output/Codex` (runs) | 11 GB |
| `/Users/agapae/agapae-work/AVEGEE/.codex-worktrees` | 5.2 GB |
| `~/.codex/worktrees` | 3.9 GB |
| `AGAPAE Agent/Output/Review` | 3.1 GB |
| `/Users/agapae/Documents/Work PAE/Claude/.codex-worktrees` | 2.8 GB |
| `AGAPAE Agent/Output/Claudy` (feedback input) | 2.2 GB |

## กติกาตัดสินว่า "ไม่ใช้แล้วจริง" (ต้องผ่านทุกข้อของหมวดนั้น)
- **เก็บไฟล์ `.md` ทุกไฟล์** (รายงาน/ใบงาน/คอมเมนต์ต้นฉบับ) ลบได้เฉพาะภาพ/คลิป/log/ไฟล์ทดลอง
- **ไม่แตะไฟล์ที่แก้ภายใน 3 วัน** (หลัง 6 ธ.ค. 2569) และห้ามแตะ: `Output/Claudy/2026-12-09-avegee-feedback/`, `~/.codex/worktrees/mirror-hall-dec09`, Codex clone `output/coordination/2026-12-09-*`, `output/preview-*` ที่ Codex โน้ตอ้างถึง, ไฟล์ที่ tracked ใน git ทุก repo
- ไฟล์ที่ path หรือชื่อไฟล์ถูกอ้างจาก `src/`, `index.html`, `scripts/`, `tests/`, หรือ `art-src/` ของ AVEGEE main (`git grep -F <ชื่อไฟล์>`) = ยังใช้ ห้ามลบ
- **worktree**: ลบด้วย `git worktree remove` (ไม่ใช่ trash) ได้เมื่อ `git status --porcelain` ว่าง **และ** branch tip อยู่ใน `origin/main` (`git merge-base --is-ancestor`) หรือ `git cherry origin/main <branch>` ไม่มีบรรทัด `+` · ไม่เข้าเกณฑ์ = ใส่รายการให้คุณเป้ตัดสิน ห้ามลบ · หลังลบ `git worktree prune` และ `git branch -d` (ตัวพิมพ์เล็กเท่านั้น)
- **feedback `Output/Claudy/<date>-*-feedback/input/`**: ลบได้เมื่อ PLAN.md ของชุดนั้นทุกรหัสเป็นสถานะเสร็จ/merge แล้ว (ตรวจกับ `git log --grep` ใน AVEGEE) ถ้ามีรหัสค้าง เก็บเฉพาะภาพของรหัสที่ค้าง
- **`Output/Review/`, `Output/Codex/runs/`, Codex clone `output/`**: ลบภาพ/คลิป/log ของงานที่อายุ >3 วัน และ branch/run ของมัน merge แล้วหรือถูกทิ้ง (run ที่ status ไม่ใช่ `ready_for_review` ค้างรอ merge) · เก็บ `report.md`, `status.json`, `*.md`
- ไม่แน่ใจ = ไม่ลบ ใส่ตาราง "รอคุณเป้ตัดสิน"

## ขั้นตอน
1. ทำ manifest ก่อนลบ: `Output/Dale/2026-12-09-cleanup-manifest.tsv` (path · ขนาด · หมวด · เหตุผลที่ผ่านเกณฑ์) — ใส่ทุกอย่างที่จะลบ
2. ลบตาม manifest (trash / worktree remove) · `df -h /` ก่อนและหลัง
3. ตรวจซ้ำ: AVEGEE `git status` ของ clone เรา + Codex clone ไม่มีไฟล์ tracked หาย (`git status --porcelain | grep '^ D'` ต้องว่างเทียบกับก่อนเริ่ม) · เกมเปิดได้ (`node --test tests/*asset*.test.mjs` หรือเทสต์ที่ตรวจไฟล์ภาพมีอยู่)

## เกณฑ์รับงาน
1. manifest ครบ + ไม่มีไฟล์ tracked/อ้างอิงหาย · 2. พื้นที่ที่ได้คืน (GB) ต่อหมวด · 3. ตาราง "รอคุณเป้ตัดสิน" (worktree ที่มีงานไม่ merge, ไฟล์ใหญ่ที่ไม่แน่ใจ)
บันทึกผล `Output/Dale/2026-12-09-cleanup.md`
