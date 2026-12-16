"""Junction ("diagonal") filters instead of mid-street filters (Nandhni, 16 Dec: no dead ends).
For each Ghent filter street, the filter moves to the junction where the street meets the main road (the end node
with the highest-priority other road): cars may turn onto and off the main road but may not drive straight across it
from one side street to another. The filter edge is opened to cars again. Every street keeps both ends; no cul-de-sac.
Writes <out>.con.xml (connection deletes, taken from a network without mid-street filters) and <out>.json (edges to reopen).
usage: junction_filters.py <scenario without mid-street filters> <out prefix>"""
import sys, json, sumolib
net = sumolib.net.readNet(f"scenarios/{sys.argv[1]}/build/net.xml"); out = sys.argv[2]
flt = json.load(open("../../analysis/out/extras/sector_filters.json"))
dels, nodes, reopen = [], set(), []
for street, eid, cnt, ll in flt:
    e = net.getEdge(eid); reopen.append(eid)
    ends = [e.getFromNode(), e.getToNode()]
    pr = lambda n: max((o.getPriority() for o in n.getIncoming() + n.getOutgoing() if o.getName() != street and o.allows("passenger")), default=-1)
    n = max(ends, key=pr)
    if n.getID() in nodes: continue
    nodes.add(n.getID()); main = pr(n)
    for a in n.getIncoming():
        if not a.allows("passenger") or a.getPriority() >= main: continue
        for b, cs in a.getOutgoing().items():
            if b.getToNode() == a.getFromNode() or b.getPriority() >= main or not b.allows("passenger"): continue
            dels.append(f'    <delete from="{a.getID()}" to="{b.getID()}"/>  <!-- {a.getName()} -> {b.getName()} across the main road at {n.getID()} -->')
open(out + ".con.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<connections>\n' + "\n".join(sorted(set(dels))) + "\n</connections>\n")
json.dump({"reopen": reopen, "nodes": sorted(nodes)}, open(out + ".json", "w"))
print("junction filters at", len(nodes), "junctions; straight-across movements removed:", len(set(dels)), "; mid-street filters reopened:", len(reopen))
for d in sorted(set(dels)): print(d.split("<!--")[1].strip(" ->"))
