# TW3d ท่าเดินข้างมือเปล่า


เทียบ WebP ที่ถอดรหัสแล้วกับ TW3c `7acc46bc` ทั้งภาพ ภาพเทียบสามช่องเริ่มจาก `ffae1b58` → TW3c → TW3d ตามลำดับ พิกัดภาพเต็ม 320 × 320


ใช้ ImageGen ในตัวแบบแก้ภาพ แนบเฟรมเต็มและภาพชุดโซนเดียวกัน ไม่มีช่องรับ mask จึงใช้เฉพาะส่วนภายใน mask ขอบ 3 px ผสมแบบ premultiplied alpha โดยย่อสม่ำเสมอทั้งภาพและเลื่อนเท่านั้น พิกัดอยู่ในไฟล์ *-align.json (dx, dy รอบจุด 160,240 และเปอร์เซ็นต์สเกลที่ปรับจากขนาด 320 ปัดขนาดและการเลื่อนเป็นจำนวนเต็ม) เก็บภาพตั้งต้นใน input/ ภาพดิบใน raw/ และ mask ที่ใช้จริงใน final/ ดู [prompts.json](prompts.json) และ [pixel-checks.json](pixel-checks.json)


## รายการซ่อมและภาพเดิน

| โซน | เฟรมซ่อม | 320 px | 2× | จังหวะ TW3c |
|---|---|---|---|---|
| th | F2, F3, F4, F5, F6, F7, F8 | [contact](th-contact-320.png) | [อกถึงเท้า](th-chest-2x.png) | [GIF](th-walk-320.gif) |
| asia | F2, F3, F4, F5, F6, F7, F8 | [contact](asia-contact-320.png) | [อกถึงเท้า](asia-chest-2x.png) | [GIF](asia-walk-320.gif) |
| west | F3, F4, F5, F6, F7, F8 | [contact](west-contact-320.png) | [อกถึงเท้า](west-chest-2x.png) | [GIF](west-walk-320.gif) |
| cyberhell | F1, F2, F3, F4, F5, F6, F7, F8 | [contact](cyberhell-contact-320.png) | [อกถึงเท้า](cyberhell-chest-2x.png) | [GIF](cyberhell-walk-320.gif) |

F1–F8 ตาม [timing.json](timing.json) เวลาเฉลี่ย 25.4239 ms ปัดเวลาสะสมเป็นหน่วย 10 ms ตาม TW3c


ใช้ ImageGen 30 ครั้ง เลือก 28 ภาพ Cyberhell F4 ทิ้งรอบแรกเพราะขาหลังผิดมุม และ F7 ทิ้งรอบแรกเพราะรองเท้าลอยต่ำเกินไป ใช้รอบสองทั้งคู่ ตรวจด้วยตา 320 px และ 2× ร่วมกับการวัด ไม่มีเฟรมที่ต้องคืน TW3c เพราะซ่อมไม่สำเร็จ เฟรมที่ไม่ได้แก้คงต้นฉบับ


## จุดที่ตรวจด้วยตา


- ไทย F2–F8 เก็บขอบกระเป๋า รอยตัดตรงสะโพก ลายขอบทองที่เข่ายกและขาหลัง โดยเฉพาะ F3 และ F7


- เอเชีย F2–F8 เก็บชายผ้า ตัดก้อนสีที่เข่า F3 และต่อผ้าพันแข้ง F7 ปลายผ้าคาด F5 แยกเป็นปลายแฉก ส่วน F6 เป็นปลายเฉียง


- ตะวันตก F3–F8 ต่อขอบกระเป๋าและเสื้อเหนือรองเท้า แยกเงาเข่าออกจากขอบรองเท้า F7 ช่องระหว่างขา F4 และ F8 คงพื้นที่เดิม 99 และ 132 px


- Cyberhell F1–F8 เก็บปลายแหลมหลังสะโพก รอยขาดบนต้นขาและสนับเข่า F4 สนับเข่าโค้งเป็นแถบกว้าง ส่วน F7 เห็นแผ่นทองแดงเล็กเหนือขอบรองเท้าที่บังเข่า


## วัดภาพที่ใช้จริง


