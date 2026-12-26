# ใบงาน Codex YM-SKIN: ผิวพี่ใหญ่เป็นแดงแบบยามาใน cutscene ที่เหลือ 4 ภาพ
26 ธ.ค. 2569 · คำสั่งคุณเป้: "อยากให้ผิวสีเดียวกับยามา เพราะเป็นพี่น้องกัน" · ใช้วิธีเดียวกับงาน C ของ YM1b ที่ผ่านแล้ว
**งานภาพเท่านั้น** ไม่แก้ `src/` `tests/` · ห้าม merge เข้า main · wrapper เป็นคน commit

ตัวอย่างที่ผ่าน + วิธีวัด: `/Users/agapae/agapae-work/.codex-worktrees/20261226T074348Z-50022087/art-src/ym1b/story-th-02.webp` และ `output/coordination/2026-12-26-ym1b/NOTES.md` ใน worktree เดียวกัน

| ต้นฉบับ (อ่านอย่างเดียว) | เขียนที่ |
|---|---|
| `/Users/agapae/agapae-work/.codex-worktrees/20261226T054904Z-427da539/img/story-th-01.webp` | `img/story-th-01.webp` |
| ตัวอย่างข้างบน (ไม่ต้องแก้สี) | `img/story-th-02.webp` |
| `/Users/agapae/agapae-work/.codex-worktrees/20261226T065022Z-fb12a611/img/story-th-03.webp` `-04` `-05` | `img/story-th-03.webp` `-04` `-05` |
| `/Users/agapae/agapae-work/.codex-worktrees/20261226T074348Z-50022087/art-src/ym1b/yomathat-th-normal.webp` (ไม่ต้องแก้สี) | `img/talk/yomathat-th-normal.webp` |

- เปลี่ยน**เฉพาะผิว**ยมทัต (หน้า หู คอ มือทุกมือ) ให้เท่าผิวยามาในภาพเดียวกัน คงเส้น สีหน้า แสงเงา · นอกมาสก์ผิวต่าง 0 พิกเซล ก่อนบีบไฟล์ · ไม่เหลือขอบม่วงรอบเส้น
- บีบเป็น WebP คุณภาพสูง: cutscene ไม่เกิน 650 KB ต่อภาพ ขนาด 1672×941 ไม่มี alpha · รูปคุย 640×960 คง alpha ไม่เกิน 350 KB · ห้ามเห็นรอยแตก

## เกณฑ์รับงาน
1. ค่ากลางผิวหน้ายมทัตต่างจากยามาในภาพเดียวกันไม่เกิน 15 ต่อช่อง
2. หลักฐาน `output/coordination/2026-12-26-ym-skin/`: `skin.jpg` (ก่อน | หลัง ทั้ง 5 ภาพ + ซูมหน้าและมือ), `NOTES.md` (ค่าสี ขนาดไฟล์)
