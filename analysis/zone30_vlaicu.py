"""Zone 30 extension for "Vlaicu" (PMUD p.31; Ana's hand-off: Calea Aurel Vlaicu): residential and living streets
within 500 m of Calea Aurel Vlaicu, outside Zona Industrială Vest, not already 30 km/h. Main roads stay 50 km/h.
usage: zone30_vlaicu.py <base-scenario> <out.edg.xml>"""
import sys, sumolib, geopandas as gpd
from shapely.geometry import LineString, Point
from shapely.ops import unary_union
net = sumolib.net.readNet(f"scenarios/{sys.argv[1]}/build/net.xml")
av = unary_union([LineString(e.getShape()) for e in net.getEdges() if e.getName() == "Calea Aurel Vlaicu"]).buffer(500)
hz = gpd.read_file("../../analysis/out/neighbourhoods/neighbourhoods.gpkg")
zi = hz[hz.name == "Zona Industrială Vest"].to_crs(epsg=4326).geometry.iloc[0]
done = set(open("scenarios/nandhni-pa-zone30/zone30-edges.txt").read().split())
pick = []
for e in net.getEdges():
    if e.getType() not in ("highway.residential", "highway.living_street") or e.getID() in done or e.getSpeed() <= 8.34: continue
    x, y = e.getFromNode().getCoord()
    if not av.contains(Point(x, y)) or zi.contains(Point(*net.convertXY2LonLat(x, y))): continue
    pick.append(e)
open(sys.argv[2], "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<edges>\n    <!-- Zone 30 extension: Aurel Vlaicu -->\n' +
    "".join(f'    <edge id="{e.getID()}" speed="8.33"/>\n' for e in pick) + "</edges>\n")
print("Vlaicu Zone 30 edges:", len(pick), "km:", round(sum(e.getLength() for e in pick) / 1000, 1))
