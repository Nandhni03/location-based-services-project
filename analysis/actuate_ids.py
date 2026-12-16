"""Append actuated versions of the given lights (as built in the scenario's net) to its patch.tll.xml.
usage: actuate_ids.py <scenario> <id> [<id> ...]"""
import sys, xml.etree.ElementTree as ET
sc, ids = sys.argv[1], set(sys.argv[2:])
p = f"scenarios/{sc}/patch.tll.xml"; tr = ET.parse(p); r = tr.getroot()
for t in ET.parse(f"scenarios/{sc}/build/net.xml").getroot().iter("tlLogic"):
    if t.get("id") not in ids: continue
    t.set("type", "actuated")
    for ph in t.iter("phase"):
        s, d = ph.get("state"), float(ph.get("duration"))
        if "y" not in s and ("G" in s or "g" in s): ph.set("minDur", str(min(10, d))); ph.set("maxDur", str(min(60, max(d, 2 * d))))
    for prm in list(t.findall("param")): t.remove(prm)
    r.append(t)
ET.indent(r); tr.write(p, encoding="UTF-8", xml_declaration=True); print("actuated added:", sorted(ids))
