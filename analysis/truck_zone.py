"""Edges inside a no-truck zone (polygon, lon/lat) plus named bridges; prints counts and writes edge list.
usage: truck_zone.py <net.xml> <trips.xml> <out_edges.txt>"""
import sys, sumolib, xml.etree.ElementTree as ET
from shapely.geometry import Polygon, LineString
net = sumolib.net.readNet(sys.argv[1])
# Central Arad: inside Bd. Dragalina / Calea Aurel Vlaicu north side, river loop and both central bridges to the south
ZONE = [(21.3000, 46.1800), (21.3260, 46.1800), (21.3330, 46.1700), (21.3300, 46.1610), (21.3150, 46.1580), (21.3000, 46.1640)]
poly = Polygon([net.convertLonLat2XY(*p) for p in ZONE])
keep_types = ("highway.motorway", "highway.motorway_link", "highway.trunk", "highway.trunk_link")
edges = []
for e in net.getEdges():
    if not e.allows("truck") or e.getType() in keep_types: continue
    if poly.intersects(LineString(e.getShape())) or e.getName() in ("Podul Traian", "Podul Decebal"):
        edges.append(e)
open(sys.argv[3], "w").write("\n".join(e.getID() for e in edges))
ids = {e.getID() for e in edges}
names = sorted({e.getName() for e in edges if e.getName()})
print(len(edges), "edges,", round(sum(e.getLength() for e in edges)/1000, 1), "km;", len(names), "named streets")
n_tr = n_in = 0
for t in ET.parse(sys.argv[2]).getroot().iter("trip"):
    if t.get("type") == "truck":
        n_tr += 1
        if t.get("from") in ids or t.get("to") in ids: n_in += 1
print("trucks:", n_tr, "| trucks starting or ending inside the zone (become unroutable):", n_in)
