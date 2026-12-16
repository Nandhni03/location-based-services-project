# Reply for Ana (filled in 16 December 2026)

All runs are full runs (microscopic SUMO, 3 seeds, morning peak hour), mean of the 3 seeds. "0b" = our corrected reference: trucks off the central streets, Podul Traian at 50 km/h (OSM had 100), 244 false pedestrian crossings removed. Scripts are in `analysis/`; numbers are also in `PROGRESS_LOG.md` and the team doc's Results tab.

## 1. Model check: car travel times on the PMUD routes

Method (`analysis/pmud_route_check.py`): the route follows the named streets in order (other streets only as short connectors), from the far end of the first street to the far end of the last. Model time = sum of the peak-hour mean travel time of every edge on the route (`edgedata.xml`), both directions.

| Route | PMUD | Model, original baseline | Model, 0b | Length | Edges | Start → end used |
|---|---|---|---|---|---|---|
| 1 Calea Zimandului – Bd. Revoluției – Calea Timișorii | 14 min | 17.2 / 18.2 min | 15.8 / 18.4 min (+13% / +32%) | 8.6 / 8.3 km | 83 / 91 | north end of Calea Zimandului (Centura Nord) → south end of Calea Timișorii (Aradu Nou), via Bd. Revoluției, Calea Romanilor, Podul Traian |
| 2 Zona Industrială Vest – Calea Aurel Vlaicu – Piața Romană – Calea Timișorii | 24 min | 27.5 / 22.7 min | 26.3 / 22.4 min (+10% / −7%) | 11.8 / 11.6 km | 98 / 105 | west end of Str. I Zona Industrială Arad Vest → south end of Calea Timișorii |
| 3 Sânnicolau Mic – Bd. Titulescu – Calea Iuliu Maniu – Calea Zimandului | 18 min | 11.7 / 10.1 min | 12.4 / 9.8 min (−31% / −46%) | 6.1 / 6.0 km | 59 / 55 | south end of Bd. Nicolae Titulescu → north end of Calea Zimandului |
| 4 Zona Industrială Vest – Piața Podgoria – Calea Radnei | 18 min | 24.9 / 18.9 min | 25.1 / 18.7 min (+39% / +4%) | 10.7 / 10.6 km | 81 / 79 | west end of Str. I Zona Industrială Arad Vest → east end of Calea Radnei (Micălaca) |

Anything odd: route 3 is only about 6 km in our version, because Bd. Titulescu's south end is not deep in Sânnicolau Mic; the PMUD's start point is probably farther out, so route 3 is not a fair check. On routes 1, 2 and 4 the model is within about 30% of the measured time in at least one direction (average +12%): fine for a peak-hour model with borrowed demand. Route 4 inbound (+39%) and route 1 outbound (+32%) go in the report as limits.

## 2. Package 0 check against the truck rules

Compared with `zone-a-streets.csv` (`analysis/zone_a_check.py`, output `analysis/out/zone_a/check.csv`; matching by street name inside Arad, section limits not applied):
- Zone A streets the model did NOT ban trucks from (package 0b): 66 of 122, mainly the Micălaca streets around Calea Radnei, Bd. Nicolae Titulescu, Splaiul Gh. Magheru, Diogene, Bd. Iuliu Maniu, Corneliu Coposu, Bihorului and a few central side streets (Andrei Mureșanu, Vasile Milea, Ioan Alexandru, Piața Caius Iacob). 8 more are partly banned; 17 are not in the network at all.
- Streets the model bans trucks from that are NOT in Zone A: 125 central streets (67 km), e.g. Andrei Șaguna, Hunedoarei, Kogălniceanu, Mărășești, Episcopiei. These are Zone B, where vehicles over 7.5 t are banned without a permit; the model's trucks are heavy, so banning them there is correct.
- Fix: `nandhni-p0c-zone-a` adds the missing Zone A streets (458 edges, 60.8 km; Calea Radnei only west of Str. Renașterii, as in the decision). Result: no change beyond run-to-run noise (central waiting 65/62/67 h vs 63/67/63 h), so earlier results stand; the full plan uses the exact rule.
- Did trucks over 7.5 t follow the official transit route: mostly (`analysis/truck_route_check.py`, free-flow routes on the A + B + C network). Of 1,278 routed trucks, 586 start or end inside Arad (deliveries, which need a permit in Zone B) and 692 pass through. Through trucks drive 73% of their in-city kilometres on Annex 3 routes, the ring roads or motorways; about 80% if the DN7 detour and unnamed national roads count as part of the route. Main shortcut: Str. Prof. Dr. Aurel Ardelean (108 truck-km in the peak hour), then Bd. Titulescu (44 km, Zone A, closed to trucks in the full plan). Enforcing the full Zone B rule in the model would drop 779 truck trips that in reality hold permits, so it was checked, not run as a scenario.

