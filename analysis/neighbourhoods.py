"""Neighbourhood overview and connectivity assessment for Arad (baseline).

- Neighbourhood zones = Voronoi cells of the OSM suburb points (+ nearby communes), clipped to built-up land
  (150 m around buildings) inside the study area. An approximation: OSM has no neighbourhood boundaries for Arad.
- Per zone: building footprint (proxy for residents), daily services (food shops, schools/kindergartens,
  doctors/pharmacies/clinics), tram stops.
- Car connectivity: shortest car route between zone centres on the SUMO network, free-flow (speed limits)
  vs morning peak (baseline edge travel times, mean of seeds). Delay index = peak / free-flow.
- Bottlenecks: edges with the most waiting in the baseline.

usage (inside the lab image, from arad-metro/arad-metro):
  neighbourhoods.py --mode full --outdir ../../analysis/out/neighbourhoods
"""
import argparse, heapq, json, os, xml.etree.ElementTree as ET
import geopandas as gpd, pandas as pd, numpy as np, sumolib
import matplotlib.pyplot as plt, matplotlib.patheffects as pe
from shapely.geometry import Point, MultiPoint, box
from shapely.ops import voronoi_diagram, unary_union

ap = argparse.ArgumentParser(); ap.add_argument("--mode", default="full"); ap.add_argument("--outdir", required=True)
ap.add_argument("--gpkg", default="data/arad-metro.gpkg"); a = ap.parse_args()
os.makedirs(a.outdir, exist_ok=True)
CRS = 3844
COMMUNES = ["Vladimirescu", "Livada", "Fântânele", "Zimandu Nou", "Sânleani"]

pl = gpd.read_file(a.gpkg, layer="gis_osm_places_free").to_crs(CRS)
pts = pl[(pl.fclass == "suburb") | (pl.name.isin(COMMUNES))].drop_duplicates("name")
pts = pts[pts.name != "Utviniș"]  # isolated industrial locality far north
area = gpd.read_file(a.gpkg, layer="study_area").to_crs(CRS).geometry.union_all()
bld = gpd.read_file(a.gpkg, layer="gis_osm_buildings_a_free").to_crs(CRS)
built = unary_union(bld.geometry.buffer(220).values).buffer(-90).simplify(25).intersection(area)
vor = voronoi_diagram(MultiPoint(list(pts.geometry)), envelope=area.envelope)
cells = []
for poly in vor.geoms:
    hit = pts[pts.geometry.within(poly)]
    if len(hit): cells.append(dict(name=hit.iloc[0]["name"], kind="commune" if hit.iloc[0]["name"] in COMMUNES else "Arad",
                                   geometry=poly.intersection(built)))
z = gpd.GeoDataFrame(cells, crs=CRS)
z = z[~z.geometry.is_empty]

# stats per zone
bld["a"] = bld.geometry.area
pois = pd.concat([gpd.read_file(a.gpkg, layer="gis_osm_pois_free"),
                  gpd.read_file(a.gpkg, layer="gis_osm_pois_a_free").assign(geometry=lambda d: d.geometry.centroid)]).to_crs(CRS)
cat = {"food": ["supermarket", "convenience", "greengrocer", "bakery", "butcher", "mall", "department_store", "market_place"],
       "school": ["school", "kindergarten"], "health": ["doctors", "pharmacy", "clinic", "hospital", "dentist"]}
tr = gpd.read_file(a.gpkg, layer="gis_osm_transport_free").to_crs(CRS)
tram = tr[tr.fclass == "tram_stop"]
for k in ("bld_ha", "food", "school", "health", "tram_stops"): z[k] = 0.0
for i, r in z.iterrows():
    g = r.geometry
    z.at[i, "bld_ha"] = round(bld[bld.centroid.within(g)].a.sum() / 1e4, 1)
    inside = pois[pois.geometry.within(g)]
    for k, v in cat.items(): z.at[i, k] = int(inside.fclass.isin(v).sum())
    z.at[i, "tram_stops"] = int(tram.geometry.within(g).sum())

