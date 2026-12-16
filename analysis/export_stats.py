"""Add per-scenario headline numbers (per seed and mean of 3 seeds) to webapp/data.json.
Bridges counted as in area_totals.py (max vehicles entering any edge of the bridge), so app and log agree.
usage (from arad-metro/arad-metro): export_stats.py"""
import json, xml.etree.ElementTree as ET, sumolib
D = "../../webapp/data.json"; data = json.load(open(D))
net = sumolib.net.readNet("scenarios/baseline/build/net.xml")
zone = set(open("scenarios/nandhni-trucks-legal-routes/zone-edges.txt").read().split())
z30 = set(open("scenarios/nandhni-pa-zone30/zone30-edges.txt").read().split())
ln = {e.getID(): e.getLength() for e in net.getEdges()}
BR = {k: [e.getID() for e in net.getEdges() if e.getName() == n] for k, n in
      (("traian", "Podul Traian"), ("decebal", "Podul Decebal"), ("saguna", "Podul Andrei Șaguna"))}
SC = {"ref": "nandhni-p0b-model-fix", "square": "nandhni-pa-square-lazar", "school": "nandhni-pa-school-streets",
      "zone30": "nandhni-pa-zone30", "combined": "nandhni-pa-combined", "signals": "nandhni-pa-signals",
      "allsig": "nandhni-p0b-allsignals", "alllights": "nandhni-pa-alllights", "traian": "nandhni-pb-traian",
      "revolutiei": "nandhni-pc-revolutiei", "best": "nandhni-pbc-best", "best85": "nandhni-pbc-best-d85",
      "best75": "nandhni-pbc-best-d75", "zonea": "nandhni-p0c-zone-a", "sectors": "nandhni-pb-sectors", "final": "nandhni-final",
      "finalring": "nandhni-final-ring", "finalring2": "nandhni-plan", "reft": "nandhni-p0b-trams", "finalt": "nandhni-final-trams", "finalrt": "nandhni-final-ring-trams",
      "transit": "nandhni-transit"}
st = {}
for k, s in SC.items():
    try:
        cw, rv, br, tt, n, tele = [], [], {b: [] for b in BR}, 0, 0, []
        for sd in ("seed-1", "seed-2", "seed-3"):
            d = {e.get("id"): e for e in ET.parse(f"scenarios/{s}/out/{sd}/edgedata.xml").getroot().iter("edge")}
            cw.append(sum(float(d[i].get("waitingTime", 0)) for i in zone if i in d) / 3600)
            rv.append(sum(float(d[i].get("entered", 0)) * ln.get(i, 0) / 1000 for i in z30 if i in d))
            for b, ids in BR.items(): br[b].append(max([float(d[i].get("entered", 0)) for i in ids if i in d] or [0]))
            du = [float(t.get("duration")) for t in ET.parse(f"scenarios/{s}/out/{sd}/tripinfo.xml").getroot().iter("tripinfo") if t.get("vType") in ("car", "truck", None)]  # cars and trucks only (tram/bus versions)
            tt += sum(du); n += len(du)
            tp = ET.parse(f"scenarios/{s}/out/{sd}/stats.xml").getroot().find("teleports"); tele.append(int(tp.get("total")) if tp is not None else 0)
    except (FileNotFoundError, ET.ParseError):
        print("skip", k); continue
    m = lambda xs: sum(xs) / len(xs)
    st[k] = {"centre_wait_h": round(m(cw), 1), "centre_seeds": [round(x) for x in cw], "resid_vkm": round(m(rv)), "trip_min": round(tt / n / 60, 1),
             "finished": round(n / 3), "teleports": round(m(tele)), **{b: round(m(v)) for b, v in br.items()}}
    print(k, st[k])
data["stats"] = st; import os; open(D + ".tmp", "w").write(json.dumps(data, separators=(",", ":"), ensure_ascii=False)); os.replace(D + ".tmp", D)
