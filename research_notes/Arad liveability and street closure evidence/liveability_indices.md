# Neighbourhood liveability and wellbeing indices computable for Arad (OSM + census grid + SUMO)

Researched 2026-12-16. "Verified" = the number was read on the fetched page or PDF text (not just a search snippet). Several primary PDFs (Higgs 2019 ULI on Springer/PMC, Frank 2010 BJSM, TfL Healthy Streets guide) were blocked by captcha or maintenance pages; where that happened it is stated and the claim is weaker.

## 1. Urban Liveability Index (Higgs, Badland, Giles-Corti et al., 2019)

### Takeaway
The ULI is a relative composite (13 sub-indicators across walkability, services, employment, food, housing, public open space, public transport) calculated per residential address, then aggregated. It was validated against travel behaviour (2019) and later physical activity and BMI, but not against mental-health outcomes. Its own authors warn that relative (standardised against the study-area average) composites cannot be compared across cities or over time, which matters for before/after scenario comparison in Arad.

### Cited Findings
- Citation: Higgs C, Badland H, Simons K, Knibbs LD, Giles-Corti B. (2019) "The Urban Liveability Index: developing a policy-relevant urban liveability composite measure and evaluating associations with transport mode choice." Int J Health Geographics 18:14. DOI 10.1186/s12942-019-0178-8. Estimates were calculated for 1,550,641 residential addresses in Melbourne; the index was "significantly and approximately linearly associated with adult travel behaviours" — [search summary of the paper / PMC6558748](https://pmc.ncbi.nlm.nih.gov/articles/PMC6558748) (full text blocked by captcha; numbers from search snippet, not verified on page).
- Health validation (later study, Victorian Population Health Survey 2014): higher liveability positively associated with physical activity and negatively with BMI; "no clear evidence of adjusted associations" with hypertension, self-rated health, psychological distress or life satisfaction — [npj Urban Sustainability, s42949-021-00039-5](https://link.springer.com/article/10.1038/s42949-021-00039-5) (search summary; not opened).
- Domains (verified on page, Higgs et al. 2022): walkability (Frank et al. 2010), access to community and health services, local employment, food, affordable housing, public open space, public transport. Liveable community definition: "safe, attractive, socially cohesive and inclusive, and environmentally sustainable; with affordable and diverse housing linked to employment, education, public open space, local shops, health and community services, and leisure and cultural opportunities; via convenient public transport, walking and cycling infrastructure" — [Higgs et al. 2022, Urban Policy and Research, DOI 10.1080/08111146.2022.2076215](https://escholarship.org/uc/item/3rc617wq)
- Composite is relative: scores are "relative to the average residential exposure across the study region"; authors list two limitations: cannot be computed for a single or small cluster of points, and "measures subsequently calculated for different study regions and/or time points cannot be meaningfully compared". They recommend scoring against "policy-relevant targets and evidence-based thresholds" for an "absolute" assessment, e.g. "70% of dwellings should be within 400 m of public transport stop" (verified) — [Higgs et al. 2022](https://escholarship.org/uc/item/3rc617wq)
- Where address data are missing, they used "point locations ... at regular intervals along a pedestrian accessible street network in populated regions", with gridded population (WorldPop, GHS-POP) as the population source; OSM street networks were adequate internationally but "a range of local amenities and services were not" well mapped, so local data had to be substituted (verified) — [Higgs et al. 2022](https://escholarship.org/uc/item/3rc617wq)
- Public open space indicator: access to large public open space >1.5 ha within 400 m (li_public_os_large_400m), using proxy entry points every 20 m along the park boundary; RMIT checklist benchmark: 80% of dwellings within 400 m network distance of >1.5 ha open space — [RMIT Urban Liveability Checklist](https://www.rmit.edu.au/content/dam/rmit/au/en/research/networks-centres-groups/cur/urban_livability_checklist4pp-a3-aw-002.pdf); dataset descriptor [Scientific Data 2023, DOI 10.1038/s41597-023-02013-5](https://springernature.figshare.com/collections/The_Urban_Liveability_Index_developing_a_policy-relevant_urban_liveability_composite_measure_and_evaluating_associations_with_transport_mode_choice/4538195) (search snippets).
- Open-source software exists for computing these indicators globally from OSM + gridded population (Global Healthy and Sustainable City-Indicators, 25 cities incl. Ghent) — [Higgs et al. 2022](https://escholarship.org/uc/item/3rc617wq)

### Inferences
- For Arad, a ULI-style index is feasible only in reduced form (no housing affordability or employment data at hex level). An absolute, threshold-based version (share of residents meeting each target) is more defensible than a z-score composite, because it lets us compare "today" vs "plan" scenarios, which the authors say relative composites cannot do.
- The ULI 400 m / 1.5 ha open-space and 400 m transit-stop thresholds are directly computable from OSM parks and our GTFS stops.

### Gaps
- Exact 13 indicator list, the aggregation formula (the paper reportedly uses a penalised composite of standardised indicators, possibly Mazziotta-Pareto-style; scaling to mean 100) and odds ratios could not be verified: Springer and PMC full text were blocked. Treat any "mean 100, SD 10" description as unverified.

## 2. Walkability indices (Frank, Walk Score, Bruno 15-minute index, Moreno)

### Takeaway
Three computable families: (a) Frank-type built-form index (z-scores of intersection density, residential density, land-use mix entropy, optionally retail FAR); (b) amenity distance-decay scores (Walk Score); (c) the 15-minute "proximity time" index of Bruno et al. (2024), which is the most transparent, OSM-native and population-weighted, and comes with a Gini inequality measure. (c) maps best onto our existing access15.py work.

### Cited Findings
- Frank index components: net residential density, intersection density, land-use mix, retail floor area ratio; "a zero centered, composite score"; "weighted sum of z-scores"; retail FAR often unavailable so a three-attribute version is used — [search summaries of PMC3877990, PMC3500640, 1476-072X-12-61](https://pmc.ncbi.nlm.nih.gov/articles/PMC3877990). Original: Frank LD, Sallis JF, Saelens BE et al. (2010) "The development of a walkability index: application to the Neighborhood Quality of Life Study." Br J Sports Med 44:924–933, DOI 10.1136/bjsm.2009.058701 (online 29 Apr 2009) — [UBC mirror](https://atl.sites.olt.ubc.ca/files/2011/06/developing-a-walkability-index.pdf) (blocked; formula not verified).
- Three-attribute variant (verified on page): WI computed "by summing the standard z-scores of the three attributes" (street connectivity, net residential density, land-use mix) — equal weights; street connectivity = "count of three (or more) way intersections over the area (km2)"; net residential density = dwellings per hectare of residential land; land-use mix = Frank entropy H with p_i the share of land-use class i among n classes of interest; neighbourhood = 1.6 km (15-minute walk) network service area trimmed to 100 m from roads — [Christian et al. 2011, IJBNPA 8:55, DOI 10.1186/1479-5868-8-55](https://pmc.ncbi.nlm.nih.gov/articles/PMC3142478)
- Entropy normalised 0 (single use) to 1 (even distribution across 5 uses) — [Brown et al., Health & Place (Utah)](https://content.csbs.utah.edu/~fan/research/36-BrownYamadaSmithZickKowaleskiJonesFanHealthPlace.pdf) (search snippet).
- Walk Score (official page): amenities within a 5-minute walk (0.25 miles) get maximum points; a decay function gives fewer points further away, "with no points given after a 30 minute walk"; claims validation by academics without naming studies — [Walk Score methodology](https://www.walkscore.com/methodology.shtml). Replications use exponential decay to 2,400 m ([arXiv 2212.05192](https://arxiv.org/pdf/2212.05192)) or polynomial decay, max at ~500 m, zero at 1,500 m ([arXiv 2004.05822](https://arxiv.org/pdf/2004.05822)). Weights are proprietary.
- Bruno et al. 15-minute index (verified on arXiv page): Bruno M, Monteiro Melo HP, Campanelli B, Loreto V. (2024) "A universal framework for inclusive 15-minute cities." Nature Cities 1:633–641, DOI 10.1038/s44284-024-00119-4; data: OSM POIs (service POIs only), WorldPop 100 m population, OSRM walking/cycling times, hexagons with 200 m side; 9 categories: outdoor activities, learning, supplies, eating, moving, cultural activities, physical exercise, services, healthcare — [arXiv 2408.03794](https://arxiv.org/html/2408.03794v1)
  - Category time per hexagon = mean travel time to the n = 20 nearest POIs of that category; hexagon Proximity Time PT_k = simple mean over the m categories (not max); city PT = population-weighted mean Σ PT_k·p_k / Σ p_k.
  - F15 = population in hexagons with PT_k ≤ 15 min / total population × 100.
  - Inequality: Gini over individuals, G = 1 − 2·Σ_p Σ_{p′≤p} PT_{p′} / (N_pop·Σ_p PT_p).
  - Capacity: POIs per 1000 residents; a greedy algorithm relocates POIs to reach a target F15 (Mumbai and Bogotá need only 0.45 and 0.56 POIs per 1000 for F15 = 90%; Atlanta >15 per 1000). Walking speeds not stated in the paper.
  - About 10,000 cities analysed; web tool at whatif.sonycsl.it/15mincity — [CSH press release](https://csh.ac.at/news/why-time-shouldnt-be-the-only-factor-in-future-city-planning/)
- Moreno's chrono-urbanism: no primary methodological source retrieved in this session (see Gaps).

### Inferences
- Our existing "share of residents reaching all six needs in 15 min" is a stricter (max-type) version of Bruno's F15 (which averages over categories). Reporting both Bruno's PT/F15 and our "all needs" share, plus the Gini, would align the project with a Nature Cities method and add an equity number at almost no cost.
- A Frank index is computable for Arad except retail FAR: intersection density (OSM via OSMnx), residential density (census hexes / building footprints), and land-use mix entropy (OSM landuse polygons). Use the equal-weight three-attribute variant (Christian 2011) and say why.
- Walk Score itself cannot be reproduced (proprietary weights); cite it only as background.

### Gaps
- Frank 2010 exact weights (commonly reported as 2× intersection density z-score plus z of the other three) could not be verified — BJSM PDF blocked. Do not state the 2× weight without checking the paper.
- Moreno et al. 2021 ("Introducing the '15-Minute City'", Smart Cities 4:93–111) not opened; no formal index there to my knowledge — unverified.
- Critiques of Walk Score validity not retrieved.

## 3. Healthy Streets Indicators (Lucy Saunders / TfL)

### Takeaway
Ten people-centred indicators, scored at street level by the "Healthy Streets Check for Designers" spreadsheet: 31 metrics (2018 version) each scored 0–3 at the street's weakest point, then averaged per indicator. Many metrics (traffic volume, speed, HGVs, noise, NO2, crossings, footway width) can be partly proxied from SUMO + OSM, but shade, lighting, surface quality and resting points need site visits.

### Cited Findings
- Indicators confirmed in the TfL guide's contents include "Pedestrians from all walks of life", "Easy to cross", "Shade and shelter", "Not too noisy", "Clean air"; UCL produced a Healthy Streets Index scoring every street in Greater London 0–100 — [TfL Guide to the Healthy Streets Indicators](https://london.gov.uk/sites/default/files/osd54_guide-to-the-healthy-streets-indicators_copy.pdf) (site under maintenance when fetched; contents from search snippet); [UCL case study](https://www.ucl.ac.uk/research-innovation/case-studies/2022/aug/creating-index-healthy-streets-london); "places to stop and rest" and "people feel relaxed" also named — [search results](https://www.movementandplace.nsw.gov.au/design-principles/supporting-tools/healthy-streets-design-check-tool)
- Check for Designers (verified in Saunders' Feb 2018 slides): "a technical assessment of the street based on 31 metrics mapped to the 10 Healthy Streets Indicators"; "Each metric is scored at its weakest point"; metrics cover volume, through movement and speed of motorised traffic; large vehicles vs cyclists; traffic noise; NO2 concentrations (from TfL's air quality model); crossings; footway width and shared use; collision risk for cycling; space for cycling; surface quality; surveillance; lighting; cycle parking; street trees; resting points; shelter; bus priority; public transport accessibility. Traffic-dependent metrics use peak-hour data. 3 is the highest metric score; some metrics' lowest is 1, others 0. "The spreadsheet adds together all the scores that have contributed to each Indicator and divides the score by the number of contributing metrics"; one metric can feed several indicators — [Saunders 2018, Healthy Streets Check slides](https://londonlivingstreets.com/wp-content/uploads/2018/04/20180312-lucy-saunders-healthy-streets-check-feb-2018.pdf)
- Later Design Check versions (Sustrans/Walk Wheel Cycle Trust UK 2021; NSW Australia) use 0–3 scoring; the NSW version has 19 metrics; the Check "holds no formal status in guidance" — [Sustrans 2021](https://sustrans.org.uk/our-blog/news/new-healthy-streets-design-check-launches), [NSW Movement and Place](https://www.movementandplace.nsw.gov.au/design-principles/supporting-tools/healthy-streets-design-check-tool)

### Inferences
- For Arad, a "Healthy Streets traffic sub-score" per edge is defensible: SUMO gives peak-hour vehicle flow, truck share and speed per edge before/after closure; OSM gives crossings (highway=crossing), lanes, maxspeed, sidewalk tags. This directly supports the street closure argument (e.g. Revoluției car-free, school streets) with a recognised framework. Present it as "inspired by" the Check, since the official 0–3 thresholds per metric were not retrieved.

### Gaps
- Full verbatim list of all ten indicators and the per-metric 0–3 thresholds (e.g. vehicles per hour bands) not verified: TfL guide offline. The commonly quoted remaining indicators ("People choose to walk, cycle and use public transport", "People feel safe", "Things to see and do") are from memory and should be checked against the TfL guide.

## 4. Bikeability and Level of Traffic Stress (LTS)

### Takeaway
LTS (Mekuria, Furth & Nixon 2012) classifies each segment 1–4 by bikeway type, speed, lanes and (for bike lanes) widths, combining dimensions by "weakest link". It is fully computable from OSM (highway, maxspeed, lanes, cycleway*, parking) and SUMO edge speeds; OSM-derived LTS agreed with reference data on 89.9% of network length (high vs low stress). Then "low-stress connectivity" = which districts are linked by LTS ≤2 paths.

### Cited Findings
- Original: Mekuria MC, Furth PG, Nixon H. (2012) "Low-Stress Bicycling and Network Connectivity." Mineta Transportation Institute Report 11-19 — [Furth LTS page](https://peterfurth.sites.northeastern.edu/level-of-traffic-stress/) (page links to transweb.sjsu.edu/project/1005.html; report number from my knowledge, not on page).
- Criteria tables (verified from Furth's 2014 "LTS Criteria tables" PDF) — [LTS-Tables1.pdf](https://peterfurth.sites.northeastern.edu/files/2014/05/LTS-Tables1.pdf):
  - Table 1: stand-alone paths LTS 1; segregated paths (sidepaths, cycle tracks) LTS 1; bike lanes and mixed traffic 1–4.
  - Table 4, mixed traffic (speed × total lanes): ≤25 mph: 2–3 lanes LTS 1 or 2, 4–5 lanes LTS 3, 6+ LTS 4; 30 mph: LTS 2 or 3 / 4 / 4; 35+ mph: LTS 4 at all widths. Lower value "for streets without marked centerlines and with ADT < 3000".
  - Table 2, bike lane alongside parking: LTS ≥2 if lane+parking width 14–14.5 ft or speed 30 mph; ≥3 if 2+ through lanes per direction, width ≤13.5 ft, 35 mph or frequent blockage; 4 if ≥40 mph; LTS 1 requires 1 lane per direction, ≥15 ft, ≤25 mph, rare blockage.
  - Table 3, bike lane not alongside parking: LTS 1 needs 1 lane per direction, ≥6 ft, ≤30 mph, rare blockage; ≥2 if 2 lanes/direction with raised median or ≤5.5 ft; ≥3 if more lanes or no median, 35 mph or frequent blockage; 4 if ≥40 mph.
  - "Dimensions aggregate using Weakest Link logic" (the worst dimension sets the segment LTS).
  - Table 6, unsignalised crossings without island: ≤30 mph: up to 3 lanes LTS 1, 4–5 lanes LTS 2, 6+ LTS 4; 35 mph: 2/3/4; 40+: 3/4/4. With island the values drop by about one level. Signalised crossings are assumed no stress.
- OSM implementation: osm-lts Python package (Furth rules, first match wins): LTS 1 = highway=cycleway/path/track, living_street, cycleway=track; LTS 2 = residential ≤25 mph or bike lane on slow street; LTS 3 = tertiary, fast residential, bike lane on faster street; LTS 4 = primary/trunk, >35 mph, or ≥3 lanes and >30 mph; footway/pedestrian/motorway return None; parking and buffer width not read — [osm-lts on PyPI](https://pypi.org/project/osm-lts/)
- Validity: OSM-derived LTS correctly identified 89.9% of network length as high (3–4) or low (1–2) stress — [TRR 2019, DOI 10.1177/0361198119836772](https://journals.sagepub.com/doi/ref/10.1177/0361198119836772) (search snippet); results differ by LTS method — [UC Berkeley ITS](https://its.berkeley.edu/publications/comparing-methods-and-data-sources-classifying-bicycle-level-traffic-stress-how-well-do)

### Inferences
- Metric conversion for Arad: 25 mph ≈ 40 km/h, 30 mph ≈ 50 km/h, 35 mph ≈ 56 km/h; Romanian urban default 50 km/h puts most untagged 2-lane streets at LTS 2–3, and Zone 30 streets at LTS 1–2. So the Zone 30 and filter scenarios can be shown to raise the low-stress network share, a strong argument the SUMO waiting-time metric cannot make.
- SUMO gives per-edge flow, so the ADT < 3000 rule can be applied with modelled volumes (caveat: volumes copied from Timișoara).
- Output: % of residents (census hexes) connected to the centre / Lunca Mureșului / schools via LTS ≤2 networks today vs plan.

### Gaps
- Furth's 2017 LTS update (adds ADT thresholds per lanes in metric-friendly form) not retrieved.

## 5. Green space access standards (WHO Europe 2016; 3-30-300)

### Takeaway
Two simple, defensible thresholds: WHO Europe indicator default of ≤300 m straight-line distance to a green space ≥1 ha; and Konijnendijk's 3-30-300 (3 trees visible from every home, 30% canopy per neighbourhood, ≤300 m to nearest public green space). The 300 m and canopy parts are computable from OSM (parks, wood, tree rows) and optionally Copernicus Urban Atlas / tree cover; the "3 trees visible" part is not.

### Cited Findings
- WHO Europe indicator defaults: maximum 300 m linear distance to the green space boundary and minimum green space size of 1 hectare — [Annerstedt van den Bosch et al. 2016, "Development of an urban green space indicator and the public health rationale", Scand J Public Health, PMID 26573907](https://pubmed.ncbi.nlm.nih.gov/26573907/); WHO Regional Office for Europe (2016) "Urban green spaces and health: a review of evidence" includes the indicator and a GIS toolkit tested in three cities — [WHO Europe](https://www.who.int/europe/publications/i/item/who-euro-2016-3352-43111-60341)
- EEA: WHO recommends all people live within 300 m of green space; less than half of Europe's urban population met this (2012 data) — [EEA "Who benefits from nature in cities"](https://www.eea.europa.eu/publications/who-benefits-from-nature-in)
- 3-30-300: Konijnendijk CC (2023) "Evidence-based guidelines for greener, healthier, more resilient neighbourhoods: Introducing the 3–30–300 rule." J Forestry Research 34(3):821–830, DOI 10.1007/s11676-022-01523-z (online 26 Aug 2022): at least 3 well-established trees visible from every home, school and workplace; ≥30% tree canopy in every neighbourhood; ≤300 m to the nearest public green space — [PMC9415244](https://pmc.ncbi.nlm.nih.gov/articles/PMC9415244)

### Inferences
- For Arad: compute share of census residents within 300 m (straight line, WHO default) and within 300 m network distance of ≥1 ha green (OSM leisure=park, landuse=forest/grass/recreation_ground, natural=wood), plus canopy % per hex. Lunca Mureșului and the Mureș banks will dominate; this supports the "green route to Lunca Mureșului" scenario with a WHO-backed metric.

### Gaps
- The 0.5 ha variant often quoted with the WHO standard was not found in the sources retrieved; use 1 ha as default and mention 0.5 ha only as a sensitivity test if a source is found.
- Copernicus tree cover density / Urban Atlas availability for Arad not checked in this session.

## 6. Other composite indices (OECD, EU, Copenhagenize, Global Liveability, Romanian/CEE)

### Takeaway
Most other well-known indices are city- or region-level and not computable at neighbourhood scale from OSM; they are context, not tools for this project.

### Cited Findings
- The EIU Global Liveability Index is cited by Higgs et al. as a city-ranking index (contrasted with their address-level approach) — [Higgs et al. 2022](https://escholarship.org/uc/item/3rc617wq)
- Higgs et al. point to OECD (2019) SDG targets as possible absolute benchmarks for city indicators — [Higgs et al. 2022](https://escholarship.org/uc/item/3rc617wq)

### Inferences
- The OECD Regional Well-Being (TL2/TL3 regions), EU Urban Audit and Copenhagenize Index are not neighbourhood-scale; mention them only to justify choosing address/hex-level indices.

### Gaps
- No primary sources retrieved for OECD Regional Well-Being, Eurostat Urban Audit, Copenhagenize criteria, or Romanian/CEE neighbourhood liveability studies (tool budget exhausted). These need a separate search if the report should cite them.

## 7. Equity extensions

### Takeaway
The simplest rigorous options: (1) Gini coefficient of proximity time across residents (Bruno et al. formula above); (2) report indices separately for vulnerable groups (children/elderly from census age bands) or for low-income areas; (3) population-weighted means rather than area means.

### Cited Findings
- Bruno et al. compute a person-level Gini of proximity time and report a good fit between city PT and inequality — [arXiv 2408.03794](https://arxiv.org/html/2408.03794v1); [CSH](https://csh.ac.at/publication/a-universal-framework-for-inclusive-15-minute-cities/)
- Higgs et al. emphasise mapping "within-city inequities in liveability" and using gridded population for consistent units; relative composites hide change over time — [Higgs et al. 2022](https://escholarship.org/uc/item/3rc617wq)
- EEA documents social inequalities in access to urban green and blue spaces across Europe — [EEA](https://www.eea.europa.eu/publications/who-benefits-from-nature-in)

### Inferences
- With census 2021 age data, compute 15-minute access separately for residents under 15 and over 65 (they walk slower: use e.g. 3.6 km/h instead of 4.8 km/h as a sensitivity test).

### Gaps
- Vulnerable-group weighting schemes (e.g. Lucas' transport poverty measures, Rawlsian min-access) not researched in this session.

## Recommendation for Arad (one day of work): compute these 4–5

1. **15-minute proximity index (Bruno et al. 2024)**: PT per hex, F15, and Gini, walking and cycling, population-weighted with census hexes. It extends access15.py; the method is fully specified (verified) and published in Nature Cities.
2. **Bicycle Level of Traffic Stress (Furth)** per OSM edge (verified tables, osm-lts rules), using SUMO speeds and flows before and after the plan. Report the share of network length and of residents connected by LTS ≤2, and whether Lunca Mureșului can be reached on a low-stress route. This is the strongest quantitative case for Zone 30 and filters.
3. **Green space access (WHO 300 m / 1 ha + 3-30-300's 30% canopy and 300 m)** per hex, as share of residents.
4. **Healthy Streets traffic sub-score** for the streets the plan changes: peak flow, truck share, speed (SUMO) plus crossings, lanes and sidewalks (OSM), with 0–3 bands set by us and stated openly, because the official thresholds were not retrieved.
5. Optional: **three-attribute Frank walkability** (intersection density, residential density, land-use entropy, equal-weight z-scores per Christian et al. 2011) as a built-form baseline. It does not change between traffic scenarios, so it only describes the neighbourhoods.

Combine them in an absolute, threshold-based dashboard (share of residents meeting each target) rather than one z-score composite, following Higgs et al. 2022's warning about relative indices.
