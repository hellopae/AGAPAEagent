# CB1 — bump cache id รวบยอดก่อนเปิด Pages deploy (Dale, 18 ธ.ค. 2569)

repo AVEGEE: main `da7a7298` -> **`8457ec7b`** (fast-forward, push แล้ว) · preview 8942 ย้ายไป `8457ec7b` แล้ว
**ไม่ได้เปิด/trigger Pages deploy** (workflow เป็น workflow_dispatch อย่างเดียว, `gh run list` ไม่มีรอบใหม่)

## 1. commit deploy ล่าสุดที่ขึ้นเว็บจริง
- `430dd00e` (PG-S2, Deploy Pages run 49375004806, 14 ธ.ค. 2569 19:38Z) คือ run `success` ล่าสุด
- ทุก run หลังจากนั้น (PF5, TR404, CT1 ฯลฯ ถึง 17 ธ.ค.) ผลเป็น `failure` = ไม่เคยขึ้นเว็บ
  ดังนั้นเกณฑ์ "ต้อง bump" = ไฟล์ที่ เนื้อหาเปลี่ยนตั้งแต่ `430dd00e` แต่ id ที่เบราว์เซอร์จะขอ **ยังเท่ากับ id ของ `430dd00e`**
  (ไฟล์ที่ถูก bump ไปแล้วระหว่างทาง เช่น art.js / game.js / scene.js / preload.js ฯลฯ id ต่างจากของเว็บจริงอยู่แล้ว ไม่ต้องแตะ)
- วิธีหา: สคริปต์เทียบ URL ที่เบราว์เซอร์ขอจริง (import-map value / script entry / import ใน src / Worker) ที่ `430dd00e` กับ `da7a7298` ไฟล์ไหนชุด URL ทับกัน = ค้าง

## 2. ไฟล์ที่ bump (ต่อท้าย `-cb1` ทุก alias ใน import-map + entry script + link)
| ไฟล์ | เหตุผล (งานที่แก้หลัง 430dd00e) |
|---|---|
| battle-fx.js | FX1/FX2a/FX2b flipbook, FXO1, T2b, PT1 |
| battle-fx-map.js | FX1, T2, T3 BT3+BT4 |
| battle-fx-tex.js | FX1, FX2a, FX2b, T2 |
| battle-camera.js | RM1 (camera.motion/reduced/enabled) |
| battle-turn-step.js | T3 BT2+BT5 |
| ui.js (import-map ทุก alias + `<script src=src/ui.js?v=>` entry) | LT1, FXO1, T2b, FX2a, T1, T4 ฯลฯ (id ต่างจากของเว็บจริงอยู่แล้ว แต่ใบงานระบุให้ bump รวม จึง bump ด้วย) |
| yama-sword.js | T3 BT2+BT5 |
| team-hud.js | T1 (วงเลือด HUD) |
| cases.js, data.js, diagnosis-ui.js, i18n.js, lamp.js, quest-cases.js, weapons.js | T4 (ไอคอนบัวเป็นภาพ ไม่ใช้ Emoji 12+) |
| minigames/lan.js, lokan.js, training/host.js, training/mirror.js, training/targets.js | T4 (เหมือนกัน) |
| battle-turns.css (`<link>` ใน index.html) | T3 BT3+BT4 |
| fetch `img/manifest.json?v=...-cb1` ใน art.js | ไฟล์ manifest เปลี่ยนใน F4C (`fc58186f`) แต่สตริง id ใน art.js ไม่เคยเปลี่ยน |

รวม 20 โมดูล JS + 1 CSS + 1 สตริง fetch = index.html 31 บรรทัด (alias ซ้ำของ data/weapons/yama-sword/battle-fx*/battle-camera/turn-step ฯลฯ) + src/art.js 1 บรรทัด

เช็คแล้วไม่ต้อง bump:
- ไฟล์ที่ id ต่างจากของเว็บจริงอยู่แล้ว (รายการเต็มจากสคริปต์: art, asset-preload, game, scene, preload, combat-sprites ฯลฯ รวม ~45 ไฟล์), CSS menu-ui / training / team-hud (id ต่างแล้ว), `img/preload-catalog.json` (CATALOG_VERSION เปลี่ยนแล้ว), `img/combat-animation-v1/manifest.json` (id มี hash ของไฟล์ ตรงกับไฟล์ปัจจุบัน)
- ไฟล์ใหม่ชื่อไม่ซ้ำ (A) 103 ไฟล์ — ไม่มี cache เก่า
- `src/minigames/krata.js`: เนื้อหาเปลี่ยน (T4) แต่ไม่มีโมดูลไหนโหลดมัน (dead module) จึงไม่มี id ให้ bump

