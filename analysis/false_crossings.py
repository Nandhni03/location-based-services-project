"""Find 'false crossings': nodes where two opposite traffic streams pass straight through (each incoming edge feeds
exactly one outgoing edge in roughly the same heading, the two streams ~180 degrees apart) but the node is regulated,
so SUMO makes them yield to each other. Typical artefact where OSM splits a road into two carriageways.
usage: false_crossings.py <net.xml> <edgedata dir glob prefix, e.g. scenarios/nandhni-p0-model-fix/out> <out.nod.xml>"""
import sys, math, glob, sumolib, xml.etree.ElementTree as ET
net = sumolib.net.readNet(sys.argv[1]); outdir = sys.argv[2]
w = {}
files = sorted(glob.glob(f"{outdir}/seed-*/edgedata.xml"))
for f in files:
    for x in ET.parse(f).getroot().iter("edge"): w[x.get("id")] = w.get(x.get("id"), 0) + float(x.get("waitingTime", 0)) / len(files) / 3600
def head(e, end):
    s = e.getShape(); a, b = (s[-2], s[-1]) if end else (s[0], s[1])
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360
def diff(a, b): return abs((a - b + 180) % 360 - 180)
found = []
for nd in net.getNodes():
    if nd.getType() in ("dead_end", "rail_crossing", "unregulated") or nd.getType().startswith("traffic_light"): continue
    ins = [i for i in nd.getIncoming() if i.allows("passenger")]; outs = [o for o in nd.getOutgoing() if o.allows("passenger")]
    if len(ins) != 2 or len(outs) != 2: continue
    m = {i.getID(): {c.getTo().getID() for l in i.getLanes() for c in l.getOutgoing()} for i in ins}
    if any(len(v) != 1 for v in m.values()) or len(set.union(*m.values())) != 2: continue
    straight = all(diff(head(i, True), head(net.getEdge(next(iter(m[i.getID()]))), False)) < 35 for i in ins)
    opposite = diff(head(ins[0], True), head(ins[1], True)) > 140
    if straight and opposite:
        lon, lat = net.convertXY2LonLat(*nd.getCoord())
        found.append((sum(w.get(i.getID(), 0) for i in ins), nd.getID(), ins[0].getName() or ins[0].getType(), lon, lat))
found.sort(reverse=True)
print(f"{len(found)} false crossings; waiting on their incoming edges (vehicle-hours, mean of seeds):")
for v, nid, name, lon, lat in found[:15]: print(f"  {v:6.1f} h  node {nid:14} {name:24} {lon:.4f},{lat:.4f}")
print("total:", round(sum(f[0] for f in found), 1), "h")
rows = ['<?xml version="1.0" encoding="UTF-8"?>', "<nodes>",
        "    <!-- Model fix: opposite carriageways meet at one point in OSM and the model makes them yield to each other;"
        " in reality they never cross. Unregulated = no false give-way. Found by analysis/false_crossings.py -->"]
rows += [f'    <node id="{nid}" type="unregulated"/>' for _, nid, _, _, _ in found]
rows.append("</nodes>"); open(sys.argv[3], "w").write("\n".join(rows) + "\n")
