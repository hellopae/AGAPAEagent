# Dale — AVEGEE merge E7 + C14b + C16b (4 ธ.ค. 2569)

ใบงาน: `Output/Claudy/briefs/2026-12-04-avegee-merge-e7.md` · repo `/Users/agapae/agapae-work/AVEGEE`

## ผล: ข้อ 1-3 PASS · ข้อ 4 (ล้าง branch) ยังไม่ได้ทำ — ระบบสิทธิ์ปฏิเสธคำสั่งลบ → FIX LIST 1 ข้อ

## SHA
- main ใหม่ = `43ea72ec37e6661b755d045af5913c14a5c27be6` (push แล้ว, ไม่ force; ก่อนหน้า `b7cafd5f`)
- ลำดับ merge --no-ff: `2e921daf` E7 (toby/e7 c0661b17) -> `9ef03fe1` C14b (codex/…054b8841) -> `43ea72ec` C16b (codex/…e42ae358)
- Live: `https://hellopae.github.io/AVEGEE/version.json` = `{"build":"43ea72ec"}` (ยืนยันแล้ว) · meta avegee-deploy = 43ea72ec ทั้งจอ 1440 และ 390x844 · console/404 ไม่มี error

## ข้อ 1 รีวิว
- E7 diff อ่านครบ: ไผ่ (BORDER12_BAMBOO_SWAYS=false) · หมอกพื้นโซน 3 (ภาพอบครั้งเดียว fogFrameMs 140) · หิมะ/ฝนชั้นบน 4 จุด + canvas ชั้นบนในห้อง · WATSON scan DOM (ui.js 2 จุด + watson-scan-dom.js) · ลูแปง (seized.js hallHeldByRobot) · คลื่นเรือภาพอบ 3 ใบ (dot/ring/vee) · นิรา hybrid th (nira-rig-walk.js/nira-rig-assets.js) · สะพาน B (128,80) +1 เซลล์
- cache id: ทุกโมดูลที่แตะ bump ทั้ง importmap และ `<script src>` ของ ui.js; โมดูลใหม่ 3 ไฟล์มี entry; watson-scan.js key `?v=scan-v1` ยังตรงกับ import ใน ui.js/scene.js/watson-scan-dom.js ที่ map ไป `scan-v1-e7h`
- ไม่พบ console.log/debugger/TODO ในโค้ดที่เพิ่ม
- regex cache id ในเทสต์ e5/e6: `e[56](?:-[a-z0-9]+)*"` ยังบังคับ e5/e6 + ต้องจบที่ `"` ไม่หลวมจนผ่านทุกค่า · scene-fx: `(-e\d[a-z0-9-]*)*$` หลวมกว่าเล็กน้อย (รับ suffix ใดๆ หลัง -eN) แต่ยังบังคับ prefix 20261106-fx5/20261115-z3fog… — ยอมรับได้
- C14b: README docs ชน (ต่อท้ายทั้งสองฝั่ง) เก็บทั้งสองฝั่ง; index.html ไม่ชน — `worker-region-rig-assets.js` ?v=worker-regions-v7 (ไม่ซ้ำกับค่าอื่น); `worker-*-meal-v5.webp` ถูกลบ — ไม่มีโค้ดจริงอ้าง (เหลือแค่ชื่อไฟล์ใน mock Image ของ tests/worker-walk-a3.test.mjs ซึ่งเป็นตัวจำลองโหลดล้มเหลว ผ่านเทสต์) · live: v5 = 404, v6/v7 = 200
- C16b: ภาพ/สคริปต์/docs อย่างเดียว ไม่แตะไฟล์ที่ E7 แตะ (เช็คแล้วไม่ทับกัน), ไม่เสียบเข้าเกม

## ข้อ 2 เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` (ที่ main local 43ea72ec)
| รอบ | tests | pass | fail | หมายเหตุ |
|---|---|---|---|---|
| 1 | 2791 | 2777 | 14 | 1153 s · ชื่อ 14 ข้อตรง `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt` ทุกข้อ |
| 2 | 2791 | 2777 | 14 | 522 s · ชุดชื่อเดียวกับรอบ 1 และฐาน |
- ไม่มีข้อตกใหม่ · เทสต์ใหม่ E7 +16 ผ่านหมด (2775 -> 2791)
- `construction-workers` "two simultaneous builds…": ผ่านทั้งสองรอบเต็ม (ไม่ใช่ข้อตก)
- รันไฟล์ construction-workers เดี่ยว 21 รอบ: ผ่าน 7/7 = 20 รอบ, ตก 1 รอบ (รอบแรกสุดหลังรันเต็มเสร็จ ไม่ได้จับชื่อข้อ — ไม่ซ้ำอีกใน 20 รอบถัดมา) => ไวต่อจังหวะ ตามข้อตัดสิน 1 ของ Claudy ไม่ขวาง บันทึกไว้ว่ามีโอกาสตกเป็นครั้งคราวทั้งที่รันเดี่ยว

