"""Write an edge patch banning trucks on the Zone A (HCL 303/2016) streets the model does not yet ban.
Calea Radnei only between the Micălaca underpass and Str. Renașterii (west of the Renașterii junction).
usage: zone_a_patch.py <scenario-with-0b> <out.edg.xml>"""
import sys, csv, sumolib
sys.argv += []; S, OUT = sys.argv[1], sys.argv[2]
exec(open("../../analysis/zone_a_check.py").read().split("rows = list")[0].replace("S = sys.argv[1]", "S = sys.argv[1]"))
rows = list(csv.DictReader(open("../../other/for-nandhni/3-scenario-data/truck-rules/zone-a-streets.csv", encoding="utf-8-sig")))
ren = [e for e in edges if norm(e.getName()) == "renasterii"]
ren_lon = min(net.convertXY2LonLat(*e.getFromNode().getCoord())[0] for e in ren) if ren else 99
pick = []
for r in rows:
    k = norm(r["street"])
    for e in edges:
        if not (norm(e.getName()) == k or (len(k) > 5 and norm(e.getName()).endswith(" " + k))) or not truck_ok(e): continue
        if k == "radnei" and net.convertXY2LonLat(*e.getFromNode().getCoord())[0] > ren_lon: continue
        pick.append(e)
rows_out = ['<?xml version="1.0" encoding="UTF-8"?>', "<edges>", "    <!-- HCL 303/2016 Zone A streets missing from the package-0 truck ban -->"]
for e in pick:
    rows_out.append(f'    <edge id="{e.getID()}">' + "".join(f'<lane index="{l.getIndex()}" disallow="truck trailer"/>' for l in e.getLanes()) + "</edge>")
rows_out.append("</edges>"); open(OUT, "w").write("\n".join(rows_out) + "\n")
print("edges added:", len(pick), "km:", round(sum(e.getLength() for e in pick) / 1000, 1), "Renasterii lon", ren_lon)
