"""Largest remaining queues in a scenario (whole network): waiting vehicle-hours per edge, mean of 3 seeds, with
location and the junction at its end. usage: top_queues.py <scenario> [n]"""
import sys, statistics as st, xml.etree.ElementTree as ET, sumolib, collections
s = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 15
net = sumolib.net.readNet(f"scenarios/{s}/build/net.xml"); W = collections.defaultdict(float)
for k in (1, 2, 3):
    for e in ET.parse(f"scenarios/{s}/out/seed-{k}/edgedata.xml").getroot().iter("edge"): W[e.get("id")] += float(e.get("waitingTime", 0)) / 3600 / 3
tot = sum(W.values()); print(f"total waiting {tot:.0f} veh-h")
for eid, w in sorted(W.items(), key=lambda x: -x[1])[:n]:
    try: e = net.getEdge(eid)
    except KeyError: continue
    to = e.getToNode(); names = sorted({i.getName() for i in to.getIncoming() + to.getOutgoing() if i.getName()})
    print(f"{w:6.1f} h  {e.getName() or '(unnamed ' + e.getType().replace('highway.', '') + ')':32s} lanes {e.getLaneNumber()} -> node {to.getID()} {to.getType():14s} {[round(v, 4) for v in net.convertXY2LonLat(*to.getCoord())]} {', '.join(names)[:60]}")
