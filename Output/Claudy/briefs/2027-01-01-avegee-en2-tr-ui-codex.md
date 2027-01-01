> ยกเลิก 1 ม.ค. 2570: Codex app ทำเสร็จแล้ว (claude/perf53 e6a09b52)

# EN2-TR-UI — ร่างคำแปลข้อความหน้า UI
ฐาน: worktree ของ EN2-W3

## ทำ
- เลือกแถวจาก `tools/en2/strings-common.json` ที่ status=missing และ kind=ui **ยกเว้น `src/game.js`** เอาเฉพาะ th ที่ไม่ซ้ำ → เก็บรายการต้นทางที่ `tools/en2/drafts/ui-source.json` (รูปแบบเดียวกับไฟล์ใน en2-batches) และคำแปลที่ `tools/en2/drafts/ui.json`
- ปุ่มและป้ายต้องสั้นพอดีช่องเดิม ใช้คำเดียวกับที่ `src/i18n.js` ใช้อยู่แล้ว
- ชุดนี้ไม่มีไฟล์ใน en2-batches ให้คัดลอก check.py มาไว้ชั่วคราวแล้วชี้ต้นทางไปที่ ui-source.json

## กติกาแปลร่วม (ใช้กับทุกใบแปล)
- อ่านก่อน: glossary `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Rae/en2/z1-1-notes.md`, `z1-2-notes.md`, `z1-3-notes.md` · คำสะกดมาตรฐานและคำตัดสินท้ายไฟล์ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-27-avegee-en1-trailer-text.md` · ตัวอย่างสำนวนที่ผ่านแล้ว `tools/en2/translations/z1-*.json` และ `src/story-en.js`
- คำตัดสินที่มีผลเหนือ glossary: ป้ายผู้พูดใช้ **"Yama:"** และ **"Narration:"** · คนในโซนเรียกยามาว่า "My lord" หรือ "sir" ไม่ใช้ "Lord Yama" (Lord Yama = พญายมเท่านั้น) · หมาย = warrant
- บุญ / เมกุมิ / บัฟเฟอร์ เป็นเด็กกำพร้าเผ่าปีศาจ ไม่ใช่พระหรือเณร ห้ามเรียก monk / novice
- ภาษาอังกฤษแบบเกม: สั้น พูดเป็นธรรมชาติ รักษาน้ำเสียงผู้พูด ไม่แปลคำต่อคำ ไม่เพิ่มข้อเท็จจริง · เปิดไฟล์ต้นทางตาม `at` ดูบริบทเมื่อข้อความสั้นหรือกำกวม
- `{ช่อง}`, `${...}`, แท็ก HTML, ตัวเลข, emoji ต้องครบ ยกเว้น {i} {p} {na} {my} (สรรพนามไทย) ห้ามมีใน en · ห้ามมีอักษรไทยใน en · ชื่อ (kind=name) ไม่เกิน 36 ตัวอักษร · เลขไทยเป็นเลขอารบิก
- นี่คือ **ร่าง**: เขียนลง `tools/en2/drafts/` เท่านั้น ห้ามใส่ใน `translations/` ห้าม import เข้าเกม ห้ามแก้ src/ · จะมีคนตรวจภาษาก่อนใช้
- รูปแบบไฟล์: array ของ `{"id","en"}` ลำดับและจำนวนตรงกับชุดต้นทาง · แปลด้วยตัวเองทีละชุด ไม่เรียกบริการแปลภายนอก · จบชุดไหนบันทึกชุดนั้นก่อนเริ่มชุดถัดไป
- ตรวจทุกชุด: `python3 -I "/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/en2-batches/check.py" <ชุด> 16 <พาธไฟล์ร่าง>` ต้อง ids match True และไม่มี BAD / SLOT / TAG / NUM / LONGNAME (ถ้า NUM ต่างเพราะเขียนเลขเป็นคำ ให้แก้เป็นตัวเลขหรืออธิบายในโน้ต)
- โน้ต `tools/en2/drafts/<ชุดงาน>-notes.md`: คำใหม่ใน glossary + จุดกำกวมที่ต้องให้คนตัดสิน
