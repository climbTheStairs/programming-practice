#!/bin/sh
awk -vRS= -vOFS=+ '{$1=$1}1' | bc | sort -rn | sed 3q | paste -sd+ | bc
