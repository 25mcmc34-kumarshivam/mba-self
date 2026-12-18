#!/usr/bin/env bash
# usage: go.sh gen_module TopicNN_Slug   -> build + QA; marks the checklist only on a fresh PASS
cd "$(dirname "$0")"
out=$(PYTHONIOENCODING=utf-8 python run_topic.py "$1" 2>&1)
echo "$out" | grep -E "PASS|FAIL|GEN|SIM|Error|error" | cut -c1-220
if echo "$out" | grep -q "^$2: PASS"; then python mark.py "$2"; else echo "NOT MARKED"; fi
