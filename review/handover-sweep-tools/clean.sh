#!/bin/bash
# clean.sh deck : invisible text, template guide labels, doubled text -> /tmp/sweep/fixd/<name>.pptx
f=$1; b=$(basename $f .pptx); D=/tmp/sweep/fixd
python3 /tmp/sweep/invis.py $f $D/$b.1.pptx $D/$b.txt > $D/$b.log 2>&1
python3 /tmp/sweep/junk.py $D/$b.1.pptx $D/$b.2.pptx >> $D/$b.log 2>&1
python3 /tmp/sweep/dup.py $D/$b.2.pptx $D/$b.pptx $D/$b.txt >> $D/$b.log 2>&1
head -1 $D/$b.log; tail -1 $D/$b.log
