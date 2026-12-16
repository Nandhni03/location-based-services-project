"""Cost against result per package (task 15). Costs: PMUD Arad 2021-2027 Table 33 (2021 prices, lei), as compiled
in Ana's economics draft. Result: model time saved = (reference time loss - scenario time loss) per finished trip x
finished trips, mean of 3 seeds, one morning peak hour. Money: Ana's reading of the PMUD's value of time,
about 4.6 euro per vehicle-hour = 23 lei (1 euro ~ 5 lei); one peak a day, 250 working days.
Order of magnitude only: one modelled peak hour, demand copied from Timisoara, vehicle-hours not person-hours.
usage (from arad-metro/arad-metro): costs.py -> ../../analysis/out/costs/costs.json"""
import json, os, statistics as stt, xml.etree.ElementTree as ET
VOT_LEI, DAYS = 23, 250
def stats(s):
    out = []
    for k in (1, 2, 3):
        r = ET.parse(f"scenarios/{s}/out/seed-{k}/stats.xml").getroot()
        v, ts = r.find("vehicles"), r.find("vehicleTripStatistics")
        out.append((int(v.get("inserted")) - int(v.get("running")), float(ts.get("timeLoss"))))
    return stt.mean(x[0] for x in out), stt.mean(x[1] for x in out) / 60
REF = "nandhni-p0b-model-fix"; rn, rl = stats(REF)
P = [
 {"pkg": "0", "name": "Fix the model: trucks on legal routes, Traian 50 km/h", "scen": "nandhni-p0c-zone-a", "when": "now",
  "cost": [["Truck routes for vehicles over 7.5 t: signs and enforcement (PMUD 9.3.2)", 0.045, 0]]},
 {"pkg": "A", "name": "Manage what exists: square + Gheorghe Lazăr, school streets, Zone 30, adaptive lights", "scen": "nandhni-pa-alllights", "when": "0-18 months",
  "cost": [["Piața Avram Iancu regeneration (PMUD 9.4.4)", 10, 0], ["Pedestrian streets programme incl. Gheorghe Lazăr (PMUD 9.4.10)", 0, 1],
           ["School streets: Piața Plevnei, Kuncz Aladar (PMUD 9.4.7)", 20, 0], ["Bike racks at schools (PMUD 9.4.19)", 0, 0.2],
           ["Zone 30 traffic calming (PMUD 9.4.18)", 0, 0.5], ["Adaptive signals: traffic management system with public transport priority (PMUD 9.5.4)", 85, 0]]},
 {"pkg": "B", "name": "Reorganise circulation: Podul Traian for trams, buses and bikes; Ghent-style filters", "scen": "nandhni-pb-sectors", "when": "1.5-5 years",
  "cost": [["Bollards, signs; cameras inside PMUD 9.5.4 (counted in A)", 0, 0], ["Parking policy, 2-hour limit in the centre (PMUD 9.5.9): raises revenue", 0, 0],
           ["Park-and-ride terminals Aradu Nou, Arad Vest, Calea Radnei (PMUD 9.7.1-9.7.3)", 75, 0], ["Park & Walk Podgoria (PMUD 9.5.6)", 35, 0]]},
 {"pkg": "C", "name": "Long term: car-free Bd. Revoluției Theatre-City Hall, Mureș riverside path", "scen": "nandhni-final", "when": "5-15 years",
  "cost": [["Bd. Revoluției redesign (PMUD 9.4.11)", 143.7, 0], ["Footbridge to Insula Mureș (PMUD 9.4.0)", 7.5, 0], ["Ramps and stairs on the dike (PMUD 9.4.1)", 0.7, 0],
           ["Footbridge at Sala Polivalentă (PMUD 9.4.9)", 15, 0], ["Footbridge Micălaca-Cetate (PMUD 9.4.12)", 15, 0]]},
]
for p in P:
    n, l = stats(p["scen"]); vh = (rl - l) * n / 60
    p.update({"capital_m_lei": round(sum(c[1] for c in p["cost"]), 1), "yearly_m_lei": round(sum(c[2] for c in p["cost"]), 1),
              "loss_min_per_trip": round(l, 1), "ref_loss_min": round(rl, 1), "veh_hours_saved_peak": round(vh),
              "m_lei_per_year": round(vh * DAYS * VOT_LEI / 1e6, 1)})
    print(p["pkg"], p["capital_m_lei"], p["yearly_m_lei"], p["veh_hours_saved_peak"], p["m_lei_per_year"])
os.makedirs("../../analysis/out/costs", exist_ok=True)
json.dump({"note": __doc__, "packages": P, "pmud_budgets_m_lei": {"minimum": 315, "medium": 951, "maximum": 1781}}, open("../../analysis/out/costs/costs.json", "w"), ensure_ascii=False, indent=1)
