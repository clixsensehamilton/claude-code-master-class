#!/usr/bin/env bash
# usage: mkgoal.sh NN slug  -> writes gauntlet/mNN/goal.md
set -euo pipefail
B=/home/dev/repo/va/tasks/development/projects/AI/claude-code-masterclass/work
NN=$1; SLUG=$2; S=$B/staging/$NN; D=$B/gauntlet/m$NN; mkdir -p "$D"
if (( 10#$NN >= 7 )); then DEPTH="Advanced track: it must go to pro depth, meaning real-world patterns, trade-offs and failure modes, plus at least one exercise that combines this module with earlier ones."; else DEPTH="Core track: practical depth for a first day."; fi
if [[ $NN == 12 ]]; then DEPTH="$DEPTH Capstone exception: SOURCES.md is an index. Every Claude Code claim must be cited inline as (Module N) and must match a row in that module's SOURCES (the research files are listed in the index), and UNVERIFIED items from every module apply."; fi
sed -e "s|__NN__|$NN|g" -e "s|__SLUG__|$SLUG|g" -e "s|__S__|$S|g" -e "s|__DEPTH__|$DEPTH|g" $B/briefs/GOAL-TEMPLATE.md > "$D/goal.md"
echo "$D/goal.md"
