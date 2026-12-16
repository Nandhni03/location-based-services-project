"""Task 8 check: do heavy trucks follow HCL 303/2016's Annex 3 routes? Uses free-flow routes of all trips on a
scenario network (duarouter output). Trucks are split into: start or end inside Arad (deliveries; need a permit
for Zone B) and through trucks (both ends outside). For through trucks: share of their in-city km on Annex 3 routes,
the ring roads or motorways, and the streets they use outside those routes.
usage: truck_route_check.py <scenario> <routes.rou.xml>"""
import sys, json, collections, xml.etree.ElementTree as ET, sumolib, geopandas as gpd
from shapely.geometry import Point
from shapely.ops import unary_union
sys.argv += []
exec(open("../../analysis/zone_b_patch.py").read().split("hz = gpd")[0].replace('net = sumolib.net.readNet(f"scenarios/{sys.argv[1]}/build/net.xml")', ''))
net = sumolib.net.readNet(f"scenarios/{sys.argv[1]}/build/net.xml")
hz = gpd.read_file("../../analysis/out/neighbourhoods/neighbourhoods.gpkg").to_crs(4326); city = unary_union(hz[hz.kind == "Arad"].geometry)
inside = {}
def ins(eid):
    if eid not in inside:
        e = net.getEdge(eid); inside[eid] = city.contains(Point(*net.convertXY2LonLat(*e.getShape()[len(e.getShape()) // 2])))
    return inside[eid]
legal = lambda e: e.getType() in ("highway.motorway", "highway.motorway_link", "highway.trunk", "highway.trunk_link") or ok_name(e.getName())
n_local = n_thr = 0; km_in = km_legal = 0; bad = collections.Counter()
for _, el in ET.iterparse(sys.argv[2]):
    if el.tag != "vehicle": continue
    if "truck" not in (el.get("type") or ""): el.clear(); continue
    r = el.find("route"); es = r.get("edges").split() if r is not None else []
    if not es: el.clear(); continue
    if ins(es[0]) or ins(es[-1]): n_local += 1
    else:
        n_thr += 1
        for i in es:
            if not ins(i): continue
            e = net.getEdge(i); L = e.getLength() / 1000; km_in += L
            if legal(e): km_legal += L
            else: bad[e.getName() or "(unnamed " + e.getType().replace("highway.", "") + ")"] += L
    el.clear()
res = {"trucks_local": n_local, "trucks_through": n_thr, "through_km_in_city": round(km_in, 1), "share_on_legal_routes": round(km_legal / km_in, 3) if km_in else None,
       "off_route_streets_km": [(k, round(v, 1)) for k, v in bad.most_common(12)]}
print(json.dumps(res, ensure_ascii=False, indent=0)); json.dump(res, open("../../analysis/out/zone_a/truck_routes.json", "w"), ensure_ascii=False, indent=1)
