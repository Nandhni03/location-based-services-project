"""Plan step 5 optimisation on the OSM walk network (Arad municipality homes).
(1) 15-minute index per home: walking minutes to the nearest place of each of six needs. Reported as
    "all six within 15 min" (strict) and as the mean of the six times (Bruno et al. 2024, Nature Cities style),
    with a population-weighted Gini for inequality between homes.
(2) Link gain: short new walking/cycling links across the railway, the Mures or the motorway, scored by how many
    residents they bring to "all six within 15 min"; chosen greedily (each pick updates the network before the next).
(3) Service location: greedy maximum coverage for three cheap facility types (service point = food shop +
    pharmacy/doctor + post/bank counter; pocket park/playground; bus stop), same objective.
Residents = census 2021 per ~400 m hexagon (teammate's pop_combined), shared among the hexagon's homes by footprint weight.
usage (from arad-metro/arad-metro): optimise_access.py"""
import json, numpy as np, pandas as pd, geopandas as gpd
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from shapely.geometry import LineString
from shapely.strtree import STRtree

G = "data/arad-metro.gpkg"; NBF = "../../analysis/out/neighbourhoods/neighbourhoods.gpkg"
HOMES = "../../analysis/out/access/homes_access.gpkg"; O = "../../analysis/out/optimise/"
CRS = 3844; LIM = 1200.0; FAR = 4000.0; SPEED = 80.0; POP = 145078
import os; os.makedirs(O, exist_ok=True)

# ---------- walk network with integer node ids ----------
rd = gpd.read_file(G, layer="gis_osm_roads_free").to_crs(CRS)
rd = rd[~rd.fclass.isin(["motorway", "motorway_link"])]
idx, w = {}, {}
def nid(p):
    k = idx.get(p)
    if k is None: k = idx[p] = len(idx)
    return k
for geom in rd.geometry:
    for line in getattr(geom, "geoms", [geom]):
        cs = [(round(x, 1), round(y, 1)) for x, y in line.coords]
        for a, b in zip(cs[:-1], cs[1:]):
            if a == b: continue
            i, j = sorted((nid(a), nid(b))); d = float(np.hypot(a[0] - b[0], a[1] - b[1]))
            w[(i, j)] = min(d, w.get((i, j), 1e9))
N = len(idx); XY = np.array(list(idx.keys()))
ii, jj = np.array([k[0] for k in w]), np.array([k[1] for k in w]); ww = np.array(list(w.values()))
A = csr_matrix(coo_matrix((ww, (ii, jj)), shape=(N, N)))
tree = cKDTree(XY)
print("walk network:", N, "nodes", len(w), "segments")

# ---------- needs ----------
pois = pd.concat([gpd.read_file(G, layer=l) for l in ("gis_osm_pois_free", "gis_osm_pois_a_free", "gis_osm_transport_free")]).to_crs(CRS)
pois["geometry"] = pois.geometry.representative_point()
lu = gpd.read_file(G, layer="gis_osm_landuse_a_free").to_crs(CRS)
NEEDS = {
 "food shop": ["supermarket", "convenience", "greengrocer", "bakery", "butcher", "marketplace", "mall", "department_store", "general"],
 "pharmacy or doctor": ["pharmacy", "doctors", "clinic", "hospital"],
 "school": ["school", "kindergarten"],
 "park": ["park", "playground", "recreation_ground"],
 "tram or bus stop": ["railway_station", "railway_halt"],  # + frequent CTP stops from the GTFS timetable, below
 "post, bank or library": ["post_office", "bank", "library", "town_hall"],
}
NK = list(NEEDS)
D = np.full((len(NK), N), np.inf)
for k, (need, cls) in enumerate(NEEDS.items()):
    pts = [p.coords[0] for p in pois[pois.fclass.isin(cls)].geometry]
    if need == "park":
        for poly in lu[lu.fclass.isin(["park", "recreation_ground"])].geometry:
            for part in getattr(poly, "geoms", [poly]): pts += list(part.exterior.coords)[::3]
    if need == "tram or bus stop":  # decision 33: a stop counts only if trams/buses leave at least 4 times 7:00-8:00 (every 15 min or better)
        st = pd.read_csv("../../other/for-nandhni/3-scenario-data/public-transport/stops.csv", encoding="utf-8-sig")
        st = st[st.departures_7_to_8_weekday >= 4]
        st = gpd.GeoDataFrame(st, geometry=gpd.points_from_xy(st.lon, st.lat), crs=4326).to_crs(CRS)
        pts += [p.coords[0] for p in st.geometry]; print("frequent CTP stops:", len(st))
    d, s = tree.query(np.array(pts)); src = np.unique(s[d < 150])
    D[k] = dijkstra(A, directed=False, indices=src, limit=FAR, min_only=True)

