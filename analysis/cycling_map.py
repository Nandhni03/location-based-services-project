"""Map of Arad's cycling network (Nandhni, 16 Dec 2026): how stressful each street is to cycle on (simplified Level of
Traffic Stress), where the cycle paths and lanes are, the riverside greenway to Padurea Ceala and, if bike_gaps.py has run,
the streets proposed for protected lanes.
usage (from arad-metro/arad-metro): cycling_map.py [--package]"""
import sys, os, geopandas as gpd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.patheffects
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

O = "../../analysis/out/cycling/"; G = "data/arad-metro.gpkg"; CRS = 3844
pkg = "--package" in sys.argv and os.path.exists(O + "bike_package.gpkg")
lt = gpd.read_file(O + "lts.gpkg").to_crs(CRS); lt = lt[lt.bike_ok.astype(bool)]
nb = gpd.read_file("../../analysis/out/neighbourhoods/neighbourhoods.gpkg").to_crs(CRS)
water = gpd.read_file(G, layer="gis_osm_water_a_free").to_crs(CRS)
ar = gpd.read_file(O + "osm_areas.gpkg").to_crs(CRS); ar["ha"] = ar.area / 1e4
forest = ar[((ar.landuse == "forest") | (ar.natural == "wood")) & (ar.ha > 20)]
rail = gpd.read_file(G, layer="gis_osm_railways_free").to_crs(CRS); rail = rail[rail.fclass == "rail"]
gw = gpd.read_file(O + "greenway.gpkg").to_crs(CRS)
core = nb[nb.name.isin(["Gai", "Micălaca", "Aradu Nou", "Grădiște", "6 Vânători", "Centru", "Bujac"])]
x0, y0, x1, y1 = core.total_bounds
x0 = min(x0, gw.total_bounds[0]) - 2200; y0 -= 300; x1 += 300; y1 += 300
fig, ax = plt.subplots(figsize=(13, 13 * (y1 - y0) / (x1 - x0)), dpi=150); fig.subplots_adjust(0, 0.02, 1, 0.97); ax.set_facecolor("#f4f2ec")
forest.plot(ax=ax, color="#cfe3c4", lw=0); water.plot(ax=ax, color="#b9d7ea", lw=0)
nb[nb.kind == "Arad"].boundary.plot(ax=ax, color="#9aa3a6", lw=0.6, linestyle="--")
rail.plot(ax=ax, color="#555", lw=1.1, linestyle="--")
COL = {1: "#1a7f4b", 2: "#9bcf9f", 3: "#f0a050", 4: "#d1402a"}; LW = {1: 2.0, 2: 0.7, 3: 1.6, 4: 2.2}
for k in (2, 3, 4, 1):
    lt[lt.lts == k].plot(ax=ax, color=COL[k], lw=LW[k])
lt[lt.infra == "painted lane"].plot(ax=ax, color="#1a7f4b", lw=0.9, linestyle=":")
if pkg:
    pk = gpd.read_file(O + "bike_package.gpkg").to_crs(CRS); pk.plot(ax=ax, color="#5b2a86", lw=3.2)
gw.plot(ax=ax, color="#0b4f6c", lw=4.2, alpha=.85)
for _, r in nb[nb.kind == "Arad"].iterrows():
    p = r.geometry.representative_point()
    if x0 < p.x < x1 and y0 < p.y < y1:
        ax.text(p.x, p.y, r["name"], fontsize=8, ha="center", va="center", color="#222", fontweight="bold",
                path_effects=[matplotlib.patheffects.withStroke(linewidth=2.6, foreground="white")])
ax.text(gw.total_bounds[0] - 1100, gw.total_bounds[1] - 700, "Pădurea Ceala\n(Lunca Mureșului\nNatural Park)", fontsize=10, color="#2c5d2a",
        ha="center", fontweight="bold", path_effects=[matplotlib.patheffects.withStroke(linewidth=2.6, foreground="white")])
ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal"); ax.axis("off")
# scale bar and north arrow
sb = 1000; bx, by = x1 - 1800, y0 + 400
ax.plot([bx, bx + sb], [by, by], color="#222", lw=3); ax.text(bx + sb / 2, by + 140, "1 km", ha="center", fontsize=9)
ax.annotate("N", xy=(x1 - 500, y0 + 1500), xytext=(x1 - 500, y0 + 900), ha="center", fontsize=11, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color="#222", lw=1.5))
h = [Line2D([], [], color=COL[1], lw=2.4, label="Cycle path or track (calm)"),
     Line2D([], [], color=COL[1], lw=1.2, ls=(0, (2, 1.5)), label="Painted cycle lane"),
     Line2D([], [], color=COL[2], lw=1.4, label="Quiet street (calm)"),
     Line2D([], [], color=COL[3], lw=2, label="Busy street: most people won't cycle"),
     Line2D([], [], color=COL[4], lw=2.6, label="Main road, no cycle facility (stressful)"),
     Line2D([], [], color="#0b4f6c", lw=4, label="Proposed greenway: centre to Pădurea Ceala")]
if pkg: h.append(Line2D([], [], color="#5b2a86", lw=3.2, label="Proposed protected lanes that join the pieces"))
h += [Line2D([], [], color="#555", lw=1.1, ls=(0, (6, 3)), label="Railway"), Patch(color="#cfe3c4", label="Forest")]
ax.legend(handles=h, loc="lower left", fontsize=8.5, frameon=True, facecolor="white", framealpha=.92, edgecolor="#ccc")
ax.set_title("Cycling in Arad: calm streets exist, but busy roads and the railway cut them apart", fontsize=14, loc="left", fontweight="bold")
fig.text(0.01, 0.01, "Stress levels: simplified Level of Traffic Stress (Mekuria, Furth & Nixon 2012) from OpenStreetMap tags. "
         "Map data © OpenStreetMap contributors (ODbL).", fontsize=7.5, color="#555")
out = O + ("cycling-network-package.png" if pkg else "cycling-network.png")
fig.savefig(out, bbox_inches="tight", facecolor="white"); print("map", out)
