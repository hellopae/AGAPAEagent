# Dale — merge TW1 ท่าแบกของคนงาน 4 ทิศ (AVEGEE) — 2026-12-11

ผลรีวิว: **PASS** (ไม่มี FIX LIST)

## ทำอะไร
- merge `--no-ff` branch `codex/20261211T114132Z-19ad99b4` (`559656d3`) เข้า `main` → **merge commit `b7b4d654`**, push `185ecaf2..b7b4d654` (ไม่ force)
- คนงานทุกโซนมีแผ่นท่าเดินแบก 4 ทิศ (ข้าว / กิ่งงิ้ว thorns / เศษดาบ shards) = 11 ไฟล์ webp+json ใหม่ + แท็ก `tw1` ใน preload/index.html/ui.js
- ลบ 🍙 ลอยของโซน 2–4 ใน `scene.js` (ใช้ภาพถือถาดแทน)

## รีวิวโค้ด (ตามใบงาน)
1. `workers.js`: `workerCarryAssets` คืนไฟล์ข้าวทุกโซน, `workerCargoAssets` สำหรับ thorns/shards; ไม่มีไฟล์/ยังโหลดไม่เสร็จ → ตกกลับแถว 10/11 เดิม; ยืนนิ่งพร้อมของ = เฟรมแรกของทิศ — ผ่าน
2. `scene.js`: แค่จัดโครง block คนงานใหม่ + ตัด label 🍙 โซน 2–4 ไม่กระทบดำ/ลูกทีม/ไกด์ — ผ่าน
3. ไฟล์เดิม (`worker-<zone>-sheet-v2`, carry ของดำ, `worker-th-carry-v1.*`) ไม่ถูกแก้ (diff มีแต่ไฟล์ใหม่) — ผ่าน
4. `.gitignore` เพิ่มแค่ `/output/coordination/2026-12-11-tw1/`; เทสต์เดิม `food-system` (ถอด assert `asia==null` ที่ขัดกับฟีเจอร์) กับ `fn1-border` (regex รับ `-tw1`) ไม่ลดความเข้ม — ผ่าน

## ตรวจ
- `node --test tests/*.test.mjs` บน main หลัง merge: **2,928 pass / 0 fail**
- ตรวจในเกมจริง (Chrome headless + Playwright, เซิร์ฟเวอร์ชั่วคราวพอร์ต 8942 จาก repo `agapae-work/AVEGEE`, ปิดแล้ว; ไม่แตะเบราว์เซอร์ของคุณเป้): ทั้ง 4 โซน × 3 ของ × 4 ทิศ = 48 ภาพ ตัวแทนคนงานตรึงตำแหน่งแล้วเทียบ — หน้า/หลัง/ข้างซ้าย/ข้างขวาถูก, ถือถาดข้าวโซน 2–4 ไม่มี 🍙 ลอย, เท้าตรงจุดเดียวกันทุกทิศ ไม่โต/หดตอนเปลี่ยนทิศ
- ภาพหลักฐาน: `Output/Review/2026-12-11-tw1/tw1-ingame-{th,asia,west,cyberhell}.png` (แถว: ข้าว/กิ่งงิ้ว/เศษดาบ · คอลัมน์: ขวา/ซ้าย/ลง/ขึ้น)
- หมายเหตุวิธีตรวจ: โซนตะวันตกต้องตั้ง `zoneEvents.west.westHypnotized='cleared'` ไม่งั้น `westRescuePending` ซ่อนคนงานทั้งหมด (ปกติของเกม ไม่ใช่บั๊ก TW1)

## Live
- https://hellopae.github.io/AVEGEE/ (deploy run 48784064147 success, headSha b7b4d654cc68a7a7199cd3aaefddc0dc82bc1021; live ยืนยัน: webp ใหม่ 200 + index.html มีแท็ก tw1)
- วิธีเช็ค: เปิดโซน 1 มีคนงาน → กิ่งงิ้ว/เศษดาบ/ข้าว เดินขึ้น-ลง-ข้างเห็นท่าตรงทิศ; โซน 2–4 ถือข้าวเห็นถาด

## ย้อนกลับ
`git revert -m 1 b7b4d654` บน main แล้ว push (ไฟล์ภาพใหม่เป็นไฟล์เพิ่ม ไม่ทับของเดิม)

## ล้างแล้ว
worktree + branch `codex/20261211T114132Z-19ad99b4` (local + remote). ไม่แตะ worktree TW2 `20261211T121341Z-7094c44e`.
- TW2 merge รอบหน้าอาจชน `index.html` / แท็ก `ui.js` / `preload-catalog.json` → รวม suffix ทั้งสองฝั่งตาม docs/git-push-protocol.md
