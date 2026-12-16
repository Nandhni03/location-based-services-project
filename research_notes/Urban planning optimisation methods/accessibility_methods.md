# Measuring and optimising 15-minute-city accessibility: leading methods and what fits Arad

Research notes, 2026-12-16. Scope: open-data, Python methods; Arad (~160k), OSM GeoPackage, SUMO car model, no GTFS.
Source quality: the Bruno et al. methods were read in full (arXiv HTML). Most other findings come from search-result abstracts or summaries. The Nature, AAAI and ScienceDirect full texts were blocked for automated fetching, so details from those papers are marked.

## 1. Which accessibility measures are state of the art, and how is each computed?

### Takeaway
There are three families. (a) Cumulative opportunities / isochrones ("is the service reachable within X minutes?"). (b) Gravity and floating-catchment measures (2SFCA), which weight by distance decay and supply-demand competition. (c) Proximity-time indices such as Bruno et al. 2024, which average network travel times to the nearest services across a basket of categories, then weight by population. Abbiasov et al. 2024 is a usage measure built on GPS traces, not an access measure; it shows that access drives local use. For a student project, a Bruno-style proximity time on hexagons is the most citable and reproducible choice.

### Cited Findings
- **Bruno, Monteiro Melo, Campanelli, Loreto (2024), "A universal framework for inclusive 15-minute cities", Nature Cities, DOI 10.1038/s44284-024-00119-4**. The online platform covers about 10,000 cities worldwide — [CSH summary](https://csh.ac.at/publication/a-universal-framework-for-inclusive-15-minute-cities/); [arXiv 2408.03794](https://arxiv.org/html/2408.03794v1)
  - Nine service categories: outdoor activities, learning, supplies, eating, moving, cultural activities, physical exercise, services, healthcare — [arXiv](https://arxiv.org/html/2408.03794v1)
  - Hexagonal grid with 200 m sides. Travel times computed with OSRM on OSM, for walking (main text) and cycling — [arXiv](https://arxiv.org/html/2408.03794v1)
  - Per category c and hexagon k: ⟨t⟩_{c,k} = mean time to the **nearest n = 20 POIs**. PT_k = mean over the m categories. City PT = population-weighted mean of PT_k. **F15 = % of population with PT_k ≤ 15 min**. Inequality: a Gini index over individuals sorted by PT — [arXiv](https://arxiv.org/html/2408.03794v1)
  - Data: OSM POIs classified by tag. **WorldPop 100 m population**, rescaled to UN municipal totals. OECD core-city boundaries, or GHS Urban Centre where those are missing — [arXiv](https://arxiv.org/html/2408.03794v1)
  - The authors conclude that the proximity paradigm "must be generalized to work on a wide range of local population densities", and that socio-economic and cultural factors should be added so cities shift "from time-based to value-based" — [search summary of arXiv/CSH](https://www.arxiv.org/pdf/2408.03794)
- **Abbiasov, Heine, Sabouri, Salazar-Miranda, Santi, Glaeser, Ratti (2024), "The 15-minute city quantified using human mobility data", Nature Human Behaviour 8:445–455 (published 5 Feb 2024)**. Uses GPS data from about 40 million US devices. Residents make only about 14% of daily consumption trips within a 15-minute walk. A Harvard Kennedy School (HKS) summary says 12% (median), so the figure depends on the summary version. Local amenity access explains 84% of the variation in 15-minute usage across cities (HKS says 80%) and 74% within cities. Historical New York zoning is used as causal evidence. Higher local usage goes with more experienced income segregation — [HKS](https://www.hks.harvard.edu/publications/15-minute-city-quantified-using-human-mobility-data); [MIT Senseable PDF](https://senseable.mit.edu/papers/pdf/20240205_Abbiasov-etal_15-minuteCity_NatureHB.pdf); [IDEAS](https://ideas.repec.org/a/nat/nathum/v8y2024i3d10.1038_s41562-023-01770-y.html)
- **Pozoukidou & Chatziyiannaki (2021), "15-Minute City: Decomposing the New Urban Planning Eutopia", Sustainability 13(2):928**. Evaluates Paris, Portland and Melbourne against three pillars: inclusion, safety and health. Argues the concept repackages long-established planning principles, and that it means a shift "from accessing neighbourhood functions to locating urban functions within neighbourhoods", with systemic changes in resource allocation and governance — [MDPI](https://www.mdpi.com/2071-1050/13/2/928/htm); [IDEAS](https://ideas.repec.org/a/gam/jsusta/v13y2021i2p928-d482327.html)
- **Gravity and 2SFCA**. A 2023 systematic review names 2SFCA and kernel density as the two major conceptual developments in gravity-type potential-access measures. "Virtually all other methodological developments evolved from the 2SFCA method" — [Int J Health Geographics review, PMC10693160](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10693160/)
- Across 24 2SFCA variants at small scale, catchment size matters more than the shape of the decay function (Chen & Jia 2019, as summarised) — [ICA abstract](https://ica-abs.copernicus.org/articles/1/41/2019/)
- The choice between cumulative opportunities and 2SFCA changes the spatial pattern of accessibility and its equity reading (Chen et al. 2026, IET Intelligent Transport Systems) — [White Rose eprint](https://eprints.whiterose.ac.uk/id/eprint/238158/1/IET%20Intelligent%20Trans%20Sys%20-%202026%20-%20Chen%20-%20Revisiting%20Accessibility%20to%20Amenities%20%20Equity%20Implications%20From%20Comparing.pdf)
- "False proximity": a 2025 Timișoara preprint tests whether nearby amenities are actually usable by people with visual or mobility impairments. Not peer-reviewed — [Preprints.org 202508.1605](https://www.preprints.org/manuscript/202508.1605)

### Inferences
- Measure choice for Arad:
  - **Cumulative / isochrone (binary "within 15 min")** is the clearest to explain to a city council.
  - **Bruno proximity time + F15 + Gini** is comparable with a global benchmark: Arad can be placed next to Timișoara on the same index.
  - **2SFCA** fits capacity-limited services (GPs, kindergartens, schools) if capacity data exist (e.g. number of pupils or doctors).
  - Utility-based (logsum) measures need a calibrated mode-choice model, which we lack. Not feasible.
- Bruno's "mean of the nearest 20 POIs" penalises small cities with few POIs per category, such as Arad. A sensitivity variant with n = 1 (nearest only) and n = 3 should be reported.
- Abbiasov's result (access explains most local usage) is the empirical justification for proposing new amenities in the Arad scenarios. Its segregation trade-off is an equity caveat worth citing.

### Gaps
- Barbieri et al. (the Italian 15-minute-city study the brief mentions) was not found; no claims are made about it.
- Bruno's walking/cycling speed assumptions are not stated in the arXiv text (OSRM profile defaults are likely). Unverified.
- Utility-based accessibility was not researched further (judged infeasible without a demand model).

## 2. How are walking/cycling networks built from OSM, and what are the pitfalls?

### Takeaway
The standard Python stack is: OSMnx or pyrosm to build the graph, then pandana (or its maintained NumPy-2 fork **pandarm**) for fast nearest-POI and aggregation queries. **r5py** (Python wrapper of R5) computes travel-time matrices for walk, bike, car and transit, and accepts GTFS later. Bruno et al. used OSRM. The main pitfalls are incomplete sidewalk and POI tagging (biased towards city cores) and the choice of population layer.

### Cited Findings
- **pandana** uses contraction hierarchies for fast accessibility queries. Main calls: `set_pois` / `nearest_pois` (distance to the k-th nearest POI per node) and `aggregate` (sum or count within a radius, with decay options) — [pandana tutorial](https://udst.github.io/pandana/tutorial.html); [pandana demo notebook](https://nbviewer.org/github/UDST/pandana/blob/v0.5/examples/Pandana-demo.ipynb)
- pyrosm exports networks to NetworkX/OSMnx and to **pandarm**, described as the maintained, NumPy-2-compatible fork of pandana — [pyrosm docs](https://pyrosm.readthedocs.io/en/stable/graphs.html)
- **r5py** (latest on PyPI 1.1.7) runs R5 locally from Python and computes travel-time matrices for walking, cycling, transit and car, working with GeoDataFrames. The tutorials derive accessibility from the matrix (e.g. median time per origin) rather than from a built-in function — [r5py GitHub](https://github.com/r5py/r5py); [PyPI](https://pypi.org/project/r5py/); [tutorial](https://finest.readthedocs.io/en/latest/notebooks/geoprocessing/r5py_calculating_travel_time_matrices.html)
- A generalised open-data framework for pedestrian accessibility worldwide was built on OSM + pandana (arXiv 2105.08814) — [arXiv](https://arxiv.org/pdf/2105.08814)
- **POI bias**: a 2025 comparison of OSM and Google Maps proximity amenities in four European cities (Versilia, Gothenburg, Nice, Vienna) found that **OSM systematically underrepresents peripheral amenities**, which biases accessibility metrics towards city cores — [Sustainability 17(20):9016](https://mdpi.com/2071-1050/17/20/9016)
- **Sidewalk completeness**: an evaluation of German OSM sidewalk data for wheelchair routing assessed completeness at three levels (objects, attributes, values) (2017) — [Sustainability 9(6):997](https://www.mdpi.com/2071-1050/9/6/997). In Maryland only 57.8% of sampled locations agreed between OSM and Street View on sidewalks, and incompleteness was worse in low-density areas (2026) — [CDC PCD](https://www.cdc.gov/pcd/issues/2026/26_0255.htm)
- **OSM buildings**: average completeness in Europe & Central Asia is about 71%, and spatial bias in completeness can mislead analysts — [Nature Communications 2023](https://link.springer.com/10.1038/s41467-023-39698-6)
- **Population layers**:
  - Eurostat **GEOSTAT 2021 census 1 km grid** (version dated 22 Jan 2025; CSV, GPKG and raster; ETRS89-LAEA) — [Eurostat GEOSTAT](https://ec.europa.eu/eurostat/en/web/gisco/geodata/population-distribution/geostat)
  - JRC-ESTAT **Census Population Grid 2021 at 100 m**, disaggregated from the 1 km census grid using GHS-BUILT-V R2023A and building data. The JRC warns that assuming residents scale with built volume affects quality — [JRC Data Catalogue](https://data.jrc.ec.europa.eu/dataset/98336641-fd1c-4992-8c7b-c470dd5eb81e)
  - Bruno et al. used WorldPop 100 m — [arXiv](https://arxiv.org/html/2408.03794v1)

### Inferences
- For Arad, prefer the **JRC-ESTAT 100 m census grid 2021**: it is official census-based and covers Romania as an EU member state. A further option is dasymetric disaggregation of each 100 m cell onto OSM residential building footprints (area × levels) to get building-level origins. WorldPop is the fallback, for comparability with Bruno.
- Walking graph: use OSMnx `network_type="walk"`, which includes residential roads and treats roads without sidewalk tags as walkable. Main local pitfalls:
  - Mureș crossings: only the real bridges should connect the banks. Check that no ferry or railway bridge is wrongly walkable.
  - Ring roads / DN7 / DN79 and railway lines act as barriers. OSM shows where people can legally cross; it does not show where crossing is unpleasant.
  - Large blocks with private or gated access.
- POIs: do a validation pass for Arad. Count schools against the official Ministry of Education list, pharmacies against a public registry, and GP practices against county health data; report coverage. The European bias study suggests peripheral districts (Gai, Grădiște, Sânicolau Mic, Aradul Nou, Bujac) will look worse than they are.
- r5py only becomes necessary once a GTFS for Arad's trams/buses exists. For walking and cycling, OSMnx + pandana(rm) is enough and simpler.

### Gaps
- No Romania-specific quantitative assessment of OSM POI or sidewalk completeness was found.
- UrbanAccess (pandana + GTFS) documentation was not retrieved. It is relevant only once GTFS exists.
- OpenTripPlanner was not researched; r5py covers the same need in Python.

## 3. Optimisation on top of accessibility: facility location, network gap filling, equity

### Takeaway
There are two optimisation levers, each with an established method.
- **Where to add services**: location models. Set covering (LSCP, minimum facilities for full coverage), maximal covering (MCLP, maximum population covered with p new facilities), p-median (minimum population-weighted travel time). Bruno's greedy demand-based redistribution is also available. Huang & Khalil (AAAI 2023) show that **greedy is near-optimal** for walkability-score maximisation.
- **Which links to add**: score each candidate link (bridge, crossing, path through a block) by the accessibility gain once it is inserted. Proposed by Zhang & Khani (integer programming), Verma & Ukkusuri 2023 ("pednet") and a 2025 missing-links method.
- **Equity**: F15 (share served), the Gini of proximity time (Bruno) and the Palma ratio.

### Cited Findings
- **Bruno et al. redistribution algorithm**: start from an empty city. Repeatedly place a POI in (a neighbour of) the highest-demand hexagon. Then remove CAP_c = N_pop / N_c people of demand from the hexagons reachable within 15 minutes, until all POIs are placed. Run per category.
  - Car-centric cities (e.g. Atlanta) would need to relocate more than 70% of POIs in some categories; Milan, Copenhagen, Lisbon and Paris need very little relocation.
  - Density needed for F15 = 90%: about 0.45 POIs per 1,000 residents in Mumbai, 0.56 in Bogotá, more than 15 in Atlanta.
  - Note: the paper's text and its algorithm listing differ slightly on how the neighbour is chosen.
  — [arXiv](https://arxiv.org/html/2408.03794v1)
- **Huang & Khalil (2023), "Walkability Optimization: Formulations, Algorithms, and a Case Study of Toronto", AAAI 37:14249–14258 (arXiv 2212.05192)**
  - Chooses sites for new amenities to maximise a WalkScore-type objective, taking existing amenities into account.
  - Formulated as a MILP and as constraint programming. The MILP gives the best solutions but does not scale; greedy (motivated by submodularity) scales and is near-optimal.
  - Case study: 31 Toronto Neighbourhood Improvement Areas. Code: github.com/khalil-research/walkability
  — [arXiv abstract](https://arxiv.org/abs/2212.05192v1); [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/26667)
- **Wang, Kwan, Xiu, Deng (2024), Geography and Sustainability**: uses the **Location Set Covering Problem** to estimate the resources needed for full 15-minute coverage, and knee-point detection to judge a city's "15minC potential" (marginal returns of extra facilities) — [DOAJ](https://doaj.org/article/68463bf054154c9daf135e631ae28585)
- Shanghai 15-minute community life circle optimisation based on supply-demand matching — [PMC8407582](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8407582/). Zhengzhou healthcare: optimal supply-demand allocation compared with a **capacitated p-median**; both redefining service areas and opening new centres improve access (ISPRS IJGI 2022) — [DOAJ](https://doaj.org/article/9a3a1cbcbcaf4b2c83aacfb30be03f14)
- MCLP answers "how much demand can be covered within a distance or time threshold with p facilities?" — [MCLP course notes](https://gisyaliny.github.io/math/docs/Spatial-Optimization/mclp.html)
- **Link addition**:
  - Zhang & Khani: an integer programme that maximises the opportunities reachable within a time budget, under a construction budget, to find critical links — [UMN Experts](https://experts.umn.edu/en/publications/identifying-critical-links-in-transportation-network-design-probl/)
  - ML-augmented bilevel optimisation for maximum-accessibility cycling network design — [arXiv 2209.09404](https://arxiv.org/pdf/2209.09404)
  - **Verma & Ukkusuri (2023), npj Urban Sustainability**: a "pednet" link-criticality score for candidate sidewalk and crosswalk segments. Strategic selection raised walking trips by up to 236% in hypothetical cases — [TU Delft repository](https://repository.tudelft.nl/record/uuid:b3beb4c2-3fc2-46b0-b94c-dbbc816fefcf); [npj PDF](https://www.nature.com/articles/s42949-023-00114-z.pdf)
  - A 2025 method, "So close, yet so far", identifies high-impact missing links in pedestrian networks from topology (Charlotte, NC). Only a third-party mirror was seen; authorship (a Bhagat-Conway attribution in one summary) is unverified — [mirror](https://search.napstic.cn/literature/periodical/0220250800155888)
  - Vybornova et al. (2023, Geographical Analysis) find the most important missing links in urban bicycle networks (open Python code, "BikeNetKit"-style gap analysis) — mentioned in [search results](https://arxiv.org/abs/2201.03402v2). The arXiv ID was not opened, so verify it.
  - UNSW City Futures (Sydney, Cooks River): three short pedestrian bridges (each under 50 m) would substantially improve walkable access; pedestrian-only bridges are far cheaper than road bridges — [City Futures blog](https://blogs.unsw.edu.au/cityfutures/?p=2229)
- **Equity metrics**: Bruno defines F15 and a Gini over individuals sorted by proximity time — [arXiv](https://arxiv.org/html/2408.03794v1)

### Inferences
- Link-gain scoring is directly relevant to Gabriela's Mureș crossings strategy and scenario 11 (south-bank link). The procedure:
  1. Add each candidate footbridge or crossing as an edge in the walk/bike graph.
  2. Recompute PT_k and F15.
  3. Report Δ population reaching each category within 15 minutes, per candidate.
  This is a brute-force version of Zhang & Khani. It is cheap with pandana when there are fewer than about 50 candidates.
- Facility location for Arad: run MCLP or greedy per category with candidate sites at:
  - vacant/brownfield parcels from OSM landuse,
  - ground floors on main streets,
  - the PMUD neighbourhood-hub sites (scenario 13).
  Covered population and Δ F15 per added facility give a "next best facility" ranking for the council. The Python libraries **spopt** (PySAL: LSCP, MCLP, p-median, p-center) and PuLP/OR-Tools solve these quickly at city scale. spopt was not verified in this session's sources.
- The Palma ratio (top 10% / bottom 40%) is easy to add next to the Gini. It is not in Bruno; no source was retrieved for its use in 15-minute studies.

### Gaps
- No paper found that applies MCLP specifically to a European mid-sized city's 15-minute goal; the closest examples are Chinese and Toronto cases.
- The spopt documentation was not fetched this session (known PySAL package; verify the API before use).
- Full texts of the Verma & Ukkusuri and the 2025 missing-links papers were not accessible (Nature redirect, mirror only).

## 4. Published case studies in European / Central-Eastern European / Romanian cities

### Takeaway
Romania already has several 15-minute studies: Bucharest (TR Part A 2025), Cluj-Napoca vs Pécs (2025), Timișoara (disability-focused, 2025) and a 15-city Romanian conference paper. None appears to be a full OSM network-based proximity index with optimisation. An Arad study combining a Bruno-style index with location and link optimisation would fill that gap.

### Cited Findings
- **Bucharest**: Profiroiu, Constantin, Profiroiu, Delcea, Nica, Ionescu, Cotfas (2025), "The 15-minute challenge: Evaluating the gaps in accessibility and urban mobility", Transportation Research Part A 195, 104453, DOI 10.1016/j.tra.2025.104453.
  - Composite indices: learning & healthcare; wellbeing; essential services & mobility; food.
  - Methods: geospatial analysis plus Python cluster analysis across 6 districts.
  - Findings: District 2 aligns best with the 15-minute model; peripheral District 6 lacks mobility and healthcare access.
  - Data sources not visible (paywall).
  — [IDEAS](https://ideas.repec.org/a/eee/transa/v195y2025ics0965856425000813.html)
- **Cluj-Napoca vs Pécs** (Urban Science 2025, 10(4):180): GIS-based assessment of urban functionality through the 15-minute lens — [MDPI](https://www.mdpi.com/2413-8851/10/4/180)
- **Timișoara**: Tănase & Povian (2025), Sustainability 17(19):8727. A survey of 605 residents set accessibility priorities for people with disabilities, adapting Moreno's dimensions — [MDPI](https://mdpi.com/2071-1050/17/19/8727). Also the "false proximity" preprint above — [Preprints](https://www.preprints.org/manuscript/202508.1605)
- **15 Romanian cities**: an ERSA conference paper measuring walking times to frequent services (details not verified) — [ERSA PDF](https://airdrive.eventsair.com/eventsairwesteuprod/production-ersa-public/ab272fa760534dc7a5add00c36b577a0)
- **Global benchmark** including European mid-sized cities: the Bruno et al. platform (about 10,000 cities) — [CSH](https://csh.ac.at/publication/a-universal-framework-for-inclusive-15-minute-cities/)
- **Poland**: a 2025 Silesian University of Technology management paper on 15-minute cities (Naramski & Herman; contents not verified) — [PDF](https://managementpapers.polsl.pl/wp-content/uploads/2025/12/234-Naramski-Herman.pdf)

### Inferences
- Check whether Arad appears on Bruno's platform (whatyoucanreachin15min / 15-minute city platform). If it does, report the published Arad PT and F15 and compare them with our OSM-validated recomputation. The platform URL was not verified this session.
- The Timișoara work (other team) is disability-focused. Arad can differentiate by being network-based and optimisation-based, and could add a "reduced walking speed" variant (e.g. 3 km/h for elderly users) to address inclusion (the Pozoukidou pillar).

### Gaps
- Whether Arad is covered by the Bruno platform: not checked.
- No CEE mid-sized city case with explicit facility location or link optimisation was found.

## 5. Which 2–4 methods give the most value for Arad, with concrete steps

### Takeaway
The recommended set, given the OSM GeoPackage, no GTFS and the SUMO car model:
1. Bruno-style proximity-time index (walk + bike) with F15 and Gini on 200 m hexagons, population from the JRC 100 m census grid.
2. Greedy / MCLP "next best facility" per service category.
3. Candidate-link accessibility-gain scoring for Mureș footbridges, rail or ring-road crossings and filtered-permeability links.
4. Optionally, 2SFCA for capacity-limited services (schools, GPs).

SUMO stays the tool for the car-side effects of scenarios. The accessibility work measures the walk/bike benefit.

### Cited Findings
- The proximity-time and F15/Gini formulas, data and 200 m hexagons: [Bruno et al. arXiv](https://arxiv.org/html/2408.03794v1)
- Greedy is near-optimal for amenity placement (code available): [Huang & Khalil](https://arxiv.org/abs/2212.05192v1)
- Set-covering + knee-point for "how many facilities are enough": [Wang et al. 2024](https://doaj.org/article/68463bf054154c9daf135e631ae28585)
- Link-criticality / missing-link scoring: [Verma & Ukkusuri 2023](https://repository.tudelft.nl/record/uuid:b3beb4c2-3fc2-46b0-b94c-dbbc816fefcf); [Zhang & Khani](https://experts.umn.edu/en/publications/identifying-critical-links-in-transportation-network-design-probl/); [UNSW bridges](https://blogs.unsw.edu.au/cityfutures/?p=2229)
- Population grid: [JRC-ESTAT 100 m](https://data.jrc.ec.europa.eu/dataset/98336641-fd1c-4992-8c7b-c470dd5eb81e). Fast queries: [pandana](https://udst.github.io/pandana/tutorial.html) / [pandarm via pyrosm](https://pyrosm.readthedocs.io/en/stable/graphs.html)

### Inferences (concrete steps, all in Python, feasible in a few days each)

**Method 1: Arad 15-minute index (baseline).**
1. Build the walk graph from the GeoPackage roads (or OSMnx `graph_from_polygon(arad_boundary, network_type="walk")`, plus a "bike" variant). Walk speed 4.8 km/h (with a 3.6 km/h elderly variant); bike about 15 km/h. Snap to graph nodes.
2. Map OSM POI tags onto Bruno's 9 categories. Validate counts for schools, GPs/clinics, pharmacies and supermarkets against official lists; note the gaps.
3. Population: clip the JRC 100 m 2021 grid to Arad. Optionally disaggregate it onto residential buildings (footprint area × building:levels).
4. Run pandana `nearest_pois` (k = 1..20) per category. Average to the 200 m hex grid (H3 resolution 9 is about 174 m edge, close to 200 m). Compute PT_k, PT_city, F15 and the Gini. Also compute per-category maps: "% of residents within 15 min of a GP", and so on.
5. Outputs for the council: a hex map of PT, category coverage bars, and a list of the worst neighbourhoods by F15.

**Method 2: "Next best facility" location-allocation.**
1. Candidate sites: vacant or brownfield landuse polygons, commercial ground floors, PMUD hub locations, school yards.
2. For each weak category (likely healthcare, culture, supplies in the periphery), run greedy MCLP: add the facility that covers the most currently uncovered population within 15 minutes; repeat p = 1..10.
3. Plot the marginal F15 gain curve (knee point = "enough facilities").
4. Report: "3 new GP points at X, Y, Z raise healthcare F15 from a% to b%."

**Method 3: Link-gain scoring (bridges, crossings, filtered permeability).**
1. Candidates:
   - Gabriela's Mureș crossing proposals and scenario 11 (south-bank link).
   - Railway underpasses.
   - Ring-road crossings (scenario 2 junctions).
   - Paths through superblocks.
2. Insert each candidate edge, recompute PT and F15, and record Δ residents gaining 15-minute access and Δ mean PT.
3. Rank by gain per metre or per estimated cost.
4. Use the SUMO run for the same scenario to show the car-side cost or benefit next to it. This is a two-sided evidence table: walk/bike gain from the accessibility model, car delay from SUMO.

**Method 4 (optional): 2SFCA for schools / GPs.** Only if capacity data exist (pupil numbers, doctors per practice). Shows where supply is short even though a facility is near (crowding), which cumulative measures miss.

**Not recommended now**:
- Utility-based measures (no demand model).
- Transit accessibility with r5py (no GTFS; revisit if CTP Arad tram/bus GTFS appears).
- GPS-usage analysis à la Abbiasov (no mobile data).

### Gaps
- Arad's boundary choice (administrative UAT vs built-up area) changes F15; it should be decided and stated.
- Capacity data for schools and GPs in Arad: availability unknown.
- OSM POI completeness in Arad: unmeasured until the validation pass is done.
