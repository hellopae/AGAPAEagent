# ใบงาน Codex TV6-R3: ร่างแยกหงอคงใน Trailer V6 ไม่ขึ้น (เห็นแค่รอยไฟส้ม) — แก้ในเกมแล้วตัดช็อตใหม่

วันที่ 14 ธ.ค. 2569 · ผู้สั่ง คุณเป้ · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy
repo `/Users/agapae/agapae-work/AVEGEE` main `50467820` (รวม TV6-W, P2 แล้ว)

## ปัญหา
- คุณเป้: "Wukong.mp4 คือ animation ล่าสุดที่แก้ให้ แต่ในรูปคือที่อยู่ใน Trailers มันคนละแบบกัน เอาตามใน wukong.mp4"
- **แบบที่ต้องการ:** `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-14-avegee-trailer-v6/input/v6-wukong-wanted.mp4` (คลิป TV6-V fix1 ของ Toby: ร่างแยก **ตัวหงอคงสีส้มเรืองแสง** หนึ่งร่างต่อศัตรู พุ่งเข้าไปฟันทุกตัว)
- **แบบที่ออกมาใน trailer V6** ช็อต 01:36.25–01:40 (บอสโซนบูรพา): `…/input/v6-wukong-trailer.jpg` และ `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/20261214T145121Z-1dfab54d/output/trailer-v6/Trailer-V6/compare/11.jpg` — เห็นแค่ควันส้มที่ตัวหงอคงกับรอยไฟส้มพุ่ง 4 เส้น **ไม่มีตัวร่างแยกเลย**
- สงสัย: TV6-W แก้ `src/summon-motion.js` เปลี่ยน `warmSummon` จาก `await whenPoseCatalogReady()` เป็น `warmAnimatedSprite` และ `loadPoseCatalog()` — ถ้าแผ่นภาพ `foe:boss-wukong-asia` ยังโหลดไม่เสร็จตอนเรียกท่าครั้งแรก `orangeClone`/`drawAnimatedSprite` คืน false แล้วไม่มีร่างวาด · หรือสาเหตุอื่นในศึกบูรพา **หาสาเหตุจริงก่อนแก้**

## สิ่งที่ต้องทำ
1. แก้ในเกมให้ร่างแยกส้มขึ้น **ตั้งแต่การใช้ท่าครั้งแรก** ทุกศึก (ไม่ใช่แค่ในฉากถ่าย) หน้าตาเหมือนคลิปที่คุณเป้ต้องการ · ตรวจด้วยว่าหนุมาน มูซาชิ และ 5 ตัวของ TV6-W ไม่มีอาการเดียวกัน (ท่าครั้งแรกขึ้นภาพครบ)
2. ถ่ายช็อตหงอคงใหม่ (01:36.25–01:40 ฉบับเต็ม และช็อตหงอคงในฉบับสั้นถ้ามี) จากเกมที่แก้ ใช้สคริปต์และไฟล์งาน V6 ที่ `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/20261214T145121Z-1dfab54d/output/trailer-v6/` (คัดลอกมาไว้ใน worktree นี้) แล้ว **ประกอบวิดีโอทั้ง 4 ไฟล์ใหม่** โดยช็อตอื่นเหมือน V6 เดิมทุกเฟรม · ตั้งชื่อ `AVEGEE-V6b-{TH,EN}-{140s,15s}.mp4`
3. ห้ามแก้ตัวเลขเกม/จังหวะกระทบ/effect ท่าอื่น · bump cache id `tv6r3` · ห้าม `git add` วิดีโอ/เฟรม

## เกณฑ์รับงาน
1. สาเหตุที่พบ (1–3 บรรทัด) + เทสต์ที่จับอาการนี้ได้ (ท่าครั้งแรกก่อนแผ่นภาพโหลด)
2. ภาพเทียบ V6 | V6b ช็อตหงอคง 3 เฟรม (พุ่ง กระทบ สลาย) + เทียบกับเฟรมเดียวกันใน v6-wukong-wanted.mp4
3. วิดีโอ 4 ไฟล์ผ่าน verify (ffprobe + ถอดรหัสครบ) ที่ `output/trailer-v6/Trailer-V6b/`
4. เทสต์เต็มชุด 0 fail · `docs/handoffs/2026-12-14-tv6-r3.md`
