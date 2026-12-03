#!/usr/bin/env bash
# ส่งงานให้ Dot / อ่านผล ผ่านกล่องรับงาน GitHub (hellopae/agapae-dot-inbox) · ดู scripts/DOT-AGENT.md
#   scripts/dot-task.sh send "<ชื่อเรื่อง>" <ไฟล์เนื้อหา.md>   เปิด Issue ใหม่ป้าย dot-task
#   scripts/dot-task.sh status                               รายการงานที่เปิดอยู่ + ปิดล่าสุด
#   scripts/dot-task.sh read <เลข Issue>                       อ่าน Issue + ความเห็นของ Dot
set -euo pipefail
R=hellopae/agapae-dot-inbox
case "${1:-}" in
  send)   gh issue create -R "$R" --label dot-task --title "$2" --body-file "$3" ;;
  status) echo "== เปิดอยู่"; gh issue list -R "$R" --state open --limit 30
          echo "== ปิดล่าสุด"; gh issue list -R "$R" --state closed --limit 10 ;;
  read)   gh issue view "$2" -R "$R" --comments ;;
  *) sed -n 2,5p "$0"; exit 1 ;;
esac
