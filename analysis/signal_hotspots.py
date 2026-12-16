"""Rank traffic lights by the extra waiting on their approaches, scenario vs reference (full runs, mean of 3 seeds).
usage: signal_hotspots.py <reference> <scenario> [top_n]"""
import sys, xml.etree.ElementTree as ET, sumolib
from collections import defaultdict
ONLY_TLS = "--all" not in sys.argv; sys.argv = [a for a in sys.argv if a != "--all"]
ref, sc = sys.argv[1], sys.argv[2]; top = int(sys.argv[3]) if len(sys.argv) > 3 else 15
net = sumolib.net.readNet(f"scenarios/{sc}/build/net.xml")
def wait(s):
    w = defaultdict(float)
    for sd in ("seed-1", "seed-2", "seed-3"):
        for e in ET.parse(f"scenarios/{s}/out/{sd}/edgedata.xml").getroot().iter("edge"):
            w[e.get("id")] += float(e.get("waitingTime", 0)) / 3 / 3600
    return w
wr, ws = wait(ref), wait(sc)
tls = defaultdict(lambda: dict(ref=0.0, sc=0.0, streets=set(), xy=None))
for e in net.getEdges():
    n = e.getToNode()
    if ONLY_TLS and n.getType() != "traffic_light": continue
    t = tls[n.getID()]
    t["ref"] += wr.get(e.getID(), 0); t["sc"] += ws.get(e.getID(), 0)
    t["type"] = n.getType(); t["streets"].add(e.getName() or "?"); t["xy"] = net.convertXY2LonLat(*n.getCoord())
rows = sorted(tls.items(), key=lambda kv: kv[1]["sc"] - kv[1]["ref"], reverse=True)[:top]
print("| junction node | approaches | lon,lat | ref h | scen h | change h |\n|---|---|---|---|---|---|")
for k, t in rows:
    print(f"| {k[:22]} ({t["type"][:8]}) | {' / '.join(sorted(t['streets']))} | {t['xy'][0]:.5f},{t['xy'][1]:.5f} | {t['ref']:.1f} | {t['sc']:.1f} | {t['sc']-t['ref']:+.1f} |")
