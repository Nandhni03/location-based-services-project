"""Create <new> = <base> + tram tracks (R1). Copies the base patches, appends the tram nodes/edges, builds; if the base
has adaptive lights, regenerates them on the new build (tram links change the junctions) as derive_scenario does.
Also adds the ring-junction upgrade (R2: adaptive lights at Centura Est x DJ682 and Calea Zimandului x Centura Nord) with --ring.
usage (from arad-metro/arad-metro): tram_scenario.py <new> <base> [--no-trams] [--ring] [--tram-priority] [--access]"""
import sys, os, shutil, subprocess, re
new, base = sys.argv[1], sys.argv[2]; S, B = f"scenarios/{new}", f"scenarios/{base}"; py = sys.executable
if not os.path.isdir(S): subprocess.run([py, "tools/new_scenario.py", new], check=True, capture_output=True)
for f in ("patch.edg.xml", "patch.nod.xml", "patch.con.xml", "extra.trips.xml", "scenario.json"): shutil.copy(f"{B}/{f}", f"{S}/{f}")
j = open(f"{S}/scenario.json").read(); open(f"{S}/scenario.json", "w").write(re.sub(r'"name": "[^"]*"', f'"name": "{new}"', j))
def append(path, extra, tag):
    body = "".join(l for l in open(extra) if l.strip().startswith("<" + tag[:-1] + " "))
    s = open(path).read(); i = s.rindex(f"</{tag}>"); open(path, "w").write(s[:i] + body + s[i:])
if "--no-trams" not in sys.argv:
    append(f"{S}/patch.nod.xml", "../../analysis/out/trams/patch_tram.nod.xml", "nodes")
    src = "../../analysis/out/trams/patch_tram.edg.xml"
    if "--tram-priority" in sys.argv:  # R3: trams get right of way at junctions without lights
        txt = open(src).read().replace('priority="4"', 'priority="15"'); src = f"{S}/_tram_prio.edg.xml"; open(src, "w").write(txt)
    append(f"{S}/patch.edg.xml", src, "edges")
if "--ring" in sys.argv:
    append(f"{S}/patch.nod.xml", "../../analysis/out/extras/ring_junctions.nod.xml", "nodes")
if "--access" in sys.argv:  # dead-end fix: two-way access edges and turning points (access_fix.py)
    append(f"{S}/patch.edg.xml", "../../analysis/out/extras/access_fix.edg.xml", "edges")
    append(f"{S}/patch.con.xml", "../../analysis/out/extras/access_fix.con.xml", "connections")
if "--edge" in sys.argv:  # R2b: five more edge junctions
    append(f"{S}/patch.nod.xml", "../../analysis/out/extras/edge_junctions.nod.xml", "nodes")
actuated = 'type="actuated"' in open(f"{B}/patch.tll.xml").read() or "--ring" in sys.argv or "--edge" in sys.argv
open(f"{S}/patch.tll.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<tlLogics>\n</tlLogics>\n')
chk = lambda: subprocess.run([py, "tools/check_scenario.py", new], capture_output=True, text=True).stdout
out = chk()
if actuated:
    subprocess.run([py, "../../analysis/make_actuated.py", f"{S}/build/net.xml", f"{S}/patch.tll.xml"], check=True)
    import xml.etree.ElementTree as ET  # keep the 4 hand-tuned package-A lights where their links are unchanged (as derive_scenario)
    net0 = open(f"{S}/build/net.xml").read(); ref = open("scenarios/nandhni-pa-signals/build/net.xml").read()
    nl = lambda txt, t: len(re.findall(f'tl="{t}" linkIndex', txt))
    t = ET.parse(f"{S}/patch.tll.xml"); r = t.getroot()
    ov = {e.get("id"): e for e in ET.parse("scenarios/nandhni-pa-signals/patch.tll.xml").getroot().iter("tlLogic")}
    for i, e in enumerate(list(r)):
        k = e.get("id")
        if k in ov and nl(net0, k) == nl(ref, k) and len(e.find("phase").get("state")) == len(ov[k].find("phase").get("state")):
            r.remove(e); r.insert(i, ov[k]); print("kept hand-tuned", k)
    ET.indent(r); t.write(f"{S}/patch.tll.xml", encoding="UTF-8", xml_declaration=True)
    out = chk()
print("\n".join(l for l in out.splitlines() if l.startswith("trips:") or "check" in l or "rror" in l))
net = open(f"{S}/build/net.xml").read()
print("actuated:", net.count('type="actuated"'), "| tram edges in build:", len(re.findall(r'<edge id="tram_', net)))
