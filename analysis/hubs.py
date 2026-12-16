"""Neighbourhood hubs (scenario 13): rank Arad neighbourhoods by residents who cannot reach all six daily needs
within 15 minutes on foot (census-weighted index), and list the needs that are farther than 15 minutes on average.
Joins Zizi's service counts (zones_services.csv). Output: out/hubs/hubs.json"""
import pandas as pd, json, os
ix = pd.read_csv("out/optimise/index15_by_neighbourhood.csv")
sv = pd.read_csv("../other/for-nandhni/3-scenario-data/population-and-services-zizi/zones_services.csv").rename(columns={"zone": "neighbourhood"})
d = ix.merge(sv, on="neighbourhood", how="left")
d["without_all_six"] = (d.residents_est * (1 - d.all_six_pct / 100)).round()
needs = [c for c in ix.columns if c.endswith(" min") and c not in ("mean_walk_min", "farthest_need_min")]
d["missing"] = d.apply(lambda r: [n[:-4] for n in needs if r[n] > 15], axis=1)
d = d.sort_values("without_all_six", ascending=False)
os.makedirs("out/hubs", exist_ok=True)
rows = d[["neighbourhood", "residents_est", "all_six_pct", "without_all_six", "missing", "school", "gp_pharmacy", "grocery", "park"]].to_dict("records")
json.dump(rows, open("out/hubs/hubs.json", "w"), ensure_ascii=False, indent=0, default=float)
print(d[["neighbourhood", "residents_est", "all_six_pct", "without_all_six", "missing"]].head(12).to_string(index=False))
