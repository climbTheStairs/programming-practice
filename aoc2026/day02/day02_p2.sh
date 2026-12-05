#!/bin/sh
tr roygbv 61-5 | fold -w1 | sort -rn |
awk '{r+=$1+($1<=p)*6-p; p=$1} END {print r}'
