"""Readable proposal map around a point: light basemap (buildings, water, parks), main-street labels without
overlaps, highlighted edges by category, optional zone polygon, proposed new links, landmark points,
legend, scale bar and north arrow.

usage (run inside the lab image, from arad-metro/arad-metro):
  area_map.py --net <net.xml> --out <png> --center LON,LAT --radius M --title "..."
              [--closed ID,ID] [--transit ID,ID] [--zone "lon,lat;lon,lat;..."] [--zone-label TEXT]
              [--link "lon,lat;lon,lat"] [--point "Label:lon:lat"]... [--gpkg data/arad-metro.gpkg]
--closed  = edges closed to all cars (red)        --transit = edges kept for trams/buses only (orange)
"""
import argparse
import geopandas as gpd
import matplotlib.pyplot as plt
import sumolib
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from shapely.geometry import LineString, Point, Polygon, box

ap = argparse.ArgumentParser()
ap.add_argument("--net", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--center", required=True); ap.add_argument("--radius", type=float, default=400)
ap.add_argument("--title", default=""); ap.add_argument("--subtitle", default="")
ap.add_argument("--closed", default=""); ap.add_argument("--transit", default=""); ap.add_argument("--slow", default=""); ap.add_argument("--slow-label", default="30 km/h")
ap.add_argument("--zone", default=""); ap.add_argument("--zone-label", default="Zone")
ap.add_argument("--link", action="append", default=[]); ap.add_argument("--point", action="append", default=[])
ap.add_argument("--gpkg", default="data/arad-metro.gpkg")
a = ap.parse_args()

CRS = 3844
lon, lat = map(float, a.center.split(","))
c = gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(CRS)[0]
frame = box(c.x - a.radius, c.y - a.radius * 0.8, c.x + a.radius, c.y + a.radius * 0.8)
bbox = tuple(gpd.GeoSeries([frame.buffer(a.radius * 0.2)], crs=CRS).to_crs(4326).total_bounds)

def layer(name):
    try:
        return gpd.read_file(a.gpkg, layer=name, bbox=bbox).to_crs(CRS).clip(frame)
    except Exception:
        return gpd.GeoDataFrame(geometry=[], crs=CRS)

fig, ax = plt.subplots(figsize=(12, 9.6))
ax.set_facecolor("#f7f6f2")
# basemap
land = layer("gis_osm_landuse_a_free")
land[land.fclass.isin(["park", "grass", "forest", "meadow", "recreation_ground", "cemetery"])].plot(ax=ax, color="#dcebd3", lw=0)
layer("gis_osm_water_a_free").plot(ax=ax, color="#b9d9f0", lw=0)
layer("gis_osm_buildings_a_free").plot(ax=ax, color="#e3e0d8", lw=0)
roads = layer("gis_osm_roads_free")
major = roads.fclass.isin(["primary", "secondary", "trunk", "primary_link", "secondary_link"])
mid = roads.fclass.isin(["tertiary", "tertiary_link"])
minor = roads.fclass.isin(["residential", "unclassified", "service", "living_street"])
ped = roads.fclass.isin(["pedestrian", "footway"])
roads[minor].plot(ax=ax, color="white", lw=1.6, zorder=2)
roads[minor].plot(ax=ax, color="#c9c5bc", lw=0.4, zorder=1)
roads[mid].plot(ax=ax, color="#fdf3d0", lw=3.0, zorder=3)
roads[major].plot(ax=ax, color="#f9d98a", lw=4.2, zorder=3)
roads[ped].plot(ax=ax, color="#5fb36b", lw=1.2, zorder=4)
rail = layer("gis_osm_railways_free")
if len(rail):
    rail[rail.fclass == "tram"].plot(ax=ax, color="#7b2cbf", lw=1.8, linestyle=(0, (5, 2)), zorder=5)

# zone and highlighted edges
net = sumolib.net.readNet(a.net)
def edge_geoms(ids):
    out = []
    for eid in [e for e in ids.split(",") if e]:
        try:
            shp = [net.convertXY2LonLat(*p) for p in net.getEdge(eid).getShape()]
            out.append(LineString(shp))
        except KeyError:
            print("edge not in network:", eid)
    return gpd.GeoSeries(out, crs=4326).to_crs(CRS)
legend = []
if a.zone:
    pts = [tuple(map(float, q.split(","))) for q in a.zone.split(";")]
    z = gpd.GeoSeries([Polygon(pts)], crs=4326).to_crs(CRS)
    z.plot(ax=ax, color="#d62828", alpha=0.13, zorder=6)
    z.boundary.plot(ax=ax, color="#d62828", lw=2.2, linestyle=(0, (6, 3)), zorder=6)
    legend.append(Patch(facecolor="#d62828", alpha=0.25, edgecolor="#d62828", label=a.zone_label))
for ids, col, lab in [(a.slow, "#1d7fd8", a.slow_label), (a.closed, "#d62828", "Closed to cars"), (a.transit, "#f77f00", "Trams, buses, emergency only")]:
    g = edge_geoms(ids)
    if len(g):
        wide = 3.5 if ids is a.slow else 5
        g.plot(ax=ax, color="white", lw=wide + 3, zorder=7); g.plot(ax=ax, color=col, lw=wide, zorder=8)
        legend.append(Line2D([], [], color=col, lw=wide, label=lab))
for chain in a.link:
    pts = [tuple(map(float, q.split(","))) for q in chain.split(";")]
    gpd.GeoSeries([LineString(pts)], crs=4326).to_crs(CRS).plot(ax=ax, color="#1d4ed8", lw=4, linestyle=(0, (4, 2)), zorder=8)
if a.link:
    legend.append(Line2D([], [], color="#1d4ed8", lw=4, linestyle=(0, (4, 2)), label="Proposed new road"))

# labels: main streets and pedestrian streets first, no overlaps
placed = []
def free(bb):
    return not any(bb.overlaps(p) or bb.within(p) or p.within(bb) for p in placed)
def label(x, y, text, size, color, weight="normal", rot=0, halo="white"):
    w = len(text) * size * a.radius / 700; h = size * a.radius / 380
    bb = box(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    if not frame.buffer(-h).contains(Point(x, y)) or not free(bb): return False
    placed.append(bb)
    t = ax.text(x, y, text, fontsize=size, color=color, weight=weight, ha="center", va="center", rotation=rot, zorder=12, clip_on=True)
    import matplotlib.patheffects as pe
    t.set_path_effects([pe.withStroke(linewidth=3, foreground=halo)])
    return True
import math
named = roads[roads.name.notna() & (major | mid | ped | minor)].copy()
named["rank"] = named.fclass.map({"primary": 0, "trunk": 0, "secondary": 1, "tertiary": 2, "pedestrian": 3, "footway": 4}).fillna(5)
named["len"] = named.geometry.length
done = set()
for _, r in named.sort_values(["rank", "len"], ascending=[True, False]).iterrows():
    n = r["name"]
    if n in done or r["len"] < a.radius * 0.12: continue
    g = r.geometry
    if g.geom_type == "MultiLineString": g = max(g.geoms, key=lambda s: s.length)
    p = g.interpolate(0.5, normalized=True); q = g.interpolate(min(0.55, 0.5 + 20 / max(g.length, 1)), normalized=True)
    ang = math.degrees(math.atan2(q.y - p.y, q.x - p.x))
    if ang > 90: ang -= 180
    if ang < -90: ang += 180
    short = n.replace("Strada ", "Str. ").replace("Bulevardul ", "Bd. ").replace("General ", "Gen. ")
    ped_name = r.fclass in ("pedestrian", "footway")
    if label(p.x, p.y, short, 9.5 if r["rank"] < 2 else 8.5, "#1b6b32" if ped_name else "#333", "bold" if r["rank"] < 2 else "normal", ang):
        done.add(n)

# landmark points
for item in a.point:
    lab, plon, plat = item.rsplit(":", 2)
    q = gpd.GeoSeries([Point(float(plon), float(plat))], crs=4326).to_crs(CRS)[0]
    ax.plot(q.x, q.y, "o", ms=11, mfc="#ffd166", mec="#333", mew=1.2, zorder=13)
    ax.annotate(lab, (q.x, q.y), xytext=(0, 13), textcoords="offset points", ha="center", fontsize=10.5, weight="bold",
                bbox=dict(boxstyle="round,pad=0.25", fc="#fff8dc", ec="#333", lw=0.8), zorder=14)

# legend, scale bar, north arrow, frame
legend += [Line2D([], [], color="#5fb36b", lw=2, label="Already pedestrian"),
           Line2D([], [], color="#7b2cbf", lw=2, linestyle=(0, (5, 2)), label="Tram tracks"),
           Line2D([], [], color="#f9d98a", lw=4, label="Main road")]
leg = ax.legend(handles=legend, loc="lower left", fontsize=10, framealpha=1, edgecolor="#999"); leg.set_zorder(30)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_aspect("equal")
ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(""); ax.set_ylabel("")
for s in ax.spines.values(): s.set_color("#999")
step = [50, 100, 200, 250, 500, 1000, 2000][min(range(7), key=lambda i: abs([50, 100, 200, 250, 500, 1000, 2000][i] - a.radius / 3))]
x0, y0 = frame.bounds[2] - a.radius * 0.12 - step, frame.bounds[1] + a.radius * 0.08
ax.plot([x0, x0 + step], [y0, y0], color="#222", lw=3, solid_capstyle="butt", zorder=15)
ax.text(x0 + step / 2, y0 + a.radius * 0.025, f"{step} m" if step < 1000 else f"{step // 1000} km", ha="center", fontsize=10, zorder=15)
nx, ny = frame.bounds[2] - a.radius * 0.07, frame.bounds[3] - a.radius * 0.18
ax.annotate("N", xy=(nx, ny + a.radius * 0.1), xytext=(nx, ny), ha="center", fontsize=12, weight="bold",
            arrowprops=dict(arrowstyle="-|>", color="#222", lw=1.5), zorder=15)
ax.set_title(a.title, fontsize=15, weight="bold", loc="left", pad=22)
if a.subtitle: ax.text(0, 1.012, a.subtitle, transform=ax.transAxes, fontsize=10.5, color="#555")
ax.text(1, -0.02, "Map data © OpenStreetMap contributors, ODbL", transform=ax.transAxes, fontsize=8, ha="right", color="#666")
fig.savefig(a.out, dpi=150, bbox_inches="tight")
print("map:", a.out)
