"""Three ways to get around Arad: walking, cycling and car (Nandhni, 16 Dec 2026), plus the cycling network and
the Lunca Muresului greenway scenario.

Network: full OpenStreetMap tags (valhalla/custom_files/arad.osm.pbf -> analysis/out/cycling/osm_lines.gpkg).
Cycling stress: a simplified Level of Traffic Stress (Mekuria, Furth & Nixon 2012), adapted to OSM tags:
  LTS 1 = cycle track/path, living street, pedestrian street open to bikes
  LTS 2 = residential, service, unclassified, track; or tertiary with a painted lane; or any road with maxspeed <= 30
  LTS 3 = tertiary without a lane; secondary/primary with a painted lane
  LTS 4 = secondary/primary/trunk without a cycle facility
"Comfortable cycling" = LTS 1-2 only (what most people will ride, Dill & McNeil 2013 "interested but concerned").
Speeds: walk 4.8 km/h (80 m/min), bike 15 km/h (250 m/min), car = speed limit x 0.6 in the urban area (peak; checked
against the SUMO peak matrix in the output), outside it the limit x 0.85.
Destinations: the same six daily needs as the walking index (OSM + frequent CTP stops), and nature = the edge of
Padurea Ceala / Parcul Natural Lunca Muresului and other forests over 300 ha.
Greenway scenario: a continuous LTS 1 route along the Mures from the centre to the Ceala forest edge, on existing
riverside ways where they exist (upgraded to LTS 1) plus short new links across gaps.
usage (from arad-metro/arad-metro, host python with geopandas): three_modes.py"""
import json, re, os, numpy as np, pandas as pd, geopandas as gpd
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.csgraph import dijkstra, connected_components
from scipy.spatial import cKDTree
from shapely.geometry import LineString, Point

G = "data/arad-metro.gpkg"; OSM = "../../analysis/out/cycling/osm_lines.gpkg"; AREAS = "../../analysis/out/cycling/osm_areas.gpkg"
NBF = "../../analysis/out/neighbourhoods/neighbourhoods.gpkg"; HOMES = "../../analysis/out/access/homes_access.gpkg"
HEX = "../../other/for-nandhni/3-scenario-data/population-and-services-zizi/arad_poi.gpkg"
O = "../../analysis/out/cycling/"; CRS = 3844; os.makedirs(O, exist_ok=True)
WALK, BIKE = 80.0, 250.0

# ---------- network with tags ----------
ln = gpd.read_file(OSM).to_crs(CRS)
tags = ln.other_tags.fillna("")
def tag(k): return tags.str.extract(r'"' + re.escape(k) + r'"=>"([^"]*)"')[0].fillna("")
for k in ["cycleway", "cycleway:right", "cycleway:left", "cycleway:both", "bicycle", "maxspeed", "foot", "access", "area"]:
    ln[k] = tag(k).to_numpy()
hw = ln.highway.fillna("")
ln = ln[~hw.isin(["construction", "proposed", "services", "platform", "raceway", "bus_stop", "elevator", "corridor"]) & (ln["area"] != "yes")].copy()
hw = ln.highway
lane = ln[["cycleway", "cycleway:right", "cycleway:left", "cycleway:both"]].isin(["lane", "track", "opposite_lane"]).any(axis=1)
track = ln[["cycleway", "cycleway:right", "cycleway:left", "cycleway:both"]].isin(["track"]).any(axis=1)
path_bike = (hw == "cycleway") | (hw.isin(["path", "footway", "track", "bridleway"]) & ln.bicycle.isin(["designated"]))
ms = pd.to_numeric(ln.maxspeed.str.extract(r"(\d+)")[0], errors="coerce")
ms = ms.fillna(hw.map({"motorway": 130, "trunk": 100, "primary": 50, "secondary": 50, "tertiary": 50}).fillna(50))
ms = ms.where(~ln.maxspeed.eq("RO:rural"), 90).where(~ln.maxspeed.eq("RO:urban"), 50)
lts = pd.Series(2, index=ln.index)
lts[hw.isin(["secondary", "primary", "trunk", "secondary_link", "primary_link", "trunk_link"])] = 4
lts[hw.isin(["secondary", "primary", "secondary_link", "primary_link"]) & lane] = 3
lts[hw.isin(["tertiary", "tertiary_link"])] = 3
lts[hw.isin(["tertiary", "tertiary_link"]) & lane] = 2
lts[(ms <= 30) & ~hw.isin(["trunk", "primary"])] = np.minimum(lts[(ms <= 30) & ~hw.isin(["trunk", "primary"])], 2)
lts[path_bike | track | hw.isin(["living_street"]) | (hw.eq("pedestrian") & ln.bicycle.isin(["yes", "designated"]))] = 1
bike_ok = ~hw.isin(["motorway", "motorway_link", "steps", "footway", "pedestrian"]) | path_bike | ln.bicycle.isin(["yes", "designated", "permissive"])
bike_ok &= ~ln.bicycle.isin(["no", "use_sidepath"]) | path_bike
walk_ok = ~hw.isin(["motorway", "motorway_link", "trunk", "trunk_link", "cycleway"]) | ln.foot.isin(["yes", "designated"])
car_ok = hw.isin(["motorway", "motorway_link", "trunk", "trunk_link", "primary", "primary_link", "secondary", "secondary_link",
                  "tertiary", "tertiary_link", "unclassified", "residential", "living_street", "service"]) & ~ln.access.isin(["no", "private"])
