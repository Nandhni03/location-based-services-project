"""How Arad's neighbourhoods are connected to each other (adjacent pairs) and to the centre.
Walk/bike: shortest path on the OSM walk network between home-weighted centres; detour factor = network / straight
distance (1.0 = perfectly direct; above about 1.5 = poorly connected). Car: peak and free-flow minutes from the
SUMO-based matrices (analysis/neighbourhoods.py, reference model). Barrier = the straight line crosses the Mureș or a railway.
usage (from arad-metro/arad-metro): connectivity.py"""
import json, itertools, numpy as np, pandas as pd, geopandas as gpd, networkx as nx, sumolib
from scipy.spatial import cKDTree
from shapely.geometry import LineString, Point
G = "data/arad-metro.gpkg"; O = "../../analysis/out/"; CRS = 3844
rd = gpd.read_file(G, layer="gis_osm_roads_free").to_crs(CRS); rd = rd[~rd.fclass.isin(["motorway", "motorway_link"])]
g = nx.Graph()
for geom in rd.geometry:
    cs = [(round(x, 1), round(y, 1)) for x, y in geom.coords]
    for a, b in zip(cs[:-1], cs[1:]): g.add_edge(a, b, w=float(np.hypot(a[0] - b[0], a[1] - b[1])))
nodes = list(g.nodes); tree = cKDTree(np.array(nodes))
nb = gpd.read_file(O + "neighbourhoods/neighbourhoods.gpkg").to_crs(CRS)
homes = gpd.read_file(O + "access/homes_access.gpkg").to_crs(CRS)
anc = {}
for _, r in nb.iterrows():
    h = homes[homes["name"] == r["name"]]
    if len(h) >= 5: p = Point((h.geometry.x * h.w).sum() / h.w.sum(), (h.geometry.y * h.w).sum() / h.w.sum())
    else: p = r.geometry.representative_point()
    anc[r["name"]] = p
snap = {n: nodes[tree.query([p.x, p.y])[1]] for n, p in anc.items()}
water = gpd.read_file(G, layer="gis_osm_water_a_free").to_crs(CRS); river = water[water.area > 20000].union_all()
rail = gpd.read_file(G, layer="gis_osm_railways_free").to_crs(CRS); rail = rail[rail.fclass.isin(["rail"])].union_all() if "fclass" in rail else rail.union_all()
peak = pd.read_csv(O + "neighbourhoods/car_minutes_peak.csv", index_col=0); free = pd.read_csv(O + "neighbourhoods/car_minutes_freeflow.csv", index_col=0)
geo = {r["name"]: r.geometry.buffer(25) for _, r in nb.iterrows()}
pairs = [(a, b) for a, b in itertools.combinations(sorted(geo), 2) if geo[a].intersects(geo[b])]
if "Centru" in geo: pairs += [(a, "Centru") for a in geo if a != "Centru" and (a, "Centru") not in pairs and ("Centru", a) not in pairs]
rows = []
for a, b in pairs:
    try: net_m = nx.shortest_path_length(g, snap[a], snap[b], weight="w")
    except nx.NetworkXNoPath: net_m = np.nan
    s = anc[a].distance(anc[b]); line = LineString([anc[a], anc[b]])
    adj = geo[a].intersects(geo[b])
    cp = np.nanmean([peak.loc[a, b], peak.loc[b, a]]) if a in peak.index and b in peak.columns else np.nan
    cf = np.nanmean([free.loc[a, b], free.loc[b, a]]) if a in free.index and b in free.columns else np.nan
    rows.append(dict(a=a, b=b, adjacent=adj, straight_m=round(s), walk_m=round(net_m) if net_m == net_m else None, detour=round(net_m / s, 2) if s > 0 else None,
        walk_min=round(net_m / 80, 1), bike_min=round(net_m / 250, 1), car_peak_min=round(cp, 1), car_free_min=round(cf, 1),
        river=bool(line.intersects(river)), railway=bool(line.intersects(rail))))
df = pd.DataFrame(rows); df.to_csv(O + "neighbourhoods/connections.csv", index=False)
adjd = df[df.adjacent]
print("adjacent pairs", len(adjd)); print(adjd.sort_values("detour", ascending=False).head(12).to_string(index=False))
print("\nto Centru:"); print(df[df.b == "Centru"].sort_values("walk_min")[["a", "walk_min", "bike_min", "car_peak_min", "car_free_min", "detour", "river", "railway"]].to_string(index=False))
# hood-level summary
hs = []
for n in geo:
    d = adjd[(adjd.a == n) | (adjd.b == n)]
    hs.append(dict(name=n, neighbours=len(d), mean_detour=round(d.detour.mean(), 2) if len(d) else None, worst_link=(d.sort_values("detour").iloc[-1][["a", "b"]].tolist() if len(d) else None)))
pd.DataFrame(hs).to_csv(O + "neighbourhoods/connectivity_by_hood.csv", index=False)
json.dump({n: [anc[n].x, anc[n].y] for n in anc}, open(O + "neighbourhoods/anchors_3844.json", "w"))
