# Open and obtainable datasets for Arad, Romania (traffic and 15-minute accessibility)

Research date: 15 December 2026. "Verified" means checked in this session against the live catalogue, API or file. Anything marked **[REQUEST]** needs an application, a licence or a manual export.

## 1. Public transport: GTFS for CTP Arad, route and stop lists, SUMO import, use for accessibility

### Takeaway
There **is** a GTFS feed for CTP Arad. It is unofficial (built by TransitData / gtfs.ro, not by CTP) and listed in the Mobility Database as `mdb-3595`. I downloaded it: 299 stops, 29 routes (8 tram, 21 bus), and service from 2 Oct 2026 to 4 Apr 2027. It has 299 stops against the 27 bus stops plus 106 tram stops in OSM, so it should replace OSM as the source of stops and routes. Import it into SUMO with `gtfs2pt.py`, and use it in r5py or OpenTripPlanner for transit isochrones.

### Cited Findings
- The Mobility Database catalogue lists `mdb-3595`, "Compania de Transport Public Arad", GTFS, `is_official = False`, status active. Direct URL `https://external.gtfs.ro/cities/ro-arad.zip`, mirror `https://files.mobilitydatabase.org/mdb-3595/latest.zip`. Bounding box 46.1186–46.2527 N, 21.1909–21.5937 E (extracted 19 Oct 2026). Features: Feed Information, Headsigns, Route Colors, Shapes. — [Mobility Database catalogue CSV](https://files.mobilitydatabase.org/feeds_v2.csv)
- Contents of the feed as downloaded on 15 Dec 2026 (verified):
  - `agency.txt` names "CTP Arad" (http://www.ctparad.ro/, Europe/Bucharest).
  - `feed_info.txt` gives publisher "TransitData" (https://transitdata.eu), version 1.40.
  - Files: `stops.txt` (299 stops, with lat/lon), `routes.txt` (29 routes: route_type 0 = tram ×8, route_type 3 = bus ×21), `trips.txt` (3,148 trips), `stop_times.txt`, `shapes.txt`, `calendar.txt`.
  - Service IDs are LV (Mon–Fri), S (Sat) and D (Sun), valid 20261002–20270404.
  - Routes include trams 1, 1b, 3, 6, 7, 15, 16 and 18b, and buses 18A, 19, 21, 31, 39b, 41, 46, 48, 49, 49b, 52, 54, 60 and 7A. There are also lines to Ghioroc and Vladimirescu ("GH - POD", "VL - POD") and lines named Santoma, Raza de Soare, IAS ArNou, IAS Muresul and GEN4+LTB.
  — [mdb-3595 latest.zip](https://files.mobilitydatabase.org/mdb-3595/latest.zip)
- The same gtfs.ro family hosts feeds for other Romanian cities (Oradea, Constanța, Craiova, Iași, Zalău, Sinaia). The Timișoara operator SMTT publishes its own **official** feed (`mdb-2868`, https://smtt.ro/transit/gtfs/maps/smtt-timisoara-ro.zip). — [Mobility Database catalogue CSV](https://files.mobilitydatabase.org/feeds_v2.csv)
- Railway feeds that cover Arad station:
  - `mdb-3236`, "S.C. Informatică Feroviară S.A. open data converted to GTFS", https://jbb.ghsq.de/gtfs/ro-railway.gtfs.zip. Licence: Romanian Open Government Licence (OGL-ROU-1.0).
  - `mdb-1104`, all CFR and private rail operators, from the data.gov.ro exporter (https://github.com/vasile/data.gov.ro-gtfs-exporter).
  — [Mobility Database catalogue CSV](https://files.mobilitydatabase.org/feeds_v2.csv)
- A GitHub project, "Miqell24/arad-bus-map", is described in search snippets as a CTP Arad GTFS written from "Anexa 17 + TRASEE URBANE + BusMan timetables". The snippet says the city publishes no GTFS, and that some stop positions are approximate. The repository returned **HTTP 404** on 15 Dec 2026, so it is deleted or private. — [GitHub search result](https://github.com/Miqell24/arad-bus-map)
- Importing GTFS into SUMO uses `tools/import/gtfs/gtfs2pt.py`:
  - Inputs: `-n net.xml`, `--gtfs file.zip` (or a URL), `--date YYYYMMDD`, `--modes bus,tram`.
  - Three variants: (a) the default, which routes by shortest path or uses `shapes.txt`; (b) `--osm-routes osm_ptlines.xml --repair`; (c) `--stops osm_stops.add.xml`, which the docs recommend. For (b) and (c), build the network with `netconvert --ptstop-output --ptline-output`.
  - Outputs: `pt_vtypes.xml`, `gtfs_publictransport.add.xml` (stops and routes) and `gtfs_publictransport.rou.xml` (vehicles). With options (b) and (c) it also writes `gtfs_missing.xml`.
  - Load the outputs as additional files in this order: vtypes, stops, vehicles.
  - Only bus and tram can be mapped without OSM edge types. Choose the date manually and check school holidays.
  — [SUMO GTFS tutorial](https://sumo.dlr.de/docs/Tutorials/GTFS.html)
- An example call for Arad: `python $SUMO_HOME/tools/import/gtfs/gtfs2pt.py -n arad.net.xml.gz --gtfs ro-arad.zip --date 20261209 --modes bus,tram`. The date 20261209 is a Wednesday inside the LV validity window. The pattern is from [SUMO GTFS tutorial](https://sumo.dlr.de/docs/Tutorials/GTFS.html); the date comes from the feed's calendar.txt.

### Inferences
- 299 GTFS stops against 133 stops in OSM confirms that OSM bus stops are under-mapped. Use GTFS `stops.txt` as the stop layer for "distance to nearest stop" accessibility. The stops could also be added to OSM if the licence allows; it is not stated (see Gaps).
- `calendar.txt` has no weekday exceptions (no `calendar_dates.txt`). Pick an ordinary term-time weekday.
- `gtfs2pt.py` expects `calendar_dates.txt` to exist. If it errors, add an empty file with just the header row. This is an inference from the input list in the tutorial; I did not test it.
- For transit accessibility, r5py and OpenTripPlanner both take the GTFS zip plus an OSM PBF directly. pgRouting has no native GTFS support, so with pgRouting, limit the analysis to walking and cycling plus "walk to nearest stop".

### Gaps
- **Licence of the gtfs.ro / TransitData Arad feed is not stated** in the catalogue: there is no `urls.license` field and no attribution file in the zip. Contact TransitData (https://transitdata.eu) before redistributing it.
- I found no **official** CTP feed, and data.gov.ro has no Arad public-transport dataset (verified via the data.gov.ro API `q=arad`).
- I did not open the route and timetable pages on ctparad.ro; the site responded with HTTP 200. I checked transit.land: its API needs a key and returned "Unauthorized", so I could not search it.
- I found no ridership or passenger-count data. CTP's ticketing app is arad-transport.telelink.city, listed as `agency_fare_url`. Boardings by stop would need a **[REQUEST]** to CTP Arad.

## 2. Traffic counts: national census (CNAIR/CESTRIN), PMUD Arad, commercial and crowd sources

### Takeaway
The national road traffic census produces AADT, called MZA ("media zilnică anuală", the annual average daily traffic) in Romanian, by road section. The 2020 round was moved to **2022** because of COVID. CESTRIN publishes the 2022 results only as an interactive ArcGIS viewer, with no download. A new census round ran in April 2026, but its results are not yet published. The Arad PMUD (2016, Sigma Mobility Engineering) is the only source of urban counts, and it is a PDF.

### Cited Findings
- The 2020 general census was postponed to 2022 because of the pandemic. The census runs roughly every five years and combines manual and automatic counts. — [alba24.ro](https://alba24.ro/vineri-recensamantul-circulatiei-rutiere-in-judetul-alba-categoriile-de-vehicule-vizate-933131.html); [alba24.ro 2026](https://alba24.ro/21-aprilie-incepe-recensamantul-general-al-circulatiei-rutiere-pe-drumurile-din-romania-ce-date-colecteaza-autoritatile-si-de-ce-1131879.html)
- A new general census started on **21 April 2026**. In the Timișoara regional directorate (DRDP Timișoara) it covers motorways in Alba, Arad, Hunedoara and Timiș, and national roads in Arad, Caraș-Severin, Hunedoara and Timiș. It is coordinated by CESTRIN under the Ministry of Transport. — [alba24.ro, 2026](https://alba24.ro/21-aprilie-incepe-recensamantul-general-al-circulatiei-rutiere-pe-drumurile-din-romania-ce-date-colecteaza-autoritatile-si-de-ce-1131879.html)
- CESTRIN built a web-GIS app showing MZA from the **2022** census, with classes from under 5,000 to over 25,000 veh/day. Section values are length-weighted averages of subsections. The article does not mention any download. — [puterea.ro, 8 Feb 2024](https://www.puterea.ro/aplicatie-cestrin-care-permite-vizualizarea-datelor-de-trafic-la-nivel-de-drum/)
- The app is at https://cestrin.maps.arcgis.com/apps/webappviewer/index.html?id=a951c7ba57074b869e6c55d379e41210 and is titled "Media zilnică anuala - 2022, Centrul de Studii Tehnice Rutiere și Informatică". Its web map `8772fef68a0b44348450cea11fef9bde` has one layer, "Media zilnică anuală - 2022", served through a proxied FeatureService `mza2022_ansamblu`. Direct REST queries to that service return HTTP 403. — verified via [ArcGIS item data](https://www.arcgis.com/sharing/rest/content/items/a951c7ba57074b869e6c55d379e41210/data?f=json)
- A 2015 census exists. Press reports cite national headline values, such as the Bucharest ring road at about 16,988 veh/day. — [spotmedia.ro / wall-street.ro search results](https://spotmedia.ro/stiri/social/topul-drumurilor-care-au-cel-mai-mare-trafic-din-romania)
- The Arad PMUD is the "Plan de Mobilitate Urbană Durabilă pentru Municipiul Arad, Raport final, Septembrie 2016", by Sigma Mobility Engineering. It is a PDF on the city portal and includes a methodology chapter; I did not see the counts chapter. — [primariaarad.ro PDF](https://portal2.primariaarad.ro/dm_arad/portal.nsf/52E72310809C08F1C2258776003E877E/$FILE/p954.pdf)
- The neighbouring town of Sântana has a published PMUD (2020). — [primariasantana.ro](https://www.primariasantana.ro/media/uploads/2020/05/21/pmud-oras-santana.pdf)
- AGERPRES reported in August 2026 on rising traffic in Arad in summer, with diaspora traffic at the western border, and on measures to ease flow. — [agerpres.ro, 3 Aug 2026](https://agerpres.ro/2026/08/03/arad-trafic-in-crestere-si-masuri-de-fluidizare-in-vestul-tarii-multi-romani-din-europa-vin-in-conce--1581669)

### Inferences
- **How to get MZA for DN7, DN69, DN79, DN7B and A1 around Arad:**
  1. Read the values off the CESTRIN 2022 viewer by clicking each section; the viewer does show attributes.
  2. Or **[REQUEST]** the census tables from CESTRIN or CNAIR DRDP Timișoara, citing Law 544/2001 on access to public information. Ask for MZA by vehicle category and the hourly/daily coefficients. The 2026 round should be published in 2027.
- **How to use MZA in SUMO:**
  1. Convert AADT to peak-hour volume using a K-factor, typically around 8–10 % of AADT. Ideally use CESTRIN's own hourly coefficients.
  2. Split cars from trucks with the census vehicle categories.
  3. Write the result as edge counts in `routeSampler.py` or `flowrouter.py` format, or as `--edgedata-files` for calibrators.
  4. Replace the Timișoara-copied gate flows on the external cordon roads with these.
- Internal city demand (the 6,000 trips/h) cannot come from the national census, because that census covers only national roads. Options: the PMUD 2016 counts (PDF), new counts by the students themselves, or Telraam.
- PMUD values from 2016 are old. Scale them with national traffic growth, or with the 2022 vs 2015 ratio on DN7.

### Gaps
- I could not extract numeric MZA values for the Arad sections. The FeatureServer is restricted (403), and I did not get access through the viewer.
- I found no 2015 per-section dataset online.
- TomTom Traffic Index: Arad is not among the indexed cities as far as I know, but I did not verify this. TomTom Move and O/D Analysis are commercial **[REQUEST/licence]**.
- Waze for Cities requires a government partner, so it is **[REQUEST]** through Primăria Arad.
- Google typical traffic cannot be exported under the Google Maps terms; use it only for visual comparison.
- Telraam: I did not verify whether any counters exist in Arad. Check https://telraam.net/en/map.

## 3. Population: census, grids, commuting, Urban Audit

### Takeaway
Use the **Eurostat GEOSTAT 2021 1 km census grid**, which is official INS census data, or the **JRC-ESTAT 100 m census grid 2021** derived from it, for population distribution. Add the GHSL or WorldPop 100 m rasters for detail. Disaggregate to buildings using OSM building footprints. Arad's Urban Audit transport data is old, because the Romanian Urban Audit project ended in 2018.

### Cited Findings
- The GEOSTAT 2021 census grid is published in three versions (13 Mar 2023, 16 Jun 2024, 22 Jan 2025). It comes as polygon or raster, in CSV or GPKG, in EPSG:3035, as ZIP files. Users must accept the terms of use before download. — [Eurostat GISCO GEOSTAT](https://ec.europa.eu/eurostat/en/web/gisco/geodata/population-distribution/geostat)
- The direct folder holds `Eurostat_Census-GRID_2021_V1-0.zip` (about 178 MB, EU-wide; filter by RO). In R, `giscoR::gisco_get_grid()` gives a 1 km grid with column `TOT_P_2021`. — [GISCO index](https://gisco-services.ec.europa.eu/pub/population-grid/2021); [giscoR README](https://cran.r-project.org/web/packages/giscoR/readme/README.html)
- The JRC-ESTAT Census Population Grid 2021 (100 m) is derived from the 1 km census grid by dasymetric mapping. — [JRC Data Catalogue](https://data.jrc.ec.europa.eu/dataset/98336641-fd1c-4992-8c7b-c470dd5eb81e)
- GHSL download portal (GHS-POP, GHS-BUILT, GHS-SMOD; global, so it covers Arad) is reachable (HTTP 200). — [GHSL download](https://ghsl.jrc.ec.europa.eu/download.php)
- WorldPop's 100 m population listing is reachable (HTTP 200). — [WorldPop](https://hub.worldpop.org/geodata/listing?id=29)
- INS TEMPO-Online (the statistical database) is reachable. — [TEMPO-Online](http://statistici.insse.ro:8077/tempo-online/)
- The INS Arad county office publishes county tables. One example is `TRN103B.AR` (a transport table; I did not inspect its contents). — [arad.insse.ro PDF](https://arad.insse.ro/wp-content/uploads/2025/04/TRN103B.AR_.pdf)
- Arad is one of 35 Romanian cities in the Eurostat Urban Audit. The Romanian Urban Audit project ended in August 2018. — [Eurostat urb_esms_ro](https://ec.europa.eu/eurostat/cache/metadata/EN/urb_esms_ro.htm)
- Arad's codes are under **RO008** (RO008C1, RO008F), not RO007, which appears to be Bacău. The transport table is `urb_ctran`. — [Eionet vocabulary](https://dd.eionet.europa.eu/vocabulary/eurostat/cities/view?page=531); [Eurostat urb_esms](https://ec.europa.eu/eurostat/cache/metadata/EN/urb_esms.htm)
- Local press notes that Arad municipality's electoral lists exceed the census population by more than 6,000 people. — [mediafax.ro](https://www.mediafax.ro/social/in-municipiul-arad-listele-de-electori-cuprind-cu-peste-6-000-de-persoane-mai-mult-decat-populatia-9551140/amp)

### Inferences
- **Recalibrating demand with SUMO activitygen:**
  1. Population per zone comes from the census grid cells, intersected with SUMO TAZ polygons.
  2. Workplaces and schools come from OSM and the ministry lists in section 5.
  3. Car ownership and modal split come from Urban Audit `urb_ctran` or PMUD 2016.
  4. activitygen needs a `stat.xml` file with households, streets, schools and city gates. Docs: https://sumo.dlr.de/docs/activitygen.html (reachable).
  5. External gates come from the census MZA values in section 2.
- **Commuting:** census 2021 commuting flows by locality (navetism) would give the O/D between Arad and its suburbs (Vladimirescu, Șofronea, Livada, Zimandu Nou and others). Check the INS RPL2021 results tables, or **[REQUEST]** a custom tabulation from INS.

### Gaps
- I did not confirm the exact INS 2021 commuting table names in TEMPO, or whether they are published at locality level.
- I did not retrieve Arad's `urb_ctran` values (modal split, car ownership).
- No building-level population dataset for Arad was found. Building-level estimates must be derived from OSM buildings or the GHS-BUILT volume.

## 4. Cycling and walking: Strava Metro, bike sharing, OSM network completeness

### Takeaway
Strava Metro is free, but only by application: there is one track for public bodies and advocacy groups and a separate academic programme with annual calls. I found no Arad city bike-share feed. The only GBFS feed in Arad county is **Velo Sântana** (Sântana, about 25 km north).

### Cited Findings
- Strava Metro has been free since 2020 for qualifying organisations (planners, city governments, advocates), by application. — [bicycleretailer.com](https://bicycleretailer.com/industry-news/2020/09/23/strava-metro-now-free-urban-planners-and-advocates); [road.cc](https://road.cc/index.php/news/strava-metro-made-free-cities-worldwide-inc-uk-277485/)
- A separate **Strava Metro academic research programme** started in 2024. A committee scores applications, and successful applicants get one year of access. A third-year call is reported. — [endurance.biz 2024](https://endurance.biz/2024/industry-news/strava-introduces-metro-academic-research-initiative/); [sgieurope.com](https://www.sgieurope.com/brands/strava-opens-metro-academic-program-for-third-year/123202.article)
- A 2026 arXiv paper notes that Metro access remains restricted to single cities and subject to policy changes. — [arXiv 2603.00095](https://arxiv.org/pdf/2603.00095)
- Platform: https://metro.strava.com/ (reachable).
- The Mobility Database lists `gbfs-santana_bikecity`, "Velo Sântana", Arad county, at https://santana.publicbikesystem.net/customer/gbfs/v3.0/gbfs.json, licensed CC-BY-4.0. It lists no Arad-city bike share. — [Mobility Database catalogue CSV](https://files.mobilitydatabase.org/feeds_v2.csv)

### Inferences
- **[REQUEST]** Strava Metro through the university (academic call) or through Primăria Arad. Its counts are biased towards sporty cyclists, so use them for relative route popularity, not absolute volumes.
- Pedestrian and cyclist demand in SUMO: there is no count data, so generate it with activitygen or `randomTrips.py --pedestrians` / `--persontrips`, using modal-split shares from PMUD 2016.
- Check OSM completeness with an Overpass query for `highway=footway|cycleway|path` and `sidewalk=*` within the Arad boundary, comparing against total road length. Alternatively, build walking networks in OSMnx with `network_type="walk"`, which assumes walkable roads by default and so masks missing sidewalk tags.

### Gaps
- I did not run the OSM footway/cycleway completeness numbers.
- Any Arad bike-share scheme (for example a municipal "Arad Bike") was not found in GBFS catalogues.

## 5. Services and POIs: OSM, Overture, official ministry lists

### Takeaway
Combine OSM, Overture Places and official lists that can be geocoded:
- **Pharmacies:** Ministry of Health 2022 list, with an Arad.xls file, CC-BY-4.0.
- **GPs and contracted providers:** CNAS lists of contracted medical providers.
- **Streets:** an Arad street nomenclature on data.gov.ro.

The schools list is in SIIIR / edu.ro "Rețea școlară", but I did not find a clean CSV.

### Cited Findings
- data.gov.ro has "Situatia farmaciilor din Romania - 2022" (Ministerul Sănătății, CC-BY-4.0), including **Arad.xls**. Earlier editions exist for 2016 and 2019 (UK-OGL). — [data.gov.ro Arad.xls](https://data.gov.ro/dataset/6cc57c92-859f-4afa-aece-aaf8e4022ef5/resource/9aca2f00-036c-4597-bee5-eab0a2b6f136/download/arad.xls)
- data.gov.ro has CNAS-type lists of contracted medical providers, "lista-furnizori" (CC-BY-4.0, updated 15 Apr 2026, XLS of ambulatory and clinical contracts). It also has "denumire-furnizori-de-servicii-medicale-pe-specialitati-si-judete" (CC-BY-4.0, data as of 31 Mar 2025). — [data.gov.ro API](https://data.gov.ro/api/3/action/package_search?q=farmacii)
- Other Arad datasets on data.gov.ro:
  - "nomenclator-strazi-judetul-arad", the Arad county street nomenclature (MFP, UK-OGL, 2016).
  - "unitati-sanitare-si-paturi" (health units).
  — [data.gov.ro API search "arad"](https://data.gov.ro/api/3/action/package_search?q=arad)
- The school network is managed in SIIIR. edu.ro says the network is published each year for the following school year. — [edu.ro Rețea școlară](https://www.edu.ro/retea-scolara)
- The Overture Maps Places guide is reachable. Overture is a global dataset, so it covers Romania; the format is GeoParquet. — [Overture docs](https://docs.overturemaps.org/guides/places/)

### Inferences
- Pharmacy and GP lists contain addresses, not coordinates. Geocode them against the street nomenclature, OSM `addr:*` tags or Nominatim, then check them against OSM `amenity=pharmacy|doctors|school|kindergarten`.
- Overture Places uses the CDLA-Permissive-2.0 licence for most sources, so it can fill commercial-POI gaps. I am stating the licence from Overture's general documentation; I did not check it this session.
- For schools and kindergartens, try data.gov.ro searches for "unitati de invatamant" or "retea scolara", or export the SIIIR public list for Arad county. Otherwise **[REQUEST]** it from ISJ Arad (the county school inspectorate).

### Gaps
- I found no downloadable CSV at "data.edu.ro". The domain did not appear in search results, so its existence is unconfirmed.
- I did not verify a CNAS Arad family-doctor list (CAS Arad, https://www.casan.ro/casar/). It is likely published as PDF or XLS on the CAS Arad site.

## 6. Air quality and tools

### Takeaway
Official air-quality data is ANPM's RNMCA, published on calitateaer.ro. Arad stations appear on aggregators as Str. Ioan Fluieraș / Str. Bucegi, Calea Iuliu Maniu, and Zona Pasaj Micalaca. No Sensor.Community sensors were reporting within 8 km of Arad at the time of the check.

### Cited Findings
- AQICN attributes its Arad data to ANPM (calitateaer.ro), at stations "Str. Ioan Fluieras" and "Zona Pasaj Micalaca". — [aqicn.org](https://aqicn.org/city/romania/arad/str.-ioan-fluieras); [aqicn.org](https://aqicn.org/city/romania/arad/zona-pasaj-micalaca/)
- IQAir lists Arad-RNMCA stations at Strada Bucegi and Calea Iuliu Maniu. — [IQAir](https://www.iqair.com/af/romania/arad/arad/arad-strada-bucegi)
- The calitateaer.ro portal responds (HTTP 200). — [calitateaer.ro](https://www.calitateaer.ro)
- The Sensor.Community API `area=46.18,21.32,8` returned 0 sensors on 15 Dec 2026. This endpoint returns only sensors that reported in the last 5 minutes. — [Sensor.Community API](https://data.sensor.community/airrohr/v1/filter/area=46.18,21.32,8)
- Tools:
  - SUMO activitygen: [docs](https://sumo.dlr.de/docs/activitygen.html)
  - `gtfs2pt.py`: [docs](https://sumo.dlr.de/docs/Tutorials/GTFS.html)

### Inferences
- **Isochrones for the course (pgRouting):**
  1. Load OSM into PostGIS with osm2pgrouting.
  2. Set cost = length / 1.39 m/s for walking (about 5 km/h) and length / 4.2 m/s for cycling (about 15 km/h).
  3. Run `pgr_drivingDistance` from each service, with a 900 s cutoff.
  4. Build a polygon with `ST_ConcaveHull` or `pgr_alphaShape`, then intersect with the census grid to count population served.
- r5py or OpenTripPlanner add transit isochrones from the CTP GTFS above.
- OSMnx (`graph_from_place("Arad, Romania", network_type="walk")`) is useful for quick prototyping.

### Gaps
- I did not confirm the official station codes (for example AR-1/AR-2/AR-3) or historical download options on calitateaer.ro. Historical hourly data may need an **[REQUEST]** to APM Arad (the county environmental protection agency). EEA's air-quality download service is an alternative.
- I did not check uRADMonitor coverage in Arad.
