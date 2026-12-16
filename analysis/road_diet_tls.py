"""Drop from a scenario's patch.tll.xml the light programs at junctions touched by road-diet edges, so netconvert
rebuilds those lights for the new lane count (Nandhni, 16 Dec). usage: road_diet_tls.py <scenario> <diet.edg.xml>"""
import sys, sumolib, xml.etree.ElementTree as ET
sc, diet = sys.argv[1:3]
ids = {e.get("id") for e in ET.parse(diet).getroot().iter("edge")}
n = sumolib.net.readNet(f"scenarios/{sc}/build/net.xml", withInternal=False)
tls = set()
for t in n.getTrafficLights():
    for c in t.getConnections():
        if c[0].getEdge().getID() in ids or c[1].getEdge().getID() in ids: tls.add(t.getID())
p = f"scenarios/{sc}/patch.tll.xml"; tr = ET.parse(p); r = tr.getroot()
gone = [e for e in list(r) if e.get("id") in tls]
for e in gone: r.remove(e)
tr.write(p, encoding="UTF-8", xml_declaration=True)
print("rebuilt by netconvert:", sorted(tls))
