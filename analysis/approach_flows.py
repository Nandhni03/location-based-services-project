"""Vehicles entering and waiting on given edges, mean of 3 seeds (full runs). usage: approach_flows.py <scen> [<scen>...] -- <edge> ..."""
import sys, xml.etree.ElementTree as ET
i = sys.argv.index("--"); scs, edges = sys.argv[1:i], sys.argv[i+1:]
print("| edge | " + " | ".join(f"{s} veh / wait h" for s in scs) + " |")
data = {}
for s in scs:
    d = {}
    for sd in ("seed-1", "seed-2", "seed-3"):
        for e in ET.parse(f"scenarios/{s}/out/{sd}/edgedata.xml").getroot().iter("edge"):
            if e.get("id") in edges:
                v = d.setdefault(e.get("id"), [0, 0]); v[0] += float(e.get("entered", 0)) / 3; v[1] += float(e.get("waitingTime", 0)) / 3 / 3600
    data[s] = d
for e in edges: print(f"| {e} | " + " | ".join(f"{data[s].get(e,[0,0])[0]:.0f} / {data[s].get(e,[0,0])[1]:.1f}" for s in scs) + " |")
