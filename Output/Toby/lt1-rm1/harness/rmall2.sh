#!/bin/zsh
phase=$1; port=$2
cd "$(dirname $0)"
for m in normal reduced_runtime back_to_normal camoff_runtime; do
  NOCAST=1 OUT=../data PORT=$port python3 rm.py $port $phase 390 844 $m > ../data/rmlog-$m-$phase-nocast.txt 2>&1
done
touch ../data/rmdone2-$phase
