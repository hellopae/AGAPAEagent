# ใบงาน Dale: รีวิว + merge TJC2 → TR404

## บริบท
- repo `/Users/agapae/agapae-work/AVEGEE` main `57cf377f` · ห้ามใช้/push จาก `Documents/.../AVEGEE`
- Claudy ตรวจหลักฐานแล้วผ่านทั้งคู่
| ลำดับ | run | branch / commit | ใบงาน |
|---|---|---|---|
| 1 | TJC2 cut-01 ชุดโซน 2–4 | `codex/20261216T173734Z-a44bf2af` `f3a6c1c1` (ฐาน 6f6124da) | `Output/Claudy/briefs/2026-12-17-avegee-tjc2-cut01-zones-codex.md` |
| 2 | TR404 พื้นหลังหน้าฝึก 404 | `codex/20261216T182242Z-de64ff55` `b4211485` (ฐาน 57cf377f) | `Output/Claudy/briefs/2026-12-17-avegee-tr404-training-bg-codex.md` |
- จุดชน: `index.html` (แท็ก `?v=`/import map), `src/ui.js` (TJC2 1 บรรทัดใน actorScenes, TR404 3 บรรทัด), `tests/team-judgment-finish.test.mjs` (TJC2 แตะไฟล์ที่ TJC สร้าง — ตรวจว่ารวมกับของ main ครบ)
- **CT1 (โรงอาหาร) กำลังรันอีก worktree — ห้ามแตะ**

## ขั้นตอน
1. รีวิว diff ทีละ run ไม่มี `output/` ติด commit
2. merge `--no-ff` ลำดับ 1→2 ชื่อ `TJC2:` `TR404:` แก้ conflict รวมทั้งสองฝั่ง
3. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` 0 fail
4. อัปเดตพรีวิว 8942 (skill `avegee-preview`) ตรวจในเบราว์เซอร์: ต่อสู้โซนเอเชียหรือตะวันตก ใช้ประสานพิพากษา → ภาพเปิดท่าเป็นชุดโซนนั้น · เปิดเกมแบกหินจากลานตรากตรำ → เห็นพื้นหลัง ไม่มี 404 · เก็บภาพ `Output/Dale/evidence-1217b/`
5. push main · deploy ล้มเพราะเกิน 1 GB ไม่ถือว่าตก
6. ลบ worktree/branch 2 run นี้ (local+remote) ห้ามแตะ worktree อื่น
7. build note `Output/Dale/2026-12-17-avegee-merge-tjc2-tr404.md`

## เกณฑ์รับงาน
**PASS** หรือ **FIX LIST** เรียงเลขตามขั้นตอน 1–7
