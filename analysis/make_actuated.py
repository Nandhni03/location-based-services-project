"""Write patch.tll.xml switching every traffic light in a built net to actuated control.
Same phases; green phases get minDur 10 s (pedestrian minimum) and maxDur 2x the fixed duration (cap 60 s).
usage: make_actuated.py <net.xml> <out patch.tll.xml>"""
import sys, xml.etree.ElementTree as ET
src, out = sys.argv[1:3]
root = ET.Element("tlLogics"); n = 0
for t in ET.parse(src).getroot().iter("tlLogic"):
    t.set("type", "actuated"); n += 1
    for p in t.iter("phase"):
        s, d = p.get("state"), float(p.get("duration"))
        if "y" not in s and ("G" in s or "g" in s):
            p.set("minDur", str(min(10, d))); p.set("maxDur", str(min(60, max(d, 2 * d))))
    for prm in list(t.findall("param")): t.remove(prm)
    root.append(t)
ET.indent(root); ET.ElementTree(root).write(out, encoding="UTF-8", xml_declaration=True)
print(n, "traffic lights switched to actuated")
