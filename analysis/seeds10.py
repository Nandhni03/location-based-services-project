"""Headline numbers with 10 runs per scenario (Nandhni, 16 Dec 2026): mean, standard deviation and a 95% interval
(t distribution, 9 degrees of freedom) for centre-zone waiting, mean car trip, trips finished and vehicles unfinished;
plus the paired difference plan - today per seed (same seed = same random draw of departures).
usage (from arad-metro/arad-metro, lab python): seeds10.py <today> <plan> [<seeds, default 1..10>]"""
import sys, json, math, statistics as st, xml.etree.ElementTree as ET
a, b = sys.argv[1], sys.argv[2]
seeds = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else list(range(1, 11))
zone = set(l.strip() for l in open("scenarios/nandhni-trucks-legal-routes/zone-edges.txt") if l.strip())
T95 = {2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}
def one(s, k):
    d = {e.get("id"): e for e in ET.parse(f"scenarios/{s}/out/seed-{k}/edgedata.xml").getroot().iter("edge")}
    r = ET.parse(f"scenarios/{s}/out/seed-{k}/stats.xml").getroot()
    v, ts = r.find("vehicles"), r.find("vehicleTripStatistics")
    return {"centre_wait_h": sum(float(d[i].get("waitingTime", 0)) for i in zone if i in d) / 3600,
            "mean_trip_min": float(ts.get("duration")) / 60, "finished": int(v.get("inserted")) - int(v.get("running")),
            "unfinished": int(v.get("running"))}
def summ(xs):
    m = st.mean(xs); sd = st.stdev(xs); h = T95[len(xs) - 1] * sd / math.sqrt(len(xs))
    return {"mean": round(m, 2), "sd": round(sd, 2), "ci95": [round(m - h, 2), round(m + h, 2)], "n": len(xs)}
A = [one(a, k) for k in seeds]; B = [one(b, k) for k in seeds]
out = {}
for key in A[0]:
    out[key] = {a: summ([x[key] for x in A]), b: summ([x[key] for x in B]),
                "paired_difference": summ([y[key] - x[key] for x, y in zip(A, B)])}
print(json.dumps(out, indent=1))
json.dump(out, open("../../analysis/out/seeds10.json", "w"), indent=1)
