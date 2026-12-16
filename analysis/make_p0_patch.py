"""Write lane-level truck bans (keeping every other permission as it is) and the Podul Traian speed fix.
usage: make_p0_patch.py <net.xml> <zone-edges.txt> <out patch.edg.xml> [--no-traian]"""
import sys, sumolib
net = sumolib.net.readNet(sys.argv[1]); ids = [l.strip() for l in open(sys.argv[2]) if l.strip()]
out = ['<?xml version="1.0" encoding="UTF-8"?>', "<edges>",
       "    <!-- Package 0: trucks only on Arad's legal heavy-vehicle routes (Local Police map): no trucks on "
       f"{len(ids)} central edges; every other permission kept lane by lane -->"]
for eid in ids:
    e = net.getEdge(eid); lanes = []
    for l in e.getLanes():
        # SUMO 1.29 lists deprecated aliases ("transport" = truck, "lightrail" = tram, ...): drop them and write
        # the complement as an explicit disallow list, so trucks and trailers are really banned
        deprecated = {"public_emergency", "public_authority", "public_army", "public_transport", "transport",
                      "lightrail", "cityrail", "rail_slow", "rail_fast"}
        allowed = set(l.getPermissions()) - deprecated
        every = set(sumolib.net.lane.SUMO_VEHICLE_CLASSES) - deprecated
        banned = sorted((every - allowed) | {"truck", "trailer"})
        lanes.append(f'<lane index="{l.getIndex()}" disallow="{" ".join(banned)}"/>')
    out.append(f'    <edge id="{eid}">{"".join(lanes)}</edge>')
if "--no-traian" not in sys.argv:
    tr = [e for e in net.getEdges() if e.getName() == "Podul Traian"]
    out.append("    <!-- Package 0: Podul Traian at 50 km/h (OSM tag gave 100 km/h; in-town limit, OUG 195/2002 art. 49) -->")
    out += [f'    <edge id="{e.getID()}" speed="13.89"/>' for e in tr]
out.append("</edges>")
open(sys.argv[3], "w").write("\n".join(out) + "\n"); print("edges:", len(ids), "| Traian edges:", 0 if "--no-traian" in sys.argv else len(tr))