# network travel times
net = sumolib.net.readNet("scenarios/baseline/build/net.xml")
seeds = ["seed-1"] if a.mode == "quick" else ["seed-1", "seed-2", "seed-3"]
sub = "out/quick/" if a.mode == "quick" else "out/"
tt_peak, wait = {}, {}
for sd in seeds:
    for e in ET.parse(f"scenarios/baseline/{sub}{sd}/edgedata.xml").getroot().iter("edge"):
        if e.get("traveltime"): tt_peak.setdefault(e.get("id"), []).append(float(e.get("traveltime")))
        wait[e.get("id")] = wait.get(e.get("id"), 0) + float(e.get("waitingTime", 0)) / len(seeds) / 3600
car = [e for e in net.getEdges() if e.allows("passenger")]
ff = {e.getID(): e.getLength() / e.getSpeed() for e in car}
pk = {eid: max(ff[eid], float(np.mean(tt_peak.get(eid, [ff[eid]])))) for eid in ff}
succ = {e.getID(): [o.getID() for o in e.getOutgoing() if o.allows("passenger")] for e in car}
def dijkstra(src, w):
    dist = {src: w[src]}; pq = [(w[src], src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, 1e18): continue
        for v in succ.get(u, []):
            nd = d + w[v]
            if nd < dist.get(v, 1e18): dist[v] = nd; heapq.heappush(pq, (nd, v))
    return dist
def anchor(geom):  # a well-connected edge near the zone's main point
    p = pts[pts.name == geom].geometry.iloc[0]; x, y = p.x, p.y
    lon, lat = gpd.GeoSeries([p], crs=CRS).to_crs(4326).iloc[0].coords[0]
    sx, sy = net.convertLonLat2XY(lon, lat)
    cand = sorted(net.getNeighboringEdges(sx, sy, 600), key=lambda t: t[1])
    for e, _ in cand:
        if e.allows("passenger") and e.getType() not in ("highway.residential", "highway.service", "highway.living_street") and len(succ.get(e.getID(), [])):
            return e.getID()
    return next(e.getID() for e, _ in cand if e.allows("passenger"))
names = list(z.name)
anc = {n: anchor(n) for n in names}
F = pd.DataFrame(index=names, columns=names, dtype=float); P = F.copy()
for n in names:
    df_, dp_ = dijkstra(anc[n], ff), dijkstra(anc[n], pk)
    for m in names:
        F.at[n, m] = df_.get(anc[m], np.nan) / 60; P.at[n, m] = dp_.get(anc[m], np.nan) / 60
D = P / F
F.round(1).to_csv(f"{a.outdir}/car_minutes_freeflow.csv"); P.round(1).to_csv(f"{a.outdir}/car_minutes_peak.csv"); D.round(2).to_csv(f"{a.outdir}/delay_index.csv")
z["to_centru_peak_min"] = [round(P.at[n, "Centru"], 1) for n in z.name]
z["from_centru_peak_min"] = [round(P.at["Centru", n], 1) for n in z.name]
z["mean_delay_index"] = [round(np.nanmean([D.at[n, m] for m in names if m != n] + [D.at[m, n] for m in names if m != n]), 2) for n in z.name]
out = z.drop(columns="geometry").sort_values("mean_delay_index", ascending=False)
out.to_csv(f"{a.outdir}/neighbourhoods.csv", index=False)
pairs = [(n, m, P.at[n, m], F.at[n, m], D.at[n, m]) for n in names for m in names if n != m and z.set_index("name").kind[n] == "Arad" and z.set_index("name").kind[m] == "Arad"]
pairs = sorted(pairs, key=lambda t: t[2] - t[3], reverse=True)[:15]
pd.DataFrame(pairs, columns=["from", "to", "peak_min", "freeflow_min", "delay_index"]).round(2).to_csv(f"{a.outdir}/worst_pairs.csv", index=False)
bott = []
for eid, w in sorted(wait.items(), key=lambda t: -t[1])[:20]:
    try: e = net.getEdge(eid)
    except KeyError: continue
    lon, lat = net.convertXY2LonLat(*e.getShape()[len(e.getShape()) // 2])
    zone = z[z.geometry.contains(gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(CRS).iloc[0])].name
    bott.append(dict(edge=eid, street=e.getName() or e.getType().replace("highway.", ""), zone=zone.iloc[0] if len(zone) else "-",
                     waiting_h=round(w, 1), lon=lon, lat=lat))
pd.DataFrame(bott).to_csv(f"{a.outdir}/bottlenecks.csv", index=False)

# maps: city close-up and metro overview
rd = gpd.read_file(a.gpkg, layer="gis_osm_roads_free", bbox=tuple(gpd.GeoSeries([area.envelope], crs=CRS).to_crs(4326).total_bounds)).to_crs(CRS)
water = gpd.read_file(a.gpkg, layer="gis_osm_water_a_free").to_crs(CRS).clip(area.envelope)
b = pd.DataFrame(bott)
bg = gpd.GeoSeries([Point(x, y) for x, y in zip(b.lon, b.lat)], crs=4326).to_crs(CRS) if len(b) else None
vmax = max(1.6, z.mean_delay_index.max())
def draw(sel, fname, title, pad, label_size, n_bott_labels):
    fig, ax = plt.subplots(figsize=(13, 11)); ax.set_facecolor("#f7f6f2")
    water.plot(ax=ax, color="#b9d9f0", lw=0)
    z.plot(ax=ax, column="mean_delay_index", cmap="YlOrRd", vmin=1.0, vmax=vmax, alpha=0.8, edgecolor="white", lw=2, legend=True,
           legend_kwds=dict(label="Delay index: morning-peak car time ÷ empty-road time,\nmean over trips to and from all other neighbourhoods", shrink=0.55))
    rd[rd.fclass.isin(["primary", "secondary", "trunk", "motorway"])].plot(ax=ax, color="#444", lw=0.8)
    xb = pts[pts.name.isin(z[sel].name)].total_bounds; x0, y0, x1, y1 = xb[0] - pad, xb[1] - pad, xb[2] + pad, xb[3] + pad
    if bg is not None:
        inb = [(i, p) for i, p in enumerate(bg) if x0 < p.x < x1 and y0 < p.y < y1]
        ax.scatter([p.x for _, p in inb], [p.y for _, p in inb], s=[40 + b.waiting_h[i] * 4 for i, _ in inb], color="#6a00a8", alpha=0.8,
                   edgecolor="white", zorder=6, label="Bottleneck: circle size = vehicle-hours of waiting in the peak")
        for i, p in inb[:n_bott_labels]:
            t = ax.annotate(f"{b.street[i]} {b.waiting_h[i]:.0f} h", (p.x, p.y), xytext=(8, -12), textcoords="offset points", fontsize=8.5, color="#4a0072", zorder=8)
            t.set_path_effects([pe.withStroke(linewidth=2.5, foreground="white")])
    for _, r in z[sel].iterrows():
        c = r.geometry.representative_point()
        if not (x0 < c.x < x1 and y0 < c.y < y1): continue
        t = ax.text(c.x, c.y, f"{r['name']}\n{r.mean_delay_index:.2f}", ha="center", va="center", fontsize=label_size, weight="bold", zorder=7)
        t.set_path_effects([pe.withStroke(linewidth=3, foreground="white")])
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(""); ax.set_ylabel("")
    ax.legend(loc="lower left", fontsize=10, framealpha=1)
    ax.set_title(title, fontsize=15, weight="bold", loc="left", pad=24)
    ax.text(0, 1.012, "Zones approximated from OSM neighbourhood points (no official boundaries); baseline traffic (copied from Timișoara), full run, mean of 3 seeds",
            transform=ax.transAxes, fontsize=9.5, color="#555")
    ax.text(1, -0.02, "Map data © OpenStreetMap contributors, ODbL", transform=ax.transAxes, fontsize=8, ha="right", color="#666")
    fig.savefig(f"{a.outdir}/{fname}", dpi=140, bbox_inches="tight"); plt.close(fig)
draw(z.kind == "Arad", "neighbourhoods-delay-city.png", "Arad neighbourhoods: how much the morning peak slows car trips between them", 900, 10, 6)
draw(z.kind.isin(["Arad", "commune"]), "neighbourhoods-delay-metro.png", "Arad and surrounding communes: peak delay and bottlenecks", 1800, 8, 8)
z.to_file(f"{a.outdir}/neighbourhoods.gpkg", driver="GPKG")
print(out.to_string(index=False)); print("\nworst pairs (peak minus free-flow, minutes):")
print(pd.read_csv(f"{a.outdir}/worst_pairs.csv").to_string(index=False)); print("\nbottlenecks:"); print(pd.DataFrame(bott)[["street", "zone", "waiting_h"]].to_string(index=False))
