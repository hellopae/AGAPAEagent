# ใบงาน Codex TR404: พื้นหลังหน้าฝึก (แบกหิน) หาย — 404

## บริบท
- repo `/Users/agapae/agapae-work/AVEGEE` main (หลัง `57cf377f` และ TJC2 ถ้า merge แล้ว)
- Dale เจอ 17 ธ.ค.: เปิดเกมแบกหินจากปุ่มในห้องลานตรากตรำ → 404 `src/minigames/training/img/rooms-wide/th-lan-v2.webp`
- สาเหตุ: `ui.js` ตั้ง `--room-image: url("img/...")` แต่ `training.css` ใช้ผ่าน `var()` เบราว์เซอร์แก้ path เทียบกับไฟล์ css → พื้นหลัง overlay ฝึกหาย · มีมาตั้งแต่ F4A `3a7149e3`

## งาน
1. ทำให้ path ภาพพื้นหลังถูกทุกห้อง/ทุกโซนที่เปิดหน้าฝึก (เช่น `new URL(path, document.baseURI).href` ตอนตั้งตัวแปร CSS) · ตรวจมินิเกมอื่นที่ใช้ `--room-image` แบบเดียวกันด้วย
2. bump `?v=` · เทสต์กัน path สัมพัทธ์หลุดเข้าตัวแปร CSS · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` fail 0

## ข้อห้าม
- ไม่แก้กติกามินิเกม · หลักฐานไม่ commit

## เกณฑ์รับงาน
1. เปิดหน้าฝึกจากลานตรากตรำโซน 1 และโซนอื่นอย่างน้อย 1 โซน เห็นพื้นหลังห้อง ไม่มี 404 (ภาพหลักฐานใน `output/coordination/2026-12-17-tr404/`)
2. เทสต์ผ่านครบ