ln["lts"] = lts; ln["infra"] = np.where(path_bike | track, "cycle path or track", np.where(lane, "painted lane", ""))
ln["bike_ok"], ln["walk_ok"], ln["car_ok"], ln["ms"] = bike_ok, walk_ok, car_ok, ms

# ---------- graph ----------
idx = {}
def nid(p):
    k = idx.get(p)
    if k is None: k = idx[p] = len(idx)
    return k
E = []  # (i, j, length, row)
for r, geom in zip(range(len(ln)), ln.geometry):
    for line in getattr(geom, "geoms", [geom]):
        cs = [(round(x, 1), round(y, 1)) for x, y in line.coords]
        for a, b in zip(cs[:-1], cs[1:]):
            if a != b: E.append((nid(a), nid(b), float(np.hypot(a[0] - b[0], a[1] - b[1])), r))
E = np.array(E); I, J, L, R = E[:, 0].astype(int), E[:, 1].astype(int), E[:, 2], E[:, 3].astype(int)
N = len(idx); XY = np.array(list(idx.keys())); tree = cKDTree(XY)
LTS = ln.lts.to_numpy()[R]; BOK = ln.bike_ok.to_numpy()[R]; WOK = ln.walk_ok.to_numpy()[R]; COK = ln.car_ok.to_numpy()[R]
cityg_nb = gpd.read_file(NBF).to_crs(CRS)
urban = cityg_nb.geometry.union_all().buffer(500)
import shapely
mid = shapely.points((XY[I] + XY[J]) / 2); inurb = shapely.contains(urban, mid)
SPD = ln.ms.to_numpy()[R] * np.where(inurb, 0.6, 0.85) * 1000 / 60  # m/min
print("network:", N, "nodes", len(E), "segments")

def graph(mask, cost):
    m = mask & np.isfinite(cost)
    return csr_matrix(coo_matrix((cost[m], (I[m], J[m])), shape=(N, N)))
def nets(extra=None):
    e = {"walk": graph(WOK, L / WALK), "bike_comfort": graph(BOK & (LTS <= 2), L / BIKE),
         "bike_any": graph(BOK, L / BIKE), "car": graph(COK, L / np.maximum(SPD, 1))}
    if extra is not None:  # greenway: extra LTS-1 segments for walk and both bike networks
        ei, ej, el = extra
        for k, sp in (("walk", WALK), ("bike_comfort", BIKE), ("bike_any", BIKE)):
            e[k] = (e[k] + csr_matrix(coo_matrix((el / sp, (ei, ej)), shape=(N, N)))).tocsr()
    return e

# ---------- destinations ----------
pois = pd.concat([gpd.read_file(G, layer=l) for l in ("gis_osm_pois_free", "gis_osm_pois_a_free", "gis_osm_transport_free")]).to_crs(CRS)
pois["geometry"] = pois.geometry.representative_point()
lu = gpd.read_file(G, layer="gis_osm_landuse_a_free").to_crs(CRS)
NEEDS = {"food shop": ["supermarket", "convenience", "greengrocer", "bakery", "butcher", "marketplace", "mall", "department_store", "general"],
         "pharmacy or doctor": ["pharmacy", "doctors", "clinic", "hospital"], "school": ["school", "kindergarten"],
         "park": ["park", "playground", "recreation_ground"], "tram or bus stop": ["railway_station", "railway_halt"],
         "post, bank or library": ["post_office", "bank", "library", "town_hall"]}
