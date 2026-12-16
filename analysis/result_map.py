"""Readable result map: change in waiting time per street, scenario vs reference, mean over seeds,
on a light basemap, with the biggest changes labelled (street name and +/- vehicle-hours).

usage (inside the lab image, from arad-metro/arad-metro):
  result_map.py --scenario S --ref baseline --mode full|quick --out PNG --center LON,LAT --radius M --title "..."
"""
import argparse, math, xml.etree.ElementTree as ET
import geopandas as gpd, matplotlib.pyplot as plt, matplotlib.patheffects as pe, sumolib
from shapely.geometry import LineString, Point, box

ap = argparse.ArgumentParser()
for k in ("scenario", "out", "center", "title"): ap.add_argument("--" + k, required=True)
ap.add_argument("--ref", default="baseline"); ap.add_argument("--mode", default="full")
ap.add_argument("--radius", type=float, default=600); ap.add_argument("--subtitle", default="")
ap.add_argument("--gpkg", default="data/arad-metro.gpkg"); ap.add_argument("--labels", type=int, default=8)
ap.add_argument("--closed", default=""); ap.add_argument("--transit", default=""); ap.add_argument("--point", action="append", default=[])
ap.add_argument("--noise", type=float, default=0.3)
a = ap.parse_args()
CRS = 3844
seeds = ["seed-1"] if a.mode == "quick" else ["seed-1", "seed-2", "seed-3"]
sub = "out/quick/" if a.mode == "quick" else "out/"

def waiting(s):
    w = {}
    for sd in seeds:
        for e in ET.parse(f"scenarios/{s}/{sub}{sd}/edgedata.xml").getroot().iter("edge"):
            w[e.get("id")] = w.get(e.get("id"), 0) + float(e.get("waitingTime", 0)) / len(seeds) / 3600
    return w
ws, wr = waiting(a.scenario), waiting(a.ref)
net = sumolib.net.readNet("scenarios/baseline/build/net.xml")
lon, lat = map(float, a.center.split(","))
c = gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(CRS)[0]
frame = box(c.x - a.radius, c.y - a.radius * 0.8, c.x + a.radius, c.y + a.radius * 0.8)
rows = []
for eid in set(ws) | set(wr):
    try: e = net.getEdge(eid)
    except KeyError: continue
    d = ws.get(eid, 0) - wr.get(eid, 0)
    if abs(d) < 0.05: continue
    g = gpd.GeoSeries([LineString([net.convertXY2LonLat(*p) for p in e.getShape()])], crs=4326).to_crs(CRS)[0]
    if g.intersects(frame): rows.append(dict(id=eid, name=e.getName() or "", d=d, geometry=g))
df = gpd.GeoDataFrame(rows, crs=CRS)

bbox = tuple(gpd.GeoSeries([frame.buffer(a.radius * 0.2)], crs=CRS).to_crs(4326).total_bounds)
def layer(n):
    try: return gpd.read_file(a.gpkg, layer=n, bbox=bbox).to_crs(CRS).clip(frame)
    except Exception: return gpd.GeoDataFrame(geometry=[], crs=CRS)
LESS, MORE, LAND = "#1f63ad", "#d4570b", "#f3f2ec"
BRK = [a.noise] + [b for b in (1, 2, 4) if b > a.noise]; WID = [2.2, 3.6, 5.2, 7.4][4 - len(BRK):]
fig, ax = plt.subplots(figsize=(12, 9.6)); ax.set_facecolor(LAND)
lu = layer("gis_osm_landuse_a_free"); lu[lu.fclass.isin(["park", "forest", "recreation_ground", "grass"])].plot(ax=ax, color="#dde8d3", lw=0)
layer("gis_osm_water_a_free").plot(ax=ax, color="#a9cfdb", lw=0)
layer("gis_osm_buildings_a_free").plot(ax=ax, color="#e6e3da", lw=0)
roads = layer("gis_osm_roads_free")
roads[roads.fclass.isin(["residential", "unclassified", "living_street", "tertiary", "pedestrian"])].plot(ax=ax, color="#d9d6cc", lw=0.9)
main = roads[roads.fclass.isin(["primary", "secondary", "trunk"])]; main.plot(ax=ax, color="#c3bfb3", lw=2.4)
def edges_geom(ids):
    out = []
    for i in [x for x in ids.split(",") if x]:
        try: out.append(gpd.GeoSeries([LineString([net.convertXY2LonLat(*q) for q in net.getEdge(i).getShape()])], crs=4326).to_crs(CRS)[0])
        except KeyError: pass
    return gpd.GeoSeries(out, crs=CRS)
show = df[df.d.abs() >= a.noise] if len(df) else df
for _, r in (show.sort_values("d", key=abs).iterrows() if len(show) else []):
    k = sum(abs(r.d) >= b for b in BRK) - 1
    gpd.GeoSeries([r.geometry]).plot(ax=ax, color=LESS if r.d < 0 else MORE, lw=WID[k], zorder=5, capstyle="round")
for ids, col in ((a.closed, "#111111"), (a.transit, "#7a3ea3")):
    g = edges_geom(ids)
    if len(g): g.plot(ax=ax, color="white", lw=6, zorder=7); g.plot(ax=ax, color=col, lw=3.2, zorder=8)
for pt in a.point:
    nm, x, y = pt.split(":"); q = gpd.GeoSeries([Point(float(x), float(y))], crs=4326).to_crs(CRS)[0]
    ax.scatter([q.x], [q.y], s=70, color="#111", edgecolor="white", linewidth=1.8, zorder=9)
    t = ax.annotate(nm, (q.x, q.y), xytext=(7, 6), textcoords="offset points", fontsize=9.5, weight="bold", color="#111", zorder=12)
    t.set_path_effects([pe.withStroke(linewidth=3, foreground=LAND)])
