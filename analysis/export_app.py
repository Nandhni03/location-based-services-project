"""Export everything the web app draws into webapp/data.json (coordinates = SUMO net metres).
Run from arad-metro/arad-metro: .venv/bin/python ../../analysis/export_app.py"""
import json, xml.etree.ElementTree as ET, numpy as np, pandas as pd, geopandas as gpd, sumolib
from shapely.geometry import LineString, Polygon, box, mapping
from shapely.ops import transform
OUT = "../../webapp/data.json"; G = "data/arad-metro.gpkg"
net = sumolib.net.readNet("scenarios/nandhni-p0b-model-fix/build/net.xml")
x0, y0 = net.convertLonLat2XY(21.235, 46.105); x1, y1 = net.convertLonLat2XY(21.425, 46.245)
clip = box(x0, y0, x1, y1)
R = lambda v: int(round(v))
CLS = {"motorway": 0, "trunk": 1, "primary": 1, "secondary": 2, "tertiary": 2, "unclassified": 3, "residential": 3, "living_street": 3}
# one segment per street piece, both directions merged
seg_of, segs = {}, []
for e in net.getEdges():
    if e.getFunction() == "internal": continue
    t = e.getType().replace("highway.", "").replace("_link", "")
    if t not in CLS: continue
    shp = e.getShape()
    if not LineString(shp).intersects(clip): continue
    k = tuple(sorted((e.getFromNode().getID(), e.getToNode().getID()))) + (e.getName(),)
    if k not in seg_of:
        line = LineString(shp).simplify(3)
        seg_of[k] = len(segs)
        segs.append({"c": CLS[t], "n": e.getName() or "", "p": [v for xy in line.coords for v in (R(xy[0]), R(xy[1]))], "len": e.getLength()})
    seg_of[e.getID()] = seg_of[k]
def edge_wait(s):
    w = {}
    for sd in ("seed-1", "seed-2", "seed-3"):
        for e in ET.parse(f"scenarios/{s}/out/{sd}/edgedata.xml").getroot().iter("edge"):
            i = seg_of.get(e.get("id"))
            if i is None: continue
            w.setdefault(i, [0, 0]); w[i][0] += float(e.get("waitingTime", 0)) / 3 / 3600; w[i][1] += float(e.get("entered", 0)) / 3
    return w
def deletes(path):
    try: return [d.get("id") for d in ET.parse(path).getroot().iter("delete")]
    except FileNotFoundError: return []