## 3. Scenario results against the baseline (full run)

| Scenario | Mean trip | Total waiting (veh-h) | Finished trips | Waiting in the central zone | Streets where waiting went up a lot |
|---|---|---|---|---|---|
| Original baseline | 34.6 min | 2,640 | 16,245 | – | – |
| **Package 0**, 0b (reference) | 34.9 min (+1%) | 2,648 (+0%) | 16,726 (+480) | 64 h | – |
| Package 0 with the exact Zone A rule | 34.4 min (−1%) | 2,526 (−4%) | 16,044 (−201) | 65 h | Centura Est (ring-road noise) |
| **Package A** (square + Gheorghe Lazăr, school streets, Zone 30, all 46 lights adaptive) | 34.1 min (−1%) | 2,431 (−8%) | 16,436 (+191) | 41 h (−36% vs 0b) | none in the centre; a secondary road joining Centura Nord near Calea Zimandului +7.8 h |
| **Package B** part 1: A + Podul Traian for trams, buses, bikes | 33.9 min (−2%) | 2,346 (−11%) | 16,553 (+308) | 22 h (−66%) | Calea Zimandului +9 h; DJ682 (Fântânele) approach to Centura Est +9 h |
| **Package C** part: A + car-free Revoluției (Theatre–City Hall) | 33.8 min (−2%) | 2,375 (−10%) | 17,215 (+970) | 37 h (−43%) | none above 3 h |
| A + B part 1 + C | 32.7 min (−5%) | 2,143 (−19%) | 16,329 (+84) | 23 h (−65%) | Calea Zimandului +12 h; DJ682 approach to Centura Est +16 h |
| B part 2: + Ghent-style filters on 11 side streets | 33.7 min (−3%) | 2,345 (−11%) | 16,351 (+106) | 14 h (−78%) | Centura Nord about +20 h (through traffic moves to the ring) |
| **Full plan** (all of the above + exact Zone A + Zone 30 Aurel Vlaicu) | 34.1 min (−1%) | 2,415 (−8%) | 16,259 (+14) | 13 h (−79%) | Centura Nord about +17 h; DJ682 approach to Centura Est +17 h |

Packages are tested cumulatively (decision 21), so B and C sit on top of A. Park-and-ride (B) was not simulated: the lab's rules don't allow removing baseline trips; its upper bound is the "fewer cars" runs (A + B part 1 + C with 15% fewer car trips: central waiting −84%; with 25% fewer: −88%).

Main message for the economics: the measures barely change average travel time (−1 to −5%) but take most queuing out of the centre and the residential streets. The case is liveability, not driver time. Time saved valued at 23 lei per vehicle-hour: about 1–2 million lei a year per package (order of magnitude, one peak hour), small next to the costs (A 115 million lei incl. the 85 million lei traffic management system; B 110; C 182).

## 4. Data used from the folder

- `3-scenario-data/model-check/pmud-check-data.md` → model check (section 1).
- `3-scenario-data/truck-rules/zone-a-streets.csv` and `truck-rules-hcl-303-2016.md` → Package 0 check and `nandhni-p0c-zone-a`, used in the full plan.
- `3-scenario-data/public-transport/stops.csv` → 15-minute walking index: a stop counts only with 4 or more departures 7:00–8:00 (136 of 299 stops). The GTFS itself is not in the web app.
- `3-scenario-data/population-and-services-zizi/arad_poi.gpkg` (`population_hex.pop_combined`) → residents in the 15-minute index; `school.csv` → school-street check; `zones_services.csv` → neighbourhood hubs ranking.
- `2-ana-work/ana-economics-draft.md` → costs per package (`analysis/out/costs/costs.json`).
- `2-ana-work/ana-findings.md` → "Vlaicu" in the Zone 30 list = Calea Aurel Vlaicu (230 residential edges, 31 km, added to the full plan).

## 5. Anything else Ana should know

- The ring road's two junctions with commune roads (Centura Est × DJ682 to Fântânele, Centura Nord × DN79 to Zimandu) are where diverted traffic queues in every strong scenario. This supports Gabriela's "ring-road first" sequencing: the ring junctions need upgrading (or the entry traffic data checked) before the Ghent filters.
- Valhalla isochrones (walk, bike, car per neighbourhood) are in the web app's "How far in 15 minutes" view.
- 15-minute access: 70.2% of residents reach all six daily needs on foot; 15 small new sites reach 81.5%. Largest gaps: Micălaca edges 7,456 residents, Sânicolaul Mic 5,474, Bujac 4,662, Alfa 4,510, Aradu Nou 4,293, Gai 4,160.
