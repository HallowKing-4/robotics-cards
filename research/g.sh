#!/bin/bash
cd /workspace/robotics-cards/research/texts
f=$1; shift; echo "#### $f :: $*"; grep -i -h -o -E ".{0,100}($*).{0,130}" $f.txt | head -${N:-6}
