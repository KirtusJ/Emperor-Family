#!/bin/bash
# Everything, one after the other, into work/final.log. Build first: judges/build.sh
cd /home/claude/agents/join || exit 2
E=/home/claude/now/Emperor/languages/x86-64/fold/examples L=/home/claude/lab
cp tools/emperor.txt tools/splendida.txt judges/batch.txt work/ && /home/claude/now/Humboldt/humboldt make work/batch.txt || exit 2
{
for k in "threshold 2 1000000" "typing 1 0" "typing-proofs 1 0" "bodies 3 5000" "tables 3 200000" "proofs 3 100000" "certificates 3 100000" "inputs 3 50000"; do judges/compare.sh $k; done
judges/compare.sh mutants 1 100000 $E/pair-sysv.bin $E/pair-windows.bin $E/mask-sysv.bin $E/mask-windows.bin $E/lost-carry-sysv.bin $L/fold/Foldsmith/out/http_end/http_end.bin $L/fold/Foldsmith/out/kmp_aba/kmp_aba.bin $L/fram/Fram/kernels/ridge_buggy.bin
python3 -I judges/repositories.py > work/cases.file-repositories && judges/compare.sh file repositories
echo "== rules"; python3 -I judges/rules.py work/family 3 20000
echo "== contracts"; python3 -I judges/contracts.py work/family work/canary-alone
echo "== outside"; judges/outside.sh
echo "== tamper"; python3 -I judges/tamper.py work/archive 1 400
echo "== whole"; python3 -I judges/whole.py work/family 12 500 5
echo "== end"
} > work/final.log 2>&1
