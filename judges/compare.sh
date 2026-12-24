#!/bin/bash
# compare.sh KIND SEED N [IMAGES...], or compare.sh file NAME for work/cases.file-NAME: the same cases before the originals in Rust and before the libraries in Humboldt
cd /home/claude/agents/join/work || exit 2
J=target/release/judge H=/home/claude/now/Humboldt/humboldt
n=$1-$2
if [ $1 != file ]; then nice $J cases "$@" > cases.$n || exit 2; fi
nice $J answers < cases.$n > rust.$n 2> tally.$n || exit 2
nice $H run batch.hb cases.$n --steps 100000000000000 --memory 1000000000 --output ours.$n || exit 2
if cmp rust.$n ours.$n; then echo "$n: $(head -1 tally.$n), all equal"; tail -n +2 tally.$n; r=0; rm rust.$n ours.$n cases.$n; else echo "$n: DIFFERENT"; r=1; fi
exit $r
