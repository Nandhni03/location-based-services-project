"""Isochrones from Valhalla (local Docker, OSM Dec 2026) for each neighbourhood centre: walk 5/10/15 min,
bike 5/10/15 min, car 5/10/15 min (free-flow: Valhalla has no Arad traffic data, so car = off-peak).
Also walking 5/10 min around the 15 proposed service sites. Host-side script (needs only requests + pyproj).
Output: out/isochrones/isochrones.json (lon/lat, rounded, simplified by Valhalla's denoise/generalize)."""
import json, urllib.request, os
from pyproj import Transformer
T = Transformer.from_crs(3844, 4326, always_xy=True)
URL = "http://127.0.0.1:8002/isochrone"
def iso(lon, lat, costing, mins):
    q = {"locations": [{"lat": lat, "lon": lon}], "costing": costing, "contours": [{"time": m} for m in mins],
         "polygons": True, "denoise": 0.3, "generalize": 25}
    if costing == "bicycle": q["costing_options"] = {"bicycle": {"bicycle_type": "Hybrid", "cycling_speed": 16}}
    if costing == "pedestrian": q["costing_options"] = {"pedestrian": {"walking_speed": 4.8}}
    r = json.load(urllib.request.urlopen(urllib.request.Request(URL, json.dumps(q).encode(), {"Content-Type": "application/json"}), timeout=60))
    out = {}
    for f in r["features"]:
        g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        out[int(f["properties"]["contour"])] = [[[[round(x, 5), round(y, 5)] for x, y in ring] for ring in p] for p in polys]
    return out
A = json.load(open("out/neighbourhoods/anchors_3844.json"))
res = {"source": "Valhalla 3.9 on OpenStreetMap (Geofabrik extract, Dec 2026); walk 4.8 km/h, bike 16 km/h, car free-flow", "hoods": {}, "sites": []}
for name, (x, y) in A.items():
    lon, lat = T.transform(x, y)
    res["hoods"][name] = {"c": [round(lon, 5), round(lat, 5)], **{m: iso(lon, lat, c, [5, 10, 15]) for m, c in (("walk", "pedestrian"), ("bike", "bicycle"), ("car", "auto"))}}
    print(name, "ok")
import csv
for r in csv.DictReader(open("out/optimise/service_location.csv")):
    lon, lat = map(float, r["lonlat"].split(","))
    res["sites"].append({"rank": int(r["rank"]), "kind": r["type"], "hood": r["neighbourhood"], "gain": int(r["residents_all_six"]), "c": [round(lon, 5), round(lat, 5)], "walk": iso(lon, lat, "pedestrian", [5, 10])})
os.makedirs("out/isochrones", exist_ok=True)
json.dump(res, open("out/isochrones/isochrones.json", "w"), separators=(",", ":"), ensure_ascii=False)
print("hoods", len(res["hoods"]), "sites", len(res["sites"]), "bytes", os.path.getsize("out/isochrones/isochrones.json"))
