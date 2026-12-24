#!/bin/bash
# The command as a file for Windows, under Wine: does it say and write the same as the one for Linux? windows.sh FAMILY.EXE
w=/home/claude/agents/join/work; f=$(realpath $1); mkdir -p $w/win $w/winehome; cd $w/win || exit 2
W="env -i PATH=/usr/bin:/bin HOME=$w/winehome WINEPREFIX=$w/wine WINEDEBUG=-all timeout 120 wine $f"
n=0; bad=0
same() { # ARGUMENTS WITHOUT FILES TO WRITE
  rm -f a.* b.*
  $W "$@" -o a.o --header a.h --proof a.p > a.txt 2> a.err; s=$?
  ../family "$@" -o b.o --header b.h --proof b.p > b.txt 2> b.err; t=$?
  n=$((n+1)); ok=1
  [ $s = $t ] || ok=0
  cmp -s <(tr -d '\r' < a.txt | sed 's/ a\./ b./g') b.txt || ok=0
  for x in o h p; do if [ -f b.$x ]; then cmp -s a.$x b.$x || ok=0; elif [ -f a.$x ]; then ok=0; fi; done
  [ $ok = 1 ] || { bad=$((bad+1)); echo "DIFFERENT $s $t: $*"; diff a.txt b.txt | head -5; cat a.err; }
}
for r in 'x: u32 <= 7812500' 'x: u32 <= 4294967295' 'x: u32 < 1' 'byte 10' "range 'a' 'z'" 'mask! 0xC0 0x80' "pair '\\r' '\\n'" "triple 1 2 1" "abab '\\r' '\\n'" 'edge 33 126' "span '[' ']'" "escape 92 34" 'text "GET "' 'text "a\"b"' 'nothing' 'byte 300'; do same make "$r"; done
K=/home/claude/lab/fram/Fram/kernels; cp $K/*.bin $K/*.ft01 .
same check "pair '~' '#'" ridge_buggy.bin
same check "pair '~' '#'" ridge_scan.bin
same check --rule beacon_scan.ft01 beacon_scan.bin
same check 'x: u32 <= 24' hull_limit.bin
same check 'x: u32 <= 25' missing.bin
echo "$n questions, $bad answered differently"