## ข้อ 4 ตรวจในเกม (Chromium headless, server local `serve-nocache`, ชุดที่ merge ครบ; หลักฐานภาพที่ `/private/tmp/claude-501/s/058479440300/scratchpad/dale-e7/` — ชั่วคราว ไม่ได้ย้ายเข้า Output/Review)
- ไผ่ชายแดน 1–2: ภาพกอไผ่ครบ ไม่มีรู (route12-bamboo.png); วัดความนิ่งด้วย pixel diff ไม่ได้ (ทั้งฉากขยับจากเอฟเฟกต์/กล้อง) — อาศัย sway ปิดที่โค้ด + เทสต์ e6 (`sway` undefined เมื่อสวิตช์ false)
- ห้องโซน 3 (กระทะ krata / หอทะเบียน sala): หมอกบางที่พื้น + หิมะ ตัว canvas ชั้นบน (z1) อยู่เหนือ canvas ตัวละคร · desktop 1440 และ 390x844 ไม่มี error/404
- เรือลุงโซน 1 (courtClosed drift): คลื่นเป็นแถบนุ่มสีฟ้าม่วงอ่อน ไม่มีเส้นแข็ง (wk-2.png)
- นิราโซน 1: `drawNiraRigWalk` วาดครบ 8 เฟรม ทั้งหันซ้าย/ขวา (atlas `nira-th-hybrid.webp` 200) — ตรวจผ่านโค้ดจริงบน canvas (nira-rig.png) ไม่ใช่คลิปในฉาก (คลิปที่อัดสั้นเกินจากการบูตช้า)
- คนงานโซน 2–4 กินข้าวปั้น: `workerMealPose`/`drawWorkerMeal` ครบ 6 ท่า (receive…swallow) ทั้ง asia/west/cyberhell ภาพ v6/v7 โหลด 200 (meal-*.png)
- สะพาน B โซน 3 (`n1-walk-check town west`): ไป ratio 1.00–1.01, กลับ 0.99, คีย์ไม่ติด 0 (รันครั้งแรกสะพาน A ratio 1.71 เพราะโหลดเย็น รันซ้ำ 1.04)
- ไม่ได้ตรวจในเกม: ฉาก WATSON scan (ไม่อยู่ในรายการข้อ 4; มีเทสต์ e7-watson-scan ผ่าน) · มือถือ 390x844 ตรวจเฉพาะห้องโซน 3 + หน้า live (เมนู/เกมใหม่)

## ข้อ 3 push + Pages
- `git push origin HEAD:main` สำเร็จ (b7cafd5f..43ea72ec) ตามกติกา ไม่ force
- Actions "Deploy Pages" รันแรกล้ม (`No artifacts named "github-pages"` = ปัญหาชั่วคราวของ GitHub ขั้น deploy-pages ไม่ใช่โค้ด; build/stage/upload ผ่าน) -> `gh run rerun 47173800697` -> success; version.json = 43ea72ec

## ข้อ 4 ล้าง branch — ยังไม่ทำ (FIX LIST)
คำสั่งลบ worktree/branch/remote ถูกระบบสิทธิ์ (auto mode classifier) ปฏิเสธทั้งชุด ไม่ได้ลองเลี่ยง ไม่มีอะไรถูกลบ สถานะปัจจุบัน: ยังอยู่ครบทั้ง 5 worktree และ 5 branch (local + origin)
สิ่งที่ต้องทำ (คุณเป้อนุมัติ/เพิ่ม permission rule แล้วสั่ง Dale หรือรันเอง):
```
cd /Users/agapae/agapae-work/AVEGEE
git worktree remove /Users/agapae/agapae-work/.toby-worktrees/e7
for r in 20261203T123654Z-1d89a9c4 20261203T140741Z-054b8841 20261203T141947Z-dfce8149 20261203T162935Z-e42ae358; do git worktree remove /Users/agapae/agapae-work/.codex-worktrees/$r; done
git branch -d toby/e7 codex/20261203T140741Z-054b8841 codex/20261203T162935Z-e42ae358      # อยู่ใน main แล้ว
git branch -D codex/20261203T123654Z-1d89a9c4 codex/20261203T141947Z-dfce8149             # C14 / C16 รอบกลาง ถูกแทนด้วย C14b / C16b (ไม่ใช่ ancestor ของ main ตามคาด)
git push origin --delete toby/e7 codex/20261203T123654Z-1d89a9c4 codex/20261203T140741Z-054b8841 codex/20261203T141947Z-dfce8149 codex/20261203T162935Z-e42ae358
```
(ทุก worktree สะอาด ไม่มีงานค้าง)

## Rollback
`git revert -m 1 43ea72ec 9ef03fe1 2e921daf` (ทีละ merge ตามลำดับย้อน) หรือรีเซ็ตชี้ `b7cafd5f` ด้วย revert PR — ห้าม force push main

## หมายเหตุ
- รับตามข้อตัดสิน: ลูแปงถูกยึดขณะเคส 10 pending/active · WATSON-03 สไปรต์ชั่วคราวในห้องสอบสวน (Claudy ถามคุณเป้เรื่องตำแหน่ง)
- ระหว่างตรวจแก้ `scripts/e12-fx-evidence.py` ชั่วคราว (รอ START นานขึ้น) แล้ว `git checkout` คืน — repo สะอาด ไม่ได้ commit
- ยังไม่ได้วัด fps หมอกบน GPU จริง (Toby ขอให้ Chris) · ตัวเลขเวลาหมอกใน brief ของ Toby เป็นเครื่อง software raster
