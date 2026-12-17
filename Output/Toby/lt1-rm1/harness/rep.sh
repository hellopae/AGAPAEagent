#!/bin/zsh
# usage: rep.sh phase port what n
phase=$1; port=$2; what=$3; n=$4
cd "$(dirname $0)"
for i in $(seq 1 $n); do
  for sz in "390 844" "1280 720"; do
    set -- ${=sz}
    OUT=../data/rep PORT=$port python3 lt.py $port ${phase}$i $1 $2 $what > ../data/rep/log-$what-${phase}$i-$1.txt 2>&1
  done
done
touch ../data/rep/done-$what-$phase
