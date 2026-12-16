# Leading methods for optimising urban road traffic and mobility networks (and which to test in Arad's SUMO model)

Researched 2026-12-16. Context: Arad SUMO model, morning peak, cars + trucks only, ~16,000 trips of demand borrowed from Timișoara. Already tested: Lazăr square closure, school streets, Zone 30, central truck ban (package 0b), and 4 fixed-time signals switched to SUMO `actuated` (about -40% central waiting).
Label used below: **[REAL]** = measured on real streets; **[SIM]** = simulation-only; **[HIL]** = hardware-in-the-loop.

## 1. Signal control: fixed-time optimisation, coordination, actuated, adaptive, max-pressure, RL

### Takeaway
Signal timing is the cheapest proven lever: retiming fixed plans and moving to actuated/adaptive control routinely gives 10–25% less delay in real cities, and SUMO has ready tools for every step (Webster splits, offsets, actuated and delay-based logic). Max-pressure and reinforcement learning are strong in simulation but have almost no real-world track record, so in Arad they are research extras, not recommendations to the council.

### Cited Findings
- **Fixed-time retiming [REAL]:** Benefit–cost ratios for signal retiming are commonly quoted at about 40:1 (ITE Journal, Sunkari 2004); a Texas programme reported 62:1 with -24.6% delay, -9.1% fuel, -14.2% stops; a California programme 17:1 with -14% delay; cost roughly $2,500–3,500 per intersection — [USDOT ITS benefit-cost database](https://www.itskrs.its.dot.gov/its/benecost.nsf/ID/3a0297fdbcf6a9ce8525725a0055b29a); [NCDOT Signal System Timing Philosophy Manual](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Signal%20System%20Timing%20Philosophy%20Manual.pdf). Note: the 40:1 figure traces to ITE, not a primary FHWA document.
- **SCOOT [REAL, mostly 1990s–2000s]:** Toronto 1993 demonstration: -8% journey time, -17% vehicle delay vs existing fixed plans; reviews put SCOOT at 12–20% delay savings vs *optimised* fixed-time plans — [Leeds KonSULT](https://www.its.leeds.ac.uk/projects/konsult/private/level2/instruments/instrument014/l2_014c.htm). A 2014 USDOT literature table of field studies gives SCOOT delay changes of -28% to -2% and SCATS -19% to +3% (i.e. SCATS sometimes increased delay) — [USDOT ITS KRS 2014-B00921](https://itskrs.its.dot.gov/2014-b00921); evaluation methods (before/after floating car, with/without) in [FHWA HOP-13-031 ch.9](https://ops.fhwa.dot.gov/publications/fhwahop13031/chap9.htm).
- **Surtrac (decentralised adaptive, Pittsburgh) [REAL, small pilot]:** 2012 East Liberty pilot on 9 intersections: travel time -25/26%, idling at red -40%; by period -30.1% AM peak, -32.8% midday, -22.7% PM peak — [USDOT ITS KRS 2013-B00820](https://www.itskrs.its.dot.gov/2013-b00820); [CMU news 2012](https://www.cmu.edu/piper/news/archives/2012/october/smart-signals.html). Caveat: pedestrians reported waiting longer at corners — [CMU 2019](https://www.cmu.edu/news/stories/archives/2019/october/traffic-moves-at-speed-of-technology.html); results from few signals — [Fortune 2015](https://fortune.com/2015/07/13/swarming-traffic-lights/).
- **Max-pressure [SIM/HIL]:** Minnesota Phase I simulated 7 Hennepin County signals: throughput up, waiting down; Phase 2 hardware-in-the-loop showed it "can be safely deployed on North American traffic signal control hardware"; field corridor test (3–5 signals) still planned — [UMN CTS 2025](https://www.cts.umn.edu/news-pubs/news/2025/march/signals); [ROSAP dot/79015](https://rosap.ntl.bts.gov/view/dot/79015). A 2026 review: "most MP studies still rely on simulation, while large-scale and long-term field demonstrations remain scarce"; issues are sensing coverage, measurement delay, communications — [arXiv 2611.04029](https://arxiv.org/pdf/2611.04029).
- **Reinforcement learning [SIM]:** PressLight (KDD 2019) uses max-pressure as the RL reward and state; claims to beat both conventional and earlier learning methods on arterial networks — [PressLight paper](https://jhc.sjtu.edu.cn/~gjzheng/paper/kdd2019_presslight/kdd2019_presslight_paper.pdf); [code](https://github.com/wingsweihua/presslight); base learner is a simple DQN, later scaled up by MPLight/FRAP — [AAAI 2020 follow-up](https://jhc.sjtu.edu.cn/%7Egjzheng/paper/aaai2020_toward/aaai2020_toward_paper.pdf). Quantitative gains not extracted in this session.
- **SUMO-RL toolkit:** `pip install sumo-rl`; Gymnasium (single) and PettingZoo (multi-agent) APIs; each signal picks the next green phase every `delta_time` s; observation = phase one-hot, min-green flag, lane densities and queues; reward configurable (`reward_fn`); RESCO benchmark built on it — [sumo-rl on PyPI](https://pypi.org/project/sumo-rl). Robustness of RL controllers under changed demand is an open research issue — [arXiv 2603.15283](https://arxiv.org/pdf/2603.15283).
- **SUMO tools — Webster:** `tools/tlsCycleAdaptation.py -n net.net.xml -r routes.rou.xml -o newTLS.add.xml -b <begin>` computes Webster cycle and splits from one hour of demand; `-R` caps the cycle, `-u` uses one common cycle for all junctions, `-e` adapts only splits. Each junction is optimised separately (no synchronisation). Route file must contain `<vehicle>` with `<route>` children (no flows/trips) — [SUMO Tools/tls](https://sumo.dlr.de/docs/Tools/tls.html).
- **SUMO tools — coordination (green waves):** `tools/tlsCoordinator.py -n net.net.xml -r routes.rou.xml -o tlsOffsets.add.xml` sets offsets for the given demand; works best when all signals share the same cycle; same route-file restriction; `tls_analyzeSplit.py` reports % green per link to check results — [SUMO Tools/tls](https://sumo.dlr.de/docs/Tools/tls.html).
- **SUMO signal types:** `static`; `actuated` (gap-based extension between `minDur` and `maxDur`; params `max-gap` 3.0 s, `detector-gap` 2.0 s, `passing-time` 2.0 s, `coordinated` false, `cycleTime`; per-lane `max-gap:<LANE>`; phase `earliestEnd`/`latestEnd` for coordinated actuated control); `delay_based` (extends a phase while accumulated time loss `1 - v/vmax` on approach exceeds `minTimeLoss`, default 1 s; `detectorRange`; `extendMaxDur` default false since 1.16); `NEMA` (since 1.11). With `coordinated=true`, time-in-cycle = (t - offset) % cycleTime; netconvert default cycle `--tls.cycle.time` 90 s — [SUMO Traffic Lights](https://sumo.dlr.de/docs/Simulation/Traffic_Lights.html).

### Inferences
- Arad's -40% central waiting from actuated control is in line with (somewhat above) real-world SCOOT/Surtrac ranges (-10% to -30%). Because Arad's original signals are netconvert defaults (not real plans), part of the gain is "fixing a bad baseline"; report it as such.
- Natural next ladder in SUMO: (a) Webster retime all fixed signals (`tlsCycleAdaptation.py`) → (b) coordinate the main corridors (`tlsCoordinator.py`, common cycle via `-u`) → (c) actuated / `delay_based` everywhere → (d) optional max-pressure via TraCI or SUMO-RL as an academic comparison. Each step is a separate scenario on top of package 0b.
- Pedestrian side-effect (Surtrac) matters for a 15-minute-city project: the model has no pedestrians, so note that actuated/adaptive gains for cars could lengthen pedestrian waits; set `minDur` floors for pedestrian crossing time.

### Gaps
- No published UTOPIA (Turin) field numbers found in this session.
- No real long-term on-street max-pressure deployment found.
- PressLight's exact % improvements not extracted.
- `tlsCycleAdaptation.py` min/max cycle and lost-time flag names not listed on the docs page (check `--help` in the container).

## 2. Network design and circulation: NDP, Braess / road removal, one-way schemes, circulation plans, LTNs, superblocks, traffic evaporation

### Takeaway
Removing or filtering links can reduce total delay (Braess paradox) and real circulation plans (Ghent) and LTNs (London) show little or no displaced traffic on average, partly because some traffic "evaporates". A fixed-demand SUMO model cannot reproduce evaporation by itself, so closures must be paired with explicit demand reduction assumptions (as decision 19 already does).

### Cited Findings
- **Braess / price of anarchy [model study on real networks]:** Youn, Gastner & Jeong (Phys. Rev. Lett. 2008) analysed principal roads of Boston (246 links, 88 nodes), London and New York: drivers choosing selfish rather than socially optimal routes waste up to 30%, 24% and 28% of travel time; they identified links (e.g. parts of Charles and Main streets in Boston, six closures) whose removal would reduce delay — [arXiv 0712.1598](https://ar5iv.arxiv.org/html/0712.1598); [phys.org 2008](https://phys.org/news/2008-10-counterintuitive-physics-home-quicker.html). Authors stress closing roads is "still controversial" as a general fix. The paradox also appears in dynamic traffic models — [arXiv 2203.03726](https://arxiv.org/pdf/2203.03726).
- **Traffic evaporation [REAL, older but foundational]:** Cairns, Atkins & Goodwin (Municipal Engineer 151(1), 2002) reviewed 70+ road-space-reallocation cases in 11 countries and 200+ professionals' views: forecasts of traffic chaos were often "overly alarmist"; drivers adapt (route, time, mode, destination, trip suppression) more than traditional models assume — [FHWA summary "Disappearing traffic?"](https://www.fhwa.dot.gov/planning/css/resources/distraffic). (The commonly quoted ~11% average traffic reduction is from this study but was not verified here.)
- **Ghent circulation plan (April 2017) [REAL]:** centre split into sectors, cars cannot drive directly between sectors (must use ring). First-year reported effects: -12% rush-hour traffic, +25% cyclists, +28% public transport use, ~18% better central air quality — [Transport & Environment](https://www.transportenvironment.org/discover/how-belgian-city-cutting-rush-hour-traffic/). Independent evaluations by TML (one year and early 2019) concluded the plan achieved its objectives — [TML Leuven](https://www.tmleuven.be/en/project/circulatieplangent); city page lists fewer accidents, less noise and jams without figures — [Stad Gent](https://stad.gent/en/mobility-ghent/circulation-plan). Figures are secondary reporting.
- **London LTNs [REAL, controlled studies]:** Thomas & Aldred: 46 schemes, "only marginally associated with change in traffic volume on boundary roads"; another analysis found boundary-road congestion rose in year 1 but not afterwards — [LSE CEP OP073](https://cep.lse.ac.uk/pubs/download/occasional/op073.pdf). Furlong et al. 2025, 113 LTNs 2015–2024: no overall change in boundary-road injuries (-2%, 95% CI -5% to +2%), large reductions inside — [LSHTM](https://researchonline.lshtm.ac.uk/id/eprint/4676732). Residents drive 1.3 km/day less — [Imperial College](https://www.imperial.ac.uk/news/245315/low-traffic-neighbourhoods-london-daily-driving/). Mixed-methods congestion study — [Verlinghieri et al. 2025](https://researchonline.lshtm.ac.uk/id/eprint/4676915/1/Verlinghieri-etal-2025-Can-mixed-methods-help.pdf).
- **Barcelona superblocks [REAL]:** less traffic inside, more on surrounding streets (Poblenou focus groups); Sant Antoni NO2 -25%, PM10 -17% inside; reported traffic -25% on residential streets and ~-10% on main roads (figures inconsistent between sources) — [BMC Public Health 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11831821/); [ASPB results report](https://www.aspb.cat/wp-content/uploads/2021/10/English-ASPB_salut-carrers-resultsreport-Superblocks.pdf).

### Inferences
- Network Design Problem (choose links to add/remove/convert to one-way to minimise total system time under user equilibrium) is the formal frame for Arad's package B scenario 9 (Ghent sectors) and the one-way questions. In SUMO it can be done as a small brute-force search: candidate closures (e.g. 10–20 central links) × full runs × 3 seeds, ranking by total time loss, using `--device.rerouting.probability` so drivers re-route. That is a feasible, defensible "Braess test" for the report.
- Evaporation evidence (Cairns; Ghent; LTNs) justifies applying a demand reduction for trips crossing filtered areas instead of assuming 100% diversion; present results as a range (0% / proportional / ~10% evaporation).
- Boundary-road effect in SUMO will be exaggerated because demand is fixed and the network is already congested (277 teleports); judge the Ghent-sector scenario mainly on internal streets and on the ring's waiting change.

### Gaps
- No original TML report numbers fetched; no peer-reviewed Ghent traffic counts.
- One-way scheme evidence (two-way conversion studies, e.g. US downtowns) not researched in this session.

## 3. Demand management: congestion pricing, parking pricing, park-and-ride, mode shift — and how to model them in SUMO

### Takeaway
Pricing is the method with the strongest real-world traffic effect (Stockholm cordon ~-20% that held over time), but a city of Arad's size is unlikely to adopt a cordon toll; parking pricing and park-and-ride are the realistic levers. SUMO has no mode-choice model for car-only demand, so demand management is represented by scaling or removing trips and by changing route costs.

### Cited Findings
- **Stockholm congestion charge [REAL]:** 2006 trial cut cordon traffic by about 22% (target 10–15%), affected traffic well beyond the cordon, and travel-time gains won the referendum — [Eliasson et al. 2009, TR Part A](https://econpapers.repec.org/RePEc:eee:transa:v:43:y:2009:i:3:p:240-250); 22% via secondary summary [progress.org](https://www.progress.org/wiki/eliasson-stockholm-trial-2006/). Five years on the reduction had "increased slightly over time" after controlling for external factors — [Börjesson et al. 2012, Transport Policy](https://econpapers.repec.org/RePEc:eee:trapol:v:20:y:2012:i:c:p:1-12); price elasticities rose over time in Stockholm but fell in Gothenburg — [ITF/OECD discussion paper](https://www.itf-oecd.org/sites/default/files/docs/swedish-congestion-charges.pdf).
- **Mode shift via circulation plan [REAL]:** Ghent +25% cycling, +28% public transport in year 1 — [T&E](https://www.transportenvironment.org/discover/how-belgian-city-cutting-rush-hour-traffic/); cycling share ~35% reached ahead of the 2030 target — [EU Transition Pathways](https://transition-pathways.europa.eu/articles/ghent-quiet-streets-vibrant-tourism).
- **Representing demand in SUMO with counts:** `routeSampler.py` can set the total vehicles per interval (`--total-count`), so a scenario with X% fewer car trips can be generated by resampling to scaled counts — [SUMO Tools/Turns](https://sumo.dlr.de/docs/Tools/Turns.html).

### Inferences
- Practical SUMO representations (from general SUMO practice; check exact flags in the container's `--help`): (1) global demand scaling `sumo --scale 0.9` for a mode-shift sensitivity test; (2) remove/trim trips whose destination is inside the centre and replace with a park-and-ride stop (trip ends at P+R edge) for scenario 10; (3) congestion/parking pricing as a route-cost penalty: raise edge "effort"/weights for central edges in `duarouter` (weight files) or lower allowed speed via a fake cost, then let rerouting distribute traffic; (4) elasticity-based trip removal: e.g. a Stockholm-like -20% for trips crossing a cordon as an upper bound.
- For Arad, P+R siting logic: at ring / national-road entries where incoming routes (DN7 west, DN79 north, DJ682 east, Podul Traian south) meet tram lines; test by trimming the inner part of the incoming trips.

### Gaps
- No parking-pricing elasticity studies or P+R evaluations (e.g. CIVITAS) fetched in this session.
- No London congestion charge long-term numbers fetched (commonly cited ~-30% traffic in zone 2003, later eroded; unverified here).

## 4. Calibration and validation of the borrowed demand

### Takeaway
Because Arad's demand is copied from Timișoara, any absolute number is weak; the standard fix is to collect even a few real counts and fit the demand to them with `routeSampler.py`, checking the GEH statistic (GEH < 5 for ≥ 85% of counts is the usual acceptance target).

### Cited Findings
- `routeSampler.py -r <candidate routes> --edgedata-files <counts> -o out.rou.xml` (or `--turn-files`, `--turn-ratio-files`, `--od-files`) picks routes so traffic matches counts; `--optimize <INT>|full` solves an LP (needs scipy); `--mismatch-output` writes measured count and deficit per edge for sumo-gui; `--geh-ok` (default 5) sets the GEH threshold in the quality report; candidate routes often from `randomTrips.py` — [SUMO Tools/Turns](https://sumo.dlr.de/docs/Tools/Turns.html).
- GEH = sqrt(2(M−C)²/(M+C)) for hourly flows M (model) and C (count); UK practice: GEH < 5 for 85% of links — [GEH statistic (Wikipedia, citing UK DMRB)](https://en.wikipedia.org/wiki/GEH_statistic).
- SUMO also offers calibrators (an additional object that adds/removes vehicles on an edge to match a given flow during the run) — [SUMO Calibrator docs](https://sumo.dlr.de/docs/Simulation/Calibrator.html) (page not fetched in this session).

### Inferences
- Minimum viable calibration for Arad: 10–20 manual or video counts at the main entries and bridges (Podul Traian, Podul Decebal, Calea Aurel Vlaicu, Calea Romanilor, DN7, Centura) for one morning hour; or use Google typical-traffic / Waze-for-Cities speeds as a validation check on travel times. Then rerun routeSampler with `--edgedata-files` and report GEH. Even partial calibration lets the report say "relative results on a demand fitted to N real counts".
- Until then, report results as relative changes between scenarios on the same demand, consistent across seeds (already the project rule).

### Gaps
- No Arad traffic counts known to be public; Arad PMUD 2021–2027 may contain a count campaign (check the PMUD annexes).

## 5. Multi-objective evaluation: time, delay, emissions, safety, equity

### Takeaway
SUMO can output most of what a council needs beyond waiting time: per-trip time loss (tripinfo), emissions (HBEFA/PHEMlight models), and surrogate safety conflicts (SSM device). Equity needs a post-processing step (who gains and loses by neighbourhood).

### Cited Findings
- **Safety surrogates (SSM device):** enable per vehicle with `<param key="has.ssm.device" value="true"/>` (or the `--device.ssm.*` options); measures TTC (default threshold < 3.0 s), DRAC (> 3.0 m/s²), MDRAC, PET (< 2.0 s; not computed at unregulated junctions), plus global BR, SGAP, TGAP; `device.ssm.range` default 50 m; output `<SSMLog>` with `<conflict>` elements — [SUMO SSM device](https://sumo.dlr.de/docs/Simulation/Output/SSM_Device.html).
- **Emissions:** SUMO has HBEFA-based and PHEMlight emission models, output via the emissions device / edge emissions — [SUMO Emissions models](https://sumo.dlr.de/docs/Models/Emissions.html) (page not fetched in this session).
- **Real-world multi-criteria precedent:** Ghent and Barcelona evaluations reported traffic, air quality, noise, safety, business and health together — [T&E](https://www.transportenvironment.org/discover/how-belgian-city-cutting-rush-hour-traffic/); [BMC Public Health 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11831821/).

### Inferences
- Note the PET caveat: package 0b made 244 false crossings unregulated, which is right, but PET will not be computed there; use TTC/DRAC.
- Suggested scorecard per scenario: total time loss (veh·h), mean waiting per trip, teleports, CO2 and NOx (kg), number of TTC<3 s conflicts in the centre, and change by district (equity: e.g. Aradul Nou, Micălaca, Grădiște vs centre). Truck share matters for NOx.

### Gaps
- Emission class defaults per SUMO version not checked; confirm which class `trafficlab:1.29` uses.

## 6. Recommended next 3–5 methods for Arad's SUMO model (concrete steps)

### Takeaway
Best value-for-effort, in order: (1) Webster retime + actuated/delay_based signals city-wide, (2) corridor coordination (green wave) on the main axes, (3) a Braess/closure search plus Ghent-style sector filters with evaporation ranges, (4) demand-management sensitivity (mode-shift / P+R scaling), (5) a light calibration with routeSampler + GEH. Max-pressure / SUMO-RL is optional academic add-on.

### Cited Findings
- Real-world evidence base for the ranking: retiming B/C ~17–62:1 and -14% to -25% delay — [USDOT ITS](https://www.itskrs.its.dot.gov/its/benecost.nsf/ID/3a0297fdbcf6a9ce8525725a0055b29a); adaptive -8% to -28% delay — [USDOT ITS KRS](https://itskrs.its.dot.gov/2014-b00921), [Surtrac](https://www.itskrs.its.dot.gov/2013-b00820); circulation plans -12% peak traffic — [T&E](https://www.transportenvironment.org/discover/how-belgian-city-cutting-rush-hour-traffic/); LTN boundary roads roughly unchanged — [LSHTM](https://researchonline.lshtm.ac.uk/id/eprint/4676732); pricing ~-20% — [Eliasson 2009](https://econpapers.repec.org/RePEc:eee:transa:v:43:y:2009:i:3:p:240-250); tool support — [SUMO tls tools](https://sumo.dlr.de/docs/Tools/tls.html), [routeSampler](https://sumo.dlr.de/docs/Tools/Turns.html).

### Inferences (concrete steps; each = new scenario on 0b patches, full runs, 3 seeds)
1. **`nandhni-signals-webster` → `nandhni-signals-actuated-all`:** convert flows to `<vehicle>`+`<route>` (e.g. run once with `--vehroute-output`), run `tlsCycleAdaptation.py -n net -r vehroutes -o webster.add.xml -b <peak start> -R 120`; then a variant converting all signals to `actuated` (and one to `delay_based`) keeping `minDur` ≥ pedestrian crossing time. Compare with the 4-signal actuated test. Measure waiting, time loss, teleports, CO2.
2. **`nandhni-greenwave-corridors`:** choose 2–3 axes (Bd. Revoluției / Calea Aurel Vlaicu, Bd. Decebal–Podul Decebal, Calea Romanilor / DN7); common cycle (`tlsCycleAdaptation.py -u`), then `tlsCoordinator.py` for offsets; or actuated with `coordinated=true` + `earliestEnd/latestEnd`. Check with `tls_analyzeSplit.py` and corridor travel times.
3. **`nandhni-braess-search` + package B scenario 9 (Ghent sectors):** script a loop closing one candidate central link at a time (or converting to one-way), rerouting on, rank by network time loss; then build 3–4 sectors around the centre with filters, run at 0% / proportional / 10% evaporation of sector-crossing trips (decision 19 method).
4. **`nandhni-demand-sensitivity`:** `--scale 0.95 / 0.90 / 0.80` to show how much mode shift (bikes, tram, P+R) Arad would need to remove the 277 teleports; P+R variant trims incoming trips at ring entries.
5. **Calibration (Plan step 6, Better data):** gather ≥10 counts, `routeSampler.py --edgedata-files counts.xml --optimize full --geh-ok 5 --mismatch-output mismatch.xml`, report % counts with GEH<5, rerun key scenarios on calibrated demand.
6. **Optional research add-on:** max-pressure controller via TraCI (choose the phase with largest upstream-minus-downstream queue every 5–10 s) or `sumo-rl` on the central 4–8 signals, compared with actuated. Present clearly as simulation-only, no field track record.

### Gaps
- Real Arad signal plans and cycle times unknown (model uses netconvert defaults); ask Arad's traffic department / PMUD.
- Effort estimate for converting the demand file to route-with-vehicle format not checked in the lab.
