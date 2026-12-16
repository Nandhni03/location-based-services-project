"""Overview map of Arad's ring road (existing sections), motorway, national roads and Mures bridges.
usage: ring_map.py <gpkg> <out.png>"""
import sys, geopandas as gpd, matplotlib.pyplot as plt
gpkg, out = sys.argv[1:3]
roads = gpd.read_file(gpkg, layer="gis_osm_roads_free").to_crs(3844)
water = gpd.read_file(gpkg, layer="gis_osm_water_a_free").to_crs(3844)
area = gpd.read_file(gpkg, layer="study_area").to_crs(3844)
fig, ax = plt.subplots(figsize=(12, 11))
water.plot(ax=ax, color="#a8d5f2")
roads[roads.fclass.isin(["residential", "tertiary", "unclassified", "living_street"])].plot(ax=ax, color="#ddd", lw=.4)
roads[roads.fclass.isin(["primary", "secondary", "trunk"])].plot(ax=ax, color="#888", lw=1.2)
roads[roads.fclass.isin(["motorway", "motorway_link"])].plot(ax=ax, color="#1d4ed8", lw=2.5, label="A1 / A11 motorway")
ring = roads[roads.name.fillna("").str.contains("Centura")]
ring.plot(ax=ax, color="#e85d04", lw=3.5, label="Existing ring road (Centura Nord / Est)")
br = roads[(roads.bridge == "T") & roads.fclass.isin(["primary", "secondary", "tertiary", "trunk"])]
br.plot(ax=ax, color="#d62828", lw=6, label="Road bridges")
for n in ["Podul Traian", "Podul Decebal", "Podul Andrei Șaguna"]:
    g = roads[roads.name == n]
    if len(g): c = g.geometry.union_all().centroid; ax.annotate(n.replace("Podul ", "Pod "), (c.x, c.y), xytext=(8, 8), textcoords="offset points", fontsize=9, weight="bold", bbox=dict(fc="white", ec="#d62828", pad=1.5))
for n, lab in [("Centura Arad Nord", "Centura Nord (DN7)"), ("Centura Arad Est", "Centura Est (DN69B)")]:
    g = roads[roads.name == n]; c = g.geometry.union_all().representative_point(); ax.annotate(lab, (c.x, c.y), fontsize=10, color="#9a3412", weight="bold", bbox=dict(fc="white", ec="none", alpha=.8))
x0, y0, x1, y1 = ring.total_bounds; pad = 2500
ax.set_xlim(x0 - pad - 3000, x1 + pad); ax.set_ylim(y0 - pad, y1 + pad); ax.set_axis_off(); ax.legend(loc="lower left", fontsize=9)
ax.set_title("Arad: existing ring road sections, motorway and Mureș road bridges", fontsize=12)
ax.text(.99, .01, "Map data © OpenStreetMap contributors, ODbL", transform=ax.transAxes, fontsize=7, ha="right")
fig.savefig(out, dpi=100, bbox_inches="tight")
