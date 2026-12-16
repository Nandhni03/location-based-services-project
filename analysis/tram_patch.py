"""Tram tracks as a scenario patch (round 2, R1): OSM railway=tram (Geofabrik extract, Dec 2026) converted by
netconvert into the lab's coordinates, then written as new nodes/edges with ids prefixed "tram_". A tram node within
SNAP m of a road junction is replaced by that junction, so trams and cars share it and SUMO models their conflict.
Only trams may use the new edges. The teacher's baseline is not touched.
usage: tram_patch.py <road scenario> <out.nod.xml> <out.edg.xml>"""
import sys, math, xml.etree.ElementTree as ET, sumolib
from scipy.spatial import cKDTree
SNAP = 8.0
road = sumolib.net.readNet(f"scenarios/{sys.argv[1]}/build/net.xml")
rn = [n for n in road.getNodes() if n.getType() not in ("dead_end",)]
tree = cKDTree([n.getCoord() for n in rn])
nod = ET.parse("../../analysis/out/trams/tram.nod.xml").getroot(); edg = ET.parse("../../analysis/out/trams/tram.edg.xml").getroot()
idmap, keep, snapped = {}, [], 0
for n in nod.iter("node"):
    x, y = float(n.get("x")), float(n.get("y")); d, i = tree.query((x, y))
    if d <= SNAP: idmap[n.get("id")] = rn[i].getID(); snapped += 1
    else: idmap[n.get("id")] = "tram_" + n.get("id"); keep.append((idmap[n.get("id")], x, y))
with open(sys.argv[2], "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<nodes>\n' + "".join(f'    <node id="{i}" x="{x:.2f}" y="{y:.2f}" type="priority"/>\n' for i, x, y in keep) + "</nodes>\n")
rows = []
for e in edg.iter("edge"):
    a, b = idmap[e.get("from")], idmap[e.get("to")]
    if a == b: continue
    shp = e.get("shape"); sh = f' shape="{shp}"' if shp else ""
    rows.append(f'    <edge id="tram_{e.get("id")}" from="{a}" to="{b}" numLanes="{e.get("numLanes", "1")}" speed="{min(float(e.get("speed", "13.89")), 13.89):.2f}" priority="4" allow="tram"{sh}/>')
open(sys.argv[3], "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<edges>\n' + "\n".join(rows) + "\n</edges>\n")
print("tram nodes new", len(keep), "snapped to road junctions", snapped, "tram edges", len(rows))
