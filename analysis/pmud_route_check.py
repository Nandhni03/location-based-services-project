"""Model check against the PMUD's measured peak car travel times (PMUD Arad 2022, p. 136).
Each route follows its named streets (path cost: on-route street = length, other streets = 4 x length, so short
connectors are used only where needed). Model time = sum of the hour-mean edge traveltime from edgedata.xml
(free-flow length/speed where no car used the edge), mean of the 3 seeds.
usage (from arad-metro/arad-metro): pmud_route_check.py <scenario> [<scenario> ...]
Writes ../../analysis/out/pmud_check/routes.json and route geometry for maps."""
import sys, json, heapq, os, statistics as st, xml.etree.ElementTree as ET, sumolib
ROUTES = [
 ("1", "Calea Zimandului – Bd. Revoluției – Calea Timișorii", 14, ["Calea Zimandului", "Bulevardul Revoluției", "Calea Romanilor", "Calea Timișorii"]),
 ("2", "Zona Industrială Vest – Calea Aurel Vlaicu – Piața Romană – Calea Timișorii", 24, ["Strada I Zona Industrială Arad Vest", "Calea Aurel Vlaicu", "Bulevardul Revoluției", "Calea Romanilor", "Calea Timișorii"]),
 ("3", "Sânnicolau Mic – Bd. Titulescu – Calea Iuliu Maniu – Calea Zimandului", 18, ["Bulevardul Nicolae Titulescu", "Calea Iuliu Maniu", "Calea Zimandului"]),
 ("4", "Zona Industrială Vest – Piața Podgoria – Calea Radnei", 18, ["Strada I Zona Industrială Arad Vest", "Calea Aurel Vlaicu", "Calea Iuliu Maniu", "Calea Radnei"]),
]
scens = sys.argv[1:]
net = sumolib.net.readNet(f"scenarios/{scens[0]}/build/net.xml")
car = lambda e: e.allows("passenger")
def ends(name):
    es = [e for e in net.getEdges() if e.getName() == name and car(e)]
    nodes = {n for e in es for n in (e.getFromNode(), e.getToNode())}
    return es, nodes
def path(src, dst, names):
    dist, prev, pq = {src: 0}, {}, [(0, id(src), src)]
    while pq:
        d, _, n = heapq.heappop(pq)
        if n == dst: break
        if d > dist.get(n, 1e18): continue
        for e in n.getOutgoing():
            if not car(e): continue
            w = e.getLength() * (1 if e.getName() in names else 4)
            m = e.getToNode()
            if d + w < dist.get(m, 1e18): dist[m] = d + w; prev[m] = e; heapq.heappush(pq, (d + w, id(m), m))
    out, n = [], dst
    while n != src: e = prev[n]; out.append(e); n = e.getFromNode()
    return out[::-1]
res = {"source": "PMUD Arad 2021-2027 (2022), p. 136: measured peak car travel times", "routes": []}
for rid, label, pmud, names in ROUTES:
    _, first = ends(names[0]); _, last = ends(names[-1]); _, second = ends(names[1]); _, prelast = ends(names[-2])
    cen = lambda ns: (st.mean(n.getCoord()[0] for n in ns), st.mean(n.getCoord()[1] for n in ns))
    far = lambda ns, ref: max(ns, key=lambda n: (n.getCoord()[0]-ref[0])**2 + (n.getCoord()[1]-ref[1])**2)
    src, dst = far(first, cen(second)), far(last, cen(prelast))
    best = None
    for a, b in ((src, dst), (dst, src)):  # both directions; keep the one that exists, report both
        try: p = path(a, b, set(names)); best = best or []; best.append(p)
        except KeyError: pass
    r = {"id": rid, "label": label, "pmud_min": pmud, "dirs": []}
    for p in best:
        on = sum(e.getLength() for e in p if e.getName() in names) / sum(e.getLength() for e in p)
        d = {"from": net.convertXY2LonLat(*p[0].getFromNode().getCoord()), "to": net.convertXY2LonLat(*p[-1].getToNode().getCoord()),
             "edges": len(p), "km": round(sum(e.getLength() for e in p) / 1000, 2), "on_named_streets": round(on, 2),
             "free_flow_min": round(sum(e.getLength() / e.getSpeed() for e in p) / 60, 1), "model": {}}
        for s in scens:
            per = []
            for k in (1, 2, 3):
                f = f"scenarios/{s}/out/seed-{k}/edgedata.xml"
                if not os.path.exists(f): continue
                tt = {e.get("id"): float(e.get("traveltime")) for e in ET.parse(f).getroot().iter("edge") if e.get("traveltime")}
                per.append(sum(tt.get(e.getID(), e.getLength() / e.getSpeed()) for e in p) / 60)
            d["model"][s] = {"seeds_min": [round(x, 1) for x in per], "mean_min": round(st.mean(per), 1), "vs_pmud_pct": round(100 * (st.mean(per) / pmud - 1))}
        d["shape"] = [[round(c, 5) for c in net.convertXY2LonLat(*xy)] for e in p for xy in e.getShape()[::3]]
        r["dirs"].append(d)
    res["routes"].append(r)
os.makedirs("../../analysis/out/pmud_check", exist_ok=True)
json.dump(res, open("../../analysis/out/pmud_check/routes.json", "w"), ensure_ascii=False)
for r in res["routes"]:
    for i, d in enumerate(r["dirs"]):
        print(f"route {r['id']} dir{i+1} PMUD {r['pmud_min']} min | {d['km']} km, {d['edges']} edges, {int(d['on_named_streets']*100)}% on named streets, free flow {d['free_flow_min']} | " +
              " | ".join(f"{s.replace('nandhni-','')}: {v['mean_min']} ({v['vs_pmud_pct']:+d}%) {v['seeds_min']}" for s, v in d["model"].items()))
