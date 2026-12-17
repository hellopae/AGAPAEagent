#!/bin/zsh
# usage: runall.sh phase port
phase=$1; port=$2
cd "$(dirname $0)"
for sz in "390 844" "1280 720"; do
  for what in ice seal scan skill team fire; do
    set -- ${=sz}
    OUT=../data PORT=$port python3 lt.py $port $phase $1 $2 $what > ../data/log-$what-$phase-$1.txt 2>&1
  done
done
echo finished > ../data/done-$phase
