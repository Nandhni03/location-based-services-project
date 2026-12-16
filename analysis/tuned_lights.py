"""Fair traffic-light reference (Nandhni, 16 Dec): retime every fixed light of a scenario with Webster's method
(SUMO tlsCycleAdaptation) from the scenario's own routed demand, and write it as a scenario patch.
usage (inside the lab container, from arad-metro/arad-metro): tuned_lights.py <new> <base>"""
import sys, os, shutil, subprocess, xml.etree.ElementTree as ET
new, base = sys.argv[1], sys.argv[2]; py = sys.executable
S, B = f"scenarios/{new}", f"scenarios/{base}"
if not os.path.isdir(S): subprocess.run([py, "tools/new_scenario.py", new], check=True, capture_output=True)
for f in ("patch.edg.xml", "patch.nod.xml", "patch.con.xml", "extra.trips.xml", "patch.tll.xml", "scenario.json"):
    if os.path.exists(f"{B}/{f}"): shutil.copy(f"{B}/{f}", f"{S}/{f}")
tmp = f"{S}/_tune"; os.makedirs(tmp, exist_ok=True)
net, trips = f"{B}/build/net.xml", f"{B}/build/trips.xml"
if not os.path.exists(f"{tmp}/routes.rou.xml"): subprocess.run(["duarouter", "-n", net, "-r", trips, "-o", f"{tmp}/routes.rou.xml", "--ignore-errors", "--no-warnings",
                "--routing-algorithm", "astar", "--no-step-log"], check=True)
tools = os.path.join(os.path.dirname(__import__("sumo").__file__), "tools")
subprocess.run([py, f"{tools}/tlsCycleAdaptation.py", "-n", net, "-r", f"{tmp}/routes.rou.xml", "-o", f"{tmp}/tls.add.xml",
                "-b", "0", "--min-cycle", "40", "--max-cycle", "120", "-R"], check=True)
keep = {e.get("id"): e for e in ET.parse(f"{S}/patch.tll.xml").getroot().iter("tlLogic")}
root = ET.Element("tlLogics"); n = 0
for e in ET.parse(f"{tmp}/tls.add.xml").getroot().iter("tlLogic"):
    if e.get("id") in keep: continue  # hand-made programs of the base stay
    e.set("programID", "0"); e.set("type", "static"); root.append(e); n += 1
for e in keep.values(): root.append(e)
ET.indent(root); ET.ElementTree(root).write(f"{S}/patch.tll.xml", encoding="UTF-8", xml_declaration=True)
print("retimed lights:", n, "kept:", len(keep))
out = subprocess.run([py, "tools/check_scenario.py", new], capture_output=True, text=True).stdout
print("\n".join(l for l in out.splitlines() if l.startswith("trips:") or "check" in l))
