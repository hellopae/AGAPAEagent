from checks import *
data=json.loads((OUT/'pixel-checks.json').read_text())
prompts=json.loads((OUT/'prompts.json').read_text())
report=[]
p=report.append
p('# TW3d ท่าเดินข้างมือเปล่า')
p('เทียบ WebP ที่ถอดรหัสแล้วกับ TW3c `7acc46bc` ทั้งภาพ ภาพเทียบสามช่องเริ่มจาก `ffae1b58` → TW3c → TW3d ตามลำดับ พิกัดภาพเต็ม 320 × 320')
p('ใช้ ImageGen ในตัวแบบแก้ภาพ แนบเฟรมเต็มและภาพชุดโซนเดียวกัน ไม่มีช่องรับ mask จึงใช้เฉพาะส่วนภายใน mask ขอบ 3 px ผสมแบบ premultiplied alpha โดยย่อสม่ำเสมอทั้งภาพและเลื่อนเท่านั้น พิกัดอยู่ในไฟล์ *-align.json (dx, dy รอบจุด 160,240 และเปอร์เซ็นต์สเกลที่ปรับจากขนาด 320 ปัดขนาดและการเลื่อนเป็นจำนวนเต็ม) เก็บภาพตั้งต้นใน input/ ภาพดิบใน raw/ และ mask ที่ใช้จริงใน final/ ดู [prompts.json](prompts.json) และ [pixel-checks.json](pixel-checks.json)')
p('## รายการซ่อมและภาพเดิน')
p('| โซน | เฟรมซ่อม | 320 px | 2× | จังหวะ TW3c |\n|---|---|---|---|---|')
for z,zone in data.items():
    ns=', '.join('F'+str(f['frame']) for f in zone['frames'] if f['changed'])
    p(f'| {z} | {ns} | [contact]({z}-contact-320.png) | [อกถึงเท้า]({z}-chest-2x.png) | [GIF]({z}-walk-320.gif) |')
p('F1–F8 ตาม [timing.json](timing.json) เวลาเฉลี่ย 25.4239 ms ปัดเวลาสะสมเป็นหน่วย 10 ms ตาม TW3c')
p(f'ใช้ ImageGen {len(prompts)} ครั้ง เลือก {sum(a["used"] for a in prompts.values())} ภาพ Cyberhell F4 ทิ้งรอบแรกเพราะขาหลังผิดมุม และ F7 ทิ้งรอบแรกเพราะรองเท้าลอยต่ำเกินไป ใช้รอบสองทั้งคู่ ตรวจด้วยตา 320 px และ 2× ร่วมกับการวัด ไม่มีเฟรมที่ต้องคืน TW3c เพราะซ่อมไม่สำเร็จ เฟรมที่ไม่ได้แก้คงต้นฉบับ')
p('## จุดที่ตรวจด้วยตา')
p('- ไทย F2–F8 เก็บขอบกระเป๋า รอยตัดตรงสะโพก ลายขอบทองที่เข่ายกและขาหลัง โดยเฉพาะ F3 และ F7')
p('- เอเชีย F2–F8 เก็บชายผ้า ตัดก้อนสีที่เข่า F3 และต่อผ้าพันแข้ง F7 ปลายผ้าคาด F5 แยกเป็นปลายแฉก ส่วน F6 เป็นปลายเฉียง')
p('- ตะวันตก F3–F8 ต่อขอบกระเป๋าและเสื้อเหนือรองเท้า แยกเงาเข่าออกจากขอบรองเท้า F7 ช่องระหว่างขา F4 และ F8 คงพื้นที่เดิม 99 และ 132 px')
p('- Cyberhell F1–F8 เก็บปลายแหลมหลังสะโพก รอยขาดบนต้นขาและสนับเข่า F4 สนับเข่าโค้งเป็นแถบกว้าง ส่วน F7 เห็นแผ่นทองแดงเล็กเหนือขอบรองเท้าที่บังเข่า')
p('## วัดภาพที่ใช้จริง')
p('วัดปลายเท้าที่ขวาสุดในแต่ละกรอบ TW3c (alpha ≥128, มัธยฐาน y) เทียบจุดสะโพกด้วยแพตช์ 7×7 ในระยะ ±4 px ตรวจกรอบปลายเท้าทั้งสองและแถว y=319 ทุกแชนเนลเทียบฐาน ทั้งสามชุดเท่าเดิม ค่าเดียวในตารางหมายถึงก่อนและหลังเท่ากัน พิกัดและระยะยื่นเป็น (x,y) หน่วย px')
p('| ภาพเทียบ 2× | รอบ | เปลี่ยน px | สะโพก | เท้า 1 และ 2 | เท้าลบสะโพก | Δ สูงสุด | นอก mask |\n|---|---:|---:|---|---|---|---:|---:|')
for z,zone in data.items():
    for f in zone['frames']:
        n=f['frame']; id=z+str(n)
        tries=sum(key.startswith(id+'-') for key in prompts)
        label=f'{z} F{n}'
        if tries:
            assert (OUT/f'{z}-F{n}-triptych-2x.png').exists()
            label=f'[{label}]({z}-F{n}-triptych-2x.png)'
        assert bool(tries)==bool(f['changed'])
        p(f"| {label} | {tries} | {f['changed']} | {f['hip']} | {f['toes']} | {f['reach']} | {f['delta']} | {f['outside']} |")
