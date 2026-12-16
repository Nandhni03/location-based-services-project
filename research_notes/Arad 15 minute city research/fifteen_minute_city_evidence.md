# 15-minute city and neighbourhood-scale interventions: implementations and measured outcomes (for Arad, RO)

Research date: 15 Dec 2026. Scope: definition and criticism, flagship cases (Paris, Barcelona), other cities, school streets, 30 km/h limits, accessibility measurement with OSM, cheap vs expensive. Evidence strength is marked: [peer-reviewed], [official/city], [press/advocacy], [modelled].

## 1. Definition of the 15-minute city and its criticisms

### Takeaway
Carlos Moreno (Sorbonne) proposed the concept in 2016: all basic daily needs reachable within 15 minutes on foot or by bike. There is no agreed way to measure it (thresholds, modes and service lists differ between studies). The criticism splits into conspiracy-driven backlash (Oxford 2023) and real concerns about gentrification, social exclusion, unequal access and limits for peripheral areas.

### Cited Findings
- Concept "initially formed by Carlos Moreno in 2016": a person should reach all basic living needs by foot or bike in under 15 minutes — [Logan et al., 15-min city lit review, McGill TRAM](https://tram.mcgill.ca/Research/Publications/15_Min_lit_review.pdf)
- No methodological consensus: studies use different distance thresholds, modes (walk vs cycle) and service sets, so results are hard to compare. In one meta-review 11 of 14 studies considered walking only and 9 of 14 used a 15-min threshold. Walking and cycling speeds are usually reduced to a single average, and public transport is often left out (including it enlarges the area that qualifies) — [TUM mediaTUM thesis/review](https://mediatum.ub.tum.de/doc/1767789/1767789.pdf); [AGILE GIScience Series 2025](https://agile-giss.copernicus.org/articles/6/2/2025/agile-giss-6-2-2025.pdf)
- Staricco (Turin) tested 5/10/15-min thresholds and argues for an operationalisation grounded in regional-science accessibility measures (gravity/cumulative-opportunity) rather than a single binary 15-min test — [Staricco, "An assessment of proximity in the 15-Minute City", Univ. Trieste repository](https://arts.units.it/bitstream/11368/3117781/3/An%20assessment%20of%20proximity%20in%20the%2015-Minute%20City.pdf)
- Global test: Bruno, Monteiro Melo, Campanelli & Loreto (2024, *Nature Cities*, DOI 10.1038/s44284-024-00119-4) measured proximity to services in about 10,000 cities using OpenStreetMap and GeoPandas. Only a tiny fraction meet the 15-min definition. Accessibility varies strongly within cities, and cities closer to the ideal are more equal. Most near-compliant cities are European. They also released an open web platform — [CSH Vienna](https://csh.ac.at/publication/a-universal-framework-for-inclusive-15-minute-cities/); [arXiv 2408.03794](https://arxiv.org/html/2408.03794v1); [EurekAlert](https://www.eurekalert.org/news-releases/1058044)
- Backlash: in Oxford (2023) a traffic-filter scheme was conflated with a separate 15-min city proposal. Thousands marched, many from outside the city, and five arrests followed one weekend — [Bloomberg CityLab, 2 Mar 2023](https://www.bloomberg.com/news/articles/2023-03-02/how-did-the-15-minute-city-get-tangled-up-in-a-far-right-conspiracy); [CBC](https://www.cbc.ca/lite/story/1.6808005)
- A 2024 academic typology (Journal of the American Planning Association / UAB authors) sorts the critiques into tiers, from conspiracy theories ("climate lockdowns", control) to substantive concerns: social exclusion, gentrification, feasibility in low-density areas — [UAB, "Decoding the 15-Minute City Debate", 2024](https://ddd.uab.cat/pub/artpub/2024/e6dd238b4df3/Decoding_the_15-Minute_City_Debate_Conspiracies_Backlash_and_Dissent_in_Planning_for_Proximity.pdf); [TUM abstract on opposition](https://www.mos.ed.tum.de/fileadmin/w00ccp/sv/mobil.TUM_2024/documents/Abstracts/Session_A/A1_4_Dissecting_Opposition_to_the_15-Minute_City_in_the_Post-COVID_Era.pdf)
- Inequality critique: even in "15-minute cities", access varies between neighbourhoods — [TUM review](https://mediatum.ub.tum.de/doc/1767789/1767789.pdf)

### Inferences
- For a council presentation in Arad, frame the work as "proximity and choice" (adding services and safe routes) and not as restricting cars. This defuses the Oxford-type framing. Communicate filters and closures as permeable to residents, emergency vehicles and deliveries (as Pontevedra does, see section 3).
- At ~160k inhabitants on flat terrain, Arad is the kind of mid-sized European city that Bruno et al. find most likely to come close. The useful question is "which neighbourhoods fall short, for which services", not a yes/no answer for the whole city.

### Gaps
- The founding paper (Moreno, Allam, Chabaud, Gall & Pratlong 2021, "Introducing the 15-Minute City", *Smart Cities* 4(1):93-111, https://doi.org/10.3390/smartcities4010006) was not fetched in this session. Its six social functions (living, working, commerce, healthcare, education, entertainment) and four dimensions (density, proximity, diversity, digitalisation) come from background knowledge and should be checked before citing.
- I did not retrieve an official evaluation of Paris's "Ville du quart d'heure" programme as a whole (e.g. "kiosques citoyens", opening schoolyards as "cours Oasis"). No quantified outcome for the label itself was found.

## 2. Paris: school streets, Rivoli, citywide 30 km/h, modal shift

### Takeaway
Paris's measurable results come from the specific measures (cycle tracks, the Rivoli conversion, school streets, 30 km/h), not from the "15-minute" label. Cycling went from about 3% of trips (2010) to 11.2% (2022-23), overtaking the car (4.3%). The citywide 30 km/h limit brought small but measurable noise reductions.

### Cited Findings
- Institut Paris Région GPS mobility survey (Oct 2022 to Apr 2023, 3,337 residents aged 16-80): within Paris, 53.5% of trips on foot, 11.2% by bike, 4.3% by car. Cycling was about 3% of Paris trips in 2010 — [Paris.fr](https://www.paris.fr/pages/inedit-le-velo-surpasse-la-voiture-a-paris-et-en-petite-couronne-et-de-loin-26832); [Euronews, 12 Apr 2024](https://www.euronews.com/2024/04/12/cycling-is-now-more-popular-than-driving-in-the-centre-of-paris-study-finds)
- Rue de Rivoli was converted in 2020 from a mainly motor-vehicle street to one reserved mainly for bikes, pedestrians, buses and taxis — [Paris.fr](https://www.paris.fr/pages/la-rue-de-rivoli-reservee-aux-pietons-et-aux-velos-7792%C2%A0). Counts: 97,941 cyclists in the week of 24 June 2024 and +9% year-on-year (Paris en Selle data); about 11,391 cyclists per day, second-busiest route in the city; a record day of more than 26,000 cyclists in Sept 2025 — [Paris.fr cycling records](https://www.paris.fr/pages/les-pistes-cyclables-parisiennes-battent-encore-des-records-36403); [Eco-Counter Paris case](https://www.eco-counter.com/blog/paris-cycling-capital-bike-counting-data-transforms-urban-mobility). The series differ, so these numbers are not strictly comparable.
- Rues aux écoles (school streets): more than 300 created in Paris — [Paris.fr](https://www.paris.fr/pages/la-qualite-de-l-air-mesuree-aux-abords-de-44-creches-ecoles-et-colleges-17585). Airparif/Bloomberg monitored NO2 at 44 nurseries and schools (Sept 2019 to Sept 2020; report May 2021), inside classrooms and playgrounds as well as on the pavement — [Airparif report](https://www.airparif.asso.fr/sites/default/files/document_publication/Rapport_Bloomberg_Complet_pourleweb.pdf). At one school, NO2 fell 25% between 2021 and 2023, attributed to the school street (single site, press report) — [Reporterre](https://reporterre.net/Les-enfants-respirent-mieux-grace-aux-Rues-aux-ecoles-a-Paris)
- Citywide 30 km/h since 30 Aug 2021, with speed cameras triggering from 31 km/h. Average car speed fell by only about 1 km/h in the first month — [RTBF, Sept 2021](https://www.rtbf.be/article/apres-bruxelles-premier-bilan-pour-la-zone-30-generalisee-a-paris-ville-contente-usagers-un-peu-moins-10847525)
- Bruitparif noise evaluation (Aug 2022, 10-12 months after; read directly from the PDF):
  - Theory: going from 50 to 30 km/h should cut about 3.7 dB(A) per car (CNOSSOS), or about 3-3.5 dB(A) near the road in stabilised flow.
  - Measured on the main roads: around −0.4 to −0.5 dB(A) on some (Quai de Gesvres, Bd Sébastopol), equivalent to a 10% traffic drop and barely perceptible.
  - Other sites: −1.4 dB(A) LAeq / −1.9 dB(A) LA10 averaged over the day, equivalent to a 25% traffic drop and perceptible. Close to −3 dB(A) in the middle of the night (2-5 am).
  - Conclusion: citywide effect probably limited (about 0.5 dB(A) at most), with local reductions of up to 3 dB(A) on some arterials at certain hours — [Bruitparif note de synthèse, 30 Aug 2022](https://www.bruitparif.fr/pages/Actualites/2022-08-30%20Impact%2030%20km%20h/2022-08-30%20Note%20de%20synth%C3%A8se%20%C3%A9valuation%20impact%2030%20km%20h%20Paris.pdf)
- Airparif links part of the recent NO2 decline to the limited-traffic zone (ZTL) in central Paris and to local street redesigns in 2023-2025 — [Paris.fr ZTL/Airparif](https://www.paris.fr/pages/zone-a-trafic-limite-son-efficacite-pour-ameliorer-la-qualite-de-l-air-attestee-par-airparif-36593)

### Inferences
- In congested cities, where real speeds are already below 30 km/h, a 30 km/h limit changes speed and noise only marginally. The safety benefit comes off-peak and at night. Arad's SUMO model can test this directly by comparing edge speeds before and after.
- School streets are the most transferable Paris measure for Arad: low cost, a timed closure at drop-off and pick-up, and easy to evaluate with a NO2 diffusion tube and a traffic count.

### Gaps
- No peer-reviewed citywide evaluation of rues aux écoles was found. Paris 30 km/h crash statistics were not retrieved.

## 3. Barcelona superblocks (Superilles), Sant Antoni, Eixample green axes, and comparable car-restriction schemes

### Takeaway
Measured results (Sant Antoni, pre-post): about −25% NO2 and −17% PM10 inside the area, with lower noise and better reported wellbeing. The often-quoted 667 deaths avoided per year is a modelled projection for 503 superblocks, not an observed outcome. Displacement to surrounding streets is the main caveat.

### Cited Findings
- ASPB (Barcelona Public Health Agency) "Salut als Carrers" evaluation, pre-post design, small scale: −25% NO2 and −17% PM10 in the Sant Antoni intervention area, plus lower noise — [ASPB results report 2021](https://www.aspb.cat/wp-content/uploads/2021/10/English-ASPB_salut-carrers-resultsreport-Superblocks.pdf); [ASPB infographic](https://www.aspb.cat/wp-content/uploads/2021/09/English-ASPB_salut-carrers-evaluation-Superblocks-infographic.pdf); [Ajuntament news](https://ajuntament.barcelona.cat/superilles/en/noticia/1097301). One ASPB summary says NO2 and particle levels "remained low" with no change at some sites, so the results are not uniform.
- Pollution may be rising on surrounding streets — [Cities Today](https://cities-today.com/?p=45229). Modelling suggests the gains are not uniform across the city — [Singapore CLC case study](https://isomer-user-content.by.gov.sg/50/4425387b-504f-4ce0-9607-c9a0c72e20e9/Superblocks%20-%20Barcelona%20Case%20Study.pdf)
- WHO Europe feature: the evaluation of three superblocks found improved air quality and wellbeing — [WHO](https://www.who.int/news-room/feature-stories/detail/barcelona-using-urban-design-to-improve-urban-health)
- [modelled] Health impact assessment by Mueller et al. (2020, *Environment International*, ISGlobal) for the full 503-superblock plan:
  - 667 premature deaths avoided per year (95% CI 235-1,098): 291 from lower NO2, 163 from less noise, 117 from heat-island reduction, 36 from more physical activity.
  - About 200 days more life expectancy per adult; €1.7bn per year economic impact — [PubMed 31515043](https://www.pubmed.gov/31515043/); [ISGlobal](https://www.isglobal.org/en/-/el-proyecto-original-de-las-supermanzanas-podria-evitar-cerca-de-700-muertes-prematuras-anuales-en-barcelona)
- Eixample green axes (Consell de Cent, Rocafort, Borrell, Girona plus 4 squares; first phase 2020-2023) — [NEB prize entry](https://prizes.new-european-bauhaus.europa.eu/node/367295). A UAB acoustic study (sensors 2022 vs 2023): residents on the axes report less noise interference and use their balconies more. Traffic calming cut noise without an equivalent rise in noise from people — [AlphaGalileo/UAB](https://www.alphagalileo.org/en-gb/Item-Display/ItemId/269771). Citywide NO2 at traffic stations fell 31% (2015 to Nov 2022), not specific to the axes — [Eixample climate report, Feb 2023](https://ajuntament.barcelona.cat/eixample/sites/default/files/plenari/fitxers/informe_emergencia_climatica.docx_1.pdf)
- Retail: the city says Sant Antoni showed that calming favours walking and local shopping. This is the city's own claim, not an independent measure — [Ajuntament Superilla presentation](https://bcnroc.ajuntament.barcelona.cat/jspui/bitstream/11703/123908/3/Presentacio_SUPERILLA_BARCELONA.pdf.txt)
- Comparable scheme, Ghent circulation plan (2017; 6 car sectors, crossing between them only via the ring road, done mostly with paint, signs and filters):
  - First year: −12% rush-hour traffic, +25% cyclists, −40% car traffic on key cycle routes [advocacy summary] — [Transport & Environment](https://www.transportenvironment.org/articles/how-belgian-city-cutting-rush-hour-traffic)
  - TML evaluations (Apr-Oct 2017; follow-up 2019) confirm the plan met its objectives — [TML Leuven](https://www.tmleuven.be/en/project/circulatieplangent); [Stad Gent evaluation report](https://www.Stad.Gent/sites/default/files/page/documents/Evaluatierapport%20Circulatieplan%20Gent.pdf)
  - Before the plan, nearly 40% of city-centre motorised traffic was through traffic — [EU Urban Mobility Observatory](https://urban-mobility-observatory.transport.ec.europa.eu/resources/case-studies/gents-traffic-circulation-plan-belgium_en)
  - Leuven: cycling +32% after its through-traffic ban — [EU UMO](https://urban-mobility-observatory.transport.ec.europa.eu/news-events/news/cycling-leuven-increases-32-following-its-ban-through-traffic-2019-08-19_en)
- Pontevedra (ES, about 80-83k inhabitants), centre progressively restricted since 1999:
  - Motor traffic −97% in the historic centre, −77% in adjacent areas, −53% citywide [city figures; another case study gives −92% for the centre, 1999-2014].
  - No traffic deaths since 2011 [city claim]. Not fully car-free: residents, deliveries and emergency vehicles keep access — [Eco-Business](https://www.eco-business.com/news/how-a-city-in-spain-got-rid-of-its-cars); [ClimateXChange case study](https://climatexchange.org.uk/case-study-pedestrianisation-and-walkability-in-pontevedra-in-spain-pdf)

### Inferences
- Ghent (about 260k inhabitants) and Pontevedra are closer analogues for Arad than Barcelona. Ghent's sector plan is directly testable in SUMO: close internal links between sectors, then check rerouting onto the ring road (Arad's ring/boulevards) and the change in vehicle-km.
- Always report the effects on boundary and surrounding streets. This was the main gap in the Barcelona evaluations and the main objection in council debates.

### Gaps
- No independent retail or footfall study for Sant Antoni or Consell de Cent was found. No 2024+ NO2 figure specific to Consell de Cent was found.

## 4. Other cities: Melbourne, Milan, London LTNs, Seville, Vienna/Utrecht/Copenhagen

### Takeaway
London LTNs have the strongest peer-reviewed evidence: injuries inside fall by about 35-50%, there is no detectable harm on boundary roads, and street crime falls about 10%. Seville shows that a fast, connected, segregated network can raise cycling from about 0.5% to about 6% in 4 years, but the share plateaued without complementary measures. Milan shows that tactical squares can be delivered at scale and made permanent. Melbourne's pilot produced no quantified outcomes.

### Cited Findings
- London LTN injuries [peer-reviewed]:
  - Goodman et al. (2021, *Findings*), 2020 LTNs: injuries inside roughly halved relative to the rest of London (ratio 0.51, p<0.001), with no change on boundary roads — [LSHTM Research Online](https://researchonline.lshtm.ac.uk/id/eprint/4673855)
  - Furlong, Goodman, Aldred et al. (2025, *Injury Prevention*), 113 LTNs, 2012/2015-2024, controlled before-after: all injuries −35%, killed or seriously injured −37% inside. No change in total boundary-road injuries; fewer boundary-road injuries for cyclists and motorcyclists. Smaller benefit in outer-London LTNs built since 2020 — [LSHTM 4676732](https://researchonline.lshtm.ac.uk/id/eprint/4676732)
  - Waltham Forest (Laverty, Aldred, Goodman): injury risk reductions across modes inside, with no negative impact at the boundary — [Imperial Spiral](https://spiral.imperial.ac.uk/entities/publication/da648409-92a3-4b3c-b183-86a18938c8dc)
- LTN crime: Goodman & Aldred (2021, *Findings*), Waltham Forest, police data 2012-2019. Total street crime −10% (95% CI 7-13%), largest falls in violence and sexual offences, no displacement to adjacent areas. Only bicycle theft rose, plausibly because more people cycle — [LSHTM 4674972](https://researchonline.lshtm.ac.uk/id/eprint/4674972); [TransportXtra](https://www.transportxtra.com/publications/evolution/news/68304/study-links-fall-in-street-crime-and-low-traffic-neighbourhoods). A 2026 preprint on LTN boundary-road journey times and congestion (Furlong, Aldred, Goodman, Laverty et al.) exists, but its findings were not retrieved.
- Seville:
  - An 80 km basic segregated network covering most of the city was built in about 2 years (2006-07), then about 120 km within 4 years. Cycling went from about 0.5% to about 6% of trips (2007-2011); an academic chapter gives 5.6% of all trips (9% of vehicular trips) — [Streetsblog 2018](https://nyc.streetsblog.org/2018/07/02/how-seville-built-its-bicycle-network); [Taylor & Francis chapter](https://www.taylorfrancis.com/books/e/9781351124218/chapters/10.4324%2F9781351124225-8); [TRID](https://trid.trb.org/view/1377676)
  - Weekday cycling trips rose from about 13,000 to a peak of about 72,000 — [Streetsblog](https://nyc.streetsblog.org/2020/10/13/best-practices-how-seville-became-a-city-of-cyclists)
  - Cycling stagnated after 2011, which "showed the limits of building infrastructure alone" — [T&F chapter](https://www.taylorfrancis.com/books/e/9781351124218/chapters/10.4324%2F9781351124225-8)
  - Later figures: about 9% (67,000 trips/day) with a 15% target — [UCI](https://www.uci.org/article/seville-s-ambitious-bike-network-plan-a-success-and-growing/wLbZWoPI7UUFV7x9othoF); network 185 km in 2025 — [Hábitat y Sociedad 2025](https://revistascientificas.us.es/index.php/HyS/article/download/27397/25370/155920)
- Milan Piazze Aperte (since 2018): about 60 tactical interventions and about 56,000 m² of new pedestrian space (paint, planters, benches, ping-pong tables), several made permanent after evaluation and positive resident response. The 2021 report listed more than 35 interventions — [EU UMO](https://urban-mobility-observatory.transport.ec.europa.eu/piazze-aperte-transforming-milans-streets-people-centred-public-spaces_en); [Comune di Milano report](https://www.comune.milano.it/documents/20126/33917286/Piazze+Aperte+Report_eng.pdf). Critical evaluations: post-occupancy placemaking study (Mahmoud 2024) — [Polimi](https://re.public.polimi.it/handle/11311/1272164); governance critique (Bruzzese 2026) — [Urban Planning/Cogitatio](https://www.cogitatiopress.com/urbanplanning/article/download/11032/4954); mid-term durability of Piazza Minniti — [UnivPM](https://iris.univpm.it/bitstream/11566/338352/1/Rotondo_Cariello_Ferorelli_Published-book-part-9781035317103-27.pdf)
- Melbourne 20-minute neighbourhoods: pilot launched Jan 2018 in Croydon South, Strathmore and Sunshine West. The outputs are qualitative recommendations (scale up and fund, monitor liveability); no before-after walking or cycling metrics were found — [Victoria Planning, "Creating a more liveable Melbourne"](https://www.planning.vic.gov.au/__data/assets/pdf_file/0022/653125/Creating-a-more-liveable-Melbourne.pdf); [Premier of Victoria](https://premier.vic.gov.au/20-minute-neighbourhood-pilot-program-success)

### Inferences
- Seville is the strongest precedent for Arad's council: a flat, sunny, compact city where a complete, connected network was delivered quickly. The lesson is to pair it with parking and traffic-calming measures to avoid the post-2011 plateau.
- The LTN evidence ("no harm on boundary roads") is from London. Arad's SUMO model is the right tool to check boundary-road delay locally before any trial.

### Gaps
- Vienna (Supergrätzl Favoriten, Mariahilfer Straße), Utrecht (cycle network, Catharijnesingel) and Copenhagen: no quantified evaluations were retrieved within the search budget. Treat them as qualitative examples or research them separately.

## 5. School streets and city-wide 30 km/h (Bologna, Paris, Brussels, Graz)

### Takeaway
School streets reliably cut traffic at the gate (−68% in Hackney) and NO2 (up to −23% in London, −20 to −31% in Newham) with high parent support. City-wide 30 km/h gives the clearest safety gains: Bologna 2024 deaths roughly halved and no pedestrian deaths; Graz 1992 −12% crashes and −20% serious injuries. Bologna's default limit was annulled by a regional court in January 2026.

### Cited Findings
- London school streets air-quality study (Mayor of London / FIA Foundation; 18 primary schools in Brent, Enfield, Lambeth): NO2 down by up to 23%; 81% of parents and carers supportive — [London.gov.uk](https://www.london.gov.uk/programmes-and-strategies/environment-and-climate-change/environment-publications/school-streets-air-quality-study); [press release](https://www.london.gov.uk/press-releases/mayoral/school-streets-improve-air-quality)
- Hackney (camera-enforced programme): average −68% traffic outside school gates, walking to school up to +30%, cycling up to +51%. In a 2022 poll more than 7 in 10 residents wanted at least some made permanent — [Welsh Gov guidance, Hackney case](https://www.gov.wales/node/67318); [GOV.UK Hackney case study](https://www.gov.uk/government/publications/school-streets-how-to-set-up-and-manage-a-scheme/large-school-streets-programme-with-camera-enforcement-hackney-council)
- Newham healthy school streets: NO2 −31% at morning peak and −20% at evening peak at school entrances [council figures] — [Newham](https://www.newham.gov.uk/healthyroutemaps)
- Bologna Città 30 (default 30 km/h from Jan 2024):
  - After one year (2024 vs 2023): road deaths roughly halved (10 deaths in 2024 vs 18 in 2023 and 21 in 2022). No pedestrian deaths, the first year since 1991.
  - Crashes −13%, injuries −11% (269 fewer injured).
  - Vehicle traffic −5%, cycling +10%, bike sharing +69%, car sharing +44%.
  - Pollution "most related to urban traffic" down by almost a third.
  - Italy over the same year: deaths +7.9%, crashes +0.9% — [ETSC, 21 Jan 2025](https://etsc.eu/30-km-h-bolognas-new-speed-limits-bring-positive-changes-lower-insurance-costs-in-the-uk-greece-consulting-on-national-rollout/); [Domus](https://www.domusweb.it/en/sustainable-cities/2025/01/21/bologna-30-km-h-limit-reducing-road-accidents.html); [EU UMO](https://urban-mobility-observatory.transport.ec.europa.eu/news-events/news/bologna-targets-slower-speeds-safer-streets-2025-07-07_en)
  - Some outlets report −43.6% deaths and 709 fewer crashes (different comparison periods, possibly two years) — [Autoblog](https://www.autoblog.it/post/il-bilancio-di-bologna-citta-30-dopo-un-anno-436-di-morti); [L'Adige](https://www.ladige.it/attualita/bologna-30-vittime-diminuite-del-43-6-e-709-incidenti-in-meno-hpm49gls); [SicurAuto two-year review](https://www.sicurauto.it/news/attualita-e-curiosita/bologna-citta-30-il-bilancio-dei-primi-due-anni-da-ragione-al-comune/)
  - Motorcyclist deaths reportedly did not fall — [Moto.it](https://www.moto.it/news/bologna-citta-30-dopo-un-anno-incidenti-mortali-calati-del-40-non-e-la-stessa-cosa-per-le-moto.html)
  - Bologna won the EU Road Safety Charter 2024 urban award — [EU Road Safety Charter](https://road-safety-charter.ec.europa.eu/content/our-2024-urban-category-winner-commune-di-bologna-italy)
  - Legal: on 21 Jan 2026 the Emilia-Romagna regional administrative court (TAR) annulled the default 30 km/h limit — [ETSC](https://etsc.eu/rome-looks-forward-to-safer-streets-with-30-km-h-speed-limits-while-bologna-faces-legal-setback/). The appeal status as of Dec 2026 was not verified.
- Graz (Austria), from 1 Sept 1992 (30 km/h on all except priority roads): crashes −12% network-wide, seriously injured about −20%, lower maximum speeds, noise up to −2.5 dB on 30 km/h roads. Public approval rose from 44.1% just before the change to 60.2% just after and 77.3% by June 1994 — [TRID abstract](https://trid.trb.org/View/415897); [SWOV](https://swov.nl/nl/publicatie/general-30-kmhour-speed-limit-city-results-model-project-city-graz). Sources differ on whether 30 km/h covers about 80% of the whole network or of central roads.
- Brussels, region-wide 30 km/h from Jan 2021: early official data showed a continued fall in collisions, injuries and deaths and a marked noise reduction — [ETSC 2021](https://etsc.eu/paris-moves-to-30-km-h-across-the-city-as-brussels-hails-safety-gains/)
- Paris 30 km/h noise results: see section 2.

### Inferences
- Graz (about 300k, Central European, mid-sized) is the best 30 km/h analogue for Arad. The approval curve (44% to 77%) is a useful slide against initial opposition.
- In SUMO, a 30 km/h scenario on residential streets (keeping 50 km/h on arterials, as in Graz) will show modest travel-time increases. Safety gains have to come from the literature, because SUMO is not a crash model.
- Romanian legal basis (local authority powers to set 30 km/h zones, enforcement) needs checking, given the Bologna court ruling.

### Gaps
- No quantified Brussels bilan for 2022 or later was retrieved. No peer-reviewed Bologna analysis yet (city data only).

## 6. Measuring accessibility with OSM: metrics, service categories, tools

### Takeaway
Standard practice: network-based (not straight-line) isochrones or travel-time matrices from residential origins (buildings or population grid) to the nearest POI per category, reported as the share of population within 5/10/15 min walking or cycling, plus a composite "proximity time". The open toolchain (OSMnx/pandana, r5py, openrouteservice) works with Arad's OSM data. Results depend on the tool and its speed assumptions, so those must be documented.

### Cited Findings
- Bruno et al. 2024 use OSM POIs grouped by service category. They compute walking and cycling times from each location to the nearest services and summarise by city centre, neighbourhood and periphery. Proximity is reported per category and as an average, and they publish an open platform — [arXiv 2408.03794](https://arxiv.org/html/2408.03794v1); [Nature Asia summary](https://www.natureasia.com/ja-jp/research/highlight/15023)
- Common study design: most studies use walking only and a 15-min threshold; single average walking and cycling speeds; transit often omitted — [TUM review](https://mediatum.ub.tum.de/doc/1767789/1767789.pdf). A multi-threshold (5/10/15) and graded approach is recommended over binary — [Staricco](https://arts.units.it/bitstream/11368/3117781/3/An%20assessment%20of%20proximity%20in%20the%2015-Minute%20City.pdf)
- openrouteservice (HeiGIT) was used to generate 5-, 10- and 15-min walking isochrones around thousands of assets for city-scale walkability — [HeiGIT use case](https://heigit.org/use-case-measuring-city-walkability-with-openrouteservice)
- OSMnx downloads street networks, building footprints and boundaries from OSM; isochrones are built by snapping facilities to the network and solving shortest paths by length or time — [Boeing, arXiv 1611.01890](https://arxiv.org/pdf/1611.01890); [osmnxr accessibility vignette](https://cran.r-project.org/web/packages/osmnxr/vignettes/accessibility.html)
- r5py: Python wrapper for Conveyal R5 that builds walk, bike, transit and car travel-time matrices from OSM PBF plus GTFS — [Helsinki data catalogue](https://datakatalogi.helsinki.fi/handle/123456789/5716); [tutorial](https://finest.readthedocs.io/en/latest/notebooks/geoprocessing/r5py_calculating_travel_time_matrices.html)
- Tool dependence: travel-time matrices from different tools are highly correlated but give different values for the same origin-destination pair, so analysts should report the tool and its parameters — [Higgins et al., J. Transport & Land Use 2022](https://www.doi.org/10.5198/jtlu.2022.2012)

### Inferences
- Recommended Arad metric set (consistent with the studies above):
  - Origins: OSM residential buildings, weighted by estimated population (building footprint × levels, or INS census by neighbourhood).
  - Categories:
    - Grocery: shop=supermarket/convenience/greengrocer
    - Primary school and kindergarten: amenity=school/kindergarten
    - Health: amenity=doctors/clinic/pharmacy
    - Park or green space: leisure=park/playground
    - Public transport: tram and bus stops
    - Optional: post, bank, café or restaurant, sport, library, culture
  - Thresholds: walking 5/10/15 min at about 4.5-5 km/h; cycling 15 min at about 12-15 km/h. State these values, since no source here fixes a standard speed.
  - Indicators: % population within threshold per category; % with all core categories; median proximity time; map of "15-min deficit" neighbourhoods.
- Scenarios can then be scored as before vs after:
  - adding a POI, e.g. a new market or health point in an under-served district
  - adding links, e.g. a new pedestrian or cycle bridge over the Mureș, or crossings of rail lines and arterials
  - removing barriers
- The SUMO model complements this by quantifying the car-traffic side effects (rerouting, delays on boundary roads) of filters, 30 km/h zones or school streets.
- Cycling isochrones should only use links that are cycle-friendly (cycleways, low-speed residential streets), otherwise accessibility is overstated. Seville's experience shows that connectivity matters, not only the length of the network.

### Gaps
- No source found standardising walking speed (4.8 km/h is a common default but was not confirmed in this research). OSM POI completeness for Romanian cities was not assessed; validate against municipal lists of schools, GPs and pharmacies.

## 7. Cheap/fast (tactical) vs expensive interventions; realism for a mid-sized CEE city

### Takeaway
Most of the documented gains came from low-cost reallocations (paint, planters, bollards, signs, cameras, timed closures, speed limits) trialled experimentally and made permanent once evaluated: Milan, Ghent, London LTNs and school streets, Seville's first phase, Graz. Expensive capital works (Barcelona green axes, Paris Rivoli permanent redesign) come after the trial phase.

### Cited Findings
- Milan: tactical squares (paint, furniture) at about 60 sites and 56,000 m², then permanent redesigns after evaluation and resident support — [EU UMO](https://urban-mobility-observatory.transport.ec.europa.eu/piazze-aperte-transforming-milans-streets-people-centred-public-spaces_en)
- Ghent: a city-wide circulation change implemented in 2017 with filters and signage; positive TML evaluations in 2018 and 2019 — [TML](https://www.tmleuven.be/en/project/circulatieplangent)
- London LTNs (2020 wave were experimental orders using planters and cameras): injuries −35% to −50% — [LSHTM](https://researchonline.lshtm.ac.uk/id/eprint/4676732)
- Hackney school streets with camera enforcement: −68% traffic at gates — [GOV.UK](https://www.gov.uk/government/publications/school-streets-how-to-set-up-and-manage-a-scheme/large-school-streets-programme-with-camera-enforcement-hackney-council)
- Seville: 80 km in about 2 years, cycling 0.5% to 6%, then a plateau — [Streetsblog](https://nyc.streetsblog.org/2018/07/02/how-seville-built-its-bicycle-network); [T&F](https://www.taylorfrancis.com/books/e/9781351124218/chapters/10.4324%2F9781351124225-8)
- Graz: a citywide 30 km/h limit (signage) with crashes −12% and serious injuries −20% — [TRID](https://trid.trb.org/View/415897)
- Bologna: a 30 km/h programme with results within one year, but legally fragile (TAR annulment, Jan 2026) — [ETSC](https://etsc.eu/rome-looks-forward-to-safer-streets-with-30-km-h-speed-limits-while-bologna-faces-legal-setback/)

### Inferences
Ranked candidate scenarios for Arad (cost and speed of delivery vs evidence; inferred from the cases above):
1. **School streets** at 3-5 pilot schools. Very cheap and fast, measurable in weeks (traffic count, NO2 tubes, parent survey). Evidence: London and Hackney.
2. **30 km/h in residential areas** (Graz model, arterials kept at 50 km/h). Cheap signage; test the travel-time impact in SUMO and cite Graz/Bologna safety outcomes. Check Romanian legal powers.
3. **Tactical "piazze aperte"** on under-used intersections or squares near tram stops (Milan model): paint, planters, benches, with a 6-12 month trial.
4. **Neighbourhood filters / LTN or superblock pilot** in one residential grid district. Moderate cost. SUMO is essential for boundary-road effects; cite London's no-boundary-harm results and the Barcelona displacement caveat.
5. **Connected protected cycle network** (Seville model) along main radials and the Mureș embankment, linked to tram stops. Medium cost; the quick-build segregated phase can be done in about 2 years. Pair it with parking management to avoid a plateau.
6. **Service-gap infill** (new markets, health points, schoolyard opening, parks), identified from OSM accessibility deficits. Costs vary; mainly land-use and zoning levers.
7. **Capital redesigns** (green axes, permanent squares, new Mureș pedestrian or cycle bridge). Expensive; do these last, after tactical trials prove the case.

- CEE realism: Graz is a Central European precedent. Seville and Ghent show that quick builds work in mid-sized cities. Political risk is lowest for school streets and tactical squares; LTNs and filters carry backlash risk (Oxford), so phase them with trials and resident access exemptions.

### Gaps
- No Romanian or CEE (Poland, Czechia, Hungary) 15-min or superblock evaluations were retrieved (e.g. Cluj-Napoca, Timișoara, Warsaw). Cost per km or per intervention was not found in this research; check Eltis/ITDP/C40 cost data separately.
