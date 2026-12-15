# แผนคิว FB4 + งานค้าง (15 ธ.ค. 2569)

คุณเป้สั่ง: "จัดคิวและเพิ่มในคิวงาน ใบงาน SD7 (ภาพกุมารทอง) กับ T3R และ แพ้หนุมาน ตามความเหมาะสม" · ถ้า Claude ใกล้ลิมิต ส่งต่อ Codex ได้เอง
กติกา: Codex ทีละ run (chain ต่อ worktree) · Astra อ่านอย่างเดียวขนานได้ · ทุก run `--model gpt-6.3-astra --effort high`

| ลำดับ | ใบงาน | รหัส | ผู้ทำ | หมายเหตุ |
|---|---|---|---|---|
| 0 | KO1 แพ้หนุมานได้ตะเกียง + ฉากฟื้นศาลาน้ำชา | O1 | Codex (เสร็จ 7899e40c) | Claudy ตรวจภาพผ่าน · push main แล้ว |
| 0' | F4-PF วิเคราะห์เกมกระตุกบน local (v2.mov) | PF1 | Astra (อ่านอย่างเดียว ขนาน) | ผล → ใบงาน Codex รอบถัดไป |
| 1 | SD7 ภาพกุมารทอง SD เข้าเกม | O2 | Codex (เสร็จ 792ed439) | Claudy ตรวจผ่าน · push main แล้ว |
| 2 | F4A บั๊ก/ระบบ/ข้อความ | EV8 · UI20 · EV14 · MN15c · EV6b · UI13 · UI2 · UI1b · BT23b · TX18 · RM15a · RM15b · MP1a | Codex (เสร็จ 3a7149e3) | Claudy ตรวจภาพผ่าน · push main แล้ว |
| 3 | F4B ขนาด/ท่าในศึกและบนแผนที่ | BT7 · MP6a · BT10 · BT16 · BT23a | Codex (เสร็จ 3bb77ec3) | Claudy ตรวจภาพผ่าน · push main แล้ว · Codex เปิดเบราว์เซอร์ใน sandbox ไม่ได้ → รอคุณเป้ดูในเกม · เปรตบนแผนที่ยังจาง |
| 4 | F4C งานวาด | AR1c · AR11 · AR17 · MP1a (แท่นฝึกดาบ) | Codex (เสร็จ fc58186f) | Claudy ตรวจภาพผ่าน · push main แล้ว · บอสถูกมัด 4 ตัว × 3 ฉาก |
| 5 | T3R Trailer V7 | O3 | Codex (เสร็จ 874f1e6a) | Claudy ตรวจ compare-sheet ผ่าน · วิดีโอที่ `Output/Review/2026-12-15-avegee-trailer-v7/` รอคุณเป้ดู |
| 6 | F4-PF (PF4) แก้กระตุกตามผล Astra | PF1 | Codex (เสร็จ 6f6124da · merge แล้ว) | p95 ลด 67–73% ในเครื่องทดสอบ Chromium ไม่มี GPU แต่ยังไม่ถึงเกณฑ์ Astra · จุดค้าง: วาดพื้นละเอียด ~264 ms ตอนถึงลาน · รอคุณเป้ลอง Brave จริง ถ้ายังกระตุก → รอบ PF5 · ใบงาน `briefs/2026-12-15-avegee-f4pf-perf-fix.md` · Astra `Output/Astra/runs/20261215T150034Z-9d0272a6/report.md` · ต่อคิวอัตโนมัติหลัง T3R (`wait-fb4-then-pf4.sh`) |

ตัวตรวจรหัสหลุด: ดู skill owner-feedback-intake ข้อ 3