p('## WebP และขอบเขตที่เปลี่ยน')
p('| ไฟล์ | ก่อน (B) | หลัง (B) | ผลต่าง (B) | เปลี่ยน px | นอก mask | นอก mask+12 |\n|---|---:|---:|---:|---:|---:|---:|')
for zone in data.values():
    for f in zone['files']:
        p(f"| `{f['path']}` | {f['old']:,} | {f['new']:,} | {f['new']-f['old']:+,} | {f['changed']:,} | {f['outside']} | {f['extended']} |")
diffs=[sum(f['fallback_diff_'+key] for f in data['th']['frames']) for key in ('before','after')]
p(f"ทั้งสามชุดตรงกันทุกแชนเนลใน mask และ alpha ทั้ง 32 เฟรม sheet-v2 แถว 1/12 ตรงกับ rig-v1 ทุกพิกเซล ภาพ atlas เอเชีย ตะวันตก และ Cyberhell ตรงกับทั้งคู่ทั้งเฟรม ข้อยกเว้นคือไทย F1–F8 มีสี RGB ใน atlas ต่างจากไฟล์สำรองนอก mask อยู่เดิม รวมก่อนซ่อม {diffs[0]:,} px หลังซ่อม {diffs[1]:,} px คงสีนอก mask ของแต่ละไฟล์เพื่อรักษาเงื่อนไข 0 px")
p('ทดลอง lossy กับ atlas ไทย (ดู lossy.log แต่ละแถวเป็นคุณภาพ ขนาดไบต์ จำนวนพิกเซลเปลี่ยนทั้งไฟล์ และเฉพาะ 100 แถวบน) แม้ quality 100 ยังเปลี่ยนสีภายนอก จึงใช้ lossless ทั้งหมด')
p('เมื่อเข้ารหัส atlas ไทยหลังซ่อมที่ quality 100 ได้ 217,534 B แต่มีพิกเซลเปลี่ยน 94,613 จุดเฉพาะ 100 แถวบน ซึ่งอยู่นอกพื้นที่ซ่อม')
p('## ทดสอบ')
p('[รอบแรก](full-tests-initial.log) และ [รอบสอง](full-tests.log) รอบละ 2,950 เทสต์ ล้มเหลว 0 รายการ ชุดเจาะจง 83 เทสต์ ล้มเหลว 0 รายการ')
p('[ตรวจ URL และเวอร์ชัน](url-check.log) · [ตรวจขอบเขตพิกเซล](verify.log) · [ตรวจไฟล์หลักฐาน จังหวะ GIF และค่า SHA-256](audit.log) · [ชุดทดสอบเจาะจง](targeted.log)')
p('รันชุดเต็มรอบสองหลังแก้ไทยและเอเชีย ระหว่างรันได้เก็บเศษเส้น 5 px ที่ขอบ mask ของ Cyberhell F4 จากนั้นตรวจพิกเซลใหม่ทั้ง 12 ไฟล์และรันเทสต์เจาะจงซ้ำ')
p('ตรวจกลุ่มพิกเซลแยกส่วนแบบ 8 ทิศที่ alpha 32, 100, 128 และ 180 ในช่วงขาที่แก้ ไม่พบเศษลอยหลังปรับขอบ mask')

p('ตรวจด้วย verify.py และ [ผล node --test --test-concurrency=6 tests/*.test.mjs](full-tests.log)')
if (OUT/'full-tests.log').exists():p('\n```\n'+'\n'.join((OUT/'full-tests.log').read_text().splitlines()[-8:])+'\n```')
p('## Prompt ที่ใช้แต่ละรอบ')
for k,a in prompts.items():
    assert (OUT/a['raw']).exists()
    p(f"### [{k}]({a['raw']}) "+('ใช้' if a['used'] else 'ไม่ใช้'))
    p('ภาพตั้งต้นและภาพอ้างอิง '+', '.join(a['referenced_image_paths']))
    p(a['prompt'])
(OUT/'metrics.md').write_text('\n'.join(x if x.startswith('|') else '\n'+x+'\n' for x in report).strip()+'\n')