วัดปลายเท้าที่ขวาสุดในแต่ละกรอบ TW3c (alpha ≥128, มัธยฐาน y) เทียบจุดสะโพกด้วยแพตช์ 7×7 ในระยะ ±4 px ตรวจกรอบปลายเท้าทั้งสองและแถว y=319 ทุกแชนเนลเทียบฐาน ทั้งสามชุดเท่าเดิม ค่าเดียวในตารางหมายถึงก่อนและหลังเท่ากัน พิกัดและระยะยื่นเป็น (x,y) หน่วย px

| ภาพเทียบ 2× | รอบ | เปลี่ยน px | สะโพก | เท้า 1 และ 2 | เท้าลบสะโพก | Δ สูงสุด | นอก mask |
|---|---:|---:|---|---|---|---:|---:|
| th F1 | 0 | 0 | [133, 207] | [[95, 310.5], [226, 301.0]] | [[-38, 103.5], [93, 94.0]] | 0 | 0 |
| [th F2](th-F2-triptych-2x.png) | 1 | 1186 | [132, 207] | [[94, 299.5], [190, 308.5]] | [[-38, 92.5], [58, 101.5]] | 0 | 0 |
| [th F3](th-F3-triptych-2x.png) | 1 | 4396 | [128, 205] | [[166, 308.5], [177, 273.5]] | [[38, 103.5], [49, 68.5]] | 0 | 0 |
| [th F4](th-F4-triptych-2x.png) | 1 | 2643 | [131, 201] | [[142, 308.5], [210, 281.5]] | [[11, 107.5], [79, 80.5]] | 0 | 0 |
| [th F5](th-F5-triptych-2x.png) | 1 | 3997 | [132, 207] | [[95, 310.5], [226, 301.0]] | [[-37, 103.5], [94, 94.0]] | 0 | 0 |
| [th F6](th-F6-triptych-2x.png) | 1 | 3889 | [131, 209] | [[94, 299.5], [190, 308.5]] | [[-37, 90.5], [59, 99.5]] | 0 | 0 |
| [th F7](th-F7-triptych-2x.png) | 1 | 3517 | [130, 202] | [[166, 308.5], [177, 273.5]] | [[36, 106.5], [47, 71.5]] | 0 | 0 |
| [th F8](th-F8-triptych-2x.png) | 1 | 3667 | [133, 204] | [[142, 308.5], [210, 281.5]] | [[9, 104.5], [77, 77.5]] | 0 | 0 |
| asia F1 | 0 | 0 | [178, 202] | [[143, 313.5], [278, 296.5]] | [[-35, 111.5], [100, 94.5]] | 0 | 0 |
| [asia F2](asia-F2-triptych-2x.png) | 1 | 2081 | [179, 208] | [[139, 301.5], [240, 306.0]] | [[-40, 93.5], [61, 98.0]] | 0 | 0 |
| [asia F3](asia-F3-triptych-2x.png) | 1 | 2713 | [164, 204] | [[216, 306.0], [225, 268.5]] | [[52, 102.0], [61, 64.5]] | 0 | 0 |
| [asia F4](asia-F4-triptych-2x.png) | 1 | 4749 | [162, 199] | [[192, 306.0], [261, 276.5]] | [[30, 107.0], [99, 77.5]] | 0 | 0 |
| [asia F5](asia-F5-triptych-2x.png) | 1 | 3763 | [173, 205] | [[143, 313.5], [278, 296.5]] | [[-30, 108.5], [105, 91.5]] | 0 | 0 |
| [asia F6](asia-F6-triptych-2x.png) | 1 | 3962 | [170, 211] | [[139, 301.5], [240, 306.0]] | [[-31, 90.5], [70, 95.0]] | 0 | 0 |
| [asia F7](asia-F7-triptych-2x.png) | 1 | 3715 | [174, 198] | [[216, 306.0], [225, 268.5]] | [[42, 108.0], [51, 70.5]] | 0 | 0 |
| [asia F8](asia-F8-triptych-2x.png) | 1 | 2584 | [174, 199] | [[192, 306.0], [261, 276.5]] | [[18, 107.0], [87, 77.5]] | 0 | 0 |
| west F1 | 0 | 0 | [177, 220] | [[153, 309.0], [286, 293.5]] | [[-24, 89.0], [109, 73.5]] | 0 | 0 |
| west F2 | 0 | 0 | [171, 218] | [[150, 297.0], [253, 302.5]] | [[-21, 79.0], [82, 84.5]] | 0 | 0 |
| [west F3](west-F3-triptych-2x.png) | 1 | 3204 | [180, 213] | [[229, 302.5], [240, 267.0]] | [[49, 89.5], [60, 54.0]] | 0 | 0 |
| [west F4](west-F4-triptych-2x.png) | 1 | 1819 | [172, 215] | [[205, 304.0], [271, 272.5]] | [[33, 89.0], [99, 57.5]] | 0 | 0 |
| [west F5](west-F5-triptych-2x.png) | 1 | 4904 | [171, 218] | [[153, 309.0], [286, 293.5]] | [[-18, 91.0], [115, 75.5]] | 0 | 0 |
| [west F6](west-F6-triptych-2x.png) | 1 | 5123 | [177, 220] | [[150, 297.0], [253, 302.5]] | [[-27, 77.0], [76, 82.5]] | 0 | 0 |
| [west F7](west-F7-triptych-2x.png) | 1 | 3265 | [184, 211] | [[229, 302.5], [240, 267.0]] | [[45, 91.5], [56, 56.0]] | 0 | 0 |
| [west F8](west-F8-triptych-2x.png) | 1 | 2103 | [173, 213] | [[205, 304.0], [271, 272.5]] | [[32, 91.0], [98, 59.5]] | 0 | 0 |
| [cyberhell F1](cyberhell-F1-triptych-2x.png) | 1 | 764 | [195, 213] | [[157, 314.0], [292, 301.5]] | [[-38, 101.0], [97, 88.5]] | 0 | 0 |
| [cyberhell F2](cyberhell-F2-triptych-2x.png) | 1 | 6139 | [194, 215] | [[153, 305.0], [245, 307.0]] | [[-41, 90.0], [51, 92.0]] | 0 | 0 |
| [cyberhell F3](cyberhell-F3-triptych-2x.png) | 1 | 4418 | [168, 211] | [[221, 307.0], [233, 264.5]] | [[53, 96.0], [65, 53.5]] | 0 | 0 |
| [cyberhell F4](cyberhell-F4-triptych-2x.png) | 2 | 5576 | [173, 210] | [[197, 307.0], [275, 280.5]] | [[24, 97.0], [102, 70.5]] | 0 | 0 |
| [cyberhell F5](cyberhell-F5-triptych-2x.png) | 1 | 3545 | [198, 223] | [[157, 314.0], [292, 301.5]] | [[-41, 91.0], [94, 78.5]] | 0 | 0 |
| [cyberhell F6](cyberhell-F6-triptych-2x.png) | 1 | 3769 | [190, 227] | [[153, 305.0], [245, 307.0]] | [[-37, 78.0], [55, 80.0]] | 0 | 0 |
| [cyberhell F7](cyberhell-F7-triptych-2x.png) | 2 | 3332 | [191, 205] | [[221, 307.0], [233, 264.5]] | [[30, 102.0], [42, 59.5]] | 0 | 0 |
| [cyberhell F8](cyberhell-F8-triptych-2x.png) | 1 | 3697 | [194, 208] | [[197, 307.0], [275, 280.5]] | [[3, 99.0], [81, 72.5]] | 0 | 0 |

