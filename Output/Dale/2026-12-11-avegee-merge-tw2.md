# Dale — merge TW2 ปีศาจชายแดนเดินหน้า/หลัง (AVEGEE) — 2026-12-11

ผลรีวิวโค้ด: **PASS** · ตรวจในเกมจริง: **ยังไม่ได้ทำ** (ระบบสิทธิ์ปฏิเสธการเปิดเซิร์ฟเวอร์ชั่วคราวพอร์ต 8942 ทั้ง 2 ครั้ง ไม่ได้เลี่ยง)

## ทำอะไร
- merge `--no-ff` `codex/20261211T121341Z-7094c44e` (`a14d73e5`) เข้า main → **merge commit `456297bae`**, push `b7b4d654..456297bae` (ไม่ force)
- ชน 4 ไฟล์ แก้โดยรวมทั้งสองฝั่ง: `.gitignore` (เก็บทั้ง tw1+tw2), `src/preload.js` (`...-tw1-20261211-tw2`), `index.html` (preload/ui.js แท็ก + import map ต่อท้าย `-tw1-20261211-tw2`), `tests/fn1-border.test.mjs` (regex `(?:-tw1)?(?:-20261211-tw2)?`)
- ของ TW1 ครบ (workers.js/scene.js/ไฟล์ท่าแบก ไม่ถูกแตะ)

## รีวิวโค้ด
1. `dungeon-view.js`: `drawDungeonEnemyWalk` ใช้ `workerHeading` (|dy| > |dx|×1.2; ขึ้น=หลัง ลง=หน้า) → ข้าง/ไม่มีไฟล์ตกกลับ `drawCrewWalk` เดิม; บอสไม่เดิน (เงื่อนไข `strolling=!boss&&...`); reduced motion คืน false และหยุด `enemyTime` — ผ่าน
2. `art.js`: แยก `drawVerticalWalkFrame` ออกมาใช้ร่วม ตัว `drawVerticalWalk` เดิมเรียกโค้ดเดิมเป๊ะ ลูกทีม/ไกด์/คนงานไม่เปลี่ยน — ผ่าน
3. ไฟล์ `img/<mob>.webp`/`-walk.webp` เดิมไม่ถูกแก้ (diff มีแต่ไฟล์ใหม่ใน `img/enemy-walk-vertical/` 17 ไฟล์) — ผ่าน
- เสี่ยงเล็ก: ขนาดตัวระหว่างเปลี่ยนทิศ (แผ่น 896×400 คนละขนาดกับ -walk เดิม) ยังไม่มีใครดูในเกม

## ตรวจ
- `node --test tests/*.test.mjs` บน working tree ที่ merge แล้ว: **2,931 pass / 0 fail**
- Pages: run 48787043329 success headSha `456297bae57def9c7788e08ae100b60a07836987`; live มีแท็ก `-tw1-20261211-tw2` และ `img/enemy-walk-vertical/mob-pret.webp` = 200
- วิธี QA ในเกมจริง (ยังค้าง): เดินเส้นชายแดน ไทย→เอเชีย / เอเชีย→ตะวันตก / ตะวันตก→CyberHell ดูปีศาจ: ขึ้นจอเห็นหลัง ลงจอเห็นหน้า เดินข้างท่าข้าง ไม่กระพริบ ขนาดไม่กระโดด + คนงาน (TW1) ยังเดินถูก

## ย้อนกลับ
`git revert -m 1 456297bae` บน main แล้ว push (ไฟล์ภาพใหม่เป็นไฟล์เพิ่ม)

## ล้างแล้ว
worktree + branch `codex/20261211T121341Z-7094c44e` (local + remote) · ไม่แตะ worktree TJ2 `20261211T124158Z-ab67e5f4` และ /Documents/.../AVEGEE
