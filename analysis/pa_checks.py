import xml.etree.ElementTree as ET, sumolib
net = sumolib.net.readNet("scenarios/nandhni-p0b-model-fix/build/net.xml")
z30 = set(open("scenarios/nandhni-pa-zone30/zone30-edges.txt").read().split())
ln = {e.getID(): e.getLength() for e in net.getEdges()}
appr = {"Dragalina N (light 1)": ["1489935287#1"], "Revolutiei (light 2)": ["1106556798#1"], "Horia (light 2)": ["-1106556795#1"],
        "Andrenyi K. (light 3)": ["17461031#4"], "Saguna (light 3)": ["16235622#0", "1591876634#0"], "Banu Maracine (light 4)": ["16235477#0"]}
for s in ("nandhni-p0b-model-fix", "nandhni-pa-combined", "nandhni-pa-signals"):
    vkm, w = [], {k: [] for k in appr}
    for sd in ("seed-1", "seed-2", "seed-3"):
        ed = {e.get("id"): e for e in ET.parse(f"scenarios/{s}/out/{sd}/edgedata.xml").getroot().iter("edge")}
        vkm.append(sum(float(ed[e].get("entered", 0)) * ln.get(e, 0) / 1000 for e in z30 if e in ed))
        for k, es in appr.items(): w[k].append(sum(float(ed[e].get("waitingTime", 0)) / 3600 for e in es if e in ed))
    print(s, "| Zone30 veh-km", " / ".join(f"{v:.0f}" for v in vkm), "|", " | ".join(f"{k} {sum(v)/3:.1f} h" for k, v in w.items()))
