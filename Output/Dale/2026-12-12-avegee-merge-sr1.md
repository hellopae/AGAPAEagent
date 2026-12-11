# Build note: AVEGEE merge SR1 (วิญญาณเก่า → สไตล์ใหม่)

12 ธ.ค. 2569 · Dale · ใบงาน `Output/Claudy/briefs/2026-12-12-avegee-merge-sr1.md`

## ผล: PASS (ข้อ 1–8)

- merge commit: `1e5c7a68` ("SR1: merge Codex 20261211T172314Z-ce306aea ...") เข้า `main` ต่อจาก `20730568` ไม่มีไฟล์ชน
- push `main` แล้ว (`20730568..1e5c7a68`) ไม่ force · ไม่รอ Pages
- repo: `/Users/agapae/agapae-work/AVEGEE`

## สิ่งที่เปลี่ยน
- nurse (`soul-nurse`), deva/ขอทานในวัด (`soul-deva`), spirit7 ใช้ไฟล์ `-v2` ใหม่ (`img/soul-nurse-v2.webp`, `soul-deva-v2.webp`, `spirit7-v2.webp`)
- cutscene deva th ใช้ `deva-intro-th-beggar-v3.webp` · cutscene เข้าเมืองปัจฉิมใช้ `z3-events/cut-arrive-west-v2.webp`
- `src/regional-spirits.js` เพิ่ม `DEDICATED_SPIRIT_ART` เป็นแหล่งเดียวของ 3 คีย์นี้ · `art.js` เลือกภาพจากตารางนี้และ alias ของโซนแบบ static จึงใช้ได้ก่อน manifest โหลด
- ภาพเก่าเอาออกจาก preload catalog (`make-preload-catalog.mjs` ข้าม) แต่ไฟล์ยังอยู่ครบ

## ผลตรวจรายข้อ
1. รีวิวโค้ด: ผ่าน
   - คีย์เก่า (`spirit1..10`, `soul-*`, `spirit-*`, มี/ไม่มี suffix โซน) ไปภาพชุดโซนผ่าน `SPIRIT_ALIASES` ที่สร้างตอนโหลดโมดูล ไม่ต้องรอ manifest · ตรวจ alias 124 รายการ ทั้ง 4 โซน ไฟล์อยู่จริงครบ 0 หาย
   - nurse/deva/spirit7 → `-v2` ทุกโซน (หน้าสอบสวน, ศาล, fallback `onerror`, การ์ด event, arena)
   - เซฟเก่า: ไม่มีการเปลี่ยน schema/key ที่เซฟเก็บ (`sp` เดิมยัง resolve ได้)
   - ข้อสังเกตเล็ก (ไม่แก้): alias ของ `art.js` ไม่เช็คว่าไฟล์อยู่ใน manifest แล้ว (เดิมเช็ค) — ตรวจแล้วไฟล์อยู่ครบทุก alias จึงไม่มีผล
2. ไฟล์ภาพเก่าอยู่ครบ ไม่มีไฟล์ถูกลบใน diff (`git diff --diff-filter=D` ว่าง)
3. merge `--no-ff` สำเร็จ ไม่ชน
4. เทสต์ชุดเต็ม: `node --test --test-concurrency=4 tests/*.test.mjs` → tests 2937, pass 2937, **fail 0**, cancelled 0 (776 วินาที ขณะ Codex รัน TW1c อยู่) · ไม่มีไฟล์หมดเวลา และเทสต์จับเวลางานก่อสร้างผ่าน — ที่ Codex เจอเป็นผลจากเครื่องโหลดหนัก
5. ตรวจในเกม (localhost:8942, Chromium headless 550x900, ไม่ได้ปิด PID 97260):
   - คดีพยาบาล (หน้าศาล): `img/soul-nurse-v2.webp`
   - คดีขอทานในวัด (devaMonk): `img/soul-deva-v2.webp`
   - การ์ด `nurse-ledger`: `img/soul-nurse-v2.webp` (ภาพโหลดจริง ดูด้วยตา)
   - เทวดาเผยร่าง th (`deva-th-praise` / `deva-th-warning`): `deva-intro-th-beggar-v3.webp` (1672px)
   - เข้าเมืองปัจฉิม (`z3-arrive`, `z3-clear`, notice `z3-cleared`): `cut-arrive-west-v2.webp`
   - ไม่มี pageerror
6. push `main` ตาม `docs/git-push-protocol.md` แล้ว
7. ลบ worktree + branch `codex/20261211T172314Z-ce306aea` ทั้ง local และ remote แล้ว · ไม่แตะ worktree อื่น (`037dee5b`, `cae8dafe`) และไม่ลบ branch TW1b `7ee6b365` (ไม่มีอยู่ใน local branch -a ตอนตรวจ)
   - หมายเหตุ: หลักฐานภาพใน `output/coordination/2026-12-12-sr1/` (gitignored) หายไปพร้อม worktree ตามกฎลบหลักฐานหลัง merge · ตารางตรวจ `docs/art-reviews/2026-12-12-sr1.md` อยู่ใน main

## ยังค้าง (ตามใบงาน ไม่ใช่ของงานนี้)
- SR1b: cutscene เข้าเมืองปัจฉิมที่วิญญาณ 2 ตัวหน้าเหมือนกัน

## วิธียืนยัน
- เปิดเกม → คดีพยาบาล/ขอทานในวัดต้องเห็นภาพ `-v2` · หรือ `git show 1e5c7a68 --stat`
- Pages: ยังไม่ได้ตรวจบน URL จริง (ใบงานสั่งไม่รอ Pages)

## วิธี rollback
```sh
cd /Users/agapae/agapae-work/AVEGEE
git revert -m 1 1e5c7a68   # แล้ว fetch + push ตามโปรโตคอล
```
ไฟล์ภาพเก่ายังอยู่ใน repo จึงย้อนได้ทันที
