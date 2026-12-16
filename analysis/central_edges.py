import xml.etree.ElementTree as ET, sumolib
from collections import defaultdict
net = sumolib.net.readNet("scenarios/nandhni-pa-combined/build/net.xml")
zone = set(open("scenarios/nandhni-trucks-legal-routes/zone-edges.txt").read().split())
def per_seed(s):
    out = []
    for sd in ("seed-1","seed-2","seed-3"):
        w = {e.get("id"): float(e.get("waitingTime",0))/3600 for e in ET.parse(f"scenarios/{s}/out/{sd}/edgedata.xml").getroot().iter("edge")}
        out.append(w)
    return out
R, S = per_seed("nandhni-p0b-model-fix"), per_seed("nandhni-pa-combined")
rows = []
for e in zone:
    r = [x.get(e,0) for x in R]; s = [x.get(e,0) for x in S]
    rows.append((sum(s)/3-sum(r)/3, e, r, s))
rows.sort(reverse=True)
print("total central change h:", round(sum(x[0] for x in rows),1))
for d, e, r, s in rows[:14]:
    try:
        ed = net.getEdge(e); nm = ed.getName(); to = ed.getToNode(); tt = to.getType(); tn = to.getID()
        cross = sorted({i.getName() for i in to.getIncoming() if i.getName() and i.getName()!=nm})
    except KeyError: nm, tt, tn, cross = "?", "?", "?", []
    print(f"{d:+5.1f} | {e} | {nm} -> {', '.join(cross)[:60]} | {tt} {tn} | ref {[round(x,1) for x in r]} scen {[round(x,1) for x in s]}")