# ---------- homes (Arad municipality only) ----------
h = gpd.read_file(HOMES).to_crs(CRS)
nb = gpd.read_file(NBF).to_crs(CRS)
city = set(nb[nb.kind == "Arad"].name)
h = h[h.name.isin(city)].reset_index(drop=True)
hd, hn = tree.query(np.array([p.coords[0] for p in h.geometry]))
# residents: official census 2021 (GEOSTAT 1 km grid spread over Kontur ~400 m hexagons = teammate's pop_combined),
# shared among the homes inside each hexagon in proportion to their footprint weight (decision 30)
hx = gpd.read_file("../../other/for-nandhni/3-scenario-data/population-and-services-zizi/arad_poi.gpkg", layer="population_hex").to_crs(CRS)[["pop_combined", "geometry"]]
hx = hx[hx.pop_combined > 0].reset_index().rename(columns={"index": "hex"})
j = gpd.sjoin(h[["w", "geometry"]], hx, how="left", predicate="within")
j = j[~j.index.duplicated()]
share = j.w / j.groupby("hex").w.transform("sum")
h["res"] = (share * j.pop_combined).fillna(0).to_numpy()
inside = hx[hx.geometry.intersects(h.unary_union.convex_hull)]
lost = inside[~inside.hex.isin(j.hex.dropna())].pop_combined.sum()
print(f"census residents placed on homes: {h.res.sum():,.0f} (hexagons with residents but no mapped home: {lost:,.0f})")
POP = h.res.sum()
W = h.res.to_numpy()
def times(Dm):  # minutes per need per home
    return (Dm[:, hn] + hd[None, :]) / SPEED
T = times(D); OK = T <= LIM / SPEED
ALL6 = OK.all(axis=0)
print(f"homes {len(h)} | residents reaching all six: {W[ALL6].sum():,.0f} of {POP:,} ({W[ALL6].sum()/POP*100:.1f}%)")

def gini(x, wt):
    o = np.argsort(x); x, wt = x[o], wt[o]; cw = np.cumsum(wt); cxw = np.cumsum(x * wt)
    return float(1 - 2 * np.sum(wt * (cxw - x * wt / 2)) / (cw[-1] * cxw[-1]))

# ---------- (1) 15-minute index ----------
Tc = np.minimum(T, FAR / SPEED)                 # cap unreachable at 50 min
h["mean_min"] = Tc.mean(axis=0); h["max_min"] = Tc.max(axis=0); h["all6"] = ALL6
for k, n in enumerate(NK): h[n + " min"] = Tc[k]
rows = []
for name, df in h.groupby("name"):
    wt = df.res.to_numpy()
    rows.append({"neighbourhood": name, "residents_est": round(wt.sum()), "all_six_pct": round(wt[df.all6].sum() / wt.sum() * 100, 1),
                 "mean_walk_min": round(np.average(df.mean_min, weights=wt), 1), "farthest_need_min": round(np.average(df.max_min, weights=wt), 1),
                 "gini_mean_min": round(gini(df.mean_min.to_numpy(), wt), 3),
                 **{n + " min": round(np.average(df[n + " min"], weights=wt), 1) for n in NK}})
idx15 = pd.DataFrame(rows).sort_values("mean_walk_min", ascending=False)
idx15.to_csv(O + "index15_by_neighbourhood.csv", index=False)
cityrow = {"all_six_pct": round(W[ALL6].sum() / POP * 100, 1), "mean_walk_min": round(np.average(h.mean_min, weights=W), 1),
           "farthest_need_min": round(np.average(h.max_min, weights=W), 1), "gini_mean_min": round(gini(h.mean_min.to_numpy(), W), 3)}
print(idx15.to_string(index=False)); print("CITY", cityrow)

# ---------- barriers ----------
rail = gpd.read_file(G, layer="gis_osm_railways_free").to_crs(CRS); rail = rail[rail.fclass == "rail"]
wat = gpd.read_file(G, layer="gis_osm_water_a_free").to_crs(CRS); wat = wat[wat.area > 20000]
mw = gpd.read_file(G, layer="gis_osm_roads_free").to_crs(CRS); mw = mw[mw.fclass.isin(["motorway", "motorway_link"])]
bar = {"railway": rail.geometry.union_all(), "Mures": wat.geometry.union_all(), "motorway": mw.geometry.union_all()}
cityg = nb[nb.kind == "Arad"].geometry.union_all().buffer(300)

# ---------- (2) link-gain candidates ----------
import shapely
PT = STRtree(shapely.points(XY))
near = np.zeros(N, bool)
for g_ in bar.values():
    near[PT.query(g_.buffer(260).intersection(cityg), predicate="intersects")] = True