## 3. เทสต์
- `tests/cb1-cache-bump.test.mjs` (ใหม่): ล็อกว่า 20 โมดูลทุก alias + entry ui.js + battle-turns.css + fetch manifest ใน art.js ต้องลงท้าย `-cb1` และใช้ id เดียวกันต่อไฟล์
- ผ่อน regex `$` เป็น `(?:-cb1)?$` ใน 8 เทสต์เดิม (fn1-border, sd5, tv5-r1c, tv6-p, tv6-p2, tv6-v, tv6-w, tw2-enemy-walk-vertical) — เทสต์ tv5-r1c/tv6-p/tv6-v/tv6-w/fn1-border/tw2 ตามโน้ต PLAN + sd5/tv6-p2 ที่ตกเพิ่ม
  (เทสต์เดิมตรวจ "รูปร่าง id" ต่อไป การตรวจว่า "ลืม bump" อยู่ที่เทสต์ cb1 ใหม่)
- เทสต์เต็ม `node --test tests/*.test.mjs` = **3390 / 3390 ผ่าน, fail 0** (รอบแรกหลัง bump ก่อนแก้เทสต์ตก 8 ข้อตามคาด)
- ลองถอย id: ถอย `battle-fx-map` -cb1 -> cb1 test ตก ("./src/battle-fx-map.js ... ends with -cb1") · ถอย `battle-turns.css` -> ตก · ถอย fetch manifest ใน art.js -> ตก (กู้คืนทุกอย่างแล้ว ก่อนรันเต็ม)

## 4. เปิดเกม (พอร์ต 8931 ด้วย `scripts/serve-nocache.py`, Chromium/Playwright 1280x800, ปิดเซิร์ฟเวอร์แล้ว)
- เริ่มเกมใหม่ -> เข้าฉากต่อสู้วิญญาณ (th/pol) -> โจมตี 4 รอบ: ฉากต่อสู้ขึ้นครบ (ภาพ `battle.png` ใน scratchpad ตรวจด้วยตา)
- ทุก request 4xx/5xx/requestfailed = **0**, pageerror = **0**, ไม่มี error import
- โมดูล `-cb1` ที่เบราว์เซอร์ขอจริงและได้ 200: 14 ไฟล์ในเซสชัน (battle-camera, battle-fx, battle-fx-map, battle-turns.css, data, diagnosis-ui, i18n, lamp, training/host, training/mirror, team-hud, ui, weapons, yama-sword) — ที่เหลือ (lan/lokan/targets/cases/quest-cases/battle-fx-tex/battle-turn-step) โหลดเมื่อเข้าฉากนั้น ไม่ได้เข้าในรอบนี้ แต่ผ่านการตรวจ import-map ในเทสต์
- warning อย่างเดียวคือ Canvas2D willReadFrequently (เดิมมีอยู่)

## ยังไม่ได้ยืนยัน
- ยังไม่ได้ deploy จริง จึงไม่ได้ทดสอบบน URL เว็บจริง และไม่ได้ลองกับเบราว์เซอร์ที่มี cache เก่าของ `430dd00e` จริง
- ภาพที่ **แก้ทับชื่อเดิม** (M, 36 ไฟล์ เช่น hero-yama-profile.webp, zone-boss-*, kuman-thong*, battle-lupin) โหลดโดยไม่มี `?v=` ในโค้ด จึงไม่มี id ให้ bump ตามขอบเขตใบงาน — ผู้เล่นที่มี cache เก่าอาจเห็นภาพเดิมจนกว่า cache หมดอายุ (GitHub Pages max-age ~10 นาที) ถ้าต้องการให้ชัวร์ต้องมีใบงานแยก (เปลี่ยนชื่อไฟล์หรือเพิ่ม ?v= ที่จุดโหลดภาพ)
- เข้าฉากต่อสู้แค่ 1 ฉากในโซน 1 (th) ไม่ได้ไล่ทุกโซน/ทุก effect
- เทสต์เต็มรันบนเครื่องนี้ครั้งเดียวหลังแก้ (รอบแรกตก 8 ข้อที่ล็อก id ตามคาด)

## ย้อนกลับ
- `git revert 8457ec7b` ใน AVEGEE แล้ว push (กลับเป็น id เดิม ไม่แตะโค้ดเกม) และ `git -C /Users/agapae/agapae-work/.preview/main checkout --detach origin/main`
- commit เดียว แก้แค่ index.html (id), src/art.js (1 สตริง id), tests/
