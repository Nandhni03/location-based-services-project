"""Maps for analysis/optimise_access.py: (1) best new walking/cycling crossings, (2) best places for new local services.
usage (from arad-metro/arad-metro): optimise_map.py"""
import json, numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt, matplotlib.patheffects as pe
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from shapely.geometry import box, Point
G = "data/arad-metro.gpkg"; O = "../../analysis/out/optimise/"; CRS = 3844
h = gpd.read_file(O + "homes_index15.gpkg").to_crs(CRS)
h["gx"] = (h.geometry.x // 200) * 200; h["gy"] = (h.geometry.y // 200) * 200
cells = [{"v": float((d.all6.astype(bool) * d.res).sum() / d.res.sum()), "geometry": box(x, y, x + 200, y + 200)}
         for (x, y), d in h.groupby(["gx", "gy"]) if d.res.sum() >= 40]
g = gpd.GeoDataFrame(cells, crs=CRS)
BR = [0, .25, .5, .7, .9, 1.01]; COL = ["#c44e0a", "#e98a4b", "#f3c49c", "#8fb9de", "#1f63ad"]
g["k"] = np.digitize(g.v, BR[1:-1])
anc = json.load(open("../../analysis/out/neighbourhoods/anchors_3844.json")); cx, cy = anc["Centru"]
frame = box(cx - 4300, cy - 4200, cx + 4300, cy + 4500)
bb = tuple(gpd.GeoSeries([frame], crs=CRS).to_crs(4326).total_bounds)
lay = lambda n: gpd.read_file(G, layer=n, bbox=bb).to_crs(CRS).clip(frame)
water, roads, rail = lay("gis_osm_water_a_free"), lay("gis_osm_roads_free"), lay("gis_osm_railways_free")
rail = rail[rail.fclass == "rail"]
nb = gpd.read_file("../../analysis/out/neighbourhoods/neighbourhoods.gpkg").to_crs(CRS)
def halo(t, w=3): t.set_path_effects([pe.withStroke(linewidth=w, foreground="white")]); return t
def base(title, sub):
    fig, ax = plt.subplots(figsize=(12, 11.5)); ax.set_facecolor("#f3f2ec")
    water.plot(ax=ax, color="#a9cfdb", lw=0)
    roads[roads.fclass.isin(["primary", "secondary", "trunk", "motorway"])].plot(ax=ax, color="#c9c5ba", lw=1.3, zorder=2)
    rail.plot(ax=ax, color="#4b5559", lw=1.6, linestyle=(0, (5, 3)), zorder=2)
    for k in range(5): g[g.k == k].plot(ax=ax, color=COL[k], lw=0, zorder=3, alpha=.55)
    nb.boundary.plot(ax=ax, color="white", lw=1.2, zorder=4)
    for n, (x, y) in anc.items():
        if frame.contains(Point(x, y)) and n in set(nb[nb.kind == "Arad"].name):
            halo(ax.text(x, y, n, fontsize=8.5, color="#3b4447", ha="center", va="center", style="italic", zorder=5))
    ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(""); ax.set_ylabel("")
    ax.set_title(title, fontsize=15, weight="bold", loc="left", pad=24)
    ax.text(0, 1.012, sub, transform=ax.transAxes, fontsize=10, color="#555")
    sb = 1000; x0 = frame.bounds[2] - sb - 300; y0 = frame.bounds[1] + 250
    ax.plot([x0, x0 + sb], [y0, y0], color="#222", lw=3, zorder=20); ax.text(x0 + sb / 2, y0 + 90, "1 km", ha="center", fontsize=9, zorder=20)
    ax.annotate("N", xy=(x0 + sb + 150, y0 + 700), xytext=(x0 + sb + 150, y0 + 250), ha="center", fontsize=11, weight="bold",
                arrowprops=dict(arrowstyle="-|>", color="#222", lw=1.5), zorder=20)
    return fig, ax
grid_leg = [Patch(color=c, alpha=.55, label=l) for c, l in zip(COL, ["under 25%", "25–50%", "50–70%", "70–90%", "90%+"])]
foot = "Residents: 2021 census grid (Eurostat GEOSTAT) spread over ~400 m Kontur hexagons, then over homes. Services from OpenStreetMap, which misses some.\nMap data © OpenStreetMap contributors, ODbL"

# ---- map 1: crossings ----
lk = gpd.read_file(O + "link_gain.gpkg").to_crs(CRS).head(8)
fig, ax = base("Eight short crossings that would shorten daily walks the most",
               "Candidate footbridges or underpasses over the railway and the Mureș, chosen one at a time by the residents they bring within 15 minutes of daily needs.")
rows = []
for r in lk.itertuples():
    xs, ys = r.geometry.xy
    ax.plot(xs, ys, color="white", lw=9, solid_capstyle="round", zorder=8)
    ax.plot(xs, ys, color="#12191c", lw=5, solid_capstyle="round", zorder=9)
    m = r.geometry.interpolate(0.5, normalized=True)
    ax.scatter([m.x], [m.y], s=330, color="#ffd84a", edgecolor="#12191c", linewidth=1.6, zorder=10)
    ax.text(m.x, m.y, str(r.rank), ha="center", va="center", fontsize=10, weight="bold", zorder=11)
    rows.append(f"{r.rank}  {('Mureș footbridge' if 'Mures' in r.barrier else 'Rail underpass/bridge')}, {r.length_m} m, near {r.at}: walk now {r.detour_now_m/1000:.1f} km round; +{r.resident_needs_gained:,} resident-needs")
t = ax.text(0.012, 0.988, "\n".join(rows), transform=ax.transAxes, fontsize=8.6, va="top", family="monospace", zorder=30,
            bbox=dict(boxstyle="round,pad=0.5", fc="white", ec="#12191c", lw=.8, alpha=.95))
ax.legend(handles=[Line2D([], [], color="#12191c", lw=5, label="proposed crossing (rank)"), Line2D([], [], color="#4b5559", lw=1.6, linestyle=(0, (5, 3)), label="railway")] + grid_leg,
          title="Fill: residents in the 200 m square reaching all six needs today", loc="upper left", bbox_to_anchor=(0, -0.01), ncol=4, fontsize=9, frameon=False)
ax.text(1, -0.085, "Resident-needs = residents × daily needs that come within a 15-minute walk.\n" + foot, transform=ax.transAxes, fontsize=8, ha="right", va="top", color="#666")
fig.savefig(O + "crossings.png", dpi=150, bbox_inches="tight"); print("map:", O + "crossings.png")

# ---- map 2: services ----
fc = pd.read_csv(O + "service_location.csv")
fc[["lon", "lat"]] = fc.lonlat.str.split(",", expand=True).astype(float)
pts = gpd.GeoDataFrame(fc, geometry=gpd.points_from_xy(fc.lon, fc.lat), crs=4326).to_crs(CRS)
key, cl = [], []
for p in pts.geometry:
    j = next((i for i, c in enumerate(cl) if c.distance(p) < 500), None)
    if j is None: cl.append(p); j = len(cl) - 1
    key.append(j)
pts["key"] = key
fig, ax = base(f"Fifteen small local services would lift 15-minute access from {json.load(open(O + 'summary.json'))['city']['all_six_pct']:.0f}% to {fc.cum_pct_all_six.iloc[-1]:.0f}% of residents",
               "Greedy choice of a service point (food + pharmacy/doctor + post/bank counter), pocket park or bus stop, each where it completes the most residents' six needs.")
MK = {"service point": ("s", "#12191c"), "pocket park or playground": ("^", "#2e7d32"), "bus stop": ("o", "#7a3ea3")}
for key, grp in pts.groupby("key"):
    p = grp.geometry.iloc[0]
    for i, r in enumerate(grp.itertuples()):
        m, c = MK[r.type]
        ax.scatter([p.x + i * 200], [p.y], marker=m, s=260, color=c, edgecolor="white", linewidth=1.8, zorder=10)
        ax.text(p.x + i * 200, p.y, str(r.rank), ha="center", va="center", fontsize=8, color="white", weight="bold", zorder=11)
    gain = int(grp.residents_all_six.sum())
    halo(ax.text(p.x + len(grp) * 200 - 60, p.y, f"+{gain:,}", fontsize=9, weight="bold", color="#12191c", va="center", zorder=11))
ax.legend(handles=[Line2D([], [], marker=m, color="w", markerfacecolor=c, markersize=12, label=t) for t, (m, c) in MK.items()] + grid_leg,
          title="Number = order of choice · +N = residents who then reach all six needs · fill = today", loc="upper left", bbox_to_anchor=(0, -0.01), ncol=4, fontsize=9, frameon=False)
ax.text(1, -0.085, foot, transform=ax.transAxes, fontsize=8, ha="right", va="top", color="#666")
fig.savefig(O + "services.png", dpi=150, bbox_inches="tight"); print("map:", O + "services.png")
