"""Neighbourhood wellbeing scorecard (Nandhni, 16 Dec 2026). Threshold indicators, each reported as the share of residents
who meet it (not one combined score: Higgs et al. 2022 warn that relative composites cannot compare today with a plan).
1. Green space: home within 300 m straight-line distance of a public green space of at least 1 ha
   (WHO Regional Office for Europe 2016, "Urban green spaces and health", indicator default).
2. Walking: all six daily needs within 15 minutes on foot (three_modes.py).
3. Calm cycling: all six within 15 minutes using calm streets only (three_modes.py), today and with the cycling package.
4. Proximity time: mean walking minutes to the nearest of each need (a simplified Bruno et al. 2024 proximity time:
   six categories and the nearest place, instead of nine categories and the 20 nearest).
Residents: census 2021 on homes, as in the walking index. usage (from arad-metro/arad-metro): wellbeing.py"""
import json, numpy as np, pandas as pd, geopandas as gpd
O = "../../analysis/out/cycling/"; CRS = 3844
HOMES = "../../analysis/out/access/homes_access.gpkg"; NBF = "../../analysis/out/neighbourhoods/neighbourhoods.gpkg"
HEX = "../../other/for-nandhni/3-scenario-data/population-and-services-zizi/arad_poi.gpkg"
h = gpd.read_file(HOMES).to_crs(CRS); nb = gpd.read_file(NBF).to_crs(CRS)
h = h[h.name.isin(set(nb.name))].reset_index(drop=True)
hx = gpd.read_file(HEX, layer="population_hex").to_crs(CRS)[["pop_combined", "geometry"]]
hx = hx[hx.pop_combined > 0].reset_index().rename(columns={"index": "hex"})
j = gpd.sjoin(h[["w", "geometry"]], hx, how="left", predicate="within"); j = j[~j.index.duplicated()]
h["res"] = (j.w / j.groupby("hex").w.transform("sum") * j.pop_combined).fillna(0).to_numpy()
# public green >= 1 ha: parks, gardens, recreation grounds, forests/woods (OSM full tags + Geofabrik landuse)
ar = gpd.read_file(O + "osm_areas.gpkg").to_crs(CRS)
lu = gpd.read_file("data/arad-metro.gpkg", layer="gis_osm_landuse_a_free").to_crs(CRS)
g1 = ar[(ar.leisure.isin(["park", "nature_reserve"])) | (ar.landuse.isin(["forest", "recreation_ground"])) | (ar.natural == "wood")][["geometry"]]
g2 = lu[lu.fclass.isin(["park", "forest", "recreation_ground", "nature_reserve"])][["geometry"]]
green = pd.concat([g1, g2]).explode(index_parts=False)
green = gpd.GeoDataFrame(geometry=green.geometry.buffer(0), crs=CRS).dissolve().explode(index_parts=False)
green_all = green.copy(); green = green[green.area >= 10000]; green05 = green_all[green_all.area >= 5000]
print(f"public green spaces >= 1 ha: {len(green)}, {green.area.sum()/1e4:,.0f} ha")
d = gpd.sjoin_nearest(h[["geometry"]], green, how="left", distance_col="d")
d = d[~d.index.duplicated()]
h["green300"] = (d.d <= 300).to_numpy()
d5 = gpd.sjoin_nearest(h[["geometry"]], green05, how="left", distance_col="d"); d5 = d5[~d5.index.duplicated()]
h["green300_05"] = (d5.d <= 300).to_numpy()
tm = pd.read_csv(O + "three_modes_by_neighbourhood.csv").set_index("neighbourhood")
pk = pd.read_csv(O + "bike_package_by_neighbourhood.csv").set_index("neighbourhood")
ix = pd.read_csv("../../analysis/out/optimise/index15_by_neighbourhood.csv").set_index("neighbourhood")
rows = []
for name, df in h.groupby("name"):
    w = df.res.to_numpy()
    if w.sum() < 50: continue
    rows.append({"neighbourhood": name, "kind": nb.set_index("name").kind.get(name), "residents": round(w.sum()),
                 "green_300m_pct": round(w[df.green300.to_numpy()].sum() / w.sum() * 100, 1),
                 "green_300m_05ha_pct": round(w[df.green300_05.to_numpy()].sum() / w.sum() * 100, 1),
                 "walk_all_six_pct": tm.walk_all_six_pct.get(name), "calm_bike_all_six_pct": tm.bike_comfort_all_six_pct.get(name),
                 "calm_bike_all_six_with_package_pct": pk.calm_bike_all_six_package.get(name),
                 "mean_walk_min_to_needs": ix.mean_walk_min.get(name), "calm_bike_min_to_forest": tm.bike_comfort_min_nature.get(name)})
t = pd.DataFrame(rows).sort_values("residents", ascending=False)
t.to_csv(O + "wellbeing_by_neighbourhood.csv", index=False)
city = t[t.kind == "Arad"]; w = city.residents
summary = {c: round(float((city[c] * w).sum() / w.sum()), 1) for c in ["green_300m_pct", "green_300m_05ha_pct", "walk_all_six_pct", "calm_bike_all_six_pct", "calm_bike_all_six_with_package_pct"]}
summary["residents_city"] = int(w.sum())
json.dump(summary, open(O + "wellbeing_city.json", "w"), indent=1)
print(t.to_string(index=False)); print(summary)

# ---------- new parks on open land: which plots would bring the most residents within 300 m of green ----------
op = gpd.read_file(O + "osm_open.gpkg").to_crs(CRS); op["ha"] = op.area / 1e4
cityg = nb[nb.kind == "Arad"].geometry.union_all()
op = op[op.within(cityg.buffer(100)) & (op.ha >= 1)].copy()
op["kind_"] = op.landuse.fillna(op.leisure); op = op.reset_index(drop=True)
hc = h[h.name.isin(set(nb[nb.kind == "Arad"].name))].reset_index(drop=True)
covered = hc.green300.to_numpy().copy(); W = hc.res.to_numpy()
reach = [hc.geometry.distance(g) <= 300 for g in op.geometry]
picks = []
for _ in range(len(op)):
    gains = [float(W[r.to_numpy() & ~covered].sum()) for r in reach]
    k = int(np.argmax(gains))
    if gains[k] < 100: break
    covered |= reach[k].to_numpy()
    c = op.geometry.iloc[k].representative_point()
    hood = nb[nb.contains(c)].name.iloc[0] if nb.contains(c).any() else ""
    picks.append({"site": op.name.iloc[k] if isinstance(op.name.iloc[k], str) else f"unnamed {op.kind_.iloc[k]}", "today": op.kind_.iloc[k],
                  "ha": round(op.ha.iloc[k], 1), "neighbourhood": hood, "residents_gained": round(gains[k]),
                  "city_share_after_pct": round(W[covered].sum() / W.sum() * 100, 1)})
pp = pd.DataFrame(picks); pp.to_csv(O + "new_parks.csv", index=False); print(pp.to_string(index=False))
op.iloc[[op.index[i] for i in range(len(op))]].to_file(O + "new_park_candidates.gpkg", driver="GPKG")
