# Dale — merge TJ2 ศาลโทรจัน-9 แบบ cutscene (AVEGEE)

- วันที่ 11 ธ.ค. 2569 · ผลรีวิว: **PASS**
- merge commit `04142452` (`--no-ff` "TJ2:") เข้า main ของ `/Users/agapae/agapae-work/AVEGEE` · branch `codex/20261211T124158Z-ab67e5f4` (`7f107737`) · base TW1 `b7b4d654`, main ก่อน merge `456297ba`
- live: https://hellopae.github.io/AVEGEE/

## รีวิวโค้ด (ตามใบงาน)
1. `boss-justice.js`: `ARENA_STORIES.cyberhell`, `arenaDocket` รวม cyberhell (ใช้ `Object.hasOwn`), trial = `CYBER_TRIAL` (`bossArenaTrial`), ล็อก lan / ความแรง 2, ศาลโซน 1–3 เหมือนเดิม — OK
2. เซฟเก่า: คดีโทรจัน-9 แบบไม่มี `arena` เดินจบได้, คดีปิดแล้วไม่เปิดซ้ำ — มีเทสต์ใน `tj2-trojan9-court.test.mjs` OK
3. N10-1 เปิดได้หลัง released, บอสโซน 4 retire ตามเดิม — OK
4. `t8b-order.test.mjs` แก้เพราะลำดับ story ใหม่ (toDais/punished/released ก่อน z4-reveal) ไม่ได้ลดความเข้ม — OK
5. บทใน `z4d-trojan.js` ตรงไฟล์ Rae (ไทย/อังกฤษ) — OK

## การรวมชน (4 ไฟล์ + 1 เทสต์)
- `.gitignore`: เก็บทั้ง tw2 และ tj2
- `index.html` / `src/preload.js`: แท็ก preload/ui.js = `...-tw1-20261211-tw2-tj2` (รวม tw1+tw2+tj2); `boss-court-view.js` แท็ก `-tj2`
- `tests/fn1-border.test.mjs` และ `tests/tw2-enemy-walk-vertical.test.mjs`: regex รับ `-tj2` ต่อท้าย (ตามกติกา push protocol: regex ต้องรับทุก suffix)

## ทดสอบ
- `node --test tests/*.test.mjs` = 2,936 / 2,936 ผ่าน, fail 0 (หลังแก้ regex 2 ไฟล์ข้างบน; รอบแรกแดน 1 ข้อเพราะ regex tw2 เดิมไม่รับ -tj2)

## Deploy
- push `456297bae..04142452` เข้า main
- run แรก (push) ล้มที่ขั้น deploy-pages: Pages `syncing_files` timeout (ปัญหาฝั่ง GitHub ไม่ใช่โค้ด); re-run failed ซ้ำไม่ได้ (artifact ซ้ำ 2 ตัว) จึงสั่ง `workflow_dispatch` อีก 2 ครั้ง (run 48795231366, 48797222318) — **ล้มเหมือนกันทั้ง 3 ครั้งที่ขั้น Pages sync timeout (~10 นาที)** ขณะที่ githubstatus ปกติ · **Pages live ยังเป็นรุ่นก่อน TJ2 (ยังไม่มีแท็ก -tj2)** · TW1 ใช้ 5 นาที TW2 ใช้ ~2 นาที แปลว่าอาจเป็นอาการชั่วคราวของ GitHub — แนะนำสั่ง `gh workflow run "Deploy Pages" -R hellopae/AVEGEE --ref main` ซ้ำภายหลัง แล้วเช็ก `curl -s https://hellopae.github.io/AVEGEE/ | grep -c tw2-tj2` ต้อง >0
- ลบ worktree + branch local + remote แล้ว

## ตรวจในเกมจริง
- ยังไม่ได้ตรวจ: ไม่มีเบราว์เซอร์/ไม่ได้เปิดเซิร์ฟเวอร์ในเครื่องเล่นเกม (เหมือน TW2) — ยึดเกณฑ์เทสต์ ให้ Chris/คุณเป้ลองเล่น: ชนะโทรจัน-9 → หน้าศาลขึ้นบท CYBER_TRIAL → 3 cutscene → ไม่มีม้าเลื่อนบนแผนที่ → N10-1 ขึ้นได้

## Rollback
`git revert -m 1 04142452` แล้ว push main (ภาพ cutscene 3 ไฟล์ใน `img/z4-events/*-cyberhell.webp` จะหายไปด้วย)