## WebP และขอบเขตที่เปลี่ยน

| ไฟล์ | ก่อน (B) | หลัง (B) | ผลต่าง (B) | เปลี่ยน px | นอก mask | นอก mask+12 |
|---|---:|---:|---:|---:|---:|---:|
| `img/workers/worker-th-side-walk-v3.webp` | 542,804 | 550,064 | +7,260 | 23,295 | 0 | 0 |
| `img/workers/worker-th-sheet-v2.webp` | 4,066,942 | 4,080,580 | +13,638 | 22,287 | 0 | 0 |
| `img/worker-rig-v1/th-walk.webp` | 1,933,336 | 1,944,188 | +10,852 | 22,287 | 0 | 0 |
| `img/workers/worker-asia-walk-meal-v4.webp` | 1,270,106 | 1,282,600 | +12,494 | 23,567 | 0 | 0 |
| `img/workers/worker-asia-sheet-v2.webp` | 3,937,306 | 3,951,058 | +13,752 | 23,567 | 0 | 0 |
| `img/worker-rig-v1/asia-walk.webp` | 1,879,162 | 1,894,702 | +15,540 | 23,567 | 0 | 0 |
| `img/workers/worker-west-walk-meal-v4.webp` | 1,298,122 | 1,308,348 | +10,226 | 20,418 | 0 | 0 |
| `img/workers/worker-west-sheet-v2.webp` | 3,964,698 | 3,975,540 | +10,842 | 20,418 | 0 | 0 |
| `img/worker-rig-v1/west-walk.webp` | 1,958,302 | 1,956,040 | -2,262 | 20,418 | 0 | 0 |
| `img/workers/worker-cyberhell-walk-meal-v4.webp` | 1,335,254 | 1,341,448 | +6,194 | 31,240 | 0 | 0 |
| `img/workers/worker-cyberhell-sheet-v2.webp` | 3,866,808 | 3,913,216 | +46,408 | 31,240 | 0 | 0 |
| `img/worker-rig-v1/cyberhell-walk.webp` | 1,902,862 | 1,903,556 | +694 | 31,240 | 0 | 0 |

