# Build note — tanapat.co.th บทความ 57 (Canva) · 2 ธ.ค. 2569

**Live:** https://tanapat.co.th/article-57.html · repo `hellopae/WebTANAPAT` (`Web tanapat/tanapat-website-v3`) · commit `647786a` บน main · Pages built `647786a`

## เปลี่ยนอะไร
- `article-57.html` ใหม่ ตามแม่แบบ 56 (meta/canonical/og, Article + Breadcrumb + FAQPage schema, GA4, answer box, สารบัญ 10 หัวข้อ, FAQ 5 ข้อ, เนื้อหาเต็มจากไฟล์ Rae หลัง Claudy แก้ FIX LIST)
- ภาพ `pic/bg52.webp` (hero + og:image + twitter:image), `bg53` (ท้ายหัวข้อ 2), `bg54` (ท้ายหัวข้อ 3 + คำบรรยาย "ภาพประกอบเพื่อให้เห็นภาพ ไม่ใช่ผลทดสอบจริง") alt ตาม Rae · ไม่เอา `art-review/` ขึ้น main
- ลบ 💬 และป้าย "ประสบการณ์ผู้ผลิต"/"ควรถามโรงพิมพ์:" ออกทั้งหมด ปรับคำเชื่อม 3 จุด (หัวข้อ 1 bleed, หัวข้อ 5 "แนะนำให้ถามโรงพิมพ์…", หัวข้อ 8 ข้อ 4 Flatten "ส่วนคู่มือของโรงพิมพ์บางแห่ง…")
- ลิงก์ภายใน (ตรวจแล้วว่าปลายทางมีและหัวเรื่องตรง): article-4, 56 (หัวข้อ 5) · 52, 46 (หัวข้อ 9) · 9 (หัวข้อ 3) + รายการ rel-list และการ์ด RELATED 3 ใบ (52, 4, 56)
- `article-56.html` ปุ่มถัดไปชี้ 57 · `articles.html` + `index.html` เพิ่มการ์ด (index คงไว้ 6 ใบ) · ตัวนับ 54 → **55** ทุกจุด (title/meta/h1 sub/ItemList numberOfItems/data-cnt/ปุ่ม "ทั้งหมด N เรื่อง"/llms.txt) · `sitemap.xml` · `llms.txt` · `tools/aeo8.json` + รัน `tools/inject_aeo.py` (แก้เฉพาะ 57)
- `assets/style.css` เพิ่ม CSS ตาราง `.art-table` (บทความก่อนหน้าไม่มีตาราง) — เลื่อนแนวนอนได้บนมือถือ

## ตรวจแล้ว
- localhost + หน้าจริง: desktop 1280 / มือถือ 390 ไม่มี console error ไม่มี HTTP 4xx · ไม่มี horizontal overflow · ภาพทั้ง 3 โหลดครบ · JSON-LD 3 ก้อน parse ได้ (articles.html ItemList 55 รายการ) · ไม่มี 💬 บนหน้า

## ข้อควรรู้
- title tag ใช้ตามที่ Rae เขียน (ลงท้าย "| TANAPAT") ต่างจากบทความอื่นที่ลงท้าย "| โรงพิมพ์ธนะพัฒน์พริ้นติ้ง"
- เวลาอ่านใส่ 9 นาที (ประมาณจากความยาว) · CTA ท้ายบทความใช้ชื่อ "ธนะพัฒน์พริ้นติ้ง" ตามน้ำเสียง 56
- ตารางหัวข้อ 7 บนมือถือต้องเลื่อนข้างเล็กน้อย (min-width 520px)
- ยังไม่ได้เทียบเมนู Canva กับแอปจริง (ตามหมายเหตุของ Reese/Rae ข้อ 1–3) — คุณเป้ควรเปิดแอปเช็คก่อนโปรโมต

## QA steps (Chris/คุณเป้)
เปิด URL ข้างบน → เช็คภาพ 3 ใบ ตาราง หัวข้อ 7, สารบัญกดไปถูกหัวข้อ, FAQ กดเปิดได้, ปุ่ม "← ก่อนหน้า" ไป 56, หน้า 56 มีปุ่ม "ถัดไป →" มา 57, articles.html/index.html มีการ์ดใหม่และเลข 55

## Rollback
`git revert 647786a` แล้ว push (ภาพ bg52–54 ถูกลบตามไปด้วย)

## ล้างหลัง merge
ลบ worktree `.codex-worktrees/20261202T163558Z-5d71de83` และ branch `codex/20261202T163558Z-5d71de83` ทั้งในเครื่องและ origin แล้ว
