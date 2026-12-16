"""Dead-end check (Nandhni, 16 Dec): which street segments become dead ends or lose their connection for cars
because of a scenario's measures? Car graph = edges and lane-to-lane connections that allow passenger cars.
- new dead end: a car edge whose only way out is a U-turn back onto its own reverse (or no way out at all),
  that had a real way out in the reference;
- cut off: a car edge outside the main strongly connected network (cannot reach it or be reached from it)
  that was inside it in the reference.
usage: dead_ends.py <reference> <scenario> -> ../../analysis/out/dead_ends/<scenario>.json + list"""
import sys, json, os, sumolib, networkx as nx
def graph(s):
    net = sumolib.net.readNet(f"scenarios/{s}/build/net.xml", withInternal=False)
    G = nx.DiGraph(); E = {}
    for e in net.getEdges():
        if e.getFunction() == "internal" or not e.allows("passenger"): continue
        E[e.getID()] = e; G.add_node(e.getID())
    for e in E.values():
        for to, conns in e.getOutgoing().items():
            if to.getID() in E and any(c.getFromLane().allows("passenger") and c.getToLane().allows("passenger") for c in conns): G.add_edge(e.getID(), to.getID())
    return net, G, E
def rev(e, E):
    return [o for o in E if E[o].getFromNode() == e.getToNode() and E[o].getToNode() == e.getFromNode()]
def dead(G, E):
    out = set()
    for i, e in E.items():
        succ = set(G.successors(i)); r = set(rev(e, E))
        if not succ - r: out.add(i)
    return out
ref, scen = sys.argv[1], sys.argv[2]
rn, RG, RE = graph(ref); sn, SG, SE = graph(scen)
rd, sd = dead(RG, RE), dead(SG, SE)
big = lambda G: max(nx.strongly_connected_components(G), key=len)
rb, sb = big(RG), big(SG)
newdead = sorted(i for i in sd - rd if i in RE)
cut = sorted(i for i in (set(SE) & rb) - sb)
def info(i, net):
    e = net.getEdge(i); lon, lat = net.convertXY2LonLat(*e.getShape()[len(e.getShape()) // 2])
    return {"id": i, "name": e.getName(), "type": e.getType(), "m": round(e.getLength()), "lonlat": [round(lon, 5), round(lat, 5)],
            "to_node": e.getToNode().getID()}
res = {"ref": ref, "scen": scen, "dead_ref": len(rd), "dead_scen": len(sd), "new_dead": [info(i, sn) for i in newdead], "cut_off": [info(i, sn) for i in cut],
       "main_network_edges": [len(rb), len(sb)]}
os.makedirs("../../analysis/out/dead_ends", exist_ok=True); json.dump(res, open(f"../../analysis/out/dead_ends/{scen}.json", "w"), ensure_ascii=False, indent=1)
print(f"{scen}: dead ends ref {len(rd)} -> scen {len(sd)}; NEW dead ends {len(newdead)}; edges cut off from the main network {len(cut)}")
for x in res["new_dead"]: print("  dead end:", x["name"] or "(unnamed " + x["type"] + ")", x["m"], "m", x["lonlat"], x["id"])
for x in res["cut_off"][:40]: print("  cut off :", x["name"] or "(unnamed " + x["type"] + ")", x["m"], "m", x["lonlat"], x["id"])
