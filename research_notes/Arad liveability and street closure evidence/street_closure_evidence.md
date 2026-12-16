# Evidence for and against closing or restricting streets to cars (LTNs, superblocks, Ghent, pedestrianisation, school streets, car-free bridges)

Compiled 2026-12-16 for the Arad 15-minute-city project (Plan step 3/4 support). Verification key used throughout:
- **[V-page]** = number read on the source page itself (abstract/record/press page fetched).
- **[V-snippet]** = number seen in a search-result summary of the source's abstract, not fetched in full.
- **[UNVERIFIED]** = from general knowledge / secondary reporting; check before putting on a slide.

---

## 1. Traffic evaporation ("disappearing traffic")

### Takeaway
Removing road capacity usually makes part of the traffic disappear from the network rather than all of it moving elsewhere; the classic UK/European case-study review is the core evidence, but it is a collection of case studies (no control groups), and the headline median figure could not be verified on the source page in this session.

### Cited Findings
- Cairns, Atkins & Goodwin (2002), "Disappearing traffic? The story so far", Proceedings of the ICE – Municipal Engineer 151(1), 13–22. Adds 14 new cases to the 49 in the 1998 study (about 60 cases in total). Explanations for the disappearing traffic came from a survey of transport planners' opinions (mode shift, fewer trips, changing destination) **[V-snippet]** — [UWE repository record](https://uwe-repository.worktribe.com/output/1080241/disappearing-traffic-the-story-so-far); [TRID record](https://trid.trb.org/view/720020)
- Headline figure commonly quoted: median overall traffic reduction of about 11% across the affected area (treated road plus alternative routes), with a very wide range (some cases showed increases, others reductions of more than 25%) **[UNVERIFIED: the full PDF (NACTO mirror) returned HTTP 403; check the paper's table before citing]** — [NACTO-hosted PDF](https://nacto.org/docs/usdg/disappearing_traffic_cairns.pdf)
- A later critique says the reasons for disappearance "must be regarded as tentative", and the paper itself ends by asking researchers to explore the remaining uncertainties **[V-snippet]** — [TransportXtra, "Can road closure schemes really make traffic disappear?"](https://www.transportxtra.com/publications/transit/news/69419/can-road-closure-schemes-really-make-traffic-disappear-)
- Newer, better-designed evidence of behaviour change: Lambeth LTN residents' total annual car/van mileage fell **6.4%** vs controls (about **1.3 km less driving per vehicle per day**), quasi-experimental design using MOT odometer readings linked to parking permits 2018–2020 vs 2021–2023; no difference in pre-trends; no change in car ownership; same result for households that did not move; no difference by area deprivation. Goodman, Laverty, Aldred et al., *Transport Findings*, June 2023 **[V-page]** — [Imperial College news release](https://www.imperial.ac.uk/news/245315/low-traffic-neighbourhoods-london-daily-driving/); paper at findingspress.org (article 75470)
- Thomas & Aldred meta-analysis (46 London LTNs): motor traffic inside the LTNs roughly halved **[V-snippet]** (see section 2 for detail).

### Inferences
- For Arad: our SUMO model's proportional "evaporation" estimate (decision 19) is consistent with this literature in direction; a 6% resident-mileage drop (Lambeth) and roughly 10% network drop (Cairns, unverified) are plausible ranges to quote, not the 15–25% demand cuts we tested in `-d85`/`-d75`, which should be shown as optimistic sensitivity cases.
- The Cairns evidence is old (1990s case studies) and uncontrolled; present it as "consistent pattern across many cities", and lean on the Lambeth controlled study for rigour.

### Gaps
- Exact Cairns 1998/2002 median and range not verified (PDF blocked).
- No evidence found for evaporation in Central/Eastern European cities with car ownership growing quickly (Romania's situation).

---

## 2. Boundary-road displacement

### Takeaway
The best London evidence shows little average change on boundary roads but large variation street by street; Ghent's plan pushed traffic onto the R40 ring as designed. Displacement is the strongest legitimate counter-argument and must be monitored, not denied.

### Cited Findings
- Thomas, A. & Aldred, R. (2024), "Changes in motor traffic in London's Low Traffic Neighbourhoods and boundary roads", *Case Studies on Transport Policy*, open access, DOI [10.1016/j.cstp.2023.101124](https://doi.org/10.1016/j.cstp.2023.101124). Meta-analysis of monitoring data from **46 LTN schemes in 11 boroughs** introduced May 2020–May 2021. Interior motor traffic roughly halved; schemes were "only marginally associated" with change in boundary-road traffic **[V-snippet]** — [UWE record](https://uwe-repository.worktribe.com/output/11457285/changes-in-motor-traffic-in-londons-low-traffic-neighbourhoods-and-boundary-roads); [Westminster record](https://westminsterresearch.westminster.ac.uk/item/w6xqv/changes-in-motor-traffic-in-london-s-low-traffic-neighbourhoods-and-boundary-roads)
- **Counter-evidence within the same paper:** "substantial variation in both directions, with many LTN boundary roads showing a much larger rise or fall in motor traffic than the median or mean"; the authors argue large changes on individual boundary roads are unlikely to be primarily caused by the LTNs **[V-snippet]** — same sources. (Data come from borough monitoring reports of mixed quality, mostly without control roads.)
- TfL's 2024 summary reports no change in median motor-vehicle counts on LTN boundary roads **[V-snippet]** — [TfL, Impacts of Low Traffic Neighbourhoods, Feb 2024](https://content.tfl.gov.uk/tfl-impacts-of-low-traffic-neighbourhoods-feb-2024-acc.pdf)
- Ghent circulation plan (April 2017): city centre split into 6 sectors + car-free core; through traffic sent to the R40 inner ring **[V-snippet]** — [Stad Gent, Circulation Plan](https://stad.gent/en/mobility-ghent/circulation-plan). Reported effects: about **12% less rush-hour traffic** and **25% more cyclists** in the first year — [Transport & Environment](https://www.transportenvironment.org/articles/how-belgian-city-cutting-rush-hour-traffic); about **20% fewer cars in the centre, about 10% more on the ring road "but no traffic jams"** — [TransportXtra](https://www.transportxtra.com/publications/transit/news/73807/ghent-a-city-plan-that-transformed-transport-and-livability) **[V-snippet; secondary journalism, figures differ by measure; the primary source is the TML Leuven evaluations (2018, 2019), which I could not open]** — [TML project page](https://www.tmleuven.be/en/project/circulatieplangent)
- Ghent cycling mode share target 35% by 2030 (from 22% in 2016), reportedly reached early **[V-snippet, date not given]** — [EU Transition Pathways](https://transition-pathways.europa.eu/articles/ghent-quiet-streets-vibrant-tourism)
- Counter-signal: Ghent reported an "image problem" after the plan (accessibility perception among visitors) **[V-snippet, headline only]** — [VRT NWS](https://vrtnws.be/p.Nq44nwEYk)

### Inferences
- Ghent's 10% rise on the ring is the honest analogue to our SUMO finding that diverted traffic queues at Centura Est × DJ682 and Centura Nord × Calea Zimandului (decision 35): we should present it as expected and planned for (the ring junctions in `nandhni-final-ring2`), exactly as Ghent planned for the R40.
- Average-zero but high-variance boundary effects mean Arad should commit to before/after counts on named boundary streets (e.g. the ring and bridge approaches).

### Gaps
- TML Leuven primary numbers for Ghent not retrieved.
- Exact Thomas & Aldred percentages (median interior change, boundary change with CI) not read from the paper (PDF link 404, repositories 403).

---

## 3. Road safety (LTNs, 20 mph / 30 km/h zones, school streets)

### Takeaway
Safety is the strongest and best-evidenced argument: controlled studies show roughly a third fewer injuries inside LTNs, about 40% fewer casualties in 20 mph zones, and no measurable worsening on boundary roads.

### Cited Findings
- Furlong, Fevyer, Armstrong, Edwards, Aldred & Goodman (2025), "Low Traffic Neighbourhoods in London reduce road traffic injuries: a controlled before-and-after analysis (2012–2024)", *Injury Prevention*, DOI [10.1136/ip-2024-045571](https://doi.org/10.1136/ip-2024-045571). Conditional fixed-effects Poisson on STATS19 police injury data, quarterly 2012–mid-2024, **113 LTNs** (2015–2024), **27 later removed**. Inside LTNs: **−35% all injuries (95% CI −29% to −40%)**, **−37% killed or seriously injured (95% CI −24% to −48%)**. Boundary roads: **−2% (95% CI −5% to +2%)** all injuries, **0% (−7% to +8%)** KSI; falls for cyclists and motorcyclists, no change for pedestrians or other motor users. **Where LTNs were removed, injuries returned to pre-scheme levels.** Smaller benefits in Outer London schemes from 2020 on **[V-page]** — [LSHTM record](https://researchonline.lshtm.ac.uk/id/eprint/4676732)
- Laverty, Aldred & Goodman (2021), *Findings* (Waltham Forest, STATS19 2012–2019): roughly **three-fold fall in injuries inside the LTNs** relative to the rest of the borough and Outer London; walking, cycling and driving each about **3–4 times safer per trip**; no evidence of change on boundary roads **[V-snippet]** — [LSHTM record](https://researchonline.lshtm.ac.uk/id/eprint/4674973); [DOAJ](https://doaj.org/article/ceae457589474f9c9e111660ce38d6ad)
- Goodman, Furlong, Laverty, Thomas & Aldred (2021), *Findings*: absolute injury numbers inside London's 2020 LTNs **halved** relative to the rest of London **[V-snippet]** — [LSHTM record](https://researchonline.lshtm.ac.uk/id/eprint/4673855)
- Grundy, Steinbach, Edwards, Green, Armstrong & Wilkinson (2009), "Effect of 20 mph traffic speed zones on road injuries in London, 1986–2006: controlled interrupted time series analysis", *BMJ* 339:b4469. **−41.9% road casualties (95% CI 36.0%–47.8%)** after adjusting for trends; larger for young children and KSI; **adjacent areas −8%** (no casualty migration); cyclist casualties −17% **[V-snippet: abstract via PubMed and LSHTM press release]** — [PubMed 20007666](https://pubmed.ncbi.nlm.nih.gov/20007666/); [LSHTM press release](https://www.lshtm.ac.uk/newsevents/news/2009/trafficspeedzones.html)
- Note for honesty: Grundy's zones were physically traffic-calmed (humps etc.); signed-only 20 mph limits show much smaller effects in later UK evaluations **[UNVERIFIED in this session: DfT 2018 "20 mph research study" (Atkins/AECOM) found small speed reductions and insufficient evidence on casualties]**.
- School streets: no peer-reviewed injury effect size found in this session **[gap]**.

### Inferences
- For Arad's Zone 30 (Aurel Vlaicu) and school streets: argue from Grundy only if the zones include physical calming; otherwise cite expected smaller effects.
- The "removed LTNs → injuries return" finding is a strong natural-experiment argument against reversal.

### Gaps
- School streets: injury/air-quality effect sizes (e.g. Hackney, Edinburgh, TfL school streets monitoring) not retrieved.

---

## 4. Retail and footfall

### Takeaway
Reviews find business impacts of walking/cycling improvements are usually positive or not significant; traders systematically overestimate how many customers come by car. The evidence base is mostly before/after case studies with weak controls, so claim "no harm, often gains", not guaranteed growth.

### Cited Findings
- Volker, J.M.B. & Handy, S. (2021), "Economic impacts on local businesses of investments in bicycle and pedestrian infrastructure: a review of the evidence", *Transport Reviews* 41(4). Creating or improving active travel facilities "generally has positive or non-significant economic impacts" on retail and food-service businesses; also notes that the lack of clear evidence has made it hard to support or debunk claims of harm **[V-snippet]** — [eScholarship PDF](https://escholarship.org/content/qt91531861/qt91531861.pdf?t=rgi13o)
- Berlin (2021, two shopping streets): only **6.6%** of shoppers arrived by car, vs **21.6%** estimated by traders (about 3.3×) **[V-snippet]** — [EurekAlert release](https://www.eurekalert.org/news-releases/880691); [GGWash summary](https://ggwash.org/view/96602/survey-most-shopkeepers-shoppers-overestimate-car-use)
- Graz (mid-1990s) and Bristol (about a decade later, Sustrans): traders greatly overestimated car-borne customers and underestimated walking, bus and cycling **[V-snippet; exact percentages not found]** — [TransportXtra, "Superstition ain't the way"](https://www.transportxtra.com/publications/local-transport-today/news/46780/superstition-ain-t-the-way)
- NYC DOT: street redesigns associated with increased retail sales in project areas vs comparison sites **[V-snippet]** — [NYC DOT, Economic benefits of sustainable streets](https://nyc.gov/html/dot/downloads/pdf/dot-economic-benefits-of-sustainable-streets.pdf)
- Ghent businesses reported to "boom" after the plan (business-count growth) **[V-snippet, press]** — [Brussels Times](https://brusselstimes.com/58368/ghent-businesses-boom-following-eco-conscious-plan-report-says)
- TfL "Walking and cycling: the economic benefits" and Lawlor "The Pedestrian Pound" (Living Streets, 2013/2018) — commonly cited claims that pedestrians/cyclists spend more per month though less per visit; improvements raised footfall/retail rents **[UNVERIFIED: not opened this session]**.

### Inferences
- For Revoluției / Gheorghe Lazăr: run a quick intercept survey of shoppers' arrival mode vs shopkeepers' estimate; it is cheap and directly counters the main objection.

### Gaps
- Madrid Central retail spending effect (reported Christmas footfall increase) not verified.
- No Romanian or CEE pedestrianisation retail study found.

---

## 5. Health and air quality

### Takeaway
Modelling (Barcelona) predicts large health gains; observational evidence (Madrid Central) shows NO2 reductions at monitoring stations. The Barcelona number is a health impact assessment (a model of a full rollout), not a measured outcome.

### Cited Findings
- Mueller, N., Rojas-Rueda, D., Khreis, H., et al. (2020), "Changing the urban design of cities for health: The superblock model", *Environment International* 134:105132 (online Sept 2019). HIA of implementing all **503** planned superblocks: **667 premature deaths prevented per year (95% CI 235–1,098)**, mainly from lower NO2 (**291**), noise (**163**), heat (**117**), physical activity (**36**); about **200 days life-expectancy gain** (95% CI 99–297); **€1.7 bn/year** economic value. Authors stress benefits are equitable only if built citywide **[V-snippet: abstract via PubMed/ISGlobal]** — [PubMed 31515043](https://www.pubmed.gov/31515043/); [ISGlobal press release](https://isglobal.org/documents/10179/7035461/NdP+Superilles+ENG/c17dc93b-d331-424f-8192-061181b8d327)
- Caveat: the model assumes a 19.2% reduction in private car trips citywide **[UNVERIFIED]**; only a handful of superblocks (Poblenou, Sant Antoni, Eixample "Superilla" axes) exist, so outcomes are mostly not observed.
- Madrid Central (LEZ, Nov 2018): Lebrusán & Toutouh, *Air Quality, Atmosphere & Health* — significant NO2 reduction and no pollution displacement to surrounding areas **[V-snippet]** — [Springer s11869-023-01482-2](https://link.springer.com/article/10.1007/s11869-023-01482-2); [MIT DSpace record](https://dspace.mit.edu/handle/1721.1/132013). Salas et al. (2021): positive effect on NO2 at Plaza del Carmen station **[V-snippet]** — [Uniovi accepted manuscript](https://digibuo.uniovi.es/dspace/bitstream/handle/10651/60988/Were%20traffic%20restrictions%20in%20Madrid%20effective_accepted.pdf?sequence=1). **Counter-note:** the widely quoted "−32% NO2" comes from a non-peer-reviewed report, not a peer-reviewed study **[V-snippet]** — [arXiv 2012.13782](https://arxiv.org/pdf/2012.13782)
- London LTN physical activity: Aldred & Goodman's People and Places panel survey (Outer London mini-Holland boroughs) found more active travel after 1–3 years **[UNVERIFIED: not retrieved this session]**.

### Inferences
- For Arad, quote the Barcelona HIA as "the order of magnitude a full city plan can be worth", with the CI, and label it modelling.
- Madrid Central is an LEZ (vehicle-type restriction), a different instrument from filters; avoid presenting it as evidence for closures.

### Gaps
- No measured health outcome from LTNs (only injuries and driving).

---

## 6. Equity, emergency access, disability, pushback

### Takeaway
Emergency response times show no measurable harm in London studies; driving reductions did not differ by deprivation. The real weak points are disability access, perceived fairness for boundary-road residents, and political reversals (27 of 113 London LTNs removed).

### Cited Findings
- Goodman, Laverty, Thomas & Aldred (2021), "The Impact of 2020 Low Traffic Neighbourhoods on Fire Service Emergency Response Times, in London, UK", *Findings*, DOI [10.32866/001c.23568](https://doi.org/10.32866/001c.23568). 72 LTNs rolled out Mar–Sep 2020; London Fire Brigade times Oct 2020–Feb 2021 vs same months in 2 prior years: **no evidence of change inside LTNs or on boundary roads**. Ambulance/police geo-data not available (limitation) **[V-snippet]** — [LSHTM record](https://researchonline.lshtm.ac.uk/id/eprint/4674971); [Findings](https://findingspress.org/article/23568)
- Earlier Waltham Forest study: no effect inside LTNs, slight improvement on boundary roads (not replicated in 2021) **[V-snippet]** — [Westminster record](https://westminsterresearch.westminster.ac.uk/item/v7z7q/the-impact-of-introducing-a-low-traffic-neighbourhood-on-fire-service-emergency-response-times-in-waltham-forest-london)
- Waltham Forest LTN also studied for street crime (Goodman & Aldred, *Findings*): title confirmed **[V-page: title only; result not read; recalled finding is a fall in street crime, UNVERIFIED]** — [Findings](https://findingspress.org/article/19414-the-impact-of-introducing-a-low-traffic-neighbourhood-on-street-crime-in-waltham-forest-london)
- Lambeth driving reductions similar in more and less deprived areas **[V-page]** — [Imperial news](https://www.imperial.ac.uk/news/245315/low-traffic-neighbourhoods-london-daily-driving/)
- Reversals: **27 of 113** London LTNs implemented 2015–2024 were removed **[V-page]** — [Furlong et al. 2025, LSHTM record](https://researchonline.lshtm.ac.uk/id/eprint/4676732). Well-known removals (e.g. Ealing, Wandsworth/Tooting, Kensington & Chelsea cycle lane 2020) followed rapid emergency rollout with little consultation **[UNVERIFIED specifics]**.
- Equity of LTN distribution: Aldred, Verlinghieri, Sharkey, Itova & Goodman (2021) found 2020 London LTNs were, on average, somewhat more likely in deprived areas; disability groups raised concerns about longer car/taxi journeys and loss of door-to-door access **[UNVERIFIED in this session]**.

### Inferences
- Arad design rules that answer the objections: filters passable by emergency vehicles (camera or removable bollards), blue-badge/taxi exemptions, guaranteed access to every address (our `nandhni-plan` 0 cut-off streets), and a trial-then-consult approach.

### Gaps
- No ambulance-time evidence; no Romanian emergency-service data.

---

## 7. Conditions for success or failure (and car-free bridges)

### Takeaway
Schemes that last combine a clear area-wide plan, alternatives (transit, cycling), monitoring, and a trial period; schemes that fail were rushed, piecemeal, poorly communicated, or left boundary-road effects unmanaged.

### Cited Findings
- Ghent: a single city-wide plan launched in one night (April 2017), with the ring road designed to absorb through traffic, an official independent evaluation after 1 and 2 years (TML), and objectives reported as met in the 2019 evaluation **[V-snippet]** — [TML Leuven](https://www.tmleuven.be/en/project/circulatieplangent); [EU Urban Mobility Observatory](https://urban-mobility-observatory.transport.ec.europa.eu/resources/case-studies/gents-traffic-circulation-plan-belgium_en)
- London: the smaller injury benefits for Outer London schemes from 2020 onwards (rushed emergency rollout) and the 27 removals, with injuries returning after removal **[V-page]** — [Furlong et al. 2025](https://researchonline.lshtm.ac.uk/id/eprint/4676732)
- Barcelona: authors say superblocks must be city-wide for equitable benefit **[V-snippet]** — [ISGlobal](https://isglobal.org/documents/10179/7035461/NdP+Superilles+ENG/c17dc93b-d331-424f-8192-061181b8d327)
- Car-free / bus-only bridges: no peer-reviewed evaluation found this session. Candidate cases to check: Bristol Bristol Bridge bus gate (2020), Oxford bus gates, Ghent's bridges in the sector plan, Paris Pont/riverside closures (Voie Georges Pompidou, 2016; contested traffic shift) **[UNVERIFIED]**.

### Inferences
- For Podul Traian transit-only (`nandhni-pb-traian`): there is no strong direct literature, so justify it by the general evaporation and boundary evidence plus our own model, and flag it as the highest-risk measure (only a few Mureș crossings, so displacement concentrates on Podul Decebal and other bridges).

### Gaps
- Bridge closure evaluations; school-street outcomes; Pedestrian Pound / TfL economic numbers; Ghent TML numbers; Cairns median. These are the items to verify next if time allows.
