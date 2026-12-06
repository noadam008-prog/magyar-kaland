#!/bin/bash
W=/tmp/claude-0/s/686979106278/scratchpad/w; OUT=$1; LIST=$2; mkdir -p $OUT
one() { cd $W; WAIT=2500 timeout 600 node epall.js $OUT "${1#*|}" "${1%%|*}_" ; }
export -f one; export W OUT
cat $LIST | xargs -P 4 -I{} bash -c 'one "$1"' _ {} > $OUT/results.txt 2>&1
echo ALLDONE