def segids(ids): return sorted({seg_of[i] for i in ids if i in seg_of})
sq = deletes("scenarios/nandhni-square-lazar-full/patch.edg.xml")
transit = ["75981757#0", "704784153#0", "209742259#0"]
school = deletes("scenarios/nandhni-pa-school-streets/school-only.edg.xml")
z30 = open("scenarios/nandhni-pa-zone30/zone30-edges.txt").read().split()
sig = [("Dragalina × Bălcescu", "1835556113"), ("Revoluției × Horia", "5150023241"), ("Șaguna × Mărășești", "5174315671"), ("Piața Spitalului", "6431847912")]
traian = ["209747597", "209747600"]
rev = ["1489927877", "1106556799#1", "19796811#1", "1489927873#0", "608272179#0"]
flt = [x[1] for x in json.load(open("../../analysis/out/extras/sector_filters.json"))]
vla = [l.split('"')[1] for l in open("../../analysis/out/extras/zone30_vlaicu.edg.xml") if "<edge " in l]
edge = [{"n": "Ring junction upgrade", "p": [R(v) for v in net.getNode(i).getCoord()]} for i in ("278161585", "1280069344", "11171756198", "13283010752", "1738387065")]
ring = [{"n": "Ring junction upgrade", "p": [R(v) for v in net.getNode(i).getCoord()]} for i in ("243532325", "132285367")]
allsig = [{"n": "", "p": [R(v) for v in net.getNode(n.getID()).getCoord()]} for n in net.getNodes() if n.getType() == "traffic_light"]
sigpts = [{"n": n, "p": [R(v) for v in net.getNode(i).getCoord()]} for n, i in sig]
SC = [
 ("ref", "nandhni-p0b-model-fix", {}),
 ("square", "nandhni-pa-square-lazar", {"closed": segids(sq), "transit": segids(transit)}),
 ("school", "nandhni-pa-school-streets", {"closed": segids(school)}),
 ("zone30", "nandhni-pa-zone30", {"slow": segids(z30)}),
 ("combined", "nandhni-pa-combined", {"closed": segids(sq + school), "transit": segids(transit), "slow": segids(z30)}),
 ("signals", "nandhni-pa-signals", {"closed": segids(sq + school), "transit": segids(transit), "slow": segids(z30), "signals": sigpts}),
 ("allsig", "nandhni-p0b-allsignals", {"signals": allsig}),
 ("alllights", "nandhni-pa-alllights", {"closed": segids(sq + school), "transit": segids(transit), "slow": segids(z30), "signals": allsig}),
 ("traian", "nandhni-pb-traian", {"closed": segids(sq + school), "transit": segids(transit + traian), "slow": segids(z30), "signals": allsig}),
 ("revolutiei", "nandhni-pc-revolutiei", {"closed": segids(sq + school), "transit": segids(transit + rev), "slow": segids(z30), "signals": allsig}),
 ("best", "nandhni-pbc-best", {"closed": segids(sq + school), "transit": segids(transit + traian + rev), "slow": segids(z30), "signals": allsig}),
 ("sectors", "nandhni-pb-sectors", {"closed": segids(sq + school), "transit": segids(transit + traian + rev), "slow": segids(z30), "signals": allsig, "filter": segids(flt)}),
 ("final", "nandhni-final", {"closed": segids(sq + school), "transit": segids(transit + traian + rev), "slow": segids(z30 + vla), "signals": allsig, "filter": segids(flt)}),
 ("finalring", "nandhni-final-ring", {"closed": segids(sq + school), "transit": segids(transit + traian + rev), "slow": segids(z30 + vla), "signals": allsig + ring, "filter": segids(flt)}),
 ("finalring2", "nandhni-plan", {"closed": segids(sq + school), "transit": segids(transit + traian + rev), "slow": segids(z30 + vla), "signals": allsig + ring + edge, "filter": segids(flt)}),
 ("reft", "nandhni-p0b-trams", {}),
 ("finalt", "nandhni-final-trams", {"closed": segids(sq + school), "transit": segids(transit + traian + rev), "slow": segids(z30 + vla), "signals": allsig, "filter": segids(flt)}),
 ("finalrt", "nandhni-final-ring-trams", {"closed": segids(sq + school), "transit": segids(transit + traian + rev), "slow": segids(z30 + vla), "signals": allsig + ring, "filter": segids(flt)}),
 ("transit", "nandhni-transit", {"closed": segids(sq + school), "transit": segids(transit + traian + rev), "slow": segids(z30 + vla), "signals": allsig + ring, "filter": segids(flt)}),
]
scen = {}
import os
for key, folder, ch in SC:
    if not all(os.path.exists(f"scenarios/{folder}/out/seed-{i}/stats.xml") and open(f"scenarios/{folder}/out/seed-{i}/tripinfo.xml").read()[-200:].strip().endswith("</tripinfos>") for i in (1, 2, 3)):
        print("skip (no finished full run)", key); continue
    w = edge_wait(folder)
    scen[key] = {"w": {str(i): [round(a, 2), round(b)] for i, (a, b) in w.items() if a >= 0.02 or b >= 20}, **ch}
    print(key, len(scen[key]["w"]))
def to_xy(geom):
    return transform(lambda x, y, z=None: net.convertLonLat2XY(x, y) if np.isscalar(x) else tuple(zip(*[net.convertLonLat2XY(a, b) for a, b in zip(x, y)])), geom)
