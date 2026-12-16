#!/bin/sh
# Model version with CTP buses (task 22): reruns a scenario's full-run config for one seed with the GTFS-derived
# buses (7:00-8:00, shifted to the model's 0-3600 s) and their stops, writing everything to analysis/out/pt/runs/.
# usage (from arad-metro/arad-metro): ../../analysis/pt_run.sh <scenario> <pt-key> <seed> [<config scenario> [<car trips file>]]
# The config (seed, timing, rerouting) comes from <config scenario>'s full run; network and trips from <scenario>.
S=$1; K=$2; N=$3; C=${4:-$1}; T=${5:-scenarios/$1/build/trips.xml}; P=../../analysis/out/pt; O=$P/runs/$S/seed-$N; mkdir -p $O
cp scenarios/$C/out/seed-$N/edgedata.add.xml $O/
.venv/bin/sumo -c scenarios/$C/out/seed-$N/run.sumocfg -n scenarios/$S/build/net.xml \
  -r $T,$P/pt_${K}_shifted.rou.xml \
  --additional-files $P/pt_vtypes.xml,$P/pt_${K}_stops.add.xml,$O/edgedata.add.xml \
  --tripinfo-output $O/tripinfo.xml --statistic-output $O/stats.xml --summary-output $O/summary.xml \
  --stop-output $O/stops.xml --no-step-log --no-warnings
