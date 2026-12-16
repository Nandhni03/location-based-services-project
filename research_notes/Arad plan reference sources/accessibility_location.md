# Reference sources: accessibility, 15-minute city, isochrones and facility location (Arad project)

Verification key: **[V-DOI]** = metadata checked against the Crossref record for the DOI on 2026-12-16; **[V-page]** = checked on the publisher, repository or official page; **[partly]** = some details checked, rest from secondary pages; **[unverified]** = not confirmed on a real page.

## 1. Origin, definition and critiques of the 15-minute city (chrono-urbanism, Paris)

### Takeaway
The canonical source is Moreno et al. (2021) in *Smart Cities*, which defines the 15-minute city through "chrono-urbanism" and four dimensions (density, proximity, diversity, digitalisation). The best critical reviews are Khavarian-Garmsir et al. (2023, *Land*), Pozoukidou & Chatziyiannaki (2021, *Sustainability*) and Logan et al. (2022, *Cities*), which also shows how to measure an "x-minute city".

### Cited Findings
- **Moreno, C., Allam, Z., Chabaud, D., Gall, C., & Pratlong, F. (2021). Introducing the "15-Minute City": Sustainability, resilience and place identity in future post-pandemic cities. *Smart Cities*, 4(1), 93–111. https://doi.org/10.3390/smartcities4010006** [V-page]. The founding paper. Defines a city where residents reach basic services on foot or by bicycle in about 15 minutes, built on chrono-urbanism: "the quality of urban life is inversely proportional to the amount of time invested in transportation" (Section 5). Four dimensions: density, proximity, diversity, digitalisation. *Supports:* our definition, the 15-minute threshold and our goal of cutting average trip time across Arad. — [MDPI](https://www.mdpi.com/2624-6511/4/1/6)
- **Khavarian-Garmsir, A. R., Sharifi, A., Hajian Hossein Abadi, M., & Moradi, Z. (2023). From Garden City to 15-Minute City: A historical perspective and critical assessment. *Land*, 12(2), 512. https://doi.org/10.3390/land12020512** [V-page]. Places the idea in the line of the garden city, neighbourhood unit and new urbanism. Main critiques: physical determinism (it sets "goals without specifying how or by what means they will be achieved"); too little on social, economic and environmental factors; one-size-fits-all risk ("each community needs a plan tailored to its geography"); lack of empirical evidence. *Supports:* our limitations section and the argument for tailoring to Arad's districts instead of copying Paris. — [MDPI](https://www.mdpi.com/2073-445X/12/2/512)
- **Pozoukidou, G., & Chatziyiannaki, Z. (2021). 15-Minute City: Decomposing the new urban planning eutopia. *Sustainability*, 13(2), 928. https://doi.org/10.3390/su13020928** [V-DOI]. Early review comparing Paris, Melbourne, Portland, Ottawa, etc. *Supports:* overview of city implementations. — [Crossref/DOI](https://doi.org/10.3390/su13020928)
- **Logan, T. M., Hobbs, M. H., Conrow, L. C., Reid, N. L., Young, R. A., & Anderson, M. J. (2022). The x-minute city: Measuring the 10, 15, 20-minute city and an evaluation of its use for sustainable urban design. *Cities*, 131, 103924. https://doi.org/10.1016/j.cities.2022.103924** [V-DOI; content not read, publisher page paywalled]. Measures network walking times to services for 10/15/20-minute thresholds and evaluates whether the x-minute idea is a useful design target. *Supports:* using several thresholds (10, 15, 20 min) in our sensitivity check. — [DOI](https://doi.org/10.1016/j.cities.2022.103924)
- **Paris implementation ("Paris ville du quart d'heure")**: the City of Paris's official dossier describes the programme launched in Anne Hidalgo's 2020 re-election campaign, with Moreno as adviser; Moreno's six social functions are living, working, healthcare, supplies, learning and leisure/fulfilment. — [Paris.fr dossier](https://www.paris.fr/dossiers/paris-ville-du-quart-d-heure-ou-le-pari-de-la-proximite-37); [Paris.fr interview with Moreno](https://www.paris.fr/pages/la-ville-du-quart-d-heure-est-une-reponse-a-l-urgence-climatique-et-sanitaire-15929) [V-page via search results; pages not read in full]

