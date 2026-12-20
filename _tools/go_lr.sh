#!/bin/sh
# usage: go_lr.sh <gen module> <TopicNN> <prefix>: check, build with QA, render
export PYTHONIOENCODING=utf-8; python lrcheck.py $1 2>&1 | tail -25 && python lrcheck.py $1 >/dev/null 2>&1 && python run_lr.py $1 2>&1 | tail -25 && sh view_lr.sh $2 $3
