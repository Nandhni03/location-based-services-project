"""Create a scenario = an existing scenario's patches + extra edge changes, with every traffic light adaptive.
Steps: copy base patches, merge the extra edge patch, build once without signal patch, make all lights actuated on that
build (keeping the 4 hand-tuned package-A lights where their links are unchanged), then rebuild and check.
usage (from arad-metro/arad-metro): derive_scenario.py <new> <base> [<extra.edg.xml>] [--scale 0.9]"""
import sys, os, shutil, subprocess, re, json, xml.etree.ElementTree as ET
new, base = sys.argv[1], sys.argv[2]; extra = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else None
S, B = f"scenarios/{new}", f"scenarios/{base}"; py = sys.executable  # runs inside the lab container
if not os.path.isdir(S): subprocess.run([py, "tools/new_scenario.py", new], check=True, capture_output=True)
for f in ("patch.edg.xml", "patch.nod.xml", "patch.con.xml", "extra.trips.xml"): shutil.copy(f"{B}/{f}", f"{S}/{f}")
if extra:
    subprocess.run([py, "../../analysis/merge_patches.py", f"{B}/build/net.xml", f"{S}/merged.edg.xml", f"{B}/patch.edg.xml", extra], check=True)
    os.replace(f"{S}/merged.edg.xml", f"{S}/patch.edg.xml")
if "--scale" in sys.argv:
    j = json.load(open(f"{S}/scenario.json")); j["demand_scale"] = float(sys.argv[sys.argv.index("--scale") + 1]); json.dump(j, open(f"{S}/scenario.json", "w"), indent=2)
open(f"{S}/patch.tll.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<tlLogics>\n</tlLogics>\n')
chk = lambda: subprocess.run([py, "tools/check_scenario.py", new], capture_output=True, text=True).stdout
chk()
subprocess.run([py, "../../analysis/make_actuated.py", f"{S}/build/net.xml", f"{S}/patch.tll.xml"], check=True)
net = open(f"{S}/build/net.xml").read(); ref = open("scenarios/nandhni-pa-signals/build/net.xml").read()
nl = lambda txt, t: len(re.findall(f'tl="{t}" linkIndex', txt))
t = ET.parse(f"{S}/patch.tll.xml"); r = t.getroot()
ov = {e.get("id"): e for e in ET.parse("scenarios/nandhni-pa-signals/patch.tll.xml").getroot().iter("tlLogic")}
for i, e in enumerate(list(r)):
    k = e.get("id")
    if k in ov and nl(net, k) == nl(ref, k) and len(e.find("phase").get("state")) == len(ov[k].find("phase").get("state")):
        r.remove(e); r.insert(i, ov[k]); print("kept hand-tuned", k)
ET.indent(r); t.write(f"{S}/patch.tll.xml", encoding="UTF-8", xml_declaration=True)
out = chk(); print("\n".join(l for l in out.splitlines() if l.startswith("trips:") or "check" in l))
print("actuated:", open(f"{S}/build/net.xml").read().count('type="actuated"'))