### Inferences
- Our "six needs" indicator (67%/70.1% of residents reach all six) maps directly onto Moreno's six social functions; cite Moreno 2021 for the concept and the Paris dossier for the six functions.
- Khavarian-Garmsir et al. give the vocabulary for a short "limitations" section: we say *how* (specific sites, crossings, transit), which answers their physical-determinism critique.

### Gaps
- No peer-reviewed ex-post evaluation of Paris's implementation was found in this pass; only official pages, press and a thesis. Do not claim measured Paris outcomes.
- Exact quotable sentences from Logan et al. (2022) were not read (paywall).

## 2. Bruno, Monteiro Melo, Campanelli, Loreto (2024), Nature Cities

### Takeaway
Exact citation verified. Method: hexagons (200 m side), OSRM walking/cycling times on OSM, per-category average time to the 20 nearest POIs, averaged across 9 categories, then population-weighted (WorldPop 100 m) to a city score; F15 = share of people with proximity time ≤ 15 min; plus a greedy redistribution algorithm. It is the closest published analogue to our `access15.py` + `optimise_access.py`.

### Cited Findings
- **Bruno, M., Monteiro Melo, H. P., Campanelli, B., & Loreto, V. (2024). A universal framework for inclusive 15-minute cities. *Nature Cities*, 1(10), 633–641. https://doi.org/10.1038/s44284-024-00119-4** [V-DOI]. Preprint: arXiv:2408.03794. — [Crossref/DOI](https://doi.org/10.1038/s44284-024-00119-4); [arXiv HTML](https://arxiv.org/html/2408.03794v1)
- Method (from the arXiv version): nine categories (outdoor activities, learning, supplies, eating, moving, cultural activities, physical exercise, services, healthcare); regular hexagonal grid with 200 m sides; travel times from OSRM on OpenStreetMap; per hexagon and category, average time to the 20 nearest POIs, averaged over categories = Proximity Time (PT); city PT = population-weighted average; population from WorldPop 100 m grid; inequality via Gini of PT. — [arXiv](https://arxiv.org/html/2408.03794v1)
- Optimisation: a greedy algorithm places one POI per iteration in the hexagon with highest unmet demand reachable within 15 minutes; used to show that redistributing existing services alone improves peripheral access. — [arXiv](https://arxiv.org/html/2408.03794v1)
- Quotable: "accessibility is not a 'currency' equally distributed in the population"; "the 15-minute city cannot be applicable everywhere" (low-density areas). — [arXiv](https://arxiv.org/html/2408.03794v1)
- Walking speed is not stated in the paper; it is implicit in OSRM's foot profile. — [arXiv](https://arxiv.org/html/2408.03794v1)

### Inferences
- Our method differs in one documented way: we use "reaches all six needs within 15 min" (a cumulative, all-categories test) and census 2021 residents, while Bruno et al. use an average time over categories and WorldPop. Report both framings or explain the choice.
- Their greedy POI placement legitimises our greedy site selection (15 sites → 83.7%).

### Gaps
- Published Nature Cities text was not readable (login redirect); method details come from arXiv v1 and may differ slightly in the final version.

## 3. Classic accessibility measures (Hansen, Geurs & van Wee, Levinson & King)

### Takeaway
Hansen (1959) is the founding gravity-based accessibility measure; Geurs & van Wee (2004) is the canonical review that classifies measures (infrastructure, location, person, utility) and components (land use, transport, temporal, individual). Isochrone/"reach all needs in 15 min" is a cumulative-opportunities (contour) location-based measure. Levinson & King give a practitioner manual.

### Cited Findings
- **Hansen, W. G. (1959). How accessibility shapes land use. *Journal of the American Institute of Planners*, 25(2), 73–76. https://doi.org/10.1080/01944365908978307** [V-DOI]. Defines accessibility as the potential of opportunities for interaction, opportunities weighted by an impedance (distance/time) function. *Supports:* the theoretical basis of any accessibility index. — [DOI](https://doi.org/10.1080/01944365908978307)
- **Geurs, K. T., & van Wee, B. (2004). Accessibility evaluation of land-use and transport strategies: review and research directions. *Journal of Transport Geography*, 12(2), 127–140. https://doi.org/10.1016/j.jtrangeo.2003.10.005** [V-DOI]. Canonical review; classifies cumulative-opportunity (contour) measures as location-based measures that are easy to communicate but treat all opportunities inside the threshold equally. *Supports:* naming our measure correctly and its limitation. — [DOI](https://doi.org/10.1016/j.jtrangeo.2003.10.005)
- **Levinson, D. M., & King, D. A. (2020). *Transport Access Manual: A Guide for Measuring Connection between People and Places*. Sydney: Committee of the Transport Access Manual, University of Sydney. ISBN 9781715886431. Open access (CC BY-NC 4.0).** [V-page]. Practitioner manual covering access concepts, equity, baseline trend analysis, performance monitoring and project evaluation. — [University of Sydney repository](https://ses.library.usyd.edu.au/handle/2123/23733); [NLA record](https://nla.gov.au/nla.obj-3145509212/view)
- **Levinson, D. M., & King, D. A. (2019). *A Political Economy of Access: Infrastructure, Networks, Cities, and Institutions*. Sydney: Network Design Lab.** [V-page]. Argues transport policy should be organised around access, not movement; explicitly a political rather than empirical work. — [University of Sydney repository](https://ses.library.usyd.edu.au/handle/2123/21629)

### Inferences
- In the report, call our 15-minute index a "cumulative-opportunities (isochrone) measure in the sense of Geurs & van Wee (2004)", citing Hansen (1959) as the gravity-based alternative.
- Levinson & King's "access, not mobility" framing supports the user's point: fix the problem with more transit options and proximity, not by moving congestion to another street.

### Gaps
- No specific page-numbered quote from Geurs & van Wee or Hansen was extracted (paywalled); the definitions above are standard but should be checked against the PDFs before quoting verbatim.

## 4. Isochrone tools: Valhalla, Conveyal R5, OpenStreetMap

### Takeaway
Valhalla's isochrone service returns time or distance contours as lines or polygons (options `contours`, `polygons`, `denoise`, `generalize`); Conveyal (R5) compares two regional analyses as a blue/red accessibility-difference map, the model for our "before vs after" maps. OSM data is ODbL and requires visible attribution.

### Cited Findings
- **Valhalla isochrone API reference** (Valhalla contributors, open source, MIT licence). `polygons`: rings returned as polygons; `denoise` 0–1 (default 1: only the largest contour per time); `generalize`: Douglas-Peucker tolerance in metres. [partly: official page exists but redirected on fetch; parameters confirmed through a mirror] — [Valhalla docs](https://valhalla.github.io/valhalla/api/isochrone/api-reference); [MapColonies mirror](https://mapcolonies.github.io/developer-portal/docs/MapColonies/openstreetmap/valhalla/osm-valhalla-isochrone)
- **Conway, M. W., Byrd, A., & van der Linden, M. (2017). Evidence-based transit and land use sketch planning using interactive accessibility methods on combined schedule and headway-based networks. *Transportation Research Record*, 2653(1), 45–53. https://doi.org/10.3141/2653-06** [V-DOI]. The citable paper behind Conveyal Analysis / R5 scenario planning. — [DOI](https://doi.org/10.3141/2653-06)
- **Conway, M. W., Byrd, A., & van Eggermond, M. (2018). Accounting for uncertainty and variation in accessibility metrics for public transport sketch planning. *Journal of Transport and Land Use*, 11(1). https://doi.org/10.5198/jtlu.2018.1074** [V-DOI]. Why to report percentiles of travel time. — [DOI](https://doi.org/10.5198/jtlu.2018.1074)
- **Conveyal docs, Regional analysis**: accessibility is "cumulative opportunity or decay-weighted access-to-opportunities metrics for each origin"; after choosing "Compare to", the map shows the difference, blue = gain, red = loss; aggregate results by population percentile ("90% of workers ... have access to more than ..."). [V-page] — [docs.conveyal.com/analysis/regional](https://docs.conveyal.com/analysis/regional)
- **OpenStreetMap copyright and licence**: data "licensed under the Open Data Commons Open Database License (ODbL) by the OpenStreetMap Foundation"; users must "provide credit to OpenStreetMap by displaying our attribution notice" and make clear the data is ODbL; derived databases must be shared under the same licence. Standard credit: "© OpenStreetMap contributors". [V-page] — [openstreetmap.org/copyright](https://www.openstreetmap.org/copyright)

### Inferences
- Our web app should use Conveyal's convention: a difference map (blue gain / red loss) plus a population-percentile summary, which planners already recognise.
- Every map and the app footer needs "© OpenStreetMap contributors, ODbL".

### Gaps
- Valhalla's pedestrian default `walking_speed` (believed 5.1 km/h) could not be confirmed: the dynamic-costing doc page did not load. Check https://valhalla.github.io/valhalla/sif/dynamic-costing/ before citing. [unverified]
- Valhalla has no peer-reviewed paper; cite the GitHub repository/docs with access date.

## 5. Facility location: maximal covering location problem and greedy guarantee

### Takeaway
Choosing a few sites to maximise residents within 15 minutes is the maximal covering location problem (Church & ReVelle 1974). Because coverage is monotone submodular, the greedy algorithm is guaranteed at least (1 − 1/e) ≈ 63% of the optimum (Nemhauser, Wolsey & Fisher 1978). Daskin (2013) is the textbook.

### Cited Findings
- **Church, R., & ReVelle, C. (1974). The maximal covering location problem. *Papers of the Regional Science Association*, 32(1), 101–118. https://doi.org/10.1007/BF01942293** [V-DOI]. Founding MCLP: place p facilities to maximise demand covered within a service distance/time. *Supports:* the formal name of what `optimise_access.py` solves. — [DOI](https://doi.org/10.1007/BF01942293)
- **Nemhauser, G. L., Wolsey, L. A., & Fisher, M. L. (1978). An analysis of approximations for maximizing submodular set functions—I. *Mathematical Programming*, 14(1), 265–294. https://doi.org/10.1007/BF01588971** [V-DOI]. Proves greedy achieves ≥ (1 − 1/e) of the optimum for monotone submodular maximisation under a cardinality constraint. *Supports:* a quality guarantee for our greedy 15-site result. — [DOI](https://doi.org/10.1007/BF01588971)
- **Daskin, M. S. (2013). *Network and Discrete Location: Models, Algorithms, and Applications* (2nd ed.). Hoboken, NJ: Wiley. ISBN 9780470905364. https://doi.org/10.1002/9781118537015** [V-DOI]. Standard textbook on covering, median and centre location models. — [DOI](https://doi.org/10.1002/9781118537015)
- Bruno et al. (2024) also use a greedy POI placement for 15-minute coverage (section 2). — [arXiv](https://arxiv.org/html/2408.03794v1)

### Inferences
- Report wording: "sites were chosen with a greedy heuristic for the maximal covering location problem (Church & ReVelle 1974), which is within 63% of the optimum in the worst case (Nemhauser et al. 1978) and usually much closer in practice." The guarantee applies when the objective is pure coverage; our "all six needs" objective is not strictly submodular, so state the guarantee with that caveat.

### Gaps
- None for the citations; the submodularity of our exact objective is an inference, not a published result.

## 6. Walking speed and stop catchment norms

### Takeaway
Use 1.2–1.4 m/s (4.3–5 km/h). Citable: Bohannon (1997) for comfortable adult speeds; Knoblauch et al. (1996) for field-measured pedestrian speeds (basis of the 1.2 m/s / 4 ft/s signal-timing standard). For stop catchments, El-Geneidy et al. (2014) give empirical evidence that the classic 400 m bus / 800 m rail rule is a simplification.

### Cited Findings
- **Bohannon, R. W. (1997). Comfortable and maximum walking speed of adults aged 20–79 years: reference values and determinants. *Age and Ageing*, 26(1), 15–19. https://doi.org/10.1093/ageing/26.1.15** [V-DOI]. Reference values of comfortable gait speed by age and sex. — [DOI](https://doi.org/10.1093/ageing/26.1.15)
- **Knoblauch, R. L., Pietrucha, M. T., & Nitzburg, M. (1996). Field studies of pedestrian walking speed and start-up time. *Transportation Research Record*, 1538(1), 27–38. https://doi.org/10.1177/0361198196153800104** [V-DOI]. Field measurements at 16 crosswalks in four urban areas, by age group. — [DOI](https://doi.org/10.1177/0361198196153800104); [PSU record](https://pure.psu.edu/en/publications/field-studies-of-pedestrian-walking-speed-and-start-up-time/)
- The US MUTCD uses 4.0 ft/s (1.2 m/s) for pedestrian clearance intervals. [partly, from search summary] — [FHWA report](https://www.fhwa.dot.gov/publications/research/safety/00103/00103.pdf)
- **El-Geneidy, A., Grimsrud, M., Wasfi, R., Tétreault, P., & Surprenant-Legault, J. (2014). New evidence on walking distances to transit stops: identifying redundancies and gaps using variable service areas. *Transportation*, 41(1), 193–210. https://doi.org/10.1007/s11116-013-9508-z** [V-DOI]. Montreal survey data on actual walking distances to bus and rail; supports varying catchments by mode instead of a fixed 400 m. — [DOI](https://doi.org/10.1007/s11116-013-9508-z)

### Inferences
- 5 km/h ≈ 1.39 m/s gives ~1.25 km in 15 min; 4.5 km/h (1.25 m/s, closer to older walkers) gives ~1.1 km. Stating our speed and one sensitivity run at the lower speed answers the inclusiveness critique.

### Gaps
- The exact 1.22 m/s and 15th-percentile values in Knoblauch et al. were not read in the full text. [unverified figure]
- No primary source was read for the "400 m bus / 800 m rail" norm itself (commonly attributed to TCRP Transit Capacity and Quality of Service Manual); cite El-Geneidy et al. instead.

## 7. Census population grids (Eurostat GEOSTAT 2021, Kontur)

### Takeaway
Eurostat/GISCO publishes the 2021 census population on the 1 km² INSPIRE grid (ETRS89-LAEA), mandated by Regulation (EU) 2018/1799; JRC downscales it to 100 m. Kontur publishes a global 400 m H3 hexagon population dataset on HDX (CC BY). Our project uses the teammate's census 2021 `pop_combined`; these are the citations for the inputs.

### Cited Findings
- **Eurostat (GISCO). Population grids – GEOSTAT, Census 2021, 1 km² grid, version 2021 (releases 13 Mar 2023, 16 Jun 2024, 22 Jan 2025), ETRS89/LAEA.** About 443 million residents on ~4.45 million cells; legal basis Commission Implementing Regulation (EU) 2018/1799. [V-page via search results] — [Eurostat GISCO population grids](https://ec.europa.eu/eurostat/web/gisco/geodata/population-distribution/population-grids); [Regulation (EU) 2018/1799](https://eur-lex.europa.eu/eli/reg_impl/2018/1799)
- **JRC-ESTAT Census Population Grid 2021 (100 m)**: dasymetric downscaling of the 1 km census counts using built-up volume; assumes residents proportional to residential built volume within each 1 km cell. — [JRC Data Catalogue](https://data.jrc.ec.europa.eu/dataset/98336641-fd1c-4992-8c7b-c470dd5eb81e)
- **Kontur (2020, updated 2023-11-01). *Kontur Population: Global Population Density for 400m H3 Hexagons*. Humanitarian Data Exchange (HDX). CC BY 4.0.** — [HDX](https://data.humdata.org/dataset/kontur-population-dataset)

### Inferences
- State the exact release used (e.g. GEOSTAT 2021 v. 22 Jan 2025 or Kontur 2023-11-01) and the downscaling assumption in the methods section.

### Gaps
- Which exact grid the teammate's `pop_combined` was built from should be confirmed with the teammate's notes (`other/for-nandhni`), not inferred here.
