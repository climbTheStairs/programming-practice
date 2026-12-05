#!/bin/sh
sort | uniq -c | sort -rn | awk -vr=1 'NR<=3 {r*=$2} END {print r}'
