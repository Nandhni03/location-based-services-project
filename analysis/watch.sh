#!/usr/bin/env bash
# Open a scenario run in sumo-gui WITHOUT overwriting its results.
# The teacher's "run_scenario.py --gui" writes into out/seed-1/ and wipes the real results;
# this copies the run's config and sends every output to out/gui/ instead.
# usage: analysis/watch.sh <scenario> [full|quick]
set -euo pipefail
LAB=/home/nandhni/Documents/uvt-gis/master/lbs-course/arad-metro/arad-metro
s=$1; mode=${2:-full}
sub=""; if [ "$mode" = quick ]; then sub=quick/; fi
src=$LAB/scenarios/$s/out/${sub}seed-1
dst=$LAB/scenarios/$s/out/gui; mkdir -p "$dst"
[ -f "$src/run.sumocfg" ] || { echo "no run yet: $src/run.sumocfg"; exit 1; }
sed "s#$src/#$dst/#g" "$src/run.sumocfg" > "$dst/run.sumocfg"
sed "s#$src/#$dst/#g" "$src/edgedata.add.xml" > "$dst/edgedata.add.xml"
cd "$LAB" && exec .venv/bin/sumo-gui -c "$dst/run.sumocfg"
