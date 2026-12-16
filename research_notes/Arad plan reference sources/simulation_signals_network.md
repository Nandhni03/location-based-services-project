# Reference sources: traffic simulation, signal control, network design and ring roads (Arad SUMO project)

Researched 2026-12-16. Status labels: **Verified** = citation details confirmed on a publisher, repository or index page during this session; **Partly verified** = core details confirmed, some detail (exact wording, page) not; **Unverified** = from prior knowledge, check before citing.

## SUMO: canonical citation, car-following model and the features we use

### Takeaway
Cite Lopez et al. (2018) for SUMO itself and Krauss (1998) for its default car-following model; cite the official SUMO documentation pages for actuated lights, gtfs2pt, rerouting and teleporting, with access date. Our "adaptive lights" are SUMO's gap-based `actuated` controllers, and our teleport counts are SUMO's 300 s grid-lock rule.

### Cited Findings
- **Lopez, P. A., Behrisch, M., Bieker-Walz, L., Erdmann, J., Flötteröd, Y.-P., Hilbrich, R., Lücken, L., Rummel, J., Wagner, P., Wießner, E. (2018). "Microscopic Traffic Simulation using SUMO." *21st IEEE International Conference on Intelligent Transportation Systems (ITSC)*, Maui, pp. 2575–2582. DOI 10.1109/ITSC.2018.8569938.** Verified. The SUMO team asks for this citation; some databases list the proceedings year as 2019. Supports: all simulation results. — [DLR elib](https://elib.dlr.de/124092/); [dblp](https://dblp.dagstuhl.de/rec/conf/itsc/LopezBBEFHLRWW18.html); [SUMO "Citing SUMO"](https://sumo.dlr.de/wiki/Publications)
- **Krauß, S. (1998). *Microscopic Modeling of Traffic Flow: Investigation of Collision Free Vehicle Dynamics*. PhD thesis, University of Cologne; DLR-Forschungsbericht 98-08, 115 pp.** Verified. The model rests on the assumption that vehicles move without colliding and "proves to be in good agreement with empirical data." Supports: the default car-following model behind every SUMO vehicle in our runs. — [DLR elib](https://elib.dlr.de/8380/); [TU Berlin bib entry](https://www.tkn.tu-berlin.de/bib/krauss1998microscopic/)
- **SUMO documentation, "Traffic Lights" (Simulation/Traffic_Lights).** Verified. "By default, all traffic lights are generated with a fixed cycle and a cycle time of 90s." `type="actuated"` extends a green phase while vehicles keep arriving and switches on a gap; defaults max-gap 3.0 s, detector-gap 2.0 s, passing-time 2.0 s; generated actuated greens vary between 5 s and 50 s (`--tls.min-dur`, `--tls.max-dur`); `delay_based` uses accumulated time loss (minTimeLoss 1 s) from E2 detectors. Conversion: `netconvert --tls.rebuild --tls.default-type actuated`. Supports: our 46 "adaptive" lights (packages pa-signals, p0b-allsignals, pa-alllights); also means our baseline lights are fixed 90 s cycles unless the source network says otherwise. — [SUMO docs](https://sumo.dlr.de/docs/Simulation/Traffic_Lights.html)
- **SUMO documentation, "Why Vehicles are teleporting."** Verified. Causes: a vehicle "stood too long in front of an intersection", collided with its leader, or is performing a jump; default `--time-to-teleport` is 300 s; a vehicle can teleport more than once; fcd-output does not record vehicles while teleporting. Supports: interpretation of the 277 teleports in the full baseline as a grid-lock symptom, not real behaviour. — [SUMO docs](https://sumo.dlr.de/docs/Simulation/Why_Vehicles_are_teleporting.html)
- **SUMO documentation, "GTFS" tutorial (gtfs2pt.py).** Verified. Maps a GTFS feed onto a SUMO network for one chosen date (`--date YYYYMMDD`), `--modes` (bus, tram, ...), `--osm-routes`, `--repair`, and `--stops` (recommended: map GTFS stops to OSM stops; import the net with `--ptstop-output --ptline-output`). Outputs vtypes, stops/routes and vehicles files loaded as additional files. Supports: the planned baseline_with_trams / simulated trams and buses task (Arad's tram network). — [SUMO docs](https://sumo.dlr.de/docs/Tutorials/GTFS.html)
- **SUMO documentation, "Automatic Routing" (device.rerouting).** Verified. `--device.rerouting.probability` default effectively 0; `--device.rerouting.period` default 0 (no en-route rerouting, only before insertion with pre-period 60 s); adaptation-interval default 1 s; adaptation-steps 180 (moving average). Points to Dynamic User Assignment (duaIterate) for iterative equilibrium. Supports: the method section must state whether drivers reroute around closures (it decides whether traffic shifts to parallel streets in the model). — [SUMO docs](https://sumo.dlr.de/docs/Demand/Automatic_Routing.html)

### Inferences
- Because SUMO's default lights are fixed 90 s cycles, part of our "−37% central waiting from adaptive lights" may reflect a poorly timed baseline; FHWA warns the same about field ASCT results (see signal section). Say so in the report.
- If rerouting is off in the lab scenarios, closures cannot divert traffic en route, which inflates jams near closures; check the lab config before quoting.

### Gaps
- duaIterate page and the SUMO "Dynamic User Assignment" page not fetched this session.

## Traffic flow theory and transport modelling textbooks

### Takeaway
Treiber & Kesting is the standard textbook for car-following and simulation; Ortúzar & Willumsen is the standard for four-step demand modelling, mode choice, elasticities and calibration.

### Cited Findings
- **Treiber, M., Kesting, A. (2013). *Traffic Flow Dynamics: Data, Models and Simulation*. Springer, Berlin/Heidelberg. XIV + 506 pp. DOI 10.1007/978-3-642-32460-4. ISBN 978-3-642-32459-8 (hb).** Verified (eBook out 10 Oct 2012, copyright 2013). A 2nd edition (2025) adds pedestrian dynamics, mixed traffic, dynamic navigation and routing oscillations. Supports: car-following models, capacity drop, why congestion spreads. — [SpringerLink](https://link.springer.com/book/10.1007%2F978-3-642-32460-4); [2025 edition](https://link.springer.com/978-3-031-93924-2)
- **Ortúzar, J. de D., Willumsen, L. G. (2024). *Modelling Transport*, 5th ed. Wiley, Chichester. ISBN 978-1-119-28235-8.** Verified (published 29 April 2024; 4th ed. 2011, ISBN 978-0-470-76039-0). Supports: four-step model, mode choice, elasticities, calibration/validation, GEH. — [Booktopia listing](https://booktopia.com.au/modelling-transport-juan-de-dios-ort-zar/book/9781119282358.html); [Wiley 4th ed.](https://gov.wiley.com/WileyCDA/WileyTitle/productCd-0470760397,descCd-authorInfo.html)

### Inferences
- Our model lacks a mode-choice step (cars and trucks only, demand copied from Timișoara), so mode shift to trams/buses must be an assumption (elasticity-based scenario), cited to Ortúzar & Willumsen.

### Gaps
- No specific elasticity numbers retrieved from Ortúzar & Willumsen this session (book is paywalled).

## Signal control: theory, manuals, and evidence for adaptive control and transit signal priority

### Takeaway
Webster gives the theory of optimal cycle length; the Signal Timing Manual 2nd ed. (NCHRP 812) is the current practice manual; field evidence says adaptive control cuts delay by roughly 0–28% (more against outdated timings) and transit signal priority cuts bus travel time by about 2–18% (typical 8–12%).

### Cited Findings
- **Webster, F. V. (1958). *Traffic Signal Settings*. Road Research Technical Paper No. 39, Road Research Laboratory, HMSO, London.** Partly verified (cited via secondary sources; one 1976 chapter cites an HMSO reprint dated 1961). Optimum cycle C₀ = (1.5L + 5)/(1 − Y), L = total lost time, Y = sum of critical flow ratios; formula unsuitable near/over saturation because C₀ → ∞ as Y → 1. Supports: why a fixed 90 s cycle is suboptimal and why oversaturated junctions need other treatment. — [U. Idaho signal timing lab manual](https://www.webpages.uidaho.edu/niatt_labmanual/Chapters/signaltimingdesign/theoryandconcepts/CycleLengthDetermination.htm); [TRID: optimal cycle-length formulas](https://trid.trb.org/View/1392642)
- **Urbanik, T., Tanaka, A., Lozner, B., et al. (2015). *Signal Timing Manual – Second Edition*. NCHRP Report 812. Transportation Research Board, Washington, DC. DOI 10.17226/22097. ISBN 978-0-309-30888-5.** Verified. Expands the 2008 FHWA *Traffic Signal Timing Manual* (FHWA-HOP-08-024, now archived and replaced by this); adds adaptive signal control, preferential (transit) treatments, oversaturated timing. Free from NAP. Note: the "FHWA Traffic Signal Timing Manual 2nd ed. 2015" in the brief is actually NCHRP 812. — [NAP 22097](https://www.nap.edu/catalog/22097); [TRB blurb](https://www.trb.org/Main/Blurbs/173121.aspx); [FHWA 2008 edition (archived)](https://ops.fhwa.dot.gov/publications/fhwahop08024/doc_page.htm)
- **FHWA (2013). *Measures of Effectiveness and Validation Guidance for Adaptive Signal Control Technologies*, FHWA-HOP-13-031.** Partly verified (via search excerpt of chapter pages). Field-study table: SCOOT delay −28% to −2%, travel time −29% to −5%; SCATS delay −19% to +3%, travel time −20% to 0%. Warns that very large reported gains compared ASCT against poorly configured or outdated timings, and that percentages amplify small differences. — [FHWA ch. 3](https://ops.fhwa.dot.gov/publications/fhwahop13031/chap3.htm); [ch. 8](https://ops.fhwa.dot.gov/publications/fhwahop13031/chap8.htm)
- **FHWA Every Day Counts, Adaptive Signal Control Technology.** Partly verified (search excerpt). "On average ASCT improves travel time by more than 10 percent"; with particularly outdated timing, 50% or more. — [FHWA EDC](https://www.fhwa.dot.gov/innovation/everydaycounts/edc-1/asct.cfm)
- **USDOT ITS JPO Knowledge Resources (benefits database).** Partly verified. Toronto SCOOT: −8% travel time, −22% stops, −17% delay; five US ASCT deployments: delay −19% to −44%. — [ITS KRS 2014-B00921](https://itskrs.its.dot.gov/2014-b00921); [ITS KRS 2007-B00385](https://www.itskrs.its.dot.gov/2007-b00385)
- **Kittelson & Associates et al. (2007). *Bus Rapid Transit Practitioner's Guide*. TCRP Report 118. Transportation Research Board. DOI 10.17226/23172.** Verified as citation. Figures for TSP via ITS JPO summaries: bus running-time savings ~2–18%; one European study −6.1% bus travel time; Chicago Cermak Road −7.5%; Seattle −57% average signal delay for prioritised buses, −35% travel-time variability, cross traffic largely unaffected; effects on general traffic "inconclusive". — [NAP 23172](https://nap.nationalacademies.org/catalog/23172/bus-rapid-transit-practitioners-guide); [ITS KRS TCRP 118 summary](https://www.itskrs.its.dot.gov/its/benecost.nsf/ID/8cf97f73fbb6239485257364004c889a); [ITS KRS 2009-B00613](https://www.itskrs.its.dot.gov/2009-b00613)
- **TCRP Synthesis 83 / *Transit Signal Priority: Current State of the Practice* (TRB).** Partly verified (via summary): North American TSP travel-time savings 2–18%, typically 8–12%. — [TRB blurb](https://www.trb.org/Main/Blurbs/180680.aspx)

### Inferences
- Our simulated −37/−38% central waiting from adaptive lights is at or above the top of the field range (SCOOT up to −28% delay); report it as an upper bound against an untuned fixed 90 s baseline, consistent with FHWA's caveat.
- For trams/buses in SUMO, a TSP scenario could quote 8–12% bus travel-time savings as the field benchmark to sanity-check model output.

### Gaps
- Webster 1958 original not accessed; year/printing discrepancy (1958 vs 1961 HMSO) unresolved.
- No European (e.g. Romanian or EU) adaptive-signal evaluation found in this session.

## Network design, induced demand, Braess, Downs–Thomson, ring roads and bypasses, junction type

### Takeaway
Adding road capacity is largely self-defeating in congested cities (traffic grows ~1:1 with lane-km; Downs–Thomson/Mogridge; Braess shows extra links can worsen everyone's travel). Bypasses remove through-traffic from the places they bypass very effectively, but evidence of a single pooled "% central traffic reduction" is lacking. Roundabouts replacing signals cut injury crashes ~74–80%.

### Cited Findings
- **Duranton, G., Turner, M. A. (2011). "The Fundamental Law of Road Congestion: Evidence from US Cities." *American Economic Review* 101(6): 2616–2652. DOI 10.1257/aer.101.6.2616.** Verified. Vehicle-km travelled rises one-for-one with interstate lane-km in metro areas; new traffic comes from more driving by residents, commercial traffic and migration; little diversion from other roads; "no evidence that the provision of public transportation affects VKT"; "increased provision of roads or public transit is unlikely to relieve congestion" (without pricing). — [EconPapers](https://econpapers.repec.org/RePEc:aea:aecrev:v:101:y:2011:i:6:p:2616-52); [author PDF](https://economics.brown.edu/sites/g/files/dprerj726/files/news/Duranton_Turner_AER_2011.pdf); [NBER w15376](https://www.nber.org/papers/w15376)
- **Braess, D. (1968). "Über ein Paradoxon aus der Verkehrsplanung." *Unternehmensforschung* 12: 258–268. English: Braess, D., Nagurney, A., Wakolbinger, T. (2005). "On a Paradox of Traffic Planning." *Transportation Science* 39(4): 446–450. DOI 10.1287/trsc.1050.0127 (preface by Nagurney & Boyce, pp. 443–445, DOI 10.1287/trsc.1050.0126).** Verified (citation and pages; the translation DOI suffix .0127 inferred from the preface's .0126, confirm). Adding a link can increase everyone's equilibrium travel time; conversely closing a street can leave travel no worse. Supports: pedestrianisation/closures (Lazăr square, Revoluției) not necessarily degrading traffic. — [RePEc pp. 446–450](https://ideas.repec.org/a/inm/ortrsc/v39y2005i4p446-450.html); [INFORMS preface](https://pubsonline.informs.org/doi/abs/10.1287/trsc.1050.0126); [UMass translation page](https://supernet.isenberg.umass.edu/articles/braesstranslation.html)
- **Mogridge, M. J. H. (1997). "The self-defeating nature of urban road capacity policy: a review of theories, disputes and available evidence." *Transport Policy* 4(1): 5–23.** Verified (citation). Argues that adding road capacity under congestion can make congestion worse (Downs–Thomson / Lewis–Mogridge): car speed equilibrates with public-transport door-to-door speed, so improving transit is what speeds up the whole system. Supports: our "fix with transit, not by moving congestion to another street" argument. — [EconPapers](https://econpapers.repec.org/RePEc:eee:trapol:v:4:y:1997:i:1:p:5-23); [TRID](https://trid.trb.org/View/1165994)
- **Highways England / National Highways Post Opening Project Evaluation (POPE).** Partly verified (search excerpts). A590 High and Low Newton bypass, five years after: −97% traffic on the old route through the villages. 2015 meta-analysis: bypass schemes show the greatest journey-time reliability gains. 2019 insight paper: of 76 scheme appraisals, 24% observed to induce traffic. Supports: Centura (ring road) completion and the truck ban on the centre (package 0b) as through-traffic removal. — [POPE A590](https://www.gov.uk/government/publications/pope-of-major-schemes-a590-high-and-low-newton-bypass); [POPE meta 2015 summary](https://assets.publishing.service.gov.uk/media/5a7fff2740f0b62302690e3e/POPE___Meta_2015___summary___final.pdf); [POPE insight 2019](https://assets.publishing.service.gov.uk/media/5c791636e5274a0ecbe9a23b/POPE_Meta_Insight_Paper_2019.pdf)
- **Persaud, B. N., Retting, R. A., Gårder, P. E., Lord, D. (2001). "Safety Effect of Roundabout Conversions in the United States: Empirical Bayes Observational Before-After Study." *Transportation Research Record* 1751: 1–8. DOI 10.3141/1751-01.** Verified. 23 intersections: −40% all crashes, −80% injury crashes, ~−90% fatal/incapacitating. FHWA CMF Clearinghouse for urban signal→roundabout: CMF 0.26 injury (−74%), 0.65 all crashes (−35%). Supports: ring-road junctions (scenario 2, Fântânele/Zimandu) and any roundabout proposal. — [SAGE](https://journals.sagepub.com/doi/10.3141/1751-01); [TRID](https://trid.trb.org/View/694939); [CMF Clearinghouse](https://cmfclearinghouse.fhwa.dot.gov/study_detail.php?stid=46)
- **Transportation Research Board (2022). *Highway Capacity Manual, 7th Edition: A Guide for Multimodal Mobility Analysis*. Washington, DC. (NCHRP Project 07-26 lineage).** Unverified this session (from prior knowledge). Supports: capacity of signalised junctions vs roundabouts, level of service.

### Inferences
- Duranton & Turner also found transit does not reduce VKT by itself; the Mogridge argument and our transit scenarios therefore need demand management (Traian transit-only, Zone 30, parking) alongside, not instead of, more transit. State this tension honestly.
- The −97% bypass figure is a village on a trunk road; for Arad, quote it only as "bypasses can remove nearly all through traffic from the bypassed street", not as a city-wide number.

### Gaps
- No pooled peer-reviewed estimate of central-area traffic reduction from ring roads in mid-sized European cities found.
- HCM 7th edition details (year, DOI) not verified online.

## Model calibration and validation guidance (GEH)

### Takeaway
The standard acceptance test is GEH < 5 on hourly link flows for at least 85% of counted links (UK DMRB/TAG lineage; used across tools). We cannot pass it without Arad counts, because demand is copied from Timișoara; this must be stated as a limitation.

### Cited Findings
- GEH = sqrt(2(M−C)²/(M+C)) on hourly flows; GEH < 5 = good fit, 5–10 investigate, > 10 unacceptable; apply only to hourly (or hourly-equivalent) flows. — [Aimsun manual: calibration and validation theory](https://docs.aimsun.com/next/22.0.1/UsersManual/CalibrationAndValidationTheory.html)
- "According to DMRB, 85% of the volumes in a traffic model should have a GEH less than 5.0." Partly verified (secondary: Wikipedia citing DMRB). — [Wikipedia: GEH statistic](https://en.wikipedia.org/wiki/GEH_statistic)
- **UK Department for Transport, *TAG Unit M3.1: Highway Assignment Modelling*.** Unverified wording: the >85% of links GEH < 5 criterion is commonly attributed to it; the document itself was not retrieved. Local UK model validation reports apply "TAG criteria for link flow validation." — [North Yorkshire SDSTM validation report](https://www.northyorks.gov.uk/sites/default/files/2024-04/SDSTM%202023%20Present%20year%20validation%20-%20accessible.pdf)

### Inferences
- If teammates' data or the PMUD include traffic counts for Arad, computing GEH on even a handful of links would be the single strongest credibility gain for the model.

### Gaps
- TAG M3.1 text not fetched; confirm table number and wording on GOV.UK before citing.

## Run-to-run variability and number of seeds

### Takeaway
FHWA guidance: run each alternative with several random seeds (start with about 4, then compute the required number for 95% confidence); 5–10 runs is typical practice. Our multi-seed, street-by-street consistency rule aligns with this.

### Cited Findings
- **Wunderlich, K., Vasudevan, M., Wang, P. (2019). *Traffic Analysis Toolbox Volume III: Guidelines for Applying Traffic Microsimulation Modeling Software, 2019 Update to the 2004 Version*. FHWA-HOP-18-036. FHWA, Washington, DC.** Partly verified (report and chapters confirmed; author list from prior knowledge). Run each model sub-variant four times with different seeds to gauge variability, then run the number of replications given by the minimum-repetitions equation (mean, standard deviation, tolerance, 95% confidence). — [FHWA ch. 6](https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm); [introduction](https://ops.fhwa.dot.gov/publications/fhwahop18036/introduction.htm)
- **Dowling, R., Skabardonis, A., Alexiadis, V. (2004). *Traffic Analysis Toolbox Volume III* (original), FHWA-HRT-04-040.** Partly verified (appendix B on run counts exists online; authors from prior knowledge). — [FHWA TAT Vol III app. B](https://ops.fhwa.dot.gov/trafficanalysistools/tat_vol3/sectapp_b.htm)
- FHWA-HRT-13-026 suggests running models 5–10 times with different seeds during calibration. — [FHWA 13-026](https://www.fhwa.dot.gov/publications/research/operations/13026/007.cfm)
- TxDOT practice (not FHWA): minimum 10 runs, cap 25. — [TxDOT manual 13.7.2](https://www.txdot.gov/manuals/des/tsp/chapter-13-microsimulation-analysis/13-7-alternatives-analysis/13-7-2-number-of-simulation-runs.html)

### Inferences
- If the lab runs 3 seeds per scenario, report that as below FHWA's starting point of 4 and present results as "consistent across seeds" rather than with confidence intervals, or add a seed.

### Gaps
- Exact form of FHWA's minimum-repetitions equation not retrieved (standard form: N = (t·s/ε)², check appendix).
