# FB6 PLAN (21 ธ.ค. 2569) — Claude weekly 13% → Codex ทำหลัก
| ใบงาน | เจ้าของ | รหัส | สาระ |
|---|---|---|---|
| D4 | Codex → Dale | EV1a EV1b EV23a EV23b EV47 | โอโรจิใหญ่ขึ้น + คัตซีนไม้ตาย · คัตซีน K1 ฟ้าเปิด · แก้ข้อความ e2–e7 |
| D1 | Codex → Dale | TK1a TK1b TK1c TK3a TK3b TK7 TK8 UI2 UI4 UI5 UI9a UI9b MP10 | กล่องคุยหันหน้า/รูปวิญญาณ/ย่อตัวอักษร · ยมทัตกล่องคุย · UI อาคาร/ปุ่ม · โลกันต์ · ต้นไม้ |
| D2 | Codex → Dale | MN12 MN3 MN4a MN4b MN4c MN4d MN4e MN5 | หน้าอาวุธ Atk/Cri สี ปุ่ม เงา · ตัดขายของที่ระลึก · ตรวจ profile |
| D3 | Codex → Dale | RV1a RV1b RV2a RV2b | scan ตะราง · ท่าเดินคนงาน/ตรวจทุกเส้นทาง · ยามาถูกเบาะทับ · หน้าต่างรางวัลมินิเกม |
- คิว: `Output/Codex/runs/queue-1221-fb6.sh` (รอ VC1 จบ → D4 → D1 → D2 → D3 แต่ละใบแยก branch จาก main) log `queue-1221-fb6.log`
- ก่อนหน้า (FB5) ยังวิ่ง: Codex N1 → VC1 · Toby SF1
## log
- 21 ธ.ค. รับคอมเมนต์ FB6 · ใบงาน D1–D4 · คิวตั้งแล้ว
- 21 ธ.ค. 23:20 VC1 + D4 D1 D2 D3 ready ทั้งหมด (คิวจบ 17:10) → Codex M1 รวม 5 branch + เทสต์เต็ม (m1-launch.log) แล้ว Claude fast-forward main
- 22 ธ.ค. คุณเป้: เพิ่มคิว PROMO-01 (ภาพหน้าจอ 6 ชุด + capsule + ร่างข้อความหน้าร้าน) และ Trailer V8 หลังแก้ตามคอมเมนต์ครบ → queue-1222-promo-trailer.sh รอ M1 ขึ้น main แล้ว PROMO-01 → TV8
- 22 ธ.ค. M1 (c2cef46a) ตรวจแล้ว: ครบ 5 commit · ไม่มี output/art-src/docs หลุด · เทสต์เต็ม 3634/0 → fast-forward main + push · คิว PROMO-01 → TV8 เริ่มเอง
- 22 ธ.ค. คุณเป้ปรับ TV8: เพิ่มแค่ เปลี่ยนชุด/อาวุธ · มินิเกม+เควสต์ · ตัวละครพูดมีเสียงในศึก+สอบสวน · ไม่ใส่โอโรจิ/ซูซาโนโอะ/คัตซีนตัดสิน (แก้ใบงานก่อน TV8 เริ่ม)
