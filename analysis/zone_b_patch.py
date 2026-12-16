"""Task 8: HCL 303/2016 Zone B rule for heavy trucks: inside Arad, vehicles over 7.5 t only on the Annex 3 routes
(A transit route; B-H access routes to the industrial areas), plus the ring roads and motorway. The model's trucks
are heavy, so every other truck-permitted street inside the city's neighbourhoods gets a lane-level truck ban.
Trips that start or end on a banned street become unroutable: in reality they hold a permit (reported, not modelled).
usage: zone_b_patch.py <scenario> <out.edg.xml>"""
import sys, re, unicodedata, sumolib, geopandas as gpd
from shapely.geometry import Point
from shapely.ops import unary_union
net = sumolib.net.readNet(f"scenarios/{sys.argv[1]}/build/net.xml")
def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"^(strada|bulevardul|calea|piata|aleea|splaiul|soseaua)\s+", "", s).strip()
ROUTES = ["steagului", "flacara", "nikolaus lenau", "nicolaus lenau", "stefan cel mare", "timisorii", "ogorului", "stefan tenetchi",
          "tribunul corches", "ovidiu", "aeroportului", "bodrogului", "padurii", "cocorilor", "aurel vlaicu", "mesterul manole", "poetului",
          "campul linistii", "6 vanatori", "garii", "zimandului", "petru rares", "i. b. deleanu", "ioan budai deleanu", "orient", "cometei",
          "gradina postei", "radnei", "prutului", "lipovei", "pastorului", "muncii", "bicaz"]
ok_name = lambda n: any(r in norm(n) for r in ROUTES) or "centura" in norm(n) or "zona industriala" in norm(n)
hz = gpd.read_file("../../analysis/out/neighbourhoods/neighbourhoods.gpkg").to_crs(4326)
city = unary_union(hz[hz.kind == "Arad"].geometry)
truck_ok = lambda e: any("truck" in l.getPermissions() for l in e.getLanes())
pick = []
for e in net.getEdges():
    if e.getFunction() == "internal" or not truck_ok(e): continue
    if e.getType() in ("highway.motorway", "highway.motorway_link", "highway.trunk", "highway.trunk_link") or ok_name(e.getName()): continue
    if not city.contains(Point(*net.convertXY2LonLat(*e.getShape()[len(e.getShape()) // 2]))): continue
    pick.append(e)
open(sys.argv[2], "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<edges>\n    <!-- HCL 303/2016 Zone B: heavy trucks only on Annex 3 routes -->\n' +
    "".join(f'    <edge id="{e.getID()}">' + "".join(f'<lane index="{l.getIndex()}" disallow="truck trailer"/>' for l in e.getLanes()) + "</edge>\n" for e in pick) + "</edges>\n")
print("edges banned:", len(pick), "km:", round(sum(e.getLength() for e in pick) / 1000, 1))
