#!/bin/bash
# Functions, tables and certificates that others made, read as data. None of their programs is run.
F=/home/claude/agents/join/work/family L=/home/claude/lab w=/home/claude/agents/join/work/outside
mkdir -p $w && cd $w || exit 2
one() { # NAME RULE CODE TABLE CERTIFICATE
  grep -v '^#' "$2" | sed 's/^buggy-pair/pair/' > r.txt; rm -f p.sf01 r.ft01
  $F rule --rule r.txt --policy r.ft01 > /dev/null; cmp -s r.ft01 "$4" && t="same table" || t="OTHER TABLE"
  $F check --rule r.txt "$3" --proof p.sf01 > out; s=$?
  if [ -f "$5" ]; then cmp -s p.sf01 "$5" && c="same certificate" || c="OTHER CERTIFICATE"; else c="there is no certificate"; fi
  $F check --rule "$4" "$3" > out2; [ $? = $s ] && u="the table as a rule: the same" || u="THE TABLE AS A RULE: DIFFERENT"
  echo "$1: status $s, $t, $c, $u. $(tail -1 out)"; }
for d in $L/fold/Foldsmith/out/*/; do n=$(basename $d); [ $n = bundle ] || one $n $L/fold/Foldsmith/specs/$n.spec $d$n.bin $d$n.ft01 $d$n.sf01; done
for n in ridge_scan ridge_buggy beacon_scan lead_scan; do k=$L/fram/Fram/kernels/$n; one $n $k.spec $k.bin $k.ft01 none; done
$F check 'pressure: u32 <= 25' $L/fram/Fram/kernels/hull_limit.bin | tail -1
$F check 'ns: u32 <= 7812500' $L/tern/Tern/budget.bin | tail -1
$F check 'ns: u32 <= 7812501' $L/tern/Tern/budget.bin | sed -n '/^Splendida/,/^Canary/p'
