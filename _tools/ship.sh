#!/bin/sh
# usage: ship.sh <topic no> <notes file> <commit text>   (report, checklist, commit, push)
cd "$(dirname "$0")/.." && PYTHONIOENCODING=utf-8 python _tools/mark_ar.py "$1" "$2" && git add -A && git commit -qm "$3" && git push -q origin main; git status -sb | head -3; git log -1 --format='%h %s'
