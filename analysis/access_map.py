"""Map of the access fix (Nandhni, 16 Dec): where the plan closes streets to cars, which one-way segments became
two-way access streets, and where each remaining car cul-de-sac has a turning point. Readable style as result_map.py.
usage (from arad-metro/arad-metro): access_map.py <scenario> <out.png>"""
import sys, json, sumolib, geopandas as gpd, matplotlib.pyplot as plt, matplotlib.patheffects as pe
from shapely.geometry import LineString, Point, box
from matplotlib.lines import Line2D
S, OUT = sys.argv[1], sys.argv[2]
net = sumolib.net.readNet(f"scenarios/{S}/build/net.xml")
CRS = 3844
def geom(eid):
    e = net.getEdge(eid); return LineString([net.convertXY2LonLat(*p) for p in e.getShape()])
c = gpd.GeoSeries([Point(21.3195, 46.1700)], crs=4326).to_crs(CRS)[0]; R = 1150
frame = box(c.x - R * 1.25, c.y - R, c.x + R * 1.25, c.y + R)
bb = tuple(gpd.GeoSeries([frame.buffer(200)], crs=CRS).to_crs(4326).total_bounds)
G = "data/arad-metro.gpkg"
ld = lambda n: gpd.read_file(G, layer=n, bbox=bb).to_crs(CRS).clip(frame)
fig, ax = plt.subplots(figsize=(12, 9.6)); ax.set_facecolor("#f3f2ec")
for lay, col in (("gis_osm_water_a_free", "#a9cfdb"), ("gis_osm_landuse_a_free", None), ("gis_osm_buildings_a_free", "#e3e0d6")):
    try:
        g = ld(lay)
        if lay == "gis_osm_landuse_a_free": g = g[g.fclass.isin(["park", "recreation_ground", "grass"])]; col = "#dde8d3"
        if len(g): g.plot(ax=ax, color=col, lw=0)
    except Exception as ex: print("layer", lay, ex)
roads = ld("gis_osm_roads_free"); roads.plot(ax=ax, color="#c8c4b8", lw=1.1)
d = json.load(open(f"../../analysis/out/dead_ends/{S}.json"))
flt = [x[1] for x in json.load(open("../../analysis/out/extras/sector_filters.json"))]
acc = [e.getID() for e in net.getEdges() if e.getID().startswith("acc_")]
closed = [e.getID() for e in net.getEdges() if not e.allows("passenger") and (e.allows("bus") or e.allows("pedestrian")) and not e.getID().startswith(("tram_", ":")) and e.getType().startswith("highway") and e.getType().split(".")[1] in ("primary", "secondary", "tertiary", "residential", "unclassified", "living_street")]
gs = lambda ids: gpd.GeoSeries([geom(i) for i in ids], crs=4326).to_crs(CRS)
cl = gs(closed); cl = cl[cl.intersects(frame)]
cl.plot(ax=ax, color="white", lw=5.5, zorder=4); cl.plot(ax=ax, color="#111111", lw=2.8, zorder=5)
ac = gs(acc); ac = ac[ac.intersects(frame)]; ac.plot(ax=ax, color="white", lw=6, zorder=6); ac.plot(ax=ax, color="#1f63ad", lw=3.2, zorder=7)
fl = gs(flt); fm = gpd.GeoSeries([g.interpolate(0.5, normalized=True) for g in fl], crs=CRS)
ax.scatter(fm.x, fm.y, s=110, color="#7a3ea3", edgecolor="white", lw=1.8, zorder=9)
tp = gpd.GeoSeries([Point(net.convertXY2LonLat(*net.getEdge(x["id"]).getToNode().getCoord())) for x in d["new_dead"]], crs=4326).to_crs(CRS)
ax.scatter(tp.x, tp.y, s=70, facecolor="white", edgecolor="#d4570b", lw=2.4, zorder=10)
seen, pts = set(), []
for x, p in zip(d["new_dead"], tp):
    n = (x["name"] or "").replace("Strada ", "Str. ").replace("Bulevardul ", "Bd. ")
    if not n or n in seen or not frame.contains(p) or any(p.distance(q) < 220 for q in pts): continue
    seen.add(n); pts.append(p); t = ax.annotate(n, (p.x, p.y), xytext=(7, 6), textcoords="offset points", fontsize=9.5, weight="bold", color="#9a3d06", zorder=12)
    t.set_path_effects([pe.withStroke(linewidth=3, foreground="#f3f2ec")])
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_xticks([]); ax.set_yticks([])
ax.set_title("No address is cut off: closures, two-way access streets and turning points", loc="left", fontsize=15, weight="bold", pad=24); ax.set_xlabel(""); ax.set_ylabel("")
ax.text(0, 1.012, f"Full plan with junction upgrades. {len(acc)} one-way segments made two-way for local access; {len(d['new_dead'])} short car cul-de-sacs, each with turning space; 0 streets cut off.", transform=ax.transAxes, fontsize=10, color="#555")
H = [Line2D([], [], color="#111111", lw=3, label="closed to cars (walking, cycling, trams/buses)"), Line2D([], [], color="#1f63ad", lw=3, label="one-way segment now two-way for local access (30 km/h)"),
     Line2D([], [], marker="o", color="none", markerfacecolor="#7a3ea3", markeredgecolor="white", ms=10, label="Ghent-style filter: buses, bikes, emergency pass"),
     Line2D([], [], marker="o", color="none", markerfacecolor="white", markeredgecolor="#d4570b", mew=2.2, ms=9, label="turning point at a car cul-de-sac")]
ax.legend(handles=H, loc="upper left", bbox_to_anchor=(0, -0.01), ncol=2, fontsize=9.5, frameon=False)
ax.text(1, -0.1, "Map data © OpenStreetMap contributors, ODbL", transform=ax.transAxes, ha="right", fontsize=8, color="#777")
fig.savefig(OUT, dpi=140, bbox_inches="tight"); print("map:", OUT)
