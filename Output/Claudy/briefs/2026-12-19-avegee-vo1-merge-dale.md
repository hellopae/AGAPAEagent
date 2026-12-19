# ใบงาน Dale — รีวิว + merge VO1 เสียงยามา (Toby) · 19 ธ.ค. 2569

- branch `toby/vo1-wire` (a44a9c00 → 92eb8a9c → d69af7be) แตกจาก main e8ac57aa · worktree `/Users/agapae/agapae-work/.toby-worktrees/vo1`
- โน้ต Toby: `Output/Toby/2026-12-19-vo1-wire.md` · หลักฐาน `Output/Review/vo1/` · ใบงานเดิม `briefs/2026-12-19-avegee-vo1-wire-toby.md`

## งาน
1. รีวิว diff: `src/sfx.js` (VOICE_LINES / VOICE_RULES / yamaVoice / yamaHurtVoice), จุดผูกใน `ui.js` (doVerdict, ศึก, ปุ่มสรุปผล), stub ในเทสต์ 4 ไฟล์, cache bump `sfx.js -cb1` + `tests/cb1-cache-bump.test.mjs`
2. ตรวจ: ไม่โหลดไฟล์เสียงก่อนเข้าศึก (lazy), ปิดเสียงแล้วเงียบ, เสียงพากย์ไม่ซ้อนกัน, ไม่มีโค้ดตายหรือ global รั่ว, ไม่แตะ TK1
3. **ลด hurt ลงให้ใกล้ ~1/3** (วัดได้ 48%) ถ้าแก้ง่าย ไม่งั้นรายงาน
4. merge เข้า main · `node --test tests/*.test.mjs` เขียว · push · ไม่ deploy · 8942 เสิร์ฟ main ล่าสุด
5. เก็บ worktree Toby ไว้ก่อน (คุณเป้ยังไม่ได้ฟังเสียง)

## เกณฑ์รับงาน
1. PASS หรือ FIX LIST (แก้ข้อเล็กเองได้) · 2. main commit + ผลเทสต์ · 3. ข้อสังเกตที่ไม่ได้แก้
