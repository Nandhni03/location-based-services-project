# Multimodal scenario designs: improving car, cycling and walking travel together (for Arad)

Researched 2026-12-16. "Verified" = number read in a primary source or the source's own abstract/official page in this session. "Secondary" = number seen only in a summary or press article. Everything not marked verified needs checking before it goes in the report.

## 1. Demand-side measures that cut vehicle-km or trip lengths (15-minute city, parking, employer plans, school travel, e-bikes, bike-and-ride)

### Takeaway
Demand-side measures that people have actually evaluated give moderate effects: parking price elasticity of about -0.1 to -0.5, workplace travel plans cutting car commuting by roughly 1-13 percentage points, and school streets lowering traffic during school hours without unsafe displacement. E-bikes mostly replace conventional bikes, though for commuting they do replace some car trips. These measures help every mode at once because they take cars off the road before any street is closed.

### Cited Findings
- **Parking price elasticity (meta-analysis of 50 studies):** workplace parking volume elasticity -0.52 from revealed-preference studies (verified, abstract) and -1.07 from stated-preference studies. The authors consider the revealed-preference value more reliable. Lehner and Peer 2019, Transportation Research Part A 121:177-191. — [IDEAS/RePEc](https://ideas.repec.org/a/eee/transa/v121y2019icp177-191.html); [WU repository](https://research.wu.ac.at/en/publications/the-price-elasticity-of-parking-a-meta-analysis-3/)
- **Other parking elasticities:** Concas and Nayak (2012) estimate -0.39. Litman finds that vehicle trips respond to parking price with an elasticity of -0.1 to -0.3. The FHWA review places the range at -0.6 to -0.1 depending on context (secondary, from the FHWA review). — [FHWA Office of Operations, ch.2](https://ops.fhwa.dot.gov/publications/fhwahop23023/ch2.htm)
- **Zurich "historic compromise" (1996):** parking in the city core was capped at the 1990 level of about 7,600 spaces. Every new off-street space must replace a surface space one for one. Parking maximums have applied since 1989. In a 2010 referendum, 55% voted for strict maximums. Since 2019 a 10% reduction is allowed without compensation, which frees about 700 street spaces (secondary, city presentation). Example: Prime Tower (2011) has only 250 spaces. — [Wimmer, City of Zurich presentation (PDF)](https://impacts.org/wp-content/uploads/2019/10/05_Rupert_Wimmer-ZURICH-Parking_Policies_and_Transport_Planning.pdf); [Planetizen](https://www.planetizen.com/node/57998); [City of Zurich 2011 investigation report (German)](https://www.stadt-zuerich.ch/content/dam/misc/de/mitteilungsarchiv/2011/11/111123_historischer_parkplatzkompromiss_untersuchungsbericht.pdf). I found no independent evaluation of how the cap changed traffic.
- **Workplace travel plans:** employers with travel plans averaged a 13 percentage-point drop in car use (Sloman et al. 2010, secondary). Individual employers can double the share of commuting by bus, train, cycling and walking (Cairns, Newson and Davis 2010, Transp. Res. A 44(7):473-494, secondary attribution). The 2004 "Smarter Choices" review gave a lower range at national scale: 1-5% fewer car-driver trips over 10 years. — [Cairns, Newson, Davis 2010 (RePEc)](https://ideas.repec.org/a/eee/transa/v44y2010i7p473-494.html); [Bath & NE Somerset "Soft measures, hard facts" 2011](https://app.bathnes.gov.uk/docs/temp/Planning-Policy/Evidence-Base/Transport/SoftMeasures-HardFactsJanuary2011.pdf); [UCL Smarter Choices](https://discovery-pp.ucl.ac.uk/1224/1/1224.pdf)
- **School streets:**
  - Edinburgh pilot (2016): lower vehicle speeds on the school streets and on nearby streets, and fewer vehicles overall on the streets surveyed (no percentage in the snippet).
  - Sustrans / Road Safety Trust, Birmingham (2022): traffic fell on the school road and on surrounding roads during school-street hours and rose outside those hours. Some traffic moved to nearby streets, but the study found no safety risk that could not be mitigated.
  - Edinburgh Napier literature review (16 studies): no displacement that causes safety problems.
  — [Edinburgh pilot evaluation](https://democracy.edinburgh.gov.uk/Data/Transport%20and%20Environment%20Committee/20160830/Agenda/item_72_-_school_streets_pilot_evaluation.pdf); [Sustrans technical report](https://www.sustrans.org.uk/media/10843/school-streets-and-traffic-displacement-technical-report.pdf); [Napier review](https://napier.ac.uk/-/media/images/news/school-street-closures/school-streets-closure-traffic-displacement-literature-review-final2.ashx)
- **E-bikes:**
  - Kroesen 2017 (Transp. Res. D, Dutch national travel survey): owning an e-bike mainly replaces conventional bicycle use, with smaller effects on car and public transport use.
  - de Haas, Kroesen et al. 2021 (Transportation, longitudinal panel): the main significant substitution is of conventional bike trips, but for commuting e-bikes also replace car trips.
  — [de Haas et al. 2021, doi:10.1007/s11116-021-10195-3](https://link.springer.com/doi/10.1007/s11116-021-10195-3); [Kroesen 2017 (Utrecht repository)](https://dspace.library.uu.nl/bitstream/handle/1874/432167/1-s2.0-S2214140517306564-main.pdf?sequence=1)
- **London LTNs and residents' driving:** low-traffic neighbourhoods in one London borough cut residents' daily driving by about 1.3 km (secondary, LSHTM news). — [LSHTM news 2023](https://www.lshtm.ac.uk/newsevents/news/2023/low-traffic-neighbourhoods-london-borough-cut-daily-driving-among-residents)

### Inferences
- For Arad, parking management is the cheapest lever that helps all modes. A Zurich-style cap plus pricing in the centre, with an elasticity of about -0.3 on car trips to the centre, means a 50% price rise would cut central car trips by roughly 15%. Model this as a 10-15% cut in trips ending in the centre (`--scale` on those trips only), not across the whole city. This lies inside the range of the project's existing `-d85` scenario.
- Workplace plans and school streets justify a 3-5% cut in morning-peak commute and school trips, which matches the 3% cut already used in `nandhni-transit`.
- E-bike evidence does not support big car cuts. Treat e-bikes as making cycling to the centre (2-5 km) feasible from Micălaca, Grădiște and Aradul Nou, not as a large car reduction.

### Gaps
- No verified effect size found for bike-and-ride at tram stops.
- Not verified: Shoup's claim that "about 30% of traffic is cruising for parking" (search did not return his primary source; the claim is contested in later literature).
- No verified primary figure from Cairns, Newson and Davis 2010 itself.
- No evaluated 15-minute-city effect on vehicle-km found in this search (the adjacent research note on 15-minute indices may cover it).

## 2. Network-level designs that help every mode (circulation plans, filtered permeability, signals, roundabouts, transit priority)

### Takeaway
Circulation plans (Groningen 1977, Ghent 2017) and low-traffic neighbourhoods cut traffic inside the treated areas with little systematic displacement onto boundary roads, and cycling and public transport grow. Roundabouts cut injury crashes by about 40%. Zurich's signal priority for trams is a long-running example of giving transit priority without large losses for cars.

### Cited Findings
- **Ghent circulation plan (April 2017).** The centre inside the R40 ring was divided into 6 sectors plus a car-free core; cars move between sectors via the ring.
  - TML's official evaluations (part 1 after one year; part 2 in early 2019) found: the plan meets its objectives; multimodal access improved, especially on foot, by bike and by public transport; car access was "organised differently but broadly similar in quality"; car use fell, public transport use rose and cycling grew strongly; safety and air quality in the centre improved; the economic indicators were positive; and polarisation fell. The TML page gives no numbers.
  - Secondary numbers (Transport & Environment, first year): cyclists +25%, public transport +28%, rush-hour traffic -12%, 40% less car traffic on main cycle routes, more than 4 in 10 cars had been driving straight through the centre before the plan, and air quality 18% better.
  - Hospitality: 20% more new hotel and restaurant businesses and 7% fewer bankruptcies (secondary).
  - Cycling targets: share from 22% to 30% (EU Urban Mobility Observatory, secondary).
  — [TML evaluation page](https://www.tmleuven.be/en/project/circulatieplangent); [Stad Gent](https://stad.gent/en/mobility-ghent/circulation-plan); [T&E](https://www.transportenvironment.org/articles/how-belgian-city-cutting-rush-hour-traffic); [EU Urban Mobility Observatory case](https://urban-mobility-observatory.transport.ec.europa.eu/resources/case-studies/gents-traffic-circulation-plan-belgium_en); [Polis presentation (PDF)](https://www.polisnetwork.eu/wp-content/uploads/2019/09/3evandenbulcke.pdf)
- **Groningen Traffic Circulation Plan (1977):** the inner city was split into 4 sectors using one-way rules and physical barriers. Cars can move between sectors only via the ring road; bikes and buses can cross directly. Example given: a 12-minute car trip became a 2-minute bike trip. Shopkeepers protested at the time, and the plan was criticised for lacking public participation. Today about 61% of trips in the city are made by bike (present-day figure, not a before/after change). I found no verified before/after volume figures. — [Groningen municipality: car-limited traffic plan (PDF)](https://data.groningen.nl/sites/default/files/open-data/trafficplan-carlimited.pdf); [SWOV record](https://swov.nl/nl/publicatie/planning-fundamental-urban-traffic-changes-experiences-groningen-traffic-circulation); [TRID](https://trid.trb.org/View/187413)
- **London LTNs (Thomas and Aldred, Case Studies on Transport Policy, 2023/24, routine monitoring data from 46 schemes):** LTNs significantly reduce motor traffic inside their boundaries and are "only marginally associated with change in traffic volume on boundary roads", with "little indication of systematic displacement" (verified wording via the abstract and university news; percentages not retrieved). A separate 2022 study of 3 Islington LTNs found traffic down 58.2% relative to control sites (secondary, Wikipedia). — [UWE repository record](https://uwe-repository.worktribe.com/output/11457285/changes-in-motor-traffic-in-londons-low-traffic-neighbourhoods-and-boundary-roads); [Westminster news 2023](https://www.westminster.ac.uk/news/dr-rachel-aldred-and-asa-thomas-for-the-guardian-on-how-low-traffic-neighbourhoods-do-not-push-traffic-onto-other-roads); [Verlinghieri et al. 2025 on boundary-road congestion](https://researchonline.lshtm.ac.uk/id/eprint/4676915/1/Verlinghieri-etal-2025-Can-mixed-methods-help.pdf)
- **Roundabouts:**
  - Elvik 2017 meta-analysis (Accident Analysis & Prevention; 44 studies, 154 estimates): converting a junction to a roundabout cuts fatal accidents by about 65% and injury accidents by about 40% (verified, abstract). The FHWA CMF Clearinghouse lists an injury CMF of 0.56.
  - Earlier review of non-US studies (28 studies): 30-50% fewer injury accidents. The gain is smaller where the junction was previously signalised than where it was yield-controlled (uncertain).
  — [TØI repository, Elvik 2017](https://toi.brage.unit.no/toi-xmlui/handle/11250/2603684); [FHWA CMF Clearinghouse](https://cmfclearinghouse.fhwa.dot.gov/study_detail.php?stid=510); [Non-US review (UHasselt)](https://documentserver.uhasselt.be/bitstream/1942/8261/1/effects.pdf)
- **Zurich transit priority:**
  - Comprehensive public transport priority at signals since the 1970s. Nash's implementation paper says the signal system gives transit priority "without significantly affecting private vehicle traffic" by adjusting timing and phasing. Nash, Corman and Sauter-Servaes (2020) find priority still effective but recommend broader programmes.
  - ETH (STRC 2015, macroscopic fundamental diagram study): with very short transit headways, some intersections get blocked.
  - Modal share: about 65% of in-city commuters use public transport and 17% use cars (secondary, Wikipedia).
  — [Nash et al. 2020 (ZHAW)](https://digitalcollection.zhaw.ch/bitstream/11475/20264/2/2020_Nash-etal_Zurich-Transit-Priority_TRA-Paper.pdf); [US DOT report on Zurich transit priority](https://rosap.ntl.bts.gov/view/dot/14798); [ETH research collection](https://www.research-collection.ethz.ch/server/api/core/bitstreams/ccf14193-c92e-4134-a8ef-7ef2973c9184/content); [Zurich model (Wikipedia)](https://en.wikipedia.org/wiki/Zurich_model)

### Inferences
- Arad's existing `nandhni-pb-sectors` (13 Ghent-style filter edges) and `nandhni-final` already copy the Ghent/Groningen logic. Two things are missing, and both are what make these plans good for drivers too:
  - (a) The ring must carry the diverted traffic. In Arad that means the Centura Est × DJ682 and Centura Nord × Calea Zimandului junctions (decision 35), so the 7-junction `nandhni-plan` is the right pairing.
  - (b) Bikes and trams must be able to cross the filters directly. The SUMO model has no bikes, so the cycling gain has to come from the accessibility analysis (bike shortest paths through the filters vs car paths around them, as in the Groningen 12-minute vs 2-minute example).
- Roundabouts at the ring junctions can be argued on safety (-40% injury crashes) and are not only a capacity measure. In SUMO this means testing roundabout vs adaptive signal at each ring junction and comparing waiting time.
- Tram priority (`nandhni-transit`) has Zurich precedent. The ETH caveat means: check cross-street queues at junctions where trams run very frequently.

### Gaps
- Primary TML numbers for Ghent: the Dutch reports exist as downloads on the TML page but were not read.
- Copenhagen "green wave" for bikes: no verified effect size found in this session.
- No verified percentages from Thomas and Aldred (the full text returned 403).
- No verified evidence comparing roundabouts with signals on capacity (as opposed to safety).

## 3. Modelling mode shift and induced or evaporated demand in or alongside SUMO

### Takeaway
SUMO has no built-in mode choice. The usual practice is to set demand outside SUMO (scale trips with elasticities or an evaporation rate), then rebalance routes with dynamic user assignment (`duaIterate`) and calibrate against counts (`routeSampler`, Cadyts). For capacity cuts, evaluated schemes give an evaporation rate to use as the scaling factor.

### Cited Findings
- **Traffic evaporation (Cairns, Hass-Klau and Goodwin 1998, about 100 cases worldwide):** after a capacity reduction, total traffic fell on average by 25% of the traffic that had used the affected road or area (mean). Goodwin's 2016 recap says the median, which reduces the effect of a few extreme cases, was 14-16%. In 7 cases overall traffic rose; in 2 cases the fall was larger than all the traffic originally on the treated roads. A later review of more than 70 cases in 11 countries is reported to give a median of 10.6% (blog, unverified). — [TransportXtra, Goodwin recap](https://www.transportxtra.com/publications/transit/news/48672/-disappearing-traffic--the-report-that-didn-t-quite-disappear); [TravelWest evidence note](https://travelwest.info/essential-evidence/no-5-impact-of-highway-traffic-capacity-reductions/); [Bike Shed blog (unverified review)](https://buttondown.com/bikeshed/archive/traffic-evaporation-and-the-models-that-cant-see/)
- **SUMO dynamic user assignment:**
  - `duaIterate` iterates towards an approximate dynamic user equilibrium, using the Gawron or logit algorithm for route choice.
  - Convergence is hard to predict and logit may oscillate.
  - Traffic can be ramped up over the first iterations (`--inc-start`, `--inc-base`, `--inc-max`, `--incrementation`) to avoid jammed early iterations.
  - `marouter` gives a good starting solution.
  — [SUMO docs: Dynamic User Assignment](https://sumo.dlr.de/docs/Demand/Dynamic_User_Assignment.html)
- **Cadyts calibration:** Cadyts scales demand by cloning trips, and a large factor can distort the O-D matrix. On the mailing list, a practitioner reports that two rounds of `routeSampler` + `duaIterate` were enough to reach equilibrium routes matching counts while keeping most of the original matrix. — [SUMO wiki: Cadyts](https://sumo.dlr.de/wiki/Contributed/Cadyts); [sumo-user list](https://www.eclipse.org/lists/sumo-user/msg14923.html)
- **TUM multimodal demand poster:** an existing multimodal demand generator for SUMO states that its mode-specific demand is not yet calibrated or validated. This shows that mode choice in SUMO is still immature. — [SUMO poster 11](https://sumo.dlr.de/poster/poster-11.pdf)

### Inferences
- A defensible recipe for Arad:
  1. Car demand per scenario = baseline × (1 − evaporation). Use about 10-15% (median range) of the traffic on closed or filtered edges for closures; this is consistent with decision 19. Use parking or transit elasticities for pricing and service changes.
  2. Rerun `duaIterate` so routes re-equilibrate, rather than using fixed routes.
  3. Report a sensitivity band: 0% (no evaporation), the median (~15%) and the mean (25%). This shows the plan does not depend on optimistic evaporation.
- A simple mode-choice logit for the cycling and walking side can run outside SUMO on the accessibility network:
  - utility = −β·time, with β ≈ 0.1/min and walking/cycling/car times from the OSM and Valhalla graphs;
  - share shifted = change in logit probability;
  - the resulting car-trip cut goes back into SUMO as a scaling factor.
  This is a standard textbook form; the parameters here are illustrative, not taken from a cited source.
- Validation: the project already has `pmud_route_check.py` (model vs PMUD routes). Add a GEH or count comparison if any Arad counts exist.

### Gaps
- No found study that validates SUMO-based evaporation against a real closure.
- No published SUMO mode-choice validation for a city of Arad's size.

## 4. What does not work: road widening, induced demand, new road bridges

### Takeaway
Duranton and Turner's "fundamental law" says vehicle-km rise roughly one for one with major road capacity in US cities, so new urban road capacity does not reduce congestion in the long run. This argues against "more lanes or another central car bridge" as Arad's answer, and for managing demand and allocating space on the existing crossings.

### Cited Findings
- **Duranton and Turner 2011, AER 101(6):2616-2652, doi:10.1257/aer.101.6.2616:**
  - vehicle-km rise one for one with interstate highway lane-km in US metro areas (verified, paper);
  - the law also holds for other major urban roads: "adding road capacity will not alleviate congestion on any sort of major urban road";
  - the elasticity of about 1.03 is reported in a 2021 AEA presentation (secondary).
  — [Brown University copy of the AER paper](https://economics.brown.edu/sites/g/files/dprerj726/files/news/Duranton_Turner_AER_2011.pdf); [NBER working paper w15376](https://www.nber.org/papers/w15376.pdf); [AEA 2021 slides](https://aeaweb.org/conference/2021/preliminary/powerpoint/FsrQ4SH2)
- **Later work:** the elasticity falls with initial traffic, and some newer US estimates are below 1 (secondary, from the same AEA slides). SACTRA (1994) found that capacity increases on congested roads induce extra motorised traffic. — [AEA 2021 slides](https://aeaweb.org/conference/2021/preliminary/powerpoint/FsrQ4SH2); [TravelWest note](https://travelwest.info/essential-evidence/no-5-impact-of-highway-traffic-capacity-reductions/)

### Inferences
- In Arad, the ring-junction upgrades in `nandhni-plan` are justified because they *allocate* the existing ring (East Ring Road and its bridge) to through and diverted traffic, not because they add capacity to the centre. In the report, frame them as bottleneck fixes on the bypass alongside demand restraint in the centre.
- The SUMO runs use fixed demand, so they cannot show induced demand. State this as a limitation: any car-time gain from junction capacity is an upper bound in the short run.

### Gaps
- No European estimate of induced demand for mid-sized cities was found in this session.
- No found evaluation of a new road bridge in a city of comparable size.

## 5. River cities with few crossings: bridge roles, pedestrian and cycle bridges, riverside routes

### Takeaway
Copenhagen's walking and cycling bridges carry 18,000-23,000 cyclists per weekday, far above their forecasts. This is strong evidence that a dedicated walking/cycling crossing of a river barrier creates large demand. For Arad, this argues for giving the two old central bridges (Podul Traian, Podul Decebal) clear roles (transit, bikes and walking vs cars) and for a walking/cycling link on the Mureș.

### Cited Findings
- **Copenhagen bridges:**
  - Inderhavnsbroen: 18,300 cyclists per weekday (both directions, September 2022 count) and a peak hour of 2,353 (verified, municipal reply January 2025).
  - Second bridge, probably Bryggebroen (3.3 m cycle track): 23,300 cyclists per weekday and 3,326 in the peak hour (September 2023). The table row is not explicitly labelled.
  - Forecast vs use: the city had expected 3,000-7,000 cyclists a day on Inderhavnsbroen; in 2016 about 11,000 crossed every weekday.
  — [Københavns Kommune reply on cycle bridge capacity, Jan 2025 (PDF)](https://kk.dk/sites/default/files/2025-01/13.01.25%20-%20svar%20til%20Christopher%20R%C3%B8hl%20%28B%29%20om%20Opdaterede%20data%20for%20kapacitet%20p%C3%A5%20cykelbroer.pdf); [Copenhagen Post 2016](https://cphpost.dk/2016-08-26/news/tourists-and-citizens-flocking-across-new-city-bridge); [Inderhavnsbroen (Wikipedia)](https://en.wikipedia.org/wiki/Inderhavnsbroen)
- **Bridge-closure evaporation:** the Cairns/Goodwin evaporation evidence above includes bridge closures in its case set. It is the best general basis for estimating what happens when car capacity on a central bridge is cut. — [TransportXtra](https://www.transportxtra.com/publications/transit/news/48672/-disappearing-traffic--the-report-that-didn-t-quite-disappear)

### Inferences
- Arad already tested Podul Traian as transit-only (`nandhni-pb-traian`: centre −66% vs today) with car traffic moving to Podul Decebal and the East Ring Road bridge. This matches the bridge-role allocation idea: one central bridge for trams, bikes and walking, one for cars, and through traffic on the ring bridge.
- In the accessibility analysis, model a new walking/cycling crossing (or the converted Traian) by adding the link to the walk/bike graph and measuring the change in 15-minute coverage for south-bank homes (Aradul Nou, Sânnicolau Mic). Copenhagen's 2-3× over-forecast suggests treating the demand estimate as a lower bound.
- A Mureș riverside spine (package C5), connected to the crossings and to the Lunca Mureșului forest route, fits this river-city pattern.

### Gaps
- Basel's bridge role allocation: no source retrieved in this session.
- Car counts before and after on adjacent Copenhagen car bridges: not found.
- Riverside route usage data (for example Lyon Rives de Saône or Seville): not searched.
