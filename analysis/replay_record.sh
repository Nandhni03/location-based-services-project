#!/bin/sh
# Record vehicle positions (FCD) for the web-app replay: re-runs seed 1 of a scenario with the same config,
# writing every other output to analysis/out/replay/ so the real results stay untouched.
# usage (from arad-metro/arad-metro): ../../analysis/replay_record.sh <scenario>
S=$1; O=../../analysis/out/replay/$S; mkdir -p $O
cp scenarios/$S/out/seed-1/edgedata.add.xml $O/  # edgedata.xml then lands in $O, never in the real seed-1 folder
.venv/bin/sumo -c scenarios/$S/out/seed-1/run.sumocfg --end 2100 --additional-files $O/edgedata.add.xml \
  --tripinfo-output $O/tripinfo.xml --statistic-output $O/stats.xml --summary-output $O/summary.xml \
  --fcd-output $O/fcd.xml --fcd-output.geo true --fcd-output.attributes x,y,speed,type --device.fcd.period 2 \
  --device.fcd.begin 1500 --no-step-log --no-warnings