# orientation: names of the longest main roads, in grey, along the road
placed = []
if len(main):
    mm = main.dissolve(by="name").reset_index() if "name" in main else main
    mm = mm[mm.name.fillna("") != ""]; mm["L"] = mm.length
    for _, r in mm.sort_values("L", ascending=False).head(7).iterrows():
        g = r.geometry; g = max(g.geoms, key=lambda x: x.length) if g.geom_type.startswith("Multi") else g
        if g.geom_type != "LineString" or g.length < a.radius * 0.4: continue
        p0, p1 = g.interpolate(0.45, normalized=True), g.interpolate(0.55, normalized=True)
        ang = math.degrees(math.atan2(p1.y - p0.y, p1.x - p0.x)); ang = ang - 180 if ang > 90 else ang + 180 if ang < -90 else ang
        m = g.interpolate(0.5, normalized=True)
        t = ax.text(m.x, m.y, r["name"].replace("Strada ", "Str. ").replace("Bulevardul ", "Bd. "), rotation=ang, rotation_mode="anchor", ha="center", va="center", fontsize=8.5, color="#6b6a63", style="italic", zorder=6, clip_on=True)
        t.set_path_effects([pe.withStroke(linewidth=2.5, foreground=LAND)])
# labels for the biggest changes by street name
by_street = show[show.name != ""].groupby("name").agg(d=("d", "sum")).reset_index() if len(show) else []
for _, r in (by_street.reindex(by_street.d.abs().sort_values(ascending=False).index).head(a.labels).iterrows() if len(show) else []):
    seg = show[show.name == r["name"]].iloc[show[show.name == r["name"]].d.abs().argmax()]
    p = seg.geometry.interpolate(0.5, normalized=True)
    txt = f"{r['name'].replace('Strada ', 'Str. ').replace('Bulevardul ', 'Bd. ')}  {r.d:+.1f} h".replace("-", "−")
    sgn = -1 if p.y > c.y else 1
    off = (0, 14 * sgn)
    ok = False
    for _ in range(5):
        bb = box(p.x - len(txt) * a.radius / 95, p.y + off[1] * a.radius / 400 - a.radius / 40, p.x + len(txt) * a.radius / 95, p.y + off[1] * a.radius / 400 + a.radius / 40)
        if not any(bb.intersects(q) for q in placed): ok = True; break
        off = (0, off[1] + 22 * sgn)
    if not ok: continue  # no free place: leave this street unlabelled rather than overlap
    placed.append(bb)
    t = ax.annotate(txt, (p.x, p.y), xytext=off, textcoords="offset points", ha="center", fontsize=10.5, weight="bold",
                    color=MORE if r.d > 0 else LESS, arrowprops=dict(arrowstyle="-", color="#777", lw=0.8), zorder=12, annotation_clip=True)
    t.set_path_effects([pe.withStroke(linewidth=3.5, foreground="white")])
from matplotlib.lines import Line2D
H = [Line2D([], [], color=LESS, lw=WID[1], label="less waiting"), Line2D([], [], color=MORE, lw=WID[1], label="more waiting")]
H += [Line2D([], [], color="none", label="width: " + ", ".join(f"{x:g}–{y:g}" for x, y in zip(BRK, BRK[1:]) if y > x) + f", over {BRK[-1]:g} vehicle-hours")]
if a.closed: H.append(Line2D([], [], color="#111", lw=3.2, label="closed to cars"))
if a.transit: H.append(Line2D([], [], color="#7a3ea3", lw=3.2, label="trams, buses, emergency only"))
if a.point: H.append(Line2D([], [], color="#111", marker="o", lw=0, markersize=8, label="adaptive traffic light"))
H.append(Line2D([], [], color="none", label=f"changes under {a.noise:g} h not drawn (run-to-run noise)"))
ax.legend(handles=H, loc="upper left", bbox_to_anchor=(0, -0.01), ncol=3, fontsize=9.5, frameon=False)
sb = 250 if a.radius < 900 else 500; x0b, y0b = frame.bounds[2] - sb - a.radius * .06, frame.bounds[1] + a.radius * .05
ax.plot([x0b, x0b + sb], [y0b, y0b], color="#222", lw=3, zorder=20); ax.text(x0b + sb / 2, y0b + a.radius * .02, f"{sb} m", ha="center", fontsize=9, zorder=20)
ax.annotate("N", xy=(frame.bounds[2] - a.radius * .05, frame.bounds[3] - a.radius * .05), xytext=(frame.bounds[2] - a.radius * .05, frame.bounds[3] - a.radius * .15), ha="center", fontsize=11, weight="bold", arrowprops=dict(arrowstyle="-|>", color="#222"), zorder=20)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_aspect("equal")
ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(""); ax.set_ylabel("")
ax.set_title(a.title, fontsize=15, weight="bold", loc="left", pad=22)
ax.text(0, 1.012, a.subtitle or f"{a.scenario} vs {a.ref}, {a.mode} run, mean of {len(seeds)} seed(s)", transform=ax.transAxes, fontsize=10.5, color="#555")
ax.text(1, -0.11, "Map data © OpenStreetMap contributors, ODbL", transform=ax.transAxes, fontsize=8, ha="right", color="#666")
fig.savefig(a.out, dpi=150, bbox_inches="tight"); print("map:", a.out)