ทั้งสามชุดตรงกันทุกแชนเนลใน mask และ alpha ทั้ง 32 เฟรม sheet-v2 แถว 1/12 ตรงกับ rig-v1 ทุกพิกเซล ภาพ atlas เอเชีย ตะวันตก และ Cyberhell ตรงกับทั้งคู่ทั้งเฟรม ข้อยกเว้นคือไทย F1–F8 มีสี RGB ใน atlas ต่างจากไฟล์สำรองนอก mask อยู่เดิม รวมก่อนซ่อม 335,606 px หลังซ่อม 315,640 px คงสีนอก mask ของแต่ละไฟล์เพื่อรักษาเงื่อนไข 0 px


ทดลอง lossy กับ atlas ไทย (ดู lossy.log แต่ละแถวเป็นคุณภาพ ขนาดไบต์ จำนวนพิกเซลเปลี่ยนทั้งไฟล์ และเฉพาะ 100 แถวบน) แม้ quality 100 ยังเปลี่ยนสีภายนอก จึงใช้ lossless ทั้งหมด


เมื่อเข้ารหัส atlas ไทยหลังซ่อมที่ quality 100 ได้ 217,534 B แต่มีพิกเซลเปลี่ยน 94,613 จุดเฉพาะ 100 แถวบน ซึ่งอยู่นอกพื้นที่ซ่อม


## ทดสอบ


[รอบแรก](full-tests-initial.log) และ [รอบสอง](full-tests.log) รอบละ 2,950 เทสต์ ล้มเหลว 0 รายการ ชุดเจาะจง 83 เทสต์ ล้มเหลว 0 รายการ


[ตรวจ URL และเวอร์ชัน](url-check.log) · [ตรวจขอบเขตพิกเซล](verify.log) · [ตรวจไฟล์หลักฐาน จังหวะ GIF และค่า SHA-256](audit.log) · [ชุดทดสอบเจาะจง](targeted.log)


รันชุดเต็มรอบสองหลังแก้ไทยและเอเชีย ระหว่างรันได้เก็บเศษเส้น 5 px ที่ขอบ mask ของ Cyberhell F4 จากนั้นตรวจพิกเซลใหม่ทั้ง 12 ไฟล์และรันเทสต์เจาะจงซ้ำ


ตรวจกลุ่มพิกเซลแยกส่วนแบบ 8 ทิศที่ alpha 32, 100, 128 และ 180 ในช่วงขาที่แก้ ไม่พบเศษลอยหลังปรับขอบ mask


