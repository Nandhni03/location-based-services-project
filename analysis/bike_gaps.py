"""Which missing cycling links matter most in Arad (Nandhni, 16 Dec 2026).
Method: gap analysis in the spirit of Natera Orozco, Battiston, Iniguez & Szell (2020, Appl. Netw. Sci.) and
Szell et al. (2022, Sci. Rep.): every stressful street (Level of Traffic Stress 3-4) inside the city is a candidate for a
protected cycle lane (LTS -> 2). Each candidate is scored on its own by how many residents it brings within calm-cycling
reach of (a) all six daily needs in 15 minutes and (b) nature (Padurea Ceala / Lunca Muresului and forests > 300 ha)
in 20 minutes, per km built. The best are then combined greedily (each pick re-scored on the network that includes the
earlier picks) into a "connect the pieces" package, together with the riverside greenway to Padurea Ceala.
Runs on top of three_modes.py (same network, homes, destinations). Memory: < 1 GB.
usage (from arad-metro/arad-metro): bike_gaps.py"""
import time
src = open("../../analysis/three_modes.py").read()
exec(src[:src.index("# ---------- per neighbourhood table")])

T0 = time.time()
city_seg = shapely.contains(cityg.buffer(200), mid)
NAME = ln.name.to_numpy()[R]
cand_mask = BOK & (LTS >= 3) & city_seg & pd.notna(NAME)
cands = pd.Series(L[cand_mask]).groupby(NAME[cand_mask]).sum()
cands = cands[cands >= 150].sort_values(ascending=False)
print(f"candidate streets: {len(cands)}, {cands.sum()/1000:.1f} km")

def evaluate(extra_ok):
    """residents (all six <= 15 min, nature <= 20 min) by calm cycling when segments in extra_ok become calm."""
    m = (BOK & (LTS <= 2)) | extra_ok | on
    net = graph(m, L / BIKE)
    M = times(net, "bike_comfort", m)
    six = np.all([M[k] <= 15 for k in NEEDS], axis=0)
    return float(W[six].sum()), float(W[M["nature"] <= 20].sum())

base_six, base_nat = evaluate(np.zeros(len(L), bool))
print(f"with the greenway only: all six {base_six/W.sum()*100:.1f}% | nature<=20 {base_nat/W.sum()*100:.1f}%  ({time.time()-T0:.0f}s)")
rows = []
for name, km_ in cands.items():
    seg = cand_mask & (NAME == name)
    s6, sn = evaluate(seg)
    rows.append({"street": name, "km": round(km_ / 1000, 2), "gain_all_six": round(s6 - base_six), "gain_nature20": round(sn - base_nat),
                 "gain_per_km": round(((s6 - base_six) + (sn - base_nat)) / (km_ / 1000))})
single = pd.DataFrame(rows).sort_values("gain_per_km", ascending=False)
single.to_csv(O + "bike_gaps_single.csv", index=False)
print(single.head(20).to_string(index=False), f"\n({time.time()-T0:.0f}s)")

# greedy combination from the 25 best single candidates, up to 12 streets
pool = list(single[(single.gain_all_six + single.gain_nature20) > 0].head(25).street)
chosen, cur = [], np.zeros(len(L), bool); cur_six, cur_nat = base_six, base_nat; steps = []
for _ in range(12):
    best = None
    for name in pool:
        if name in chosen: continue
        seg = cand_mask & (NAME == name); s6, sn = evaluate(cur | seg)
        g = ((s6 - cur_six) + (sn - cur_nat)) / (seg @ L / 1000)
        if best is None or g > best[1]: best = (name, g, s6, sn, seg)
    if best is None or best[1] <= 0: break
    chosen.append(best[0]); cur |= best[4]; cur_six, cur_nat = best[2], best[3]
    steps.append({"pick": len(chosen), "street": best[0], "km": round(float(best[4] @ L) / 1000, 2), "km_total": round(float(cur @ L) / 1000, 2),
                  "all_six_pct": round(cur_six / W.sum() * 100, 1), "nature20_pct": round(cur_nat / W.sum() * 100, 1)})
    print(steps[-1], f"({time.time()-T0:.0f}s)")
pd.DataFrame(steps).to_csv(O + "bike_gaps_greedy.csv", index=False)

# what the package does, per neighbourhood, and connectivity between neighbourhoods
m_pkg = (BOK & (LTS <= 2)) | cur | on
net_pkg = graph(m_pkg, L / BIKE); Mp = times(net_pkg, "bike_comfort", m_pkg)
six_p = np.all([Mp[k] <= 15 for k in NEEDS], axis=0)
Dcp = dijkstra(net_pkg, directed=False, indices=cn)[:, cn]
pair_pkg = (Dcp[iu] <= 1.3 * Dany[iu]).mean() * 100
h["pkg_six"] = six_p; h["pkg_nature"] = np.minimum(Mp["nature"], 120); h["today_six"] = RES["bike_comfort"][1]; h["today_nature"] = np.minimum(RES["bike_comfort"][0]["nature"], 120)
nbrows = []
for name, df in h.groupby("name"):
    w = df.res.to_numpy()
    if w.sum() < 1: continue
    nbrows.append({"neighbourhood": name, "residents": round(w.sum()),
                   "calm_bike_all_six_today": round(w[df.today_six.to_numpy()].sum() / w.sum() * 100, 1),
                   "calm_bike_all_six_package": round(w[df.pkg_six.to_numpy()].sum() / w.sum() * 100, 1),
                   "calm_bike_min_nature_today": round(float(np.average(df.today_nature, weights=w)), 1),
                   "calm_bike_min_nature_package": round(float(np.average(df.pkg_nature, weights=w)), 1)})
nbt = pd.DataFrame(nbrows).sort_values("residents", ascending=False); nbt.to_csv(O + "bike_package_by_neighbourhood.csv", index=False)
print(nbt.to_string(index=False))
res = {"candidates": int(len(cands)), "candidate_km": round(cands.sum() / 1000, 1), "picked": steps,
       "today": {"all_six_pct": city["all_six_15"]["bike_comfort"] if "city" in dir() else None},
       "package_km": round(float(cur @ L) / 1000, 2), "greenway_km": round(glen / 1000, 1),
       "all_six_pct_package": round(float(W[six_p].sum() / W.sum() * 100), 1),
       "nature20_pct_package": round(float(W[Mp["nature"] <= 20].sum() / W.sum() * 100), 1),
       "nature20_pct_today": round(float(W[RES["bike_comfort"][0]["nature"] <= 20].sum() / W.sum() * 100), 1),
       "all_six_pct_today": round(float(W[RES["bike_comfort"][1]].sum() / W.sum() * 100), 1),
       "pairs_pct_today": round(float(pair_ok.mean() * 100), 1), "pairs_pct_package": round(float(pair_pkg), 1)}
json.dump(res, open(O + "bike_package.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in res.items() if k != "picked"}, indent=1, ensure_ascii=False))
gpd.GeoDataFrame({"street": NAME[cur]}, geometry=[LineString([XY[a], XY[b]]) for a, b in zip(I[cur], J[cur])], crs=CRS).to_file(O + "bike_package.gpkg", driver="GPKG")
