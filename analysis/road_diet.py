"""Road diet on Str. Petru Rares (Nandhni, 16 Dec): every model edge of the street with 2+ lanes per direction loses one car lane
(to a protected cycle lane). Writes analysis/out/extras/road_diet_rares.edg.xml."""
import sumolib, xml.etree.ElementTree as ET
n = sumolib.net.readNet("scenarios/nandhni-plan/build/net.xml", withInternal=False)
root = ET.Element("edges"); k = 0; L = 0
for e in n.getEdges():
    if e.getName() == "Strada Petru Rareș" and e.getLaneNumber() >= 2 and e.getFunction() == "":
        x = ET.SubElement(root, "edge", id=e.getID(), numLanes=str(e.getLaneNumber() - 1)); k += 1; L += e.getLength()
ET.indent(root); ET.ElementTree(root).write("../../analysis/out/extras/road_diet_rares.edg.xml", encoding="UTF-8", xml_declaration=True)
print("edges", k, "length m", round(L))
