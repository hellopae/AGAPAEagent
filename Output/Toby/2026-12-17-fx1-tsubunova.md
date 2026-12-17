# FX1 — นำร่อง effect TsubuNova 3 ท่า (17 ธ.ค. 2569)

Repo เกม: `/Users/agapae/agapae-work/AVEGEE` · worktree `/Users/agapae/agapae-work/.toby-worktrees/fx1-tsubunova` · branch `toby/fx1-tsubunova` · HEAD `60b77808` (ฐาน origin/main `222dd843`) · ยังไม่ push ไม่ merge

## License
- zip `TsubuNova-Flipbooks.zip` (281 MB, v2.6.0) มีไฟล์ `LICENSE` ในตัว = **MIT**, "Copyright (c) 2026 TsubuNova contributors" — อนุญาตให้ use/copy/modify/merge/publish/distribute/**sell** ข้อเดียวที่ต้องทำ = แนบข้อความ copyright + permission ไปกับสำเนา
- README ใน zip ไม่มีเงื่อนไขเพิ่ม (ไม่มี non-commercial) → ใช้ในเกมขายได้
- zip ตรวจเฉพาะ PNG/JSON/ข้อความ — แตกในโฟลเดอร์ว่างของตัวเอง ไม่รันสคริปต์ใดๆ
- เครดิตอยู่ 3 ที่ (ทั้งหมดถูกรวมใน build): `img/fx/tsubunova/LICENSE-TsubuNova` + `SOURCE-TsubuNova`, `src/third-party-notices.js` (export `THIRD_PARTY_NOTICES`), และ `THIRD-PARTY-NOTICES.md` ที่ root (root ไม่ถูกคัดลอกไป Pages → จึงมีสำเนาใน src/ กับ img/). เทสต์ยืนยันว่าสามที่เป็นข้อความเดียวกัน และอยู่ใน deploy allowlist
- **เกมยังไม่มีหน้าเครดิต** — ใส่เป็นไฟล์ที่ติดไปกับ build ตามที่ใบงานอนุญาต; ถ้าจะแสดงในเกม ต้องให้ Vera/Rae ออกแบบหน้าและข้อความ (`THIRD_PARTY_NOTICES` พร้อมให้ print)

## สิ่งที่ build
ไฟล์ที่ใช้ (เทียบด้วยตากับ `tsubunova-72-numbered.jpg` และชื่อใน `manifest.json`):

| ท่า | เลข | ไฟล์ต้นฉบับใน zip | ไฟล์ในเกม | ขนาด |
|---|---|---|---|---|
| บุญ — บัวรักษา | 1 | `moon-garden/Atlas.png` | `img/fx/tsubunova/lotus.webp` | 1,116,758 B (1.06 MiB) |
| กุมารทอง + ป้องกัน | 3 | `aether-dome/Atlas.png` | `img/fx/tsubunova/hexshield.webp` | 997,366 B |
| ยามา ผนึกน้ำแข็ง | 10 | `frost-prison/Atlas.png` | `img/fx/tsubunova/icecrystal.webp` | 688,106 B |

รวม 2.8 MB (2,802,230 B) · ทุกไฟล์ 2048×1024 = 32 เฟรม (8×4) เซลล์ 256 px, RGBA, WebP lossy · ลดจาก 64→32 เฟรม · ไม่ย้อมสี (สีต้นฉบับ)
(ใบงานเขียน "1 หรือ 6" — ลองทั้งคู่ใน battle จริง; #6 ออร์คิดมีหมอกขาวสีซีดจมใต้วงเขียวเดิม #1 อ่านเป็นดอกบัวชัดกว่าจึงเลือก #1)

Effect ที่ใส่ในแต่ละท่า (damage / MP / balance / timing ของเทิร์นไม่ถูกแตะ):
1. **บุญ — บัวรักษา** (`crew:boon` ฟื้นบารมี + skill `lotusSanctuary`): ดอกบัว+วงม่วงบานบนตัวที่ได้รับการรักษา (`ch×3`, 1.25 วิ) **แทน** ดอกไม้แบนเล็กและ aura วงกลมเขียวใหญ่เดิม (aura เดิมสว่างจนกลบบัว) · ยาและอาหารยังใช้ effect เดิมทั้งหมด
2. **กุมารทอง แสงทองคุ้มกาย**: ฟองหกเหลี่ยมปิดรอบทุกคนในทีมที่ได้โล่ ก่อนฝ่ามือเปิด 110 ms ซ้อนบนโดมทอง/โล่เดิมของ ultimate · **ท่าป้องกันทั่วไป** (ปุ่ม "ป้องกัน"): recipe ใหม่ `shield` ฟองเดียวกันรอบคนที่ตั้งรับ 0.7 วิ ตามตัวละครทุกเฟรม (ตัวละครเดินถอยเข้าแถวระหว่างท่า)
3. **ยามา ผนึกน้ำแข็ง**: กลุ่มผลึกโตจากเท้าศัตรูแล้วแตก (`ch×2.4`, 1.1 วิ) **แทน** กลุ่มผลึก procedural + ผลึกสูง 5 แท่งเดิม · ลด glow core/flash ลงเหลือ ~1/3 เพราะบวกทับกันจนขาวโพลน · วงน้ำเงิน พื้นน้ำแข็ง เศษน้ำแข็ง ประกาย กล้อง ยังเดิม

กลไก: `FLIP` table ใน `battle-fx-tex.js` (ไม่อยู่ใน `TEX_KEYS` → ไม่โดน idle prewarm/`warmAllFx`), ดึงไฟล์ครั้งเดียว 1.2 วิหลังเปิดสนาม (`FLIPBOOK_KEYS`), `flipbook()` ใน `battle-fx.js` ข้ามเงียบๆ ถ้าไฟล์ยังโหลดไม่เสร็จ (ไม่มี stand-in) และกลับไปใช้ effect เดิมเต็มรูป · **reduced motion** = เฟรมนิ่งเฟรมเดียวความเข้ม .7 เวลาเท่าเดิม · อุ่น atlas ด้วยการ decode หนึ่งครั้งหลังโหลด · ตัวลดความละเอียดของ T2 (`E.res`) ทำงานต่อได้เหมือนเดิม (เป็น sprite เดียวต่อเป้า)

## ไฟล์ที่แตะ
- ใหม่: `img/fx/tsubunova/{lotus,hexshield,icecrystal}.webp`, `LICENSE-TsubuNova`, `SOURCE-TsubuNova` · `THIRD-PARTY-NOTICES.md` · `src/third-party-notices.js` · `scripts/tsubunova-convert.py` · `tests/fx1-tsubunova.test.mjs`
- แก้: `src/battle-fx-tex.js` (FLIP, texCell เฟรม flipbook, warmFlip) · `src/battle-fx.js` (flipbook(), R.heal/R.ice/R.shield, kumanthong ใน playSpecial, preload, `cell` เป็นฟังก์ชันได้) · `src/battle-fx-map.js` (recipe `shield`) · `src/ui.js` (flag lotus, เรียก shield ตอน defend, `live` rect ให้เป้าฮีล)
- เทสต์เดิม 3 ไฟล์ที่ปักสตริง/stub ไว้ปรับให้รับอาร์กิวเมนต์ใหม่ (ไม่ได้ลดเกณฑ์): `30b.test.mjs`, `m2-battle-fx.test.mjs` (รับคีย์ FLIP), `r2-battle-fx.test.mjs` (stub `texCell`)
- commit: `16432eff` (assets+notice) · `2d65a8db` (engine) · `60b77808` (tests)
- ไม่ได้ bump cache id (งาน CB1)

## วิธีรัน/ทดสอบเอง
```
cd /Users/agapae/agapae-work/.toby-worktrees/fx1-tsubunova
python3 scripts/serve-nocache.py 8981        # เปิดแท็บ http://127.0.0.1:8981/index.html (ผมปิดตัวของผมแล้ว)
node --test tests/*.test.mjs
```
ในเกม (1280×720 เป็นหลัก):
- **ผนึกน้ำแข็ง**: ต้องปลดล็อกน้ำแข็ง → เปิดฉากรบ → พลัง → ผนึกน้ำแข็ง → เลือกศัตรู → หลังภาพคั่น ผลึกโตจากเท้าศัตรูแล้วแตก
- **บัวรักษา**: ทีมมีบุญ ให้ยามาเสียบารมี → ถึงตาบุญ → พลัง → ฟื้นบารมี → เลือกตัวที่เจ็บ (หรือ skill บัวบุญคุ้มชีพ)
- **แสงทองคุ้มกาย**: ต้องมีตะเกียง + กุมารทองในช่อง → ในศึกที่ไม่ใช่พญายม (ฉาก "วิญญาณขัดขืน") อัญเชิญกุมารทอง → ตาของเขา → แสงทองคุ้มกาย
- **ป้องกัน**: กดป้องกัน ฟองหกเหลี่ยมโผล่รอบตัวละครครู่เดียว
- ย่อหน้าต่าง/มือถือ 390×844 ตรวจ ice แล้ว effect อยู่บนศัตรู
- reduced motion: เปิด "ลดการเคลื่อนไหว" ของระบบ → effect เหลือเฟรมนิ่งจางๆ

## ผลเทสต์ (หลังแก้ครั้งสุดท้าย, `node --test tests/*.test.mjs` รอบเต็ม)
`tests 3354 · pass 3354 · fail 0 · cancelled 0 · skipped 0 · duration 347.9 s` — รวม `emoji-win10.test.mjs` ผ่าน และ `fx1-tsubunova.test.mjs` 7 ข้อใหม่ (ไฟล์มี/มี alpha/ขนาด 256 px/≤1.2 MB, ไม่อยู่ใน TEX_KEYS, key ผูกถูก, recipe `shield` ลงทะเบียนครบ, ฮีลที่ไม่ใช่บุญยังใช้ของเดิม, ข้อความ MIT ตรงกัน 3 ที่, ไฟล์อยู่ใน deploy allowlist)
รอบแรกก่อนปรับเทสต์ที่ปักสตริง: 4 ข้อล้ม (30B-9, m2 ×2, r2 ice/hypno) — สาเหตุคือ signature/stub เปลี่ยน ไม่ใช่พฤติกรรมพัง; แก้แล้วผ่าน

## ตัวเลขเฟรม (headless Chromium 1280×720, rAF delta; ก่อน = บล็อกไฟล์ flipbook = effect เดิม)
| ท่า | ก่อน avg / p95 | หลัง avg / p95 | งานของ engine ต่อเฟรม ก่อน → หลัง |
|---|---|---|---|
| ice | 17.0 / 18.9 ms | 17.3 / 18.9 ms | 0.51 → 0.49 ms |
| lotus | 16.7 / 19.1 ms | 17.1 / 20.1 ms | 0.34 → 0.32 ms |
| defend (3 รอบ) | 17.3–18.6 / 19.1–21.5 | 17.3–17.8 / 19.2–26.9 | ~0.1 → ~0.1 ms |
frame เดี่ยวที่ยาว 50–85 ms ขึ้นทั้งก่อนและหลัง (ตอนเปิดภาพคั่น/กล้อง ไม่ใช่ effect) · defend รอบแรกๆ มี p95 25–32 ms จนแก้ (อ่านตำแหน่งตัวละครทุก ~48 ms แทนทุกเฟรม + decode atlas ล่วงหน้า) · ขนาดไฟล์รวม 2.8 MB ดึงครั้งเดียวต่อเซสชัน

## ภาพหลักฐาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fx1-tsubunova/`
- `1-ice-seal-before-after-1280.jpg` · `2-boon-lotus-before-after-1280.jpg` · `3-golden-aegis-before-after-1280.jpg` · `4-guard-before-after-1280.jpg` (แถวบน = เดิม แถวล่าง = ใหม่ พร้อม ms)
- `5-ice-seal-390x844.jpg` · `6-ice-seal-reduced-motion.jpg` · `full-*-after-1280x720.jpg` · `0-source-sheets-contact.png` (เฟรมตัวอย่างของ 4 ชีตที่เทียบ) · `perf-frame-times.txt`
- เป็นภาพนิ่งเรียงเวลา (ไม่ใช่คลิป) จากการเล่นจริงในหน้าเกม

## สิ่งที่ต้องบอกตรงๆ / ยังไม่ได้ยืนยัน
- **ผนึกน้ำแข็ง**: ผลึก TsubuNova นุ่ม ขาว และโปร่งกว่ากลุ่มผลึกแข็งเดิม ไม่ได้ดู "ดีกว่า" ชัดเจน — ผู้ตัดสินคือคุณเป้/Kittanate · ครอบตัวศัตรูไว้เกือบมิดพอๆ กับของเดิม แต่เลขดาเมจยังอยู่เหนือชัดเจน
- **แสงทองคุ้มกาย**: ฟองหกเหลี่ยมเห็นชัดเฉพาะกับเพื่อนร่วมทีมที่ห่างจากกุมารทอง (ฟองสีฟ้า) บนฉากที่โดมทอง+โล่เดิมของ ultimate สว่างมาก ผลต่างจากเดิมจึงเบากว่าอีกสองท่า
- วัดเฟรมด้วย headless Chromium เครื่องเดียว รอบเดียว/ท่า (defend 3 รอบ) — ไม่ได้วัดบน GPU การ์ดเก่าหรือ Steam build; p95 มีสัญญาณรบกวน ±5 ms
- ไม่ได้ทดสอบบนจอจริงของ iOS/Android; 390×844 ตรวจเฉพาะ ice
- ไม่ได้ทดสอบฮีลที่มีหลายเป้าพร้อมกัน (ฮีลทั้งทีม) ด้วยตา — โค้ดวนตามเป้าเหมือนเดิม
- ไม่ได้ทดสอบท่าบัวบุญคุ้มชีพ (`lotusSanctuary`) ในเกมจริง (ไม่ได้ปลดล็อกในฉากทดสอบ) — มีเทสต์ยืนยันว่าส่ง flag แต่ยังไม่เห็นด้วยตา; `crew:boon` เห็นด้วยตาแล้ว
- ฮีลของยามาเองที่มาจากกุมารทอง (guard) ใช้ `heal` เดิมสีเขียว ไม่ใช่ลาย lotus (ตั้งใจ: lotus เฉพาะพลังของบุญ)

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มี (ใช้ asset สำเร็จรูป). ถ้า Kittanate อยากวาดทับ: ไฟล์ชื่อเดิม `img/fx/tsubunova/{lotus,hexshield,icecrystal}.webp` · 2048×1024 · 8 คอลัมน์×4 แถว = 32 เฟรม · เซลล์ 256×256 มี gutter โปร่งใส 2 px รอบเซลล์ · พื้นหลังโปร่งใส straight alpha · ศูนย์กลางลำตัว/ฐานตามเดิม (lotus ฐานที่ ~70% ความสูงเซลล์, hexshield กลางที่ ~52%, icecrystal ฐานที่ ~76%)

## สิ่งที่ยังไม่ทำ
- ไม่ push branch / ไม่ merge (Dale)
- ไม่ขยายไปท่าอื่นใน fx-map (ผนึกพื้น, สะกดจิต, ฯลฯ) — รอคุณเป้ดูใน 3 ท่านี้ก่อน
- หน้าเครดิตในเกม (รอ Vera/Rae) · ไม่ bump cache id (CB1)
