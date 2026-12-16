"""Compare CTP bus performance (task 22) between today (0b) and the full plan, 3 seeds each.
Bus trips = vType "bus" from gtfs2pt; metrics per bus trip that finished: travel time, time lost to traffic,
time stopped (incl. dwell at stops); and per line (mean over seeds). Writes out/pt/compare.json.
usage: python3 analysis/pt_compare.py (host-side, standard library only)"""
import json, statistics as st, xml.etree.ElementTree as ET, collections, os
P = "analysis/out/pt/runs/"
def load(s):
    seeds = []
    for k in (1, 2, 3):
        rows = [(t.get("id"), float(t.get("duration")), float(t.get("timeLoss")), float(t.get("waitingTime")))
                for t in ET.parse(f"{P}{s}/seed-{k}/tripinfo.xml").getroot().iter("tripinfo") if t.get("vType") == "bus"]
        seeds.append(rows)
    return seeds
lines = {}
for k in ("ref", "final"):
    for v in ET.parse(f"analysis/out/pt/pt_{k}.rou.xml").getroot().iter("vehicle"): lines[v.get("id")] = v.get("line").split("#")[0]
out = {}
for key, s in (("today", "nandhni-p0b-model-fix"), ("plan", "nandhni-final")):
    S = load(s)
    per_line = collections.defaultdict(list)
    for rows in S:
        for i, d, l, w in rows: per_line[lines.get(i, "?")].append((d, l))
    out[key] = {"finished": [len(r) for r in S], "mean_min": round(st.mean(st.mean(d for _, d, _, _ in r) for r in S) / 60, 2),
                "timeloss_min": round(st.mean(st.mean(l for _, _, l, _ in r) for r in S) / 60, 2),
                "stopped_min": round(st.mean(st.mean(w for _, _, _, w in r) for r in S) / 60, 2),
                "line": {ln: [round(st.mean(x[0] for x in v) / 60, 1), round(st.mean(x[1] for x in v) / 60, 1), len(v)] for ln, v in per_line.items()}}
print(json.dumps({k: {x: y for x, y in v.items() if x != "line"} for k, v in out.items()}, indent=0))
rows = sorted(((ln, out["today"]["line"][ln], out["plan"]["line"].get(ln)) for ln in out["today"]["line"]), key=lambda r: -(r[1][1] - (r[2] or r[1])[1]))
for ln, a, b in rows: print(f"{ln:14s} today {a[0]:5.1f} min (lost {a[1]:4.1f}, n={a[2]}) | plan " + (f"{b[0]:5.1f} min (lost {b[1]:4.1f}, n={b[2]})" if b else "-"))
json.dump(out, open("analysis/out/pt/compare.json", "w"), indent=0)