SRC = {}; PTS = {}
for need, cls in NEEDS.items():
    pts = [p.coords[0] for p in pois[pois.fclass.isin(cls)].geometry]
    if need == "park":
        for poly in lu[lu.fclass.isin(["park", "recreation_ground"])].geometry:
            for part in getattr(poly, "geoms", [poly]): pts += list(part.exterior.coords)[::3]
    if need == "tram or bus stop":
        st = pd.read_csv("../../other/for-nandhni/3-scenario-data/public-transport/stops.csv", encoding="utf-8-sig")
        st = st[st.departures_7_to_8_weekday >= 4]
        pts += [p.coords[0] for p in gpd.GeoSeries(gpd.points_from_xy(st.lon, st.lat), crs=4326).to_crs(CRS)]
    PTS[need] = np.array(pts); d, s = tree.query(np.array(pts)); SRC[need] = np.unique(s[d < 150])
ar = gpd.read_file(AREAS).to_crs(CRS); ar["ha"] = ar.area / 1e4
nature = ar[((ar.landuse == "forest") | (ar.natural == "wood") | (ar.leisure == "nature_reserve")) & (ar.ha > 300)]
cityg = cityg_nb[cityg_nb.kind == "Arad"].geometry.union_all()
npts = []
for poly in nature.geometry:
    for part in getattr(poly, "geoms", [poly]):
        b = part.exterior
        for t in np.arange(0, b.length, 60):
            p = b.interpolate(t)
            if p.distance(cityg) < 15000: npts.append(p.coords[0])
PTS["nature"] = np.array(npts); d, s = tree.query(np.array(npts)); SRC["nature"] = np.unique(s[d < 120])
print("nature entry nodes:", len(SRC["nature"]))

# ---------- residents on homes ----------
h = gpd.read_file(HOMES).to_crs(CRS); nb = cityg_nb
h = h[h.name.isin(set(nb.name))].reset_index(drop=True)
hx = gpd.read_file(HEX, layer="population_hex").to_crs(CRS)[["pop_combined", "geometry"]]
hx = hx[hx.pop_combined > 0].reset_index().rename(columns={"index": "hex"})
j = gpd.sjoin(h[["w", "geometry"]], hx, how="left", predicate="within"); j = j[~j.index.duplicated()]
h["res"] = (j.w / j.groupby("hex").w.transform("sum") * j.pop_combined).fillna(0).to_numpy()
HXY = np.array([p.coords[0] for p in h.geometry]); hd, hn = tree.query(HXY)
W = h.res.to_numpy(); print(f"residents on homes: {W.sum():,.0f}")

MASK = {"walk": WOK, "bike_comfort": BOK & (LTS <= 2), "bike_any": BOK, "car": COK}
def snap(mode, mask=None):
    """Nodes a home or a destination can attach to: only pieces of this mode's network with at least 200 nodes,
    so nobody is attached to an isolated car park or a stub of path that leads nowhere."""
    m = MASK[mode] if mask is None else mask
    g_ = csr_matrix(coo_matrix((np.ones(m.sum()), (I[m], J[m])), shape=(N, N)))
    _, lab_ = connected_components(g_, directed=False); sz = np.bincount(lab_)
    nodes = np.unique(np.concatenate([I[m], J[m]])); nodes = nodes[sz[lab_[nodes]] >= 200]; t = cKDTree(XY[nodes])
    return nodes, t
def times(net, mode, mask=None):
    nodes, t = snap(mode, mask)
    out = {}
    for k, pts in PTS.items():
        d, s_ = t.query(pts); src = np.unique(nodes[s_[d < (200 if k == "nature" else 150)]])
        D = dijkstra(net, directed=False, indices=src, min_only=True, limit=120)
        out[k] = D
    d, s_ = t.query(HXY)
    return {k: v[nodes[s_]] + d / WALK for k, v in out.items()}
NETS = nets()
RES = {}
for mode, net in NETS.items():
    M = times(net, mode); six = np.all([M[k] <= 15 for k in NEEDS], axis=0); RES[mode] = (M, six)
    print(f"{mode:13s} all six in 15 min: {W[six].sum()/W.sum()*100:5.1f}% | nature in 15 min: {W[M['nature']<=15].sum()/W.sum()*100:5.1f}% | median min to nature {np.median(M['nature'][np.isfinite(M['nature'])]):.1f}")

