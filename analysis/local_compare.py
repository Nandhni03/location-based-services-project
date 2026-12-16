"""Compare scenarios (same mode/seeds) on whole-area numbers and on waiting per street.
usage: local_compare.py <mode quick|full> <scenario> [<scenario> ...]  (first = reference)"""
import sys, xml.etree.ElementTree as ET, sumolib
from collections import defaultdict
mode, scs = sys.argv[1], sys.argv[2:]
seeds = ["seed-1"] if mode == "quick" else ["seed-1", "seed-2", "seed-3"]
sub = "out/quick/" if mode == "quick" else "out/"
net = sumolib.net.readNet("scenarios/baseline/build/net.xml")
def name(eid):
    try: return net.getEdge(eid).getName() or eid
    except KeyError: return eid
res = {}
for s in scs:
    tt, done, tele, wait_by_street = [], 0, 0, defaultdict(float)
    for sd in seeds:
        d = f"scenarios/{s}/{sub}{sd}/"
        trips = [float(t.get("duration")) for t in ET.parse(d + "tripinfo.xml").getroot().iter("tripinfo")]
        tt += trips; done += len(trips)
        st = ET.parse(d + "stats.xml").getroot().find("teleports"); tele += int(st.get("total")) if st is not None else 0
        for e in ET.parse(d + "edgedata.xml").getroot().iter("edge"):
            wait_by_street[name(e.get("id"))] += float(e.get("waitingTime", 0)) / len(seeds)
    res[s] = dict(tt=sum(tt) / len(tt) / 60, done=done / len(seeds), tele=tele / len(seeds), w=wait_by_street)
print("| scenario | mean travel time (min) | trips finished | teleports |\n|---|---|---|---|")
for s in scs: print(f"| {s} | {res[s]['tt']:.1f} | {res[s]['done']:.0f} | {res[s]['tele']:.0f} |")
ref = res[scs[0]]["w"]
streets = set().union(*[res[s]["w"] for s in scs])
delta = {st: max(abs(res[s]["w"].get(st, 0) - ref.get(st, 0)) for s in scs[1:]) for st in streets}
top = sorted(delta, key=delta.get, reverse=True)[:14]
print("\nWaiting per street, vehicle-hours (sum over street segments, mean of seeds)\n")
print("| street | " + " | ".join(scs) + " |\n|---|" + "---|" * len(scs))
for st in top: print(f"| {st} | " + " | ".join(f"{res[s]['w'].get(st, 0)/3600:.1f}" for s in scs) + " |")