def polys(geom, tol):
    out = []
    for p in getattr(geom, "geoms", [geom]):
        if p.geom_type != "Polygon" or p.is_empty: continue
        p = p.simplify(tol)
        if p.is_empty: continue
        out.append([v for xy in p.exterior.coords for v in (R(xy[0]), R(xy[1]))])
    return out
wat = gpd.read_file(G, layer="gis_osm_water_a_free").to_crs(4326)
water = []
for g in wat.geometry:
    gx = to_xy(g).intersection(clip)
    if gx.area > 2000: water += polys(gx, 6)
lu = gpd.read_file(G, layer="gis_osm_landuse_a_free").to_crs(4326)
parks = []
for g in lu[lu.fclass.isin(["park", "forest", "recreation_ground", "cemetery"])].geometry:
    gx = to_xy(g).intersection(clip)
    if gx.area > 3000: parks += polys(gx, 6)
rail = []
for g in gpd.read_file(G, layer="gis_osm_railways_free").to_crs(4326).geometry:
    gx = to_xy(g).intersection(clip)
    for l in getattr(gx, "geoms", [gx]):
        if l.geom_type == "LineString" and l.length > 50:
            rail.append([v for xy in l.simplify(5).coords for v in (R(xy[0]), R(xy[1]))])
nb = gpd.read_file("../../analysis/out/neighbourhoods/neighbourhoods.gpkg").to_crs(4326)
acc = pd.read_csv("../../analysis/out/access/access_by_neighbourhood.csv").set_index("neighbourhood")
dly = pd.read_csv("../../analysis/out/neighbourhoods/neighbourhoods.csv")
dcol = [c for c in dly.columns if "delay" in c.lower()]
dly = dly.set_index(dly.columns[0])
hoods = []
for _, r in nb.iterrows():
    gx = to_xy(r.geometry)
    a = acc.loc[r["name"]] if r["name"] in acc.index else None
    c = gx.representative_point()
    hoods.append({"n": r["name"], "poly": polys(gx, 15), "lab": [R(c.x), R(c.y)],
        "delay": round(float(dly.loc[r["name"], dcol[0]]), 2) if dcol and r["name"] in dly.index else None,
        "all6": None if a is None else float(a["all_six_pct"]), "needs": None if a is None else {k[:-2]: float(a[k]) for k in acc.columns if k.endswith(" %")}})
# 15-minute grid: 200 m cells, weighted share of homes reaching all six, and the most often missing need
h = gpd.read_file("../../analysis/out/access/homes_access.gpkg").to_crs(4326)
xy = np.array([net.convertLonLat2XY(p.x, p.y) for p in h.geometry])
h["gx"] = (xy[:, 0] // 200).astype(int); h["gy"] = (xy[:, 1] // 200).astype(int)
NEEDS = ["food shop", "pharmacy or doctor", "school", "park", "tram or bus stop", "post, bank or library"]
grid = []
for (gx, gy), d in h.groupby(["gx", "gy"]):
    if d.w.sum() < 400: continue
    miss = {n: float(((~d[n].astype(bool)) * d.w).sum()) for n in NEEDS}
    worst = max(miss, key=miss.get)
    grid.append([int(gx) * 200, int(gy) * 200, round(float((d.all6.astype(bool) * d.w).sum() / d.w.sum()), 2), NEEDS.index(worst) if miss[worst] > 0 else -1])
data = {"view": [R(x0), R(y0), R(x1), R(y1)], "segs": [[s["c"], s["n"], s["p"]] for s in segs], "scen": scen,
        "water": water, "parks": parks, "rail": rail, "hoods": hoods, "grid": grid, "needs": NEEDS}
import os; open(OUT + ".tmp", "w").write(json.dumps(data, separators=(",", ":"), ensure_ascii=False)); os.replace(OUT + ".tmp", OUT)
import os; print("segments", len(segs), "grid", len(grid), "hoods", len(hoods), "size KB", os.path.getsize(OUT) // 1024)
