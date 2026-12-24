#!/bin/bash
# Builds the command into work/ as README.md says, from the texts of this folder
H=/home/claude/now/Humboldt
cd /home/claude/agents/join || exit 2
$H/humboldt run tools/build.txt =agents/join =${CANARY:-agents/join/work/canary} --read /home/claude --allow programs --allow log --steps 100000000000 --output work/archive || exit 1
$H/humboldt run $H/src/build.hb work/archive --read $H/src --allow programs --output work/family --executable || exit 1
ls -l work/family
