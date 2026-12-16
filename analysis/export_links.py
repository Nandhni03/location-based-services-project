"""Add neighbourhood centres, connections and per-neighbourhood facts to webapp/data.json."""
import json, pandas as pd, geopandas as gpd, sumolib
from shapely.geometry import Point
D = "../../webapp/data.json"; O = "../../analysis/out/neighbourhoods/"; d = json.load(open(D))
net = sumolib.net.readNet("scenarios/nandhni-p0b-model-fix/build/net.xml")
anc = json.load(open(O + "anchors_3844.json"))
ll = gpd.GeoSeries([Point(*v) for v in anc.values()], crs=3844).to_crs(4326)
xy = {n: [round(c) for c in net.convertLonLat2XY(p.x, p.y)] for n, p in zip(anc, ll)}
c = pd.read_csv(O + "connections.csv")
d["links"] = [[r.a, r.b, bool(r.adjacent), r.walk_min, r.bike_min, r.car_peak_min, r.car_free_min, r.detour, bool(r.river), bool(r.railway)] for r in c.itertuples()]
f = pd.read_csv(O + "neighbourhoods.csv").set_index("name")
for h in d["hoods"]:
    h["c"] = xy.get(h["n"])
    if h["n"] in f.index:
        r = f.loc[h["n"]]; h["kind"] = r.kind; h["tram"] = int(r.tram_stops); h["to_c"] = float(r.to_centru_peak_min)
import os; open(D + ".tmp", "w").write(json.dumps(d, separators=(",", ":"), ensure_ascii=False)); os.replace(D + ".tmp", D); print("links", len(d["links"]))
