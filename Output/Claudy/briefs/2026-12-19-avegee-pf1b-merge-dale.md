# ใบงาน Dale — merge PF1b (รูปโปรไฟล์ยามา 4 โซน on-model) เข้า AVEGEE main · 19 ธ.ค. 2569

## ที่มา
คุณเป้ดูภาพเทียบแล้ว 19 ธ.ค.: "Profile ดูโอเคแล้วครับ" (ภาพ `Output/Review/pf1b/compare.jpg`)
หมายเหตุ: โซน 1 ยอดชฎาจะถูกแก้อีกรอบใน PF1c (Codex คิวถัดไป) แล้วค่อย merge แยก — รอบนี้ merge PF1b ทั้ง 4 โซนได้เลย

## งาน
- repo `/Users/agapae/agapae-work/AVEGEE/` · branch `codex/20261219T093748Z-cca660dc` (commit 33c7560a) · worktree `/Users/agapae/agapae-work/.codex-worktrees/20261219T093748Z-cca660dc`
- diff ที่คาด: ทับ 4 ไฟล์ `img/hero-yama-profile.webp` `img/Asia/hero-yama-asia-profile.webp` `img/West/hero-yama-west-profile.webp` `img/CyberHell/hero-yama-cyberhell-profile.webp` + เพิ่ม `art-src/yama-profile-pf1b/` + `docs/art-reviews/2026-12-19-pf1b/`
- ตรวจ: diff ไม่แตะ `src/` `tests/` `index.html` · 4 ไฟล์ 512×512 WebP · ถ้าเกมใช้ version query/cache-bust ของรูปโปรไฟล์ ให้ bump ตามแบบเดิมเพื่อไม่ให้เบราว์เซอร์ใช้รูปเก่า
- merge เข้า main (ระวัง main checkout อาจมีงานค้างของ Codex app — ดู `git status` ก่อน ถ้าไม่สะอาดให้ทำใน worktree แยกแล้ว fast-forward/merge) · รันเทสต์ทั้งชุด · push main
- ไม่ต้อง deploy Pages (ตรวจบนเครื่อง 8942)

## เกณฑ์รับงาน
1. main มี 4 ไฟล์ใหม่ เทสต์เขียวเท่าเดิม push แล้ว
2. รายงาน: commit merge, ผลเทสต์, cache-bust ที่ทำ (ถ้ามี)
