"""Through traffic in the central zone: car routes (duarouter, free-flow) that start and end outside the zone but use it.
usage: through_traffic.py <scenario> <routes.rou.xml> -> prints top streets by through trips, writes out/extras/through.json"""
import sys, json, collections, xml.etree.ElementTree as ET, sumolib
net = sumolib.net.readNet(f"scenarios/{sys.argv[1]}/build/net.xml")
zone = set(open("scenarios/nandhni-trucks-legal-routes/zone-edges.txt").read().split())
cnt, tot, thr = collections.Counter(), 0, 0
for _, el in ET.iterparse(sys.argv[2]):
    if el.tag != "vehicle": continue
    r = el.find("route")
    if r is None or "truck" in (el.get("type") or ""): el.clear(); continue
    es = r.get("edges").split(); tot += 1
    if es[0] not in zone and es[-1] not in zone and any(e in zone for e in es):
        thr += 1
        for e in set(es) & zone: cnt[e] += 1
    el.clear()
print("car trips", tot, "through-centre", thr)
byname = collections.Counter()
for e, c in cnt.items():
    try: byname[net.getEdge(e).getName() or e] = max(byname[net.getEdge(e).getName() or e], c)
    except KeyError: pass
for n, c in byname.most_common(30): print(c, n)
json.dump({"trips": tot, "through": thr, "edges": cnt}, open("../../analysis/out/extras/through.json", "w"))
