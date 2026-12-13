#!/bin/bash
cd "/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge6"
L=run-all.log; : > $L
for s in col10-heavy col10-ko col6-group col3-heavy col3-ko col5-group practice-ko phantom-group phantom-ko lupin-heavy zboss-cyber-ko zboss-cyber-group; do
  echo "##### $s" >> $L; python3 m6-ingame-evidence.py $s >> $L 2>&1
done
for s in yomathat-th zboss-cyber zboss-asia; do echo "##### FA2d $s" >> $L; TAG=main python3 m6-fa2d-evidence.py $s >> $L 2>&1; done
echo "##### idle facing" >> $L; python3 m6-idle-facing.py >> $L 2>&1
echo ALLDONE >> $L
