"""Merge edge patches: later files win; <delete> removes an edge's other entries; lane disallow lists are unioned,
and an edge-level disallow is turned into lane disallows so it combines with package-0 lane rules.
usage: merge_patches.py <net.xml> <out.edg.xml> <patch1.edg.xml> [<patch2.edg.xml> ...]"""
import sys, sumolib, xml.etree.ElementTree as ET
net = sumolib.net.readNet(sys.argv[1]); out = sys.argv[2]
deleted, lanes, attrs = set(), {}, {}
for f in sys.argv[3:]:
    for el in ET.parse(f).getroot():
        eid = el.get("id")
        if el.tag == "delete": deleted.add(eid); continue
        e = net.getEdge(eid)
        for k, v in el.attrib.items():
            if k == "disallow":
                for l in e.getLanes(): lanes.setdefault((eid, l.getIndex()), set()).update(v.split())
            elif k != "id": attrs.setdefault(eid, {})[k] = v
        for ln in el.findall("lane"):
            if ln.get("disallow"): lanes.setdefault((eid, int(ln.get("index"))), set()).update(ln.get("disallow").split())
rows = ['<?xml version="1.0" encoding="UTF-8"?>', "<edges>", f"    <!-- merged from: {', '.join(sys.argv[3:])} -->"]
rows += [f'    <delete id="{d}"/>' for d in sorted(deleted)]
for eid in sorted(set(attrs) | {k[0] for k in lanes}):
    if eid in deleted: continue
    a = "".join(f' {k}="{v}"' for k, v in attrs.get(eid, {}).items())
    ls = "".join(f'<lane index="{i}" disallow="{" ".join(sorted(lanes[(eid, i)]))}"/>' for (x, i) in sorted(lanes) if x == eid)
    rows.append(f'    <edge id="{eid}"{a}>{ls}</edge>' if ls else f'    <edge id="{eid}"{a}/>')
rows.append("</edges>"); open(out, "w").write("\n".join(rows) + "\n")
print("deleted:", len(deleted), "| edges with changes:", len(rows) - 4 - len(deleted))
