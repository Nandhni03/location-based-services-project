"""Street status change: each street's role by morning-peak traffic (vehicles entering the edge in the peak hour,
mean of 3 seeds): main >= 500, collector 150-499, local 20-149, quiet < 20; car-free = no private-car access.
Compares a scenario with the reference and writes the inner-city edges for the web app.
usage (from arad-metro/arad-metro): street_status.py <reference> <scenario> [...] -> ../../analysis/out/status/<scenario>.json"""
import sys, os, json, statistics as st, xml.etree.ElementTree as ET, sumolib
W, E_, S_, N_ = 21.265, 21.375, 46.135, 46.215
ROLE = lambda v: "main" if v >= 500 else "collector" if v >= 150 else "local" if v >= 20 else "quiet"
ORDER = ["car-free", "quiet", "local", "collector", "main"]
def flows(s):
    seeds = [{e.get("id"): float(e.get("entered", 0)) for e in ET.parse(f"scenarios/{s}/out/seed-{k}/edgedata.xml").getroot().iter("edge")} for k in (1, 2, 3)]
    return {k: st.mean(x.get(k, 0) for x in seeds) for k in set().union(*seeds)}
ref = sys.argv[1]; RN = sumolib.net.readNet(f"scenarios/{ref}/build/net.xml"); RF = flows(ref)
os.makedirs("../../analysis/out/status", exist_ok=True)
for s in sys.argv[2:]:
    SN = sumolib.net.readNet(f"scenarios/{s}/build/net.xml"); SF = flows(s)
    rows, moves = [], {}
    for e in RN.getEdges():
        if not e.allows("passenger") or e.getFunction() == "internal": continue
        lon, lat = RN.convertXY2LonLat(*e.getShape()[len(e.getShape()) // 2])
        if not (W < lon < E_ and S_ < lat < N_): continue
        r = ROLE(RF.get(e.getID(), 0))
        try: se = SN.getEdge(e.getID()); n = "car-free" if not se.allows("passenger") else ROLE(SF.get(e.getID(), 0))
        except KeyError: n = "car-free"
        a, b = RF.get(e.getID(), 0), SF.get(e.getID(), 0)
        if r == "quiet" and n == "quiet": continue
        shp = [[round(c, 5) for c in RN.convertXY2LonLat(x, y)] for x, y in e.getShape()]
        rows.append([shp, r, n, round(a), round(b), e.getName() or ""])
        if r != n: moves[f"{r}>{n}"] = moves.get(f"{r}>{n}", 0) + e.getLength() / 1000
    json.dump({"ref": ref, "scen": s, "classes": "main >=500 veh/h, collector 150-499, local 20-149, quiet <20, car-free", "edges": rows,
               "moves_km": {k: round(v, 1) for k, v in sorted(moves.items(), key=lambda x: -x[1])}}, open(f"../../analysis/out/status/{s}.json", "w"), separators=(",", ":"), ensure_ascii=False)
    up = sum(v for k, v in moves.items() if ORDER.index(k.split(">")[1]) > ORDER.index(k.split(">")[0])); dn = sum(moves.values()) - up
    print(s, "edges", len(rows), f"km more traffic role {up:.1f}, calmer role {dn:.1f}", dict(list({k: round(v, 1) for k, v in sorted(moves.items(), key=lambda x: -x[1])}.items())[:8]))
