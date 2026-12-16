"""Web app v3 extras (run after export_app/links/stats/act, from arad-metro/arad-metro):
 - iso: Valhalla isochrones per neighbourhood (walk/bike 5,10,15; car 15) and around the 15 proposed sites (walk 5,10), in net metres
 - pmud: model check routes (shape in net metres + times)
 - costs, hubs: package costs vs results, neighbourhood hub ranking
 - replay.json (separate file, loaded on demand): centre vehicles every 4 s for 10 min, today vs final package, net metres
usage: .venv/bin/python ../../analysis/export_v3.py"""
import json, os, xml.etree.ElementTree as ET, sumolib
from shapely.geometry import Polygon, MultiPolygon
D = "../../webapp/data.json"; data = json.load(open(D)); A = "../../analysis/out/"
net = sumolib.net.readNet("scenarios/nandhni-p0b-model-fix/build/net.xml")
XY = lambda lon, lat: [round(v) for v in net.convertLonLat2XY(lon, lat)]
def poly(rings_list, tol=12):
    out = []
    for rings in rings_list:
        ext = [net.convertLonLat2XY(x, y) for x, y in rings[0]]
        p = Polygon(ext).simplify(tol)
        for g in (p.geoms if isinstance(p, MultiPolygon) else [p]):
            if g.is_empty: continue
            out.append([round(v) for xy in g.exterior.coords for v in xy])
    return out
I = json.load(open(A + "isochrones/isochrones.json"))
data["iso"] = {"source": I["source"], "hoods": {n: {"c": XY(*h["c"]), **{m: {t: poly(h[m][t]) for t in (["5", "10", "15"] if m != "car" else ["15"])} for m in ("walk", "bike", "car")}} for n, h in I["hoods"].items()},
               "sites": [{"rank": s["rank"], "kind": s["kind"], "hood": s["hood"], "gain": s["gain"], "c": XY(*s["c"]), "walk": {t: poly(s["walk"][t]) for t in ("5", "10")}} for s in I["sites"]]}
P = json.load(open(A + "pmud_check/routes.json"))
data["pmud"] = [{"id": r["id"], "label": r["label"], "pmud": r["pmud_min"], "dirs": [{"km": d["km"], "free": d["free_flow_min"], "ref": d["model"]["nandhni-p0b-model-fix"]["mean_min"],
                 "base": d["model"]["baseline"]["mean_min"], "shape": [v for c in d["shape"] for v in XY(*c)]} for d in r["dirs"]]} for r in P["routes"]]
data["costs"] = json.load(open(A + "costs/costs.json"))["packages"] if os.path.exists(A + "costs/costs.json") else []
data["hubs"] = json.load(open(A + "hubs/hubs.json"))
# tram lines (OSM railway=tram, R1) in net metres, simplified
from shapely.geometry import LineString
tr = []
for e in ET.parse("../../analysis/out/trams/patch_tram.edg.xml").getroot().iter("edge"):
    sh = e.get("shape")
    if not sh: continue
    g = LineString([tuple(map(float, p.split(","))) for p in sh.split()]).simplify(4)
    tr.append([round(v) for xy in g.coords for v in xy])
data["trams"] = tr
# transit (buses and trams simulated from the CTP timetable): per-version summary from pt_compare2.json if present
if os.path.exists(A + "pt/compare2.json"): data["transit"] = json.load(open(A + "pt/compare2.json"))
data["refs"] = json.load(open(A + "refs.json"))
# replay
R = {"step_s": 4, "start_s": 1500, "scen": {}}
for key, s in (("ref", "nandhni-p0b-model-fix"), ("final", "nandhni-final")):
    f = A + f"replay/{s}/fcd.xml"
    if not os.path.exists(f): print("no replay for", s); continue
    W, S_, E, N = 21.298, 46.157, 21.336, 46.186; frames = []; k = 0
    for _, el in ET.iterparse(f):
        if el.tag != "timestep": continue
        if k % 2 == 0:
            fr = []
            for v in el:
                x, y = float(v.get("x")), float(v.get("y"))
                if W < x < E and S_ < y < N: fr += [*XY(x, y), round(float(v.get("speed")) * 3.6)]
            frames.append(fr)
        k += 1; el.clear()
    R["scen"][key] = frames; print("replay", key, len(frames), "frames")
R["box"] = XY(21.298, 46.157) + XY(21.336, 46.186)
json.dump(R, open("../../webapp/replay.json", "w"), separators=(",", ":"))
open(D + ".tmp", "w").write(json.dumps(data, separators=(",", ":"), ensure_ascii=False)); os.replace(D + ".tmp", D)
print("data.json", os.path.getsize(D), "replay.json", os.path.getsize("../../webapp/replay.json"))
