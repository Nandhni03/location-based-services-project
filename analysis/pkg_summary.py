"""Package numbers for Ana's reply form: mean travel time (finished trips), total waiting (vehicle-hours, all
finished trips), finished trips; mean of 3 seeds, each vs the original baseline and vs the corrected reference 0b.
usage (from arad-metro/arad-metro): pkg_summary.py <scenario> ... -> markdown table"""
import sys, statistics as st, xml.etree.ElementTree as ET
def m(s):
    r = []
    for k in (1, 2, 3):
        d = w = n = 0
        for _, e in ET.iterparse(f"scenarios/{s}/out/seed-{k}/tripinfo.xml"):
            if e.tag == "tripinfo": d += float(e.get("duration")); w += float(e.get("waitingTime")); n += 1; e.clear()
        r.append((d / n / 60, w / 3600, n))
    return [st.mean(x[i] for x in r) for i in range(3)]
B, R = m("baseline"), m("nandhni-p0b-model-fix")
pct = lambda a, b: f"{100 * (a / b - 1):+.0f}%"
print("| scenario | mean trip (min) | vs baseline | vs 0b | total waiting (veh-h) | vs baseline | vs 0b | finished trips | vs baseline | vs 0b |\n|---|---|---|---|---|---|---|---|---|---|")
for s in ["baseline", "nandhni-p0b-model-fix"] + sys.argv[1:]:
    t, w, n = m(s)
    print(f"| {s} | {t:.1f} | {pct(t, B[0])} | {pct(t, R[0])} | {w:,.0f} | {pct(w, B[1])} | {pct(w, R[1])} | {n:,.0f} | {n - B[2]:+,.0f} | {n - R[2]:+,.0f} |")
