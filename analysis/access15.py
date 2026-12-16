"""15-minute walking access to six daily needs, per home (OSM data, Plan step 5).
Walk network = all OSM roads/paths except motorways; 1,200 m = 15 min at 4.8 km/h.
Homes = residential or untyped buildings outside industrial/commercial land; weight = footprint
area x 4 for apartment blocks (rough dwelling proxy, no census grid yet).
usage: access15.py <gpkg> <neighbourhoods.gpkg> <outdir>"""
import sys, numpy as np, pandas as pd, geopandas as gpd, networkx as nx
from scipy.spatial import cKDTree
from shapely.geometry import Point
G, NB, OUT = sys.argv[1:4]; CRS = 3844; LIM = 1200.0
rd = gpd.read_file(G, layer="gis_osm_roads_free").to_crs(CRS)
rd = rd[~rd.fclass.isin(["motorway", "motorway_link"])]
g = nx.Graph()
for geom in rd.geometry:
    cs = [(round(x, 1), round(y, 1)) for x, y in geom.coords]
    for a, b in zip(cs[:-1], cs[1:]):
        g.add_edge(a, b, w=float(np.hypot(a[0]-b[0], a[1]-b[1])))
nodes = list(g.nodes); tree = cKDTree(np.array(nodes))
def snap(pts):  # -> node ids and snap distance
    d, i = tree.query(np.array(pts)); return [nodes[k] for k in i], d
pois = pd.concat([gpd.read_file(G, layer=l) for l in ("gis_osm_pois_free", "gis_osm_pois_a_free", "gis_osm_transport_free")]).to_crs(CRS)
pois["geometry"] = pois.geometry.representative_point()
lu = gpd.read_file(G, layer="gis_osm_landuse_a_free").to_crs(CRS)
NEEDS = {
 "food shop": ["supermarket", "convenience", "greengrocer", "bakery", "butcher", "marketplace", "mall", "department_store", "general"],
 "pharmacy or doctor": ["pharmacy", "doctors", "clinic", "hospital"],
 "school": ["school", "kindergarten"],
 "park": ["park", "playground", "recreation_ground"],
 "tram or bus stop": ["tram_stop", "bus_stop", "bus_station", "railway_station", "railway_halt"],
 "post, bank or library": ["post_office", "bank", "library", "town_hall"],
}
dist = {}
for need, cls in NEEDS.items():
    pts = [p.coords[0] for p in pois[pois.fclass.isin(cls)].geometry]
    if need == "park":  # park polygons: every boundary vertex is an entrance candidate
        for poly in lu[lu.fclass.isin(["park", "recreation_ground"])].geometry:
            for part in getattr(poly, "geoms", [poly]): pts += list(part.exterior.coords)[::3]
    src, sd = snap(pts); src = [s for s, d in zip(src, sd) if d < 150]
    dist[need] = nx.multi_source_dijkstra_path_length(g, set(src), cutoff=LIM, weight="w")
    print(need, len(pts), "places")
b = gpd.read_file(G, layer="gis_osm_buildings_a_free").to_crs(CRS)
b = b[b["type"].isin(["", "house", "apartments", "detached", "residential", "terrace", "bungalow", "semidetached_house", "dormitory"]) | b["type"].isna()]
nonres = lu[lu.fclass.isin(["industrial", "commercial", "retail", "farmyard", "cemetery", "quarry", "military"])].union_all()
b = b[~b.geometry.representative_point().within(nonres)]
b = b[b.geometry.area > 30]
b["w"] = b.geometry.area * np.where(b["type"] == "apartments", 4, 1)
c = b.geometry.representative_point()
bn, bd = snap([p.coords[0] for p in c])
for need in NEEDS:
    b[need] = [dist[need].get(n, np.inf) + d <= LIM for n, d in zip(bn, bd)]
b["needs"] = b[list(NEEDS)].sum(axis=1); b["all6"] = b.needs == 6
nb = gpd.read_file(NB).to_crs(CRS)[["name", "geometry"]]
b = gpd.sjoin(b.drop(columns=["name"], errors="ignore").set_geometry(c), nb, how="left", predicate="within").drop(columns="index_right")
def share(df, col): return (df[col] * df.w).sum() / df.w.sum() * 100
rows = []
for name, df in b.groupby("name"):
    r = {"neighbourhood": name, "homes_weight": round(df.w.sum()), "buildings": len(df), "all_six_pct": round(share(df, "all6"), 1), "mean_needs": round((df.needs * df.w).sum() / df.w.sum(), 2)}
    for need in NEEDS: r[need + " %"] = round(share(df, need), 1)
    rows.append(r)
s = pd.DataFrame(rows).sort_values("all_six_pct"); s.to_csv(f"{OUT}/access_by_neighbourhood.csv", index=False)
print(s.to_string(index=False))
print("CITY all six:", round(share(b, "all6"), 1), "%", {n: round(share(b, n), 1) for n in NEEDS})
b[["name", "type", "w", "needs", "all6"] + list(NEEDS) + ["geometry"]].to_file(f"{OUT}/homes_access.gpkg", driver="GPKG")
