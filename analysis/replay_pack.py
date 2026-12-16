"""Pack recorded vehicle positions (fcd.xml) for the web-app replay: centre window only, 2 s steps,
coordinates as integers (1e-5 degrees from the window's south-west corner), speed as km/h, trucks flagged.
usage: replay_pack.py <scenario> [<scenario> ...] -> out/replay/replay.json"""
import sys, json, xml.etree.ElementTree as ET
W, S, E, N = 21.298, 46.157, 21.336, 46.186
out = {"bbox": [W, S, E, N], "step_s": 2, "start_s": 1500, "scen": {}}
for s in sys.argv[1:]:
    frames = []
    for _, el in ET.iterparse(f"out/replay/{s}/fcd.xml"):
        if el.tag != "timestep": continue
        f = []
        for v in el:
            x, y = float(v.get("x")), float(v.get("y"))
            if W < x < E and S < y < N:
                f += [round((x - W) * 1e5), round((y - S) * 1e5), round(float(v.get("speed")) * 3.6), 1 if "truck" in (v.get("type") or "") else 0]
        frames.append(f); el.clear()
    out["scen"][s] = frames
    print(s, "frames", len(frames), "mean vehicles in window", round(sum(len(f) for f in frames) / 4 / len(frames)))
json.dump(out, open("out/replay/replay.json", "w"), separators=(",", ":"))
import os; print("bytes", os.path.getsize("out/replay/replay.json"))
