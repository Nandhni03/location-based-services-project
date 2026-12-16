"""Ghent-style modal filters: on each local street that carries through-centre car traffic, close the edge with the
most through trips (and its opposite direction) to private cars; buses, taxis, emergency vehicles, bikes and
pedestrians pass. Every address stays reachable from its own end of the street.
usage: sector_filters.py <scenario> <out.edg.xml>"""
import sys, json, sumolib
net = sumolib.net.readNet(f"scenarios/{sys.argv[1]}/build/net.xml")
cnt = json.load(open("../../analysis/out/extras/through.json"))["edges"]
STREETS = ["Strada Romul Veliciu", "Strada A. D. Xenopol", "Strada Nicolae Bălcescu", "Strada Tribunul Dobra", "Strada Preparandiei",
           "Strada Mihail Kogălniceanu", "Strada Mucius Scaevola", "Strada Crișan", "Strada Elena Ghiba Birta", "Strada Horia", "Strada George Coșbuc"]
BAN = "passenger private motorcycle moped delivery evehicle hov custom1 custom2"  # lane-level, so it unions with package-0 lane rules (an edge-level allow was overridden by them)
rows, picked = [], []
for s in STREETS:
    es = [e for e in net.getEdges() if e.getName() == s and e.getID() in cnt]
    if not es: print("no through edge on", s); continue
    e = max(es, key=lambda x: cnt[x.getID()])
    pair = [e] + [o for o in e.getToNode().getOutgoing() if o.getToNode() == e.getFromNode() and o.getName() == s]
    for x in pair:
        rows.append(f'    <edge id="{x.getID()}">' + "".join(f'<lane index="{l.getIndex()}" disallow="{BAN}"/>' for l in x.getLanes()) + '</edge>'); picked.append((s, x.getID(), cnt.get(x.getID(), 0), net.convertXY2LonLat(*x.getShape()[len(x.getShape())//2])))
open(sys.argv[2], "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<edges>\n    <!-- Ghent-style modal filters (through-centre local streets) -->\n' + "\n".join(rows) + "\n</edges>\n")
json.dump(picked, open("../../analysis/out/extras/sector_filters.json", "w"), ensure_ascii=False)
for p in picked: print(p)
