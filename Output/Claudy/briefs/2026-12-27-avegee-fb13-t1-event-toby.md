# FB13-T1 — event ปีศาจบุกชายแดน + ไฟไหม้อาคาร (Toby)
อ่าน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-27-avegee-fb13/briefs-common.md` ก่อน · worktree `~/agapae-work/.toby-worktrees/fb13` branch `claude/fb13` จาก `claude/en2` 4b647b47 (Codex กำลังแก้ openTrial/interrogation-ui/boss-court-view ใน branch อื่น เลี่ยงไฟล์และช่วงนั้น)

| รหัส | ทำ | จุดเริ่มดู |
|---|---|---|
| EV1a | กองทัพยืนเรียง 2 แถวซ้าย/ขวาของลานตามเส้นใน e5 หันหน้าเข้าหายามา ยืนนิ่ง (หายใจอยู่กับที่ได้ ไม่เดินไปมา) บอสคงจุดเดิม ไม่ซ้อนกัน/ไม่ทับสิ่งกีดขวาง · ใช้กติกาเดียวกันทุกโซน | `src/breach-approach.js` (breachCrowdActors, swayPose), `src/frontier.js:577` |
| EV1b | แสง/เงา 2A ลงบนปีศาจและบอสเท่ากับยามา นิรา กวนอู | `courtyardLight`/`lightActor` ใน frontier.js |
| EV2 | ออกจากประตูแล้วขึ้นฉากคุยเลย ยามาไม่เด้งตำแหน่ง ทุกโซน · ฉากคุยจบแล้ว: เปิดหน้าจัดทีมเหมือนเดิม และถ้าปิดหน้าจัดทีม ต้องเดินไปหาบอสเพื่อเริ่มใหม่ได้ (ไม่เล่นบทซ้ำ) | `openFrontier`/`openFrontierWalk` ui.js:4617, 4742 |
| BT1 | อากุระมีตัวเดียว หาว่าตัวที่ 2 (กำลังใจ 148 = 1/4 ของ 592) มาจากไหน แล้วตรวจบอสชายแดนอีก 3 โซน · ถ้าค่าความยากเคยนับตัวที่ 2 ให้คงความยากใกล้เดิมและรายงานตัวเลข | `prepareEncounter` game.js:1002 |
| EV3 | ศึกชายแดนทุกระลอกและฉากคุยหลังชนะ (e12–e14) ใช้พื้นหลังลานประตูชายแดนของโซนนั้น ไม่ใช่แท่นตัดสิน/แผนที่เมือง (ตอนนี้ `battle-background.js:39` ทำเฉพาะโซน 1) · ถ้าโซนไหนไม่มีภาพศึกชายแดน ใช้ภาพลานชายแดนของโซนนั้นและรายงานว่าต้องวาดไหม | `src/battle-background.js`, `src/talk-stage.js` |
| EV4 | จบฉากปล่อยตัว → ยามาอยู่ที่ลานประตูชายแดน ไม่ใช่แท่น ทุกโซน (queueBossJustice ย้ายผู้เล่นไป throne และ releaseBoss ไม่ย้ายกลับ) · แจ้งเตือน/เนื้อเรื่องที่ต่อท้ายต้องยังขึ้นครบ | `src/boss-justice.js` |
| BD1 | อาคารไฟไหม้: เข้าไม่ได้ ไม่มีปุ่ม "เข้าไป" ขึ้นข้อความ "ไฟไหม้อยู่ ให้คนงานซ่อมก่อน" / "On fire. Have the workers repair it first." · ถ้าอยู่ในห้องตอนไฟไหม้ให้เล่นต่อได้จนออก · ทางดับไฟ/ซ่อมที่ต้องใช้ใน event ต้องไม่ถูกปิด | scene.js `stationFire`, game.js `burnDown` |
| BD2 | คนงานซ่อมครบเวลา = เสร็จทันที ไม่รอทัณฑ์ ลบข้อความ "รอทัณฑ์ตรวจรับ" ทุกที่ · เซฟที่ค้างรอตรวจ → เสร็จเลย · งานก่อสร้างใหม่คงเดิม | game.js:2720, 6552, 6572 · scene.js:1257 |
| TX1–TX5 | ตาม owner-comments | `src/z2-events-text.js:137–170`, `z2-events.js:137`, `story.js:102`, `z2b-guanyin.js:44` |

อังกฤษ: e6 "Sir, the demons will probably attack in several waves. Please get the team ready before you go in." · e7 "Understood." · e12 หัวเรื่อง "I Accept Defeat" · e13 "I accept my punishment. I ask only one thing: let no one bind me. I'll walk to the dais myself." · e20 หัวเรื่อง "Set Free", "He walks out through the gate without looking back." · ที่ตัดออกให้ตัดอังกฤษด้วย

ไม่แก้: e16, e18, e19 · ภาพใหม่ (AR1, AR2, CS1) กับหน้าจัดทีม (UI1) อยู่ใบอื่น
เกณฑ์รับ: เล่น event โซน 2 ตั้งแต่ออกจากประตูถึงกลับมาที่ประตู 1 รอบเต็ม มีภาพทุกขั้น + ตารางผลตรวจโซน 1, 3, 4 ทุกข้อที่เขียนว่า "ทุกโซน"
