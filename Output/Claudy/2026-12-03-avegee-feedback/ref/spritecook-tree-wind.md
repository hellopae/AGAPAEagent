# SpriteCook · ต้นไม้ไหวตามลม (สรุปเทคนิคสำหรับพอร์ตลง Canvas)
ที่มา: https://www.spritecook.ai/blog/pixel-art-trees-wind-animation (อ่าน 3 ธ.ค. 2569) · ข่าวสรุป https://gameslash.app/item/spritecook-pixel-art-trees-wind-animation
ตัวเลขด้านล่างมาจากบทความ (ทดสอบที่ 320×180 ต้นไม้สูง ~100 px — บทความบอกให้สเกลระยะตามขนาดภาพ)

## แยกชิ้น (ออฟไลน์ ต่อภาพต้นไม้ 1 แบบ · สคริปต์ Python numpy/scipy/scikit-image/Pillow)
1. ใบ = พิกเซลทึบที่ไม่ใช่สีไม้น้ำตาล/เปลือกซีด อยู่ใน 78% บนของภาพ
2. blur luminance σ1.6 → seed = local maxima ห่างกัน ≥ min_dist → watershed บนภาพ blur กลับค่า จำกัดในบริเวณใบ
3. ทิ้งก้อนเล็กกว่า min_size หรือจุดศูนย์กลางอยู่ใน trunk_part ล่าง · ลำต้น = พิกเซลทึบที่ไม่อยู่ก้อนไหน
4. เส้นขอบเข้มห่างขอบโปร่ง ≤2 px ยกให้ก้อนที่ใกล้สุด (ยกเว้นใกล้ลำต้น)
- oak/pine: min_dist 5, min_size 25, trunk_part 0.4 · bush: 3, 10, 0 → oak 14 ก้อน, bush 4, pine 8 ชั้น (ตัดที่แถวแคบสุด)
- ไฟล์ออก (canvas เดียวกันทุกชิ้น): trunk, inside, clump_NN
- **inside (ชั้นหลังทึบ)** = สำเนาพุ่ม กร่อนเข้า 2 px จากขอบ × RGB 0.55 · ต้องคลุมถึงรอยต่อกับลำต้น · ลำดับวาด inside → trunk → clumps (pine วาดชั้นล่างขึ้นบน)

## น้ำหนักต่อก้อน (คำนวณครั้งเดียว)
- center = กลางกรอบพิกเซลของก้อน · normalize เทียบกรอบรวมทุกก้อน
- w = lerp(0.35, 1, min(ระยะ normalized, 1)) · h = clamp(−y/ความสูงต้น, 0, 1)

## การขยับต่อก้อน (ทุก 0.1 วินาที = 10 Hz)
- a = phase(p) = 2π·(t/1.54 − along(p)/69), along(p) = x + 0.25·y  (คลื่นวิ่ง ~45 px/s ข้ามต้นไม้ได้)
- dx = ride + w·(0.9·breeze + 1.3·gust)·(0.5 − 0.5·cos a)
- dy = −w·(0.75·breeze + 0.5·gust)·max(sin a, 0)
- ride = lean·w (oak) · pine: lean·lerp(w, h², 1)
- offset = rest + (round(dx), round(dy)) — **ปัดเป็นพิกเซลเต็มเสมอ**

## ลมกระโชก (รูปแบบวน 20 วินาที, ลมสงบระหว่างช่วง)
6 ชุด (enter, speed, center_y, half_height, length, strength):
(18.6,65,0,0,44,1.25) (19.8,65,0,0,26,0.5) (1.5,60,95,45,30,0.6) (6.0,55,150,60,34,0.75) (7.3,55,145,65,30,0.9) (8.5,50,50,55,30,0.55)
- field(p, spread): path = speed·20 · d = wrap(along(p) − speed·(t − enter)) ใน ±path/2 · a = strength·exp(−(d/(length·spread))²) · ถ้า half_height>0 คูณ exp(−((y−center_y)/(half_height·(spread>1?1.6:1)))²) · รวมทุกชุด
- gust = field(p,1) · breeze = min(1.6·field(p,2.2), 1)

## ต้นเอน (สปริง ทุกเฟรม)
- k = 2π/period · target = push·gust(โคนต้น) · lean_speed += (k²(target−lean) − 2·damping·k·lean_speed)·dt · lean += lean_speed·dt
- oak: push 2.2, period 2.2, damping 0.35 · bush: 1.4, 1.0, 0.35 · pine: 3.6, 2.8, 0.22 (+ลำต้นโค้ง: แต่ละแถวเลื่อน round(lean·up²))

## Canvas (ข้อเสนอแนะ ไม่ใช่จากบทความ)
- แยกชิ้นล่วงหน้าเป็น offscreen canvas ต่อ "แบบต้นไม้" (ใช้ร่วมทุกต้นแบบเดียวกัน) · เก็บ rest/w/h/center ต่อก้อน
- สปริงเดินทุกเฟรม · ตั้ง timer 0.1 s สำหรับ pose · วาดที่พิกัดจำนวนเต็ม imageSmoothingEnabled=false
- เทสต์: ทุกชั้นซ้อนที่ตำแหน่ง rest = ภาพต้นฉบับ · offset เป็นจำนวนเต็มเสมอ · ก้อน w=1 ในลม breeze วน 4 ท่า (0,0)→(0,−1)→(1,−1)→(1,0)
