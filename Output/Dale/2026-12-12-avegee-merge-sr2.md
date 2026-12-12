# Dale build note — AVEGEE merge SR2 + SR2b (12 ธ.ค. 2569)

## สิ่งที่เปลี่ยน
- merge `--no-ff` branch `codex/20261212T003801Z-34ba5ac0` (SR2b ซึ่งรวม SR2 `codex/20261211T201829Z-46f1cbe9` แล้ว) เข้า main
- **merge commit `45b5b6b7`** (main ก่อน merge = `628cdb1b` SR1b) push แล้ว `628cdb1b..45b5b6b7`
- วิญญาณ pol / gen / lord / star / monk / nun ใช้ `img/souls-named/soul-<k>-v2.webp` + ท่าตกใจเฉพาะตัว `img/soul-poses/soul-<k>-scared-v2.webp`; recruit ใช้ v3 เดิม (`spirit-recruit-th-v3`)
- ภาพมือหลวงพ่อ (monk) เป็นฉบับแก้ของ SR2b

## ไฟล์ที่ชนกับ SR1b และวิธีแก้ (เก็บของทั้งสองฝั่ง)
- `src/regional-spirits.js`: ตัด const `named` เก่าทิ้ง (SR2 แทนด้วย DEDICATED_SPIRIT_ART) เก็บ `refreshed` + path `-v3` ของ SR1b
- `index.html`: cache-bust รวม suffix — regional-spirits `…-sr1-sr1b-sr2`, soul-poses/soul-pose-manifest `…-sr1b-sr2`, soul-portraits `…-sr1-sr2`, art.js `…-sr2`
- `.gitignore`: เก็บทั้ง `2026-12-12-sr1b/`, `sr2/` และเพิ่ม `sr2b/`
- `tests/regional-spirit-art.test.mjs` (import ทั้ง 2 ชุด), `tests/soul-poses.test.mjs` (regex รับ named v2 + pose v1|v3)
- `img/manifest.json`, `img/preload-catalog.json` merge อัตโนมัติถูกต้อง (JSON parse ผ่าน)

## ไฟล์หลักฐาน
`output/coordination/2026-12-12-sr2b/monk-before-after.png` ไม่อยู่ใน tree ของ main (ถอดจาก index ใน merge commit + ใส่ `.gitignore`) หมายเหตุ: blob ยังอยู่ในประวัติ commit `feea3f20` ซึ่งเป็นพ่อแม่ของ merge — ไม่ rewrite history; ไฟล์ยังอยู่ในเครื่องที่ `/Users/agapae/agapae-work/AVEGEE/output/coordination/2026-12-12-sr2b/`

## ผลตรวจ
- `node --test tests/*.test.mjs` → tests 2941, pass 2941, **fail 0**
- `node scripts/soul-pose-manifest.mjs --check` → exit 0
- ไม่มีไฟล์ภาพถูกลบ (`git diff --cached --diff-filter=D` ว่าง)
- เบราว์เซอร์ headless (Playwright Chromium) กับ localhost:8942 (เซิร์ฟเวอร์เดิม ไม่ได้ปิด; ให้บริการ working tree ของ main) เปิดหน้าสอบสวนจริงแล้วกดจี้บรรทัดคำให้การ:
  - th: pol gen lord star monk nun → base `souls-named/soul-<k>-v2.webp`, ตอนจี้ขึ้น `soul-<k>-scared-v2.webp`; recruit → base `Thai/spirit-recruit-th-v3.webp` ท่า `recruit-th-necessity-v1.webp`
  - asia, west, cyberhell: ผลเหมือนกัน (ชุดไทยของคนเดิมทุกโซน ตามที่ SR2 ออกแบบ) ทดสอบ monk/recruit/star ครบ และ asia/west เพิ่ม pol nun gen lord
  - West SR1b: วิญญาณสุ่มในโซน West ขึ้น `West/spirit-clerk-west-v3.webp`; alias worker/officer/cleric/clerk West = `-v3`, woman = `-v2` (ตรง SR1b)
  - ไม่มี 404 / pageerror / console.error
  - ภาพหน้าจอ monk ท่าตกใจ: `Output/Dale/evidence-sr2/th-monk-press.png` (มือยกแล้วเรียบร้อย) และ `th-pol-press.png`
- ไม่ได้ทดสอบ: ท่าตกใจจาก mirror/hypnosis ในเบราว์เซอร์ (ปุ่มพลังล็อกในเซฟทดสอบ) — มีเทสต์ unit ครอบ `soulPoseForScare`; ไม่ได้ทดสอบบน Pages จริง (ไม่ต้องรอ Pages ตามใบงาน และ Pages ใกล้เต็ม)
- fixture ตรวจจริงตั้ง `G.casesDone=1` เพื่อข้าม onboarding กระทะ (ไม่เขียนเซฟ)

## ล้างงาน
- ลบ worktree + branch local + remote ของทั้ง 2 run แล้ว (`git push origin --delete` ทั้งสอง)
- ไม่แตะ worktree TW1c `cae8dafe`, TW3 `a8d1b3c0`, `037dee5b` และ run `9b57339e` / `ad423eff` ใน `.codex-worktrees/.codex-worktrees/`

## วิธีตรวจ (Chris/คุณเป้)
เปิดเกม localhost:8942 → โหลดเซฟ → เปิดคดี pol/gen/lord/star/monk/nun/recruit → หน้าสอบสวนต้องขึ้นภาพเฉพาะตัว → จี้คำให้การที่มีเครื่องหมายถูก → ท่าตกใจเฉพาะตัว

## Rollback
`git revert -m 1 45b5b6b7` ใน `/Users/agapae/agapae-work/AVEGEE` แล้ว push ตามกติกา (ภาพใหม่อยู่ใน `img/souls-named/` และ `img/soul-poses/soul-*-v2.webp` ไม่กระทบไฟล์เดิม)
