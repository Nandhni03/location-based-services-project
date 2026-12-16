"""Package 0 check: HCL 303/2016 Zone A (no vehicles > 3.5 t) vs edges where the model bans trucks.
Matching by street name (diacritics, prefixes and initials ignored) inside Arad city; section limits in the
decision are not applied (whole street counted), so 'partly banned' can be correct for sectioned streets.
usage (from arad-metro/arad-metro): zone_a_check.py <scenario> -> ../../analysis/out/zone_a/check.csv + summary"""
import sys, csv, json, os, re, unicodedata, sumolib
S = sys.argv[1]
net = sumolib.net.readNet(f"scenarios/{S}/build/net.xml")
PRE = r"^(strada|str\.?|bulevardul|bd\.?|calea|piata|aleea|splaiul|pasajul rutier|podul rutier spre)\s+"
def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(PRE, "", s); s = re.sub(r"\b[a-z]{1,2}\.\s*", "", s)  # initials like "M." "I. C."
    return re.sub(r"\s+", " ", s).strip()
W, E_, Sx, N = 21.24, 21.40, 46.12, 46.23
def inside(e):
    lon, lat = net.convertXY2LonLat(*e.getFromNode().getCoord()); return W < lon < E_ and Sx < lat < N
edges = [e for e in net.getEdges() if e.getName() and e.allows("passenger") and inside(e)]
truck_ok = lambda e: any("truck" in l.getPermissions() for l in e.getLanes())
rows = list(csv.DictReader(open("../../other/for-nandhni/3-scenario-data/truck-rules/zone-a-streets.csv", encoding="utf-8-sig")))
zone_ids, out = set(), []
for r in rows:
    k = norm(r["street"]); m = [e for e in edges if norm(e.getName()) == k or (len(k) > 5 and norm(e.getName()).endswith(" " + k))]
    L = sum(e.getLength() for e in m); B = sum(e.getLength() for e in m if not truck_ok(e)); zone_ids |= {e.getID() for e in m}
    st = "not in network" if not m else ("banned" if B >= 0.9 * L else ("partly banned" if B > 0.1 * L else "NOT banned"))
    out.append({"street": r["street"], "section_limit": r["section_limit"], "area": r["area"], "edges": len(m), "length_m": round(L), "banned_m": round(B), "status": st})
extra = [e for e in edges if not truck_ok(e) and e.getID() not in zone_ids and e.getFunction() != "internal"]
heavy = [e for e in extra if e.getPriority() >= 9 or e.getSpeed() > 13]
os.makedirs("../../analysis/out/zone_a", exist_ok=True)
with open("../../analysis/out/zone_a/check.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
from collections import Counter
c = Counter(o["status"] for o in out); xs = Counter(e.getName() for e in extra)
summ = {"scenario": S, "zone_a_streets": len(out), "status": c, "notbanned": [(o["street"], o["length_m"], o["area"]) for o in out if o["status"] == "NOT banned"],
        "partly": [(o["street"], o["banned_m"], o["length_m"], o["section_limit"]) for o in out if o["status"] == "partly banned"],
        "extra_banned_streets": len(xs), "extra_banned_km": round(sum(e.getLength() for e in extra) / 1000, 1), "extra_top": xs.most_common(25)}
json.dump(summ, open("../../analysis/out/zone_a/summary.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(summ, ensure_ascii=False, indent=0)[:6000])