cand_nodes = np.where(near)[0]
# thin to one node per 25 m cell (keep the best-connected = highest degree)
deg = np.diff(A.indptr) + np.diff(A.T.tocsr().indptr)
cell = {}
for n in cand_nodes:
    c = (int(XY[n, 0] // 25), int(XY[n, 1] // 25))
    if c not in cell or deg[n] > deg[cell[c]]: cell[c] = n
cn = np.array(list(cell.values())); ct = cKDTree(XY[cn])
pairs = ct.query_pairs(r=230, output_type="ndarray")
print("candidate endpoints", len(cn), "pairs within 230 m", len(pairs))
cand = []
for a, b in pairs:
    u, v = cn[a], cn[b]; seg = LineString([XY[u], XY[v]]); L = seg.length
    if L < 20: continue
    kinds = [k for k, g_ in bar.items() if seg.intersects(g_)]
    if not kinds: continue
    if "Mures" in kinds and L < 80: continue   # a real river crossing is at least ~80 m here
    if "Mures" not in kinds and L > 120: continue  # rail/motorway crossings stay short
    cand.append((u, v, L, "+".join(kinds)))
cand = pd.DataFrame(cand, columns=["u", "v", "L", "barrier"])
# network distance between endpoints: keep only real gaps (detour >= 400 m extra and >= 3x)
ends = np.unique(np.r_[cand.u, cand.v]); pos = {n: i for i, n in enumerate(ends)}
uniq_u = np.unique(cand.u); netd = {}
for s in range(0, len(uniq_u), 150):
    batch = uniq_u[s:s + 150]
    M = dijkstra(A, directed=False, indices=batch, limit=3000)
    for r, u in enumerate(batch):
        sub = cand[cand.u == u]
        for i, v in zip(sub.index, sub.v): netd[i] = M[r, v]
cand["net"] = pd.Series(netd)
cand = cand[(cand.net >= cand.L * 3) & (cand.net - cand.L >= 400)].reset_index(drop=True)
print("candidates after detour filter:", len(cand))

# reach of every endpoint to homes within LIM (sparse)
home_nodes, hinv = np.unique(hn, return_inverse=True)
ends = np.unique(np.r_[cand.u, cand.v]); erow = {n: i for i, n in enumerate(ends)}
R = np.full((len(ends), len(home_nodes)), np.inf, dtype=np.float32)
for s in range(0, len(ends), 200):
    M = dijkstra(A, directed=False, indices=ends[s:s + 200], limit=LIM)
    R[s:s + 200] = M[:, home_nodes]
RH = R[:, hinv]   # endpoint x home

def link_gain(u, v, L, Dm, ok):
    ru, rv = RH[erow[u]], RH[erow[v]]
    m = np.isfinite(ru) | np.isfinite(rv)
    if not m.any(): return 0.0, 0.0, None
    newT = np.minimum(T_cur[:, m], (np.minimum(ru[m][None, :] + L + Dm[:, v][:, None], rv[m][None, :] + L + Dm[:, u][:, None]) + hd[m][None, :]) / SPEED)
    nok = newT <= LIM / SPEED
    a6 = nok.all(axis=0) & ~ok[:, m].all(axis=0)
    gained_needs = (nok & ~ok[:, m]).sum(axis=0)
    return float(W[m][a6].sum()), float((W[m] * gained_needs).sum()), (m, newT)

T_cur = T.copy(); OK_cur = OK.copy(); Dcur = D.copy()
picks = []
scores = [link_gain(r.u, r.v, r.L, Dcur, OK_cur)[:2] for r in cand.itertuples()]
cand["g6"], cand["gneeds"] = [s[0] for s in scores], [s[1] for s in scores]
for step in range(12):
    cand["score"] = cand.g6 + 0.15 * cand.gneeds
    free = cand[~cand.index.isin([p["i"] for p in picks])]
    for p in picks:  # one link per place: suppress candidates near earlier picks
        d = np.minimum(np.hypot(*(XY[free.u].T - XY[p["u"]][:, None])), np.hypot(*(XY[free.v].T - XY[p["u"]][:, None])))
        free = free[d > 350]
    if free.empty or free.score.max() <= 0: break
    best = free.score.idxmax(); r = cand.loc[best]
    g6, gn, (m, newT) = link_gain(r.u, r.v, r.L, Dcur, OK_cur)
    T_cur[:, m] = newT; OK_cur = T_cur <= LIM / SPEED
    # update node distances for later picks (approximate: relax via the new link for the two endpoints only)
    for k in range(len(NK)):
        Dcur[k, int(r.u)] = min(Dcur[k, int(r.u)], Dcur[k, int(r.v)] + r.L); Dcur[k, int(r.v)] = min(Dcur[k, int(r.v)], Dcur[k, int(r.u)] + r.L)
    mid = (XY[int(r.u)] + XY[int(r.v)]) / 2
    hood = nb[nb.contains(gpd.points_from_xy([mid[0]], [mid[1]])[0])].name.tolist()
    near_h = h.loc[m].groupby("name").res.sum().sort_values(ascending=False).index[:2].tolist()
    picks.append({"i": best, "u": int(r.u), "v": int(r.v), "rank": step + 1, "barrier": r.barrier, "length_m": round(r.L), "detour_now_m": round(r.net),
                  "residents_all_six": round(g6), "resident_needs_gained": round(gn), "between": " / ".join(near_h), "at": hood[0] if hood else ""})
    print(picks[-1])
    # rescore candidates whose reach overlaps the changed homes
    for i in cand.index:
        if i == best: continue
        ru, rv = RH[erow[cand.at[i, "u"]]], RH[erow[cand.at[i, "v"]]]
        if (np.isfinite(ru[m]) | np.isfinite(rv[m])).any():
            cand.at[i, "g6"], cand.at[i, "gneeds"] = link_gain(cand.at[i, "u"], cand.at[i, "v"], cand.at[i, "L"], Dcur, OK_cur)[:2]
lk = pd.DataFrame(picks)
to_ll = lambda xy: gpd.GeoSeries(gpd.points_from_xy(xy[:, 0], xy[:, 1]), crs=CRS).to_crs(4326)
pu, pv = to_ll(XY[lk.u]), to_ll(XY[lk.v])
lk["u_lonlat"] = [f"{p.x:.5f},{p.y:.5f}" for p in pu]; lk["v_lonlat"] = [f"{p.x:.5f},{p.y:.5f}" for p in pv]
lk["cum_residents_all_six"] = lk.residents_all_six.cumsum()
lk.drop(columns="i").to_csv(O + "link_gain.csv", index=False)
gpd.GeoDataFrame(lk.drop(columns="i"), geometry=[LineString([XY[a], XY[b]]) for a, b in zip(lk.u, lk.v)], crs=CRS).to_file(O + "link_gain.gpkg", driver="GPKG")

# ---------- (3) service location (greedy max coverage, starting from today's network) ----------
TYPES = {"service point": [NK.index("food shop"), NK.index("pharmacy or doctor"), NK.index("post, bank or library")],
         "pocket park or playground": [NK.index("park")], "bus stop": [NK.index("tram or bus stop")]}
# candidate sites: one network node per 100 m cell inside Arad's built-up neighbourhoods
inside = PT.query(nb[nb.kind == "Arad"].geometry.union_all(), predicate="intersects")
cells = {}
for n in inside:
    c = (int(XY[n, 0] // 100), int(XY[n, 1] // 100))
    if c not in cells or deg[n] > deg[cells[c]]: cells[c] = n
sites = np.array(list(cells.values()))
rows_, cols_ = [], []
for s in range(0, len(sites), 300):
    M = dijkstra(A, directed=False, indices=sites[s:s + 300], limit=LIM)[:, hn] + hd[None, :]
    r, c = np.nonzero(M <= LIM); rows_.append(r + s); cols_.append(c)
S = csr_matrix((np.ones(sum(len(r) for r in rows_)), (np.concatenate(rows_), np.concatenate(cols_))), shape=(len(sites), len(h)))
print("service sites", len(sites))
ok = OK.copy(); fac = []
for step in range(15):
    best = None
    a6 = ok.all(axis=0)
    for t, ks in TYPES.items():
        others = np.ones(len(h), bool)
        for k in range(len(NK)):
            if k not in ks: others &= ok[k]
        target = (~a6) & others        # gaining these needs completes all six
        g = S @ (W * target)
        j = int(np.argmax(g))
        if best is None or g[j] > best[0]: best = (g[j], t, j, g[j])
    _, t, j, g = best
    if g <= 0: break
    reach = S[j].indices
    for k in TYPES[t]: ok[k, reach] = True
    p = to_ll(XY[[sites[j]]]).iloc[0]
    hood = h.iloc[reach].groupby("name").res.sum().sort_values(ascending=False).index[0]
    fac.append({"rank": step + 1, "type": t, "neighbourhood": hood, "lonlat": f"{p.x:.5f},{p.y:.5f}", "residents_all_six": round(g),
                "cum_pct_all_six": round(W[ok.all(axis=0)].sum() / POP * 100, 1)})
    print(fac[-1])
fc = pd.DataFrame(fac); fc.to_csv(O + "service_location.csv", index=False)
json.dump({"city": cityrow, "links_total_all_six": int(lk.residents_all_six.sum()), "services_final_pct": fac[-1]["cum_pct_all_six"] if fac else None},
          open(O + "summary.json", "w"), indent=1)
h[["name", "res", "all6", "mean_min", "max_min", "geometry"]].to_file(O + "homes_index15.gpkg", driver="GPKG")
