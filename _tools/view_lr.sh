#!/bin/sh
# usage: view_lr.sh <topic folder start> <prefix>: page sheets for checking
S=C:/Users/kumar/AppData/Local/Temp/claude/s/637254663510/scratchpad; rm -f $S/ar/z$2[0-9]*.png $S/ar/$2[0-9]*.png
python $S/sheet.py "$(ls ../MBA*Logical*\(1\)/$1*/*_60_Practice.pdf)" $2 4 100 && python $S/comb.py $2
