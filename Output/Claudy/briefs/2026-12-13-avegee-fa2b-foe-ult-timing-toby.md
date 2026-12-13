# ใบงาน Toby FA2b — จูนจังหวะท่าไม้ตายศัตรู 2 จุด · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` main 1c97e27c (FA2 + ภาพ FA1/FA3/FA4 merge แล้ว) · ทำใน worktree ใหม่ `/Users/agapae/agapae-work/.toby-worktrees/fa2b` branch `toby/fa2b-ult-timing` · ห้าม merge/push main (Dale merge)

## ที่มา
Dale ตรวจในเกมหลัง merge (โน้ต `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/2026-12-13-fa-merge.md`, ภาพ `Output/Dale/fa-merge/`) พบ 2 จุด:
1. **ไม้ตายยมทัต (group ใต้การ์ด) เห็นท่าจริงหลังการ์ดหายแค่ ~0.15–0.3 วินาที** — ช่วงง้างดาบอยู่ใต้การ์ดหมด (การ์ด 1300 ms, contact 1100 ms, ท่ารวม 960 ms contact เฟรม 4 = 470 ms)
2. **ท่าหอน/เสียงอาฆาต (group ไม่มีการ์ด) ของ mob/soul พุ่งเข้าไปหาทีมเหมือนตีปกติ** (ภาพ `Output/Dale/fa-merge/soul-pol-modes-sheet.png` ช่องล่างขวา: นักการเมืองใหญ่ไปยืนชิดทีมตอน curseChorus) — การหอนควรปล่อยจากที่ยืน คลื่น `foe_wail` วิ่งไปหาทีมเอง

## ขอบเขต
1. group ที่มีการ์ด: ให้ผู้เล่นเห็นท่าตัวละคร **ตั้งแต่เฟรมง้าง (เฟรม 2) จนจบ** หลังการ์ดเริ่มจาง — เช่นเริ่มเล่นท่าเมื่อการ์ดเริ่มจาง แล้วเลื่อนกล้องกระแทก/ดาเมจ/FX ไปที่ contact ของท่า (ใช้ข้อมูล contact เดียวกันทั้ง 3 ฝั่งตาม FA2) · ห้ามยืดเวลารวมของเทิร์นเกิน ~600 ms
2. group ที่ไม่มีการ์ด (`noCard`) ของ mob/soul ที่มีแผ่น group: **ไม่ dash** ยืนที่เดิมเล่นท่า แล้ว `foe_wail` ออกจากปาก/ตัวไปหาทีม · heavy/attack ยัง dash ตามเดิม · บอสที่ group เป็นการพุ่ง (เช่น skyDash/simoCharge/armyCharge) ยัง dash ได้ — ทำเป็นข้อมูลต่อ skill id หรือ kind ไม่ hardcode ชื่อตัว
3. เทสต์ครอบ 2 ข้อนี้ · ชุดเต็มผ่าน
4. หลักฐานในเกม (1440×900): ยมทัต blazeBlade (ภาพต่อเนื่องหลังการ์ด) + เปรต wailSwarm + นักการเมืองใหญ่ curseChorus ลง `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fa2b/`

## ข้อห้าม
ห้ามแก้ภาพ/manifest · ห้ามเปลี่ยนดาเมจ/สมดุล/เงื่อนไขสกิล · ห้ามแตะฝ่ายเรา

## เกณฑ์รับงาน (Dale รีวิว)
1. ยมทัต: เห็นง้าง→ฟัน→คืนท่า หลังการ์ด ≥ ~600 ms
2. mob/soul หอนจากที่ยืน ไม่พุ่ง · คลื่นไปถึงทีม · ดาเมจลงตอน contact
3. เทสต์ผ่านทั้งหมด · รายงาน branch/commit/ไฟล์/ผลเทสต์/ภาพ
