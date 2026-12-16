"""Access fix for dead ends and cut-off streets (Nandhni, 16 Dec). From a dead-end check (dead_ends.py output):
- a one-way segment that lost its only way in or out becomes a two-way local access street (a reverse edge,
  30 km/h, one lane, cars, deliveries and emergency vehicles), as Ghent changed or two-wayed streets so every address keeps access;
- a two-way street that ends at a closure gets a turning point (a U-turn connection onto its own reverse).
Appends to <out>.edg.xml and <out>.con.xml (cumulative over iterations).
usage: access_fix.py <scenario> <dead_ends.json> <out prefix>"""
import sys, json, os, sumolib
scen, dj, outp = sys.argv[1], sys.argv[2], sys.argv[3]
net = sumolib.net.readNet(f"scenarios/{scen}/build/net.xml")
d = json.load(open(dj)); ids = sorted({x["id"] for x in d["new_dead"] + d["cut_off"]})
E = lambda f: (open(f).read() if os.path.exists(f) else "")
edg, con = E(outp + ".edg.xml"), E(outp + ".con.xml")
new_e, new_c = [], []
def keep(r):  # netconvert drops an edge's automatic connections once any connection for it is given: restate them all
    out = []
    for to, cs in r.getOutgoing().items():
        for c in cs:
            k = f'from="{r.getID()}" to="{to.getID()}" fromLane="{c.getFromLane().getIndex()}" toLane="{c.getToLane().getIndex()}"'
            if k not in con: out.append(f'    <connection {k}/>')
    return out
for i in ids:
    e = net.getEdge(i); fn, tn = e.getFromNode(), e.getToNode()
    rv = [o for o in tn.getOutgoing() if o.getToNode() == fn and o.allows("passenger")]
    if not rv:
        rid = f"acc_{i}"
        if rid in edg or i.startswith("acc_"): continue
        shp = " ".join(f"{x:.2f},{y:.2f}" for x, y in reversed(e.getShape()))
        new_e.append(f'    <edge id="{rid}" from="{tn.getID()}" to="{fn.getID()}" numLanes="1" speed="8.33" priority="1" allow="passenger private delivery emergency authority taxi bicycle" shape="{shp}"/>')
        continue
    # unreachable from its start (entry was the closed street): turning point at its start, from the edge arriving there
    back = [o for o in fn.getIncoming() if o.getFromNode() == tn and o.allows("passenger")]
    for r in back:
        key = f'from="{r.getID()}" to="{i}"'
        if key not in con and not any(c for c in r.getOutgoing().get(e, [])):
            new_c += keep(r); new_c.append(f'    <connection {key} fromLane="{r.getLaneNumber() - 1}" toLane="{e.getLaneNumber() - 1}"/>'); con += key + "".join(new_c)
    if rv:
        r = rv[0]
        if any(c for c in e.getOutgoing().get(r, [])): continue
        key = f'from="{i}" to="{r.getID()}"'
        if key in con: continue
        new_c += keep(e); new_c.append(f'    <connection {key} fromLane="{e.getLaneNumber() - 1}" toLane="{r.getLaneNumber() - 1}"/>'); con += "".join(new_c)
# access lanes built in an earlier pass: let the streets arriving at their start turn into them
for a in [x for x in net.getEdges() if x.getID().startswith("acc_")]:
    fromN = a.getFromNode()
    feeders = [o for o in fromN.getIncoming() if o.allows("passenger") and o.getFromNode() != a.getToNode()]
    if any(a in o.getOutgoing() for o in feeders): continue
    for r in feeders:
        key = f'from="{r.getID()}" to="{a.getID()}"'
        if key in con: continue
        new_c += keep(r); new_c.append(f'    <connection {key} fromLane="0" toLane="0"/>'); con += "".join(new_c)
if new_e or not edg:
    body = "".join(l for l in edg.splitlines(True) if l.strip().startswith("<edge ")) + "".join(x + "\n" for x in new_e)
    open(outp + ".edg.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<edges>\n' + body + "</edges>\n")
if new_c or not con:
    body = "".join(l for l in con.splitlines(True) if l.strip().startswith("<connection ")) + "".join(x + "\n" for x in new_c)
    open(outp + ".con.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<connections>\n' + body + "</connections>\n")
print(f"two-way access edges added {len(new_e)}, turning points added {len(new_c)}")