# ---------- cycling network: infrastructure, components, stress ----------
inf = ln[ln.infra != ""].copy(); inf["km"] = inf.length / 1000
km = inf.groupby("infra").km.sum().round(1).to_dict()
mI = np.isin(R, np.where(ln.infra.to_numpy() != "")[0])
n_c, lab = connected_components(csr_matrix(coo_matrix((np.ones(mI.sum()), (I[mI], J[mI])), shape=(N, N))), directed=False)
seg_comp = lab[I[mI]]; comp_km = pd.Series(L[mI]).groupby(seg_comp).sum().sort_values(ascending=False) / 1000
comp_km = comp_km[comp_km > 0.05]
ltskm = pd.Series(L[BOK]).groupby(LTS[BOK]).sum().div(1000).round(1).to_dict()
# within the city only
inc = shapely.contains(cityg.buffer(300), mid)
ltskm_city = pd.Series(L[BOK & inc]).groupby(LTS[BOK & inc]).sum().div(1000).round(1).to_dict()
km_city = pd.Series(L[mI & inc]).groupby(ln.infra.to_numpy()[R][mI & inc]).sum().div(1000).round(1).to_dict()
print("cycle infrastructure km (metro):", km, "| in the city:", km_city)
print("pieces of cycle infrastructure:", len(comp_km), "largest km:", comp_km.head(5).round(2).tolist())
print("bikeable km by stress (city):", ltskm_city)

# neighbourhood-to-neighbourhood: share of pairs connected on comfortable network within 1.3x the direct bike route
hood = nb[nb.kind == "Arad"].copy(); hood["c"] = hood.geometry.representative_point()
cd, cn = tree.query(np.array([p.coords[0] for p in hood.c]))
Dany = dijkstra(NETS["bike_any"], directed=False, indices=cn)[:, cn]
Dcom = dijkstra(NETS["bike_comfort"], directed=False, indices=cn)[:, cn]
iu = np.triu_indices(len(cn), 1)
pair_ok = (Dcom[iu] <= 1.3 * Dany[iu])
print(f"neighbourhood pairs linked by comfortable cycling (<=30% detour): {pair_ok.mean()*100:.0f}% of {len(pair_ok)}")

# ---------- greenway scenario: centre -> Padurea Ceala along the Mures ----------
riv = gpd.read_file(G, layer="gis_osm_waterways_free").to_crs(CRS); riv = riv[riv.fclass == "river"].geometry.union_all()
corr = riv.buffer(450)
cen = nb[nb.name == "Centru"].geometry.iloc[0].representative_point()
start_pt = shapely.ops.nearest_points(riv, cen)[0]
ceala = nature.loc[nature.ha.idxmax()].geometry if False else None
forest = ar[(ar.landuse == "forest") & (ar.ha > 2000)].geometry.union_all()
end_pt = shapely.ops.nearest_points(forest.boundary, start_pt)[0]
_n, _t = snap("bike_comfort"); s0 = _n[_t.query(start_pt.coords[0])[1]]; e0 = _n[_t.query(end_pt.coords[0])[1]]
incor = shapely.contains(corr, mid)
cost = np.where(incor, 1.0, 6.0) * L * np.where(LTS <= 2, 1.0, 2.0)  # prefer riverside, low-stress ways
g = graph(BOK | WOK, cost)
dist, pred = dijkstra(g, directed=False, indices=s0, return_predecessors=True)
path = [e0]
while path[-1] != s0 and pred[path[-1]] >= 0: path.append(pred[path[-1]])
path = path[::-1]
pairs = set(zip(path[:-1], path[1:])) | set(zip(path[1:], path[:-1]))
on = np.array([(a, b) in pairs for a, b in zip(I, J)])
glen = L[on].sum()
state = np.where(~BOK, "no cycling allowed today (footway)", np.where(LTS <= 2, "calm today", "stressful today"))
before = pd.Series(L[on]).groupby(state[on]).sum().div(1000).round(2).to_dict()
fix = pd.DataFrame({"street": ln.name.to_numpy()[R][on], "highway": ln.highway.to_numpy()[R][on], "state": state[on], "m": L[on]})
fix = fix[fix.state != "calm today"].groupby(["street", "highway", "state"], dropna=False).m.sum().round().sort_values(ascending=False)
print("greenway sections to build or upgrade:"); print(fix.head(15).to_string())
fix.to_csv(O + "greenway_fixes.csv")
print(f"greenway: {glen/1000:.1f} km, today by stress: {before}")
LTS_g = LTS.copy(); LTS_g[on] = 1
# extra: also add the river-bank connectors (gaps) as new links where nodes on the path are > 0 apart is not needed; the path is continuous.
NETS_G = dict(NETS)
NETS_G["bike_comfort"] = graph(BOK & (LTS_g <= 2) | on, L / BIKE)
NETS_G["walk"] = graph(WOK | on, L / WALK)
RES_G = {}
GM = {"walk": WOK | on, "bike_comfort": (BOK & (LTS_g <= 2)) | on}
for mode in ("walk", "bike_comfort"):
    RES_G[mode] = times(NETS_G[mode], mode, GM[mode])["nature"]