ตรวจด้วย verify.py และ [ผล node --test --test-concurrency=6 tests/*.test.mjs](full-tests.log)



```
ℹ tests 2950
ℹ suites 0
ℹ pass 2950
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 520531.632701
```


## Prompt ที่ใช้แต่ละรอบ


### [asia2-1](raw/asia2-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/asia2.png, input/asia1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Restore the interrupted lower contour and shadow of the dark navy trouser fabric just below the two short red sash tips. Remove the flattened cut over the upper thigh with natural dark ink folds above the cream shin wraps. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [asia3-1](raw/asia3-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/asia3.png, input/asia1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Remove the grey lump above the front wrapped shin. Ink a smooth trouser cuff meeting the cream bandages. The raised far foot stays behind the front shin. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [asia4-1](raw/asia4-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/asia4.png, input/asia1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Repair the chopped pouch bottom, red sash and sliced thigh above the wrapped shin. Restore a curved outlined leather bag bottom and short red sash ends with natural cloth fold. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [asia5-1](raw/asia5-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/asia5.png, input/asia1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Restore the clipped bottom of the hanging red sash beside the brown pouch. Paint two slightly uneven pointed fabric tips with continuous dark ink outlines over the dark pants. Join torn pouch bottom to trousers naturally. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [asia6-1](raw/asia6-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/asia6.png, input/asia1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Restore the clipped bottom of the hanging red sash beside the brown pouch. Paint two slightly uneven pointed fabric tips with continuous dark ink outlines over the dark pants. Join torn pouch bottom to trousers naturally. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [asia7-1](raw/asia7-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/asia7.png, input/asia1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Reconnect the lifted foreground bent thigh to its raised green sandaled foot directly above the other foot. Replace the triangular broken dark tunic and chopped jump in the cream shin wrappings with a rounded dark trouser knee and continuous wrapped ankle. Keep the raised foot exactly where it is. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [asia8-1](raw/asia8-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/asia8.png, input/asia1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Repair the jagged cut edge below the pouch and the squared red sash tips meeting trousers. Ink the whole pouch bottom and natural folds into the trousers. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell1-1](raw/cyberhell1-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell1.png, input/cyberhell2.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Remove the sharp thin stray spike on the left outer edge behind the hip, joining the dark pants to the rear bent knee with a rounded fold. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell2-1](raw/cyberhell2-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell2.png, input/cyberhell1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Remove the cut across the rear bent thigh on the left and the small jagged protrusion beyond the front thigh on the right. Draw clean continuous fabric and round knee pad edges. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell3-1](raw/cyberhell3-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell3.png, input/cyberhell1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Repair the jagged stepped edges and broken gold knee pad in the crossing legs. Clearly separate foreground dark boot cuff with small oval copper knee pad from the raised far knee and boot behind. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell4-1](raw/cyberhell4-1.png) ไม่ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell4.png, input/cyberhell1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Repair the horizontal slice through the hip and the smeared copper pads across the knees. Smooth rounded rear hip into thigh, clean individual dark boot cuffs with separate small oval copper pads. Preserve existing long stride. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell4-2](raw/cyberhell4-2.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell4.png, input/cyberhell8.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Keep the leftmost boot planted flat and pointing right, the rightmost foot lifted pointing right. The rear shin MUST slant diagonally UP RIGHT toward the crossing knee in the middle of the image, as in both images. Do NOT spread legs apart. The legs are passing one another. Smooth only the torn outline at the back hip below the pouch and the smeared copper knee pads where the legs cross. Trace the dark cuffs along the original diagonal. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell5-1](raw/cyberhell5-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell5.png, input/cyberhell1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Restore the horizontally sliced back hip into continuous trouser folds with a clean outline just below the leather belt pouch on the left. Connect thighs to knee guards. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell6-1](raw/cyberhell6-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell6.png, input/cyberhell1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Fix straight horizontal slice under belt pouch and through the top of the copper knee pad. Restore continuous curved dark pants, boot cuff and a single clear oval copper pad at front knee. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell7-1](raw/cyberhell7-1.png) ไม่ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell7.png, input/cyberhell1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. The raised foreground leg has a broken knee melted into its boot. Paint a continuous rounded bent trouser knee with small oval copper knee patch, clear dark cuff and separate boot below. Keep both boots directly above one another. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell7-2](raw/cyberhell7-2.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell7.png, input/cyberhell3.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. EXACTLY TRACE BOTH BOOTS of image 1. This is a high stepping pose with the leg folded tightly. The large near boot is raised HIGH with its sole at y=280 immediately ON TOP OF the lower grounded boot ending at y=319. The front of the raised toe is at x=233. Do not move either or shift their separation. Fix only the small brown smear where the raised thigh meets this raised boot. Give the dark bent knee a TINY round copper pad and thin curved outline above boot. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [cyberhell8-1](raw/cyberhell8-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/cyberhell8.png, input/cyberhell1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Remove ragged slivers on rear outer thigh behind hip on left. Connect pants to rear knee with a clean curved dark boot cuff, small copper knee pad. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [th2-1](raw/th2-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/th2.png, input/th1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Complete the broken lower outline of the small brown leather pouch below the left fist, rounding off the square missing corner, and continue the adjoining dark brown trouser folds and patterned gold cuff. Keep fingers and belt unchanged. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [th3-1](raw/th3-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/th3.png, input/th1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Connect sliced gold trim of the raised far knee to its trouser leg, behind the nearer dark tunic. Define continuous curved hem with thin gold diamond lattice on its border. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [th4-1](raw/th4-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/th4.png, input/th1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Restore the missing lower outline of the brown leather pouch, and repair the sliced brown fabric below the belt, connecting to the existing patterned gold hem. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [th5-1](raw/th5-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/th5.png, input/th1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Repair horizontal slice directly below the belt under the pouch by joining the brown tunic to rear thigh in shadow with natural folds. Ink the pouch bottom. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [th6-1](raw/th6-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/th6.png, input/th1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Repair horizontal slice directly below the belt under the pouch by joining the brown tunic to rear thigh in shadow. Remove jagged overhang in front. Ink the pouch bottom. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [th7-1](raw/th7-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/th7.png, input/th1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Repaint the broken plain gold smear on the raised front bent knee into a sweeping patterned gold trim with thin repeating diamond lattice as in image 2. Connect to the dark brown fabric of the raised knee. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [th8-1](raw/th8-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/th8.png, input/th1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Round off chopped pouch bottom and complete the abruptly cut gold border on the rear thigh behind the front foot, with subtle thin gold diamond trim. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [west3-1](raw/west3-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/west3.png, input/west1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Repair the straight cut through the dark thigh below the pouch. Add natural curved shadow and continuous boot cuff where the raised far leg passes behind the front leg. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [west4-1](raw/west4-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/west4.png, input/west1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Complete the interrupted leather pouch outline and the sliced tunic edge at hip above the foreground boot cuff. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [west5-1](raw/west5-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/west5.png, input/west1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Restore clipped brown leather pouch bottom on left and lower hem of leather tabard on right with dark continuous outline and natural folds meeting the thighs. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [west6-1](raw/west6-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/west6.png, input/west1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Restore clipped leather pouch bottom on left, remove dark notch at rear bent knee and outline the sliced lower brown tunic hem, connecting naturally to trouser legs. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [west7-1](raw/west7-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/west7.png, input/west1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Separate the raised foreground bent trouser knee from boot with a curved leather boot cuff. Ink a dark continuous outline to restore the pouch and knee above the high boot. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.


### [west8-1](raw/west8-1.png) ใช้


ภาพตั้งต้นและภาพอ้างอิง input/west8.png, input/west1.png


Precise local edit of image 1, a 320x320 transparent game sprite. Output only image 1 in its original square canvas with exactly the same margins, scale, pose and silhouette, including the soles touching bottom. Image 2 is costume and ink style reference ONLY, never copy its pose. Keep the original body, head, arms, hands, belt, feet, toe positions and spacing unchanged. Inpaint only the tiny damaged patch between hips and knees in image 1. Repair tiny cut at lower edge of leather pouch, restore smooth outlines and natural transition to dark rear thigh below. Preserve the same leg directions and knee heights. Continue the existing fine near-black outlines, textured hand-inked shadows, warm highlights and original colors through the repair. No extra features or props, no ground shadow, text or border. Transparent background.
