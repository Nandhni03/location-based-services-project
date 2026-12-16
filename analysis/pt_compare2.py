"""Model versions with CTP trams and buses (round 2): per version, mean of 3 seeds, for cars, trucks, buses and trams:
trips finished, mean trip (min), time lost (min); plus central-zone waiting (veh-h) and tram/bus lines.
usage (from lbs-course): python3 analysis/pt_compare2.py key=scenario [key=scenario ...] -> analysis/out/pt/compare2.json"""
import sys, json, statistics as st, xml.etree.ElementTree as ET, collections
zone = set(open("arad-metro/arad-metro/scenarios/nandhni-trucks-legal-routes/zone-edges.txt").read().split())
out = {}
for arg in sys.argv[1:]:
    key, s = arg.split("="); seeds = []
    for k in (1, 2, 3):
        d = f"arad-metro/arad-metro/scenarios/{s}/out/seed-{k}/"
        by = collections.defaultdict(list)
        for _, t in ET.iterparse(d + "tripinfo.xml"):
            if t.tag == "tripinfo": by[t.get("vType")].append((float(t.get("duration")), float(t.get("timeLoss")))); t.clear()
        cw = sum(float(e.get("waitingTime", 0)) for e in ET.parse(d + "edgedata.xml").getroot().iter("edge") if e.get("id") in zone) / 3600
        seeds.append((by, cw))
    res = {"scenario": s, "centre_wait_h": round(st.mean(c for _, c in seeds), 1), "centre_seeds": [round(c) for _, c in seeds]}
    for vt in ("car", "truck", "bus", "tram"):
        rows = [b.get(vt, []) for b, _ in seeds]
        if not any(rows): continue
        res[vt] = {"finished": round(st.mean(len(r) for r in rows)), "trip_min": round(st.mean(st.mean(x[0] for x in r) for r in rows if r) / 60, 2),
                   "lost_min": round(st.mean(st.mean(x[1] for x in r) for r in rows if r) / 60, 2)}
    out[key] = res; print(key, json.dumps(res))
json.dump(out, open("analysis/out/pt/compare2.json", "w"), indent=1)
