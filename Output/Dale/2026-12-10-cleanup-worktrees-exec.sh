#!/bin/bash
# ลบ worktree กลุ่ม "ลบ" ตาม 2026-12-10-cleanup-worktrees.md (ยังไม่ได้รัน — รอสิทธิ์)
# รัน: bash <ไฟล์นี้>  · ข้าม PF2 (20261209T224551Z-dcdc585a) เสมอ · ตัวที่ dirty นอกรายการ FORCE จะถูกข้าม
cd /Users/agapae/agapae-work/AVEGEE
LIST="/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/2026-12-10-cleanup-worktrees-delete-list.tsv"
FORCE=" 20261209T170216Z-325df854 z1-v5 2026-11-01-art-w4 2026-11-01-cave12-audit 2026-11-02-onboard-preview "
tail -n +2 "$LIST" | while IFS=$'\t' read -r n p b kb d u anc ah cp lc tip; do
  [ "$n" = "20261209T224551Z-dcdc585a" ] && { echo "SKIP PF2"; continue; }
  case "$FORCE" in *" $n "*) fl="--force";; *) fl=""; [ -n "$(git -C "$p" status --porcelain 2>/dev/null)" ] && { echo "DIRTY $n (skip)"; continue; };; esac
  if git worktree remove $fl "$p"; then
    [ "$b" != "(detached)" ] && git branch -D "${b#refs/heads/}" >/dev/null 2>&1 || true
    echo "removed $n"
  else echo "FAIL $n"; fi
done
