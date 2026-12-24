#!/bin/bash
# fresh.sh HUMBOLDT_REPOSITORY COMMIT CANARY_COMMIT: takes the three repositories as they are committed and builds the command with
# exactly the two lines of README.md. The result has to be the command that the other judges looked at.
w=/home/claude/agents/join/work/fresh-$2; mkdir -p $w/{Family,Canary,Humboldt} && cd $w || exit 2
git -C /home/claude/agents/join archive HEAD | tar x -C Family
git -C /home/claude/now/Canary-plan archive $3 | tar x -C Canary
git -C $1 archive $2 | tar x -C Humboldt
PATH=$PWD/Humboldt:$PATH; humboldt version
grep '^humboldt run' Family/README.md | tee lines; bash -e lines 2> log || { cat log; exit 1; }
cmp family ../family && echo "the same file, $(stat -c %s family) bytes, $(sha256sum < family | cut -c1-16)"
humboldt run Humboldt/src/build.hb archive =windows --read Humboldt/src --allow programs --output family.exe && echo "a file for Windows: $(stat -c %s family.exe) bytes, not run"
