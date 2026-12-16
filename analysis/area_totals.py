"""Per-seed totals for groups of edges: centre zone waiting, bridge volumes/waiting, ring waiting.
usage: area_totals.py <mode> <scenario> [<scenario> ...]"""
import sys, xml.etree.ElementTree as ET, sumolib
mode, scs = sys.argv[1], sys.argv[2:]
seeds = ["seed-1"] if mode == "quick" else ["seed-1", "seed-2", "seed-3"]
sub = "out/quick/" if mode == "quick" else "out/"
net = sumolib.net.readNet("scenarios/baseline/build/net.xml")
zone = set(l.strip() for l in open("scenarios/nandhni-trucks-legal-routes/zone-edges.txt") if l.strip())
groups = {"Podul Traian": [e.getID() for e in net.getEdges() if e.getName() == "Podul Traian"],
          "Podul Decebal": [e.getID() for e in net.getEdges() if e.getName() == "Podul Decebal"],
          "Podul Șaguna": [e.getID() for e in net.getEdges() if e.getName() == "Podul Andrei Șaguna"],
          "Centura Nord": [e.getID() for e in net.getEdges() if e.getName() == "Centura Arad Nord"],
          "Centura Est": [e.getID() for e in net.getEdges() if e.getName() == "Centura Arad Est"],
          "A1": [e.getID() for e in net.getEdges() if e.getType().startswith("highway.motorway")]}
print("| scenario | centre zone waiting (h) | " + " | ".join(f"{g} vehicles" for g in groups) + " | " + " | ".join(f"{g} waiting (h)" for g in groups) + " |")
for s in scs:
    zw, veh, wt = [], {g: [] for g in groups}, {g: [] for g in groups}
    for sd in seeds:
        d = {e.get("id"): e for e in ET.parse(f"scenarios/{s}/{sub}{sd}/edgedata.xml").getroot().iter("edge")}
        zw.append(sum(float(d[i].get("waitingTime", 0)) for i in zone if i in d) / 3600)
        for g, ids in groups.items():
            # vehicles: max entries over the group's edges (a vehicle crosses several consecutive edges)
            veh[g].append(max([float(d[i].get("entered", 0)) for i in ids if i in d] or [0]))
            wt[g].append(sum(float(d[i].get("waitingTime", 0)) for i in ids if i in d) / 3600)
    f = lambda xs, n=0: " / ".join(f"{x:.{n}f}" for x in xs)
    print(f"| {s} | {f(zw)} | " + " | ".join(f(veh[g]) for g in groups) + " | " + " | ".join(f(wt[g]) for g in groups) + " |")
