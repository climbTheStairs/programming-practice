#!/bin/sh
sort | uniq -c | sort -n | awk -vr=1 'NR<=3 {r*=$2} END {print r}'
