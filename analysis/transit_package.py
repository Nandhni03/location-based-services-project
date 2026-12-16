"""R3 transit package inputs.
1) Frequency: every CTP line whose 7-8 headway is 10 min or longer (Ana's lines-weekday-service.csv) gets each of its
   trips duplicated half a headway later (frequency doubled); lines already at 5 min stay.
2) Car trips: a deterministic sample keeps (1 - shift) of the car trips of a scenario's build/trips.xml (every n-th car
   trip dropped; trucks kept), for the car-to-transit shift estimated from published elasticities (see PROGRESS_LOG).
usage: python3 analysis/transit_package.py <pt key> <scenario> <shift, e.g. 0.06>   (host-side, from lbs-course)"""
import sys, re, csv, xml.etree.ElementTree as ET
key, scen, shift = sys.argv[1], sys.argv[2], float(sys.argv[3])
H = {r["line"].replace(" ", "_"): float(r["approx_minutes_between_vehicles_7_to_8"] or 0) for r in csv.DictReader(open("other/for-nandhni/3-scenario-data/public-transport/lines-weekday-service.csv", encoding="utf-8-sig"))}
s = open(f"analysis/out/pt/pt_{key}_shifted.rou.xml").read()
veh = re.findall(r'(    <vehicle id="([^"]+)" route="[^"]+" type="([^"]+)" depart="([-\d.]+)" line="([^"#]+)[^"]*">.*?</vehicle>\n)', s, re.S)
extra, n_dup = [], 0
for block, vid, typ, dep, line in veh:
    h = H.get(line, 0)
    if h >= 10 and float(dep) + h * 30 < 3600:
        extra.append(block.replace(f'id="{vid}"', f'id="{vid}.x2"').replace(f'depart="{dep}"', f'depart="{float(dep) + h * 30:g}"')); n_dup += 1
i = s.rindex("</routes>"); open(f"analysis/out/pt/pt_{key}x2_shifted.rou.xml", "w").write(s[:i] + "".join(extra) + s[i:])
import shutil; shutil.copy(f"analysis/out/pt/pt_{key}_stops.add.xml", f"analysis/out/pt/pt_{key}x2_stops.add.xml")
print("PT vehicles", len(veh), "added", n_dup, "| lines doubled:", sorted({l for _, _, _, _, l in veh if H.get(l, 0) >= 10}))
src = f"arad-metro/arad-metro/scenarios/{scen}/build/trips.xml"; t = ET.parse(src); r = t.getroot()
cars = [e for e in r if e.tag in ("trip", "vehicle") and e.get("type") != "truck"]
step = round(1 / shift) if shift > 0 else 0; drop = set(cars[i] for i in range(0, len(cars), step)) if step else set()
for e in drop: r.remove(e)
out = f"analysis/out/pt/trips_{scen}_shift{int(shift*100)}.xml"; t.write(out, encoding="UTF-8", xml_declaration=True)
print("car trips", len(cars), "dropped", len(drop), f"({100*len(drop)/len(cars):.1f}%) ->", out)
