"""Add the walking-access optimisation (analysis/optimise_access.py) to webapp/data.json:
D.act.links = [x1, y1, x2, y2, rank, length_m, walk_now_m, resident_needs, residents_all_six, near, barrier]
D.act.sites = [x, y, rank, type, residents_all_six, neighbourhood, cumulative %]
D.idx15 = {neighbourhood: [mean walk min to the six needs, all-six %]}, D.act.city = city summary. Coordinates = SUMO net metres.
usage (from arad-metro/arad-metro): export_act.py"""
import json, pandas as pd, sumolib
D = "../../webapp/data.json"; O = "../../analysis/out/optimise/"; data = json.load(open(D))
net = sumolib.net.readNet("scenarios/nandhni-p0b-model-fix/build/net.xml")
xy = lambda s: [round(v) for v in net.convertLonLat2XY(*map(float, s.split(",")))]
lk = pd.read_csv(O + "link_gain.csv").head(8)
links = [[*xy(r.u_lonlat), *xy(r.v_lonlat), int(r["rank"]), int(r.length_m), int(r.detour_now_m), int(r.resident_needs_gained), int(r.residents_all_six), r["at"], r.barrier] for _, r in lk.iterrows()]
fc = pd.read_csv(O + "service_location.csv")
sites = [[*xy(r.lonlat), int(r["rank"]), r.type, int(r.residents_all_six), r.neighbourhood, float(r.cum_pct_all_six)] for _, r in fc.iterrows()]
ix = pd.read_csv(O + "index15_by_neighbourhood.csv")
summ = json.load(open(O + "summary.json"))
data["act"] = {"links": links, "sites": sites, "city": summ["city"], "final_pct": summ["services_final_pct"]}
data["idx15"] = {r.neighbourhood: [r.mean_walk_min, r.all_six_pct, int(r.residents_est)] for r in ix.itertuples()}
import os; open(D + ".tmp", "w").write(json.dumps(data, separators=(",", ":"), ensure_ascii=False)); os.replace(D + ".tmp", D); print("links", len(links), "sites", len(sites), "hoods", len(data["idx15"]))
