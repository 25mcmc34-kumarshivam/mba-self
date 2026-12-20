#!/bin/sh
# usage: ship_lr.sh <topic no> <notes file> <topic name>   (report, checklist, commit, push)
cd "$(dirname "$0")/.." && PYTHONIOENCODING=utf-8 python _tools/mark_lr.py "$1" "$2" && git add -A 2>/dev/null && git commit -qm "Add 2024 Slot 1 Logical Reasoning Topic $1: $3 set" && git push -q origin main; git status -sb | head -3; git log -1 --format='%h %s'
