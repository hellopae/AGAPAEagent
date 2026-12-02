# MyTrips: เปลี่ยนที่พักเป็น Sawasdee Place + แผนใหม่ (2 ธ.ค. 2569)

- แก้: `/Users/agapae/Documents/Work PAE/Claude/MyTrips/index.html` · commit bcd0741 บน main
- Live: https://hellopae.github.io/MyTrips/ (Pages build = built)
- สิ่งที่เปลี่ยน: hero chips, การ์ดที่พัก 2 ห้อง (2,405.70 / 2,540.57 / รวม 4,946.27), timeline 3 วันตามคุณเป้ (31 ธ.ค. ใช้ช่วง เช้า/กลางวัน/เย็น), การ์ดปูเป็น SEAFOOD PATTAYA, ปรีชาซีฟู้ดเป็นตัวเลือกสำรอง, ปราสาทสัจธรรม/สวนนงนุชเป็น "ตัวเลือกเพิ่มเติม", ตัด "ใกล้โรงแรม", footer/source
- ที่อยู่/เบอร์โรงแรม: ตัดออก (แหล่งขัดกัน: Trip.com = ถนนนาเกลือ, Kayak = 27275 หมู่ 5 พัทยาเหนือ, มี "Sawasdee Pattaya" อีกแห่ง) ใช้ปุ่มแผนที่อย่างเดียว
- ตรวจ: curl live เจอ Sawasdee Place, ไม่มี Aiyara
- Rollback: `git revert bcd0741` แล้ว push main