gw = gpd.GeoDataFrame(geometry=[LineString([XY[a], XY[b]]) for a, b in zip(path[:-1], path[1:])], crs=CRS)
gw["lts_today"] = [int(LTS[np.where(((I == a) & (J == b)) | ((I == b) & (J == a)))[0][0]]) if (((I == a) & (J == b)) | ((I == b) & (J == a))).any() else 2 for a, b in zip(path[:-1], path[1:])]
gw.to_file(O + "greenway.gpkg", driver="GPKG")

# ---------- per neighbourhood table ----------
h["walk_six"] = RES["walk"][1]; h["bike_six"] = RES["bike_comfort"][1]; h["bikeany_six"] = RES["bike_any"][1]; h["car_six"] = RES["car"][1]
for m in NETS: h[m + "_nature"] = np.minimum(RES[m][0]["nature"], 120)
h["walk_nature_g"] = np.minimum(RES_G["walk"], 120); h["bike_nature_g"] = np.minimum(RES_G["bike_comfort"], 120)
car_peak = pd.read_csv("../../analysis/out/neighbourhoods/car_minutes_peak.csv", index_col=0)
rows = []
for name, df in h.groupby("name"):
    w = df.res.to_numpy()
    if w.sum() < 1: continue
    pct = lambda col: round(w[df[col].to_numpy()].sum() / w.sum() * 100, 1)
    avg = lambda col: round(float(np.average(df[col], weights=w)), 1)
    rows.append({"neighbourhood": name, "residents": round(w.sum()),
                 "walk_all_six_pct": pct("walk_six"), "bike_comfort_all_six_pct": pct("bike_six"), "bike_any_all_six_pct": pct("bikeany_six"), "car_all_six_pct": pct("car_six"),
                 "walk_min_nature": avg("walk_nature"), "bike_comfort_min_nature": avg("bike_comfort_nature"), "bike_any_min_nature": avg("bike_any_nature"), "car_min_nature": avg("car_nature"),
                 "walk_min_nature_greenway": avg("walk_nature_g"), "bike_min_nature_greenway": avg("bike_nature_g"),
                 "car_peak_min_to_centre": float(car_peak.loc[name, "Centru"]) if name in car_peak.index else None})
tab = pd.DataFrame(rows).sort_values("residents", ascending=False)
tab.to_csv(O + "three_modes_by_neighbourhood.csv", index=False)
print(tab.to_string(index=False))
pc = lambda b: round(float(W[b].sum() / W.sum() * 100), 1)
city = {"residents": round(W.sum()),
        "all_six_15": {"walk": pc(RES["walk"][1]), "bike_comfort": pc(RES["bike_comfort"][1]), "bike_any": pc(RES["bike_any"][1]), "car": pc(RES["car"][1])},
        "nature_15": {m: pc(RES[m][0]["nature"] <= 15) for m in NETS},
        "nature_15_greenway": {"walk": pc(RES_G["walk"] <= 15), "bike_comfort": pc(RES_G["bike_comfort"] <= 15)},
        "nature_30_walk": {"today": pc(RES["walk"][0]["nature"] <= 30), "greenway": pc(RES_G["walk"] <= 30)},
        "infra_km_city": km_city, "infra_km_metro": km, "infra_pieces": int(len(comp_km)), "largest_piece_km": round(float(comp_km.iloc[0]), 1),
        "largest_piece_share": round(float(comp_km.iloc[0] / comp_km.sum() * 100), 1),
        "lts_km_city": {int(k): v for k, v in ltskm_city.items()}, "pairs_comfortable_pct": round(float(pair_ok.mean() * 100), 1),
        "greenway_km": round(glen / 1000, 1), "greenway_today_km": before}
json.dump(city, open(O + "three_modes_city.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(city, indent=1, ensure_ascii=False))
# for maps
ln[["osm_id", "name", "highway", "lts", "infra", "bike_ok", "geometry"]].to_file(O + "lts.gpkg", driver="GPKG")
gpd.GeoDataFrame({"comp": seg_comp, "km": comp_km.reindex(seg_comp).to_numpy()},
                 geometry=[LineString([XY[a], XY[b]]) for a, b in zip(I[mI], J[mI])], crs=CRS).to_file(O + "infra_pieces.gpkg", driver="GPKG")
