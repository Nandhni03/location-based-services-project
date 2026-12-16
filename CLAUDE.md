# LBS course project: Arad 15-minute city

Project brief for any Claude session in this folder. Detailed history: `PROGRESS_LOG.md` (read its Decisions table and the last Log entries before doing anything).

## What this is

- UVT master's course "Servicii bazate pe locație" (Octavian Iercan). Our team = **Arad** (other team: Timișoara). Nandhni covers all four roles; teammate Gabriela contributed the Mureș crossings strategy.
- Goal: 15-minute-city scenarios for Arad, tested in the teacher's SUMO lab plus an OSM walking/cycling accessibility analysis, ending in a report, a presentation and a shareable web app for Arad city council and the mayor.
- Language: **English** (class language), even when sources or the user write in Romanian.

## Working rules (from Nandhni)

- After every exchange, update `PROGRESS_LOG.md`: decisions with the reason, plan status, and a dated Log entry that names the plan step it belongs to ("Plan step 4 (Scenarios)").
- Also keep the team doc up to date (see Team doc below).
- Explain, never assume; be clear, concise, efficient. Confirm a place on a map before editing a scenario (lab rule).

## Plan (status in PROGRESS_LOG.md)

1. Setup (Docker) done · 2. Understand (test scenario) done · 3. Research done · 4. Scenarios in progress · 5. Accessibility · 6. Better data · 7. Report + presentation · 8. Web app

## Setup

- The lab is `arad-metro/arad-metro/` (its own `CLAUDE.md` has the lab rules and `/skills`). The Timișoara copy `traffic-lab/` has the docs.
- Everything runs in Docker image `trafficlab:1.29` (`docker/`). `arad-metro/arad-metro/.venv/bin/{python,sumo,sumo-gui,netedit,...}` are symlinks to `docker/lab`, so `.venv/bin/python tools/x.py` works unchanged. Rebuild: `docker build -t trafficlab:1.29 docker/`.
- Watch a run in sumo-gui only with `analysis/watch.sh <scenario> [full|quick]` (the teacher's `run_scenario.py --gui` overwrites the real seed-1 results).
- Our own scripts: `analysis/area_map.py` (proposal maps), `analysis/result_map.py` (result maps: waiting change per street), `analysis/local_compare.py` (compare scenarios), `analysis/ring_map.py`, `analysis/truck_zone.py`. Use these for any figure shown to people; the teacher's maps have no street names.

## Scenarios (Plan step 4)

Organised as 3 scales (city & metro / centre / neighbourhoods) × packages 0, A, B, C, tested cumulatively (decision 21). **Reference = package 0b** `nandhni-p0b-model-fix` (trucks banned on 880 central edges, Podul Traian 50 km/h, 244 false crossings unregulated). Every new scenario = 0b patches + its own, merged with `analysis/merge_patches.py` (and 0b's `patch.nod.xml`). Scenario names must be lowercase.

| Package | Scenario folders | Status |
|---|---|---|
| 0 / 0b model fixes | `nandhni-p0-model-fix`, `nandhni-trucks-legal-routes`, `nandhni-p0b-model-fix` | done |
| A | `nandhni-pa-square-lazar` (1C), `nandhni-pa-school-streets` (3), `nandhni-pa-zone30` (6), `nandhni-pa-combined`, `nandhni-pa-signals` (combined + 4 adaptive lights) | done on 0b; with adaptive lights the centre waits 27% less than the reference: package A final = `nandhni-pa-signals` |
| A, scenario 2 | ring junctions Centura Est × DJ682 (Fântânele), Centura Nord × DN79 (Zimandu) | parked as a data gap (decision 28) |
| A + all lights | `nandhni-p0b-allsignals` (46 adaptive lights only), `nandhni-pa-alllights` (package A + 46 adaptive lights) | done: both about −37% central waiting; **pa-alllights = reference for B and C** (decision 27) |
| B | 7 Traian transit-only `nandhni-pb-traian` (done: centre −66% vs today); 9 Ghent sectors, 10 park-and-ride, 11 south-bank link, 12 Gai–Grădiște, 13 neighbourhood hubs | 7 done, rest not started |
| C | 4 pedestrian Revoluției Theatre–City Hall `nandhni-pc-revolutiei` (done: free in traffic terms), 5 Mureș riverside spine | 4 done |

Earlier single tests: `nandhni-avram-iancu-pedestrian`, `nandhni-square-lazar-{pedestrian,filter,full}` (old baseline). Traffic evaporation: small closures use a proportional estimate (decision 19). Quick (mesoscopic) runs ignore junction-type fixes: use full runs for results. Open questions: which area "Vlaicu" (Zone 30) means.

## Key facts and caveats

- Arad traffic volumes in the model are copied from Timișoara; the full baseline is congested (277 teleports). Judge small changes street by street, consistent across seeds.
- Model has cars and trucks only; the original baseline lets trucks cross the centre, gives Podul Traian 100 km/h and has 244 false crossings: all fixed in package 0b.
- Arad's PMUD 2021–2027 already proposes most scenarios (Avram Iancu regeneration 9.4.4, Gheorghe Lazăr pedestrian 9.4.10, Revoluției Theatre–City Hall 9.4.11 phase 2, Zone 30 p.31).
- Research: `reports/Arad 15 minute city research.md`, notes in `research_notes/`.

## Team doc

- **Claude Doc (current team doc, university account):** "Arad 15-minute city: LBS project hub", https://claude.ai/artifact/5UzGoFhkXEqjg4YSdWxZWE (doc id 244cee89-46e8-4811-8753-e80a09d921c7). Tabs: Overview, Decisions, Scenarios, Results, Research, Mureș strategy (Gabriela), Data, Setup and methods, Sources and files. New run outcomes go in Results; new decisions at the top of Decisions. Keep it updated with PROGRESS_LOG.md.
- Old Claude Doc under the quarticle work account (https://claude.ai/artifact/6FAhh3r89SzcSC1ytc2gsf): not reachable from the university account; superseded.
- Google Doc fallback for teammates outside the UVT Claude organization: https://docs.google.com/document/d/18KLsnxEv7sTVrQOdrUKArMNauDTFQM3XZVlyxTK0Y1w/edit (empty; needs the Google Docs connector connected in the university account).

## Web app and analyses added 2026-12-16

- Web app (Plan step 8, v1, shared publicly by Nandhni): https://claude.ai/artifact/PSPJCZe8BKzvouV6NgEVKE, source `webapp/index.html` + `webapp/data.json`; rebuild data with `analysis/export_app.py`, `export_stats.py`, `export_links.py` (run from `arad-metro/arad-metro`). Republish with publish_files, shared_live "public", artifact_title "Arad 15-minute city".
- 15-minute walking access: `analysis/access15.py` (67% of homes reach all six needs); connectivity between districts: `analysis/connectivity.py` (worst detours cross the railway or the Mureș); maps `analysis/access_map.py`.
- Methods research: `reports/Urban planning optimisation methods.md`.
- Decision 26: all 46 lights adaptive alone = −38% central waiting, so present the lights as their own measure; package A = liveability package. Next fair test: package A + all lights adaptive vs all lights adaptive.

## Added 2026-12-16 (morning)

- New scenarios are derived with `analysis/derive_scenario.py <new> <base> [<extra.edg.xml>] [--scale 0.9]` (copies the base patches, merges extra, regenerates adaptive lights on its own build). Inside the container use `sys.executable`, never `.venv/bin/python`.
- Walking optimisation: `analysis/optimise_access.py` (15-minute index, greedy crossings and services) and `analysis/optimise_map.py`; outputs `analysis/out/optimise/`. Residents = census 2021 from the teammate's `other/out/arad_poi.gpkg` (`population_hex.pop_combined`, decision 30): 70.1% of residents reach all six needs; 15 small sites → 83.7%.
- App data rebuild order (from `arad-metro/arad-metro`): `export_app.py`, `export_links.py`, `export_stats.py`, `export_act.py` (all write atomically). App v2 published 2026-12-16.
- Waiting for background runs: check that each `scenarios/<s>/out/seed-N/tripinfo.xml` ends with `</tripinfos>`; never pgrep for the scenario name (the wait loop matches itself; this stalled the overnight work).
- `other/` = teammate hand-off (3.2 POI and population data) + Gabriela's strategy .docx.

## Added 2026-12-16 (afternoon, autonomous run; to-do list in `TODO.md`)

- Teammates' hand-off: `other/for-nandhni/` (Ana: PMUD PDF, findings, economics draft, HCL 303/2016 truck rules + `zone-a-streets.csv`, CTP GTFS + `stops.csv`, PMUD model-check numbers, reply form; Zizi: population/services gpkg + CSVs). The old `other/out/` is gone; scripts point to `other/for-nandhni/3-scenario-data/population-and-services-zizi/`. GTFS: project use only, never in the web app.
- New scenarios (full runs done): `nandhni-pbc-best` (A + all lights + Traian transit + car-free Revoluției, −65% central waiting), `-d85`/`-d75` (15%/25% fewer trips: −84%/−88%), `nandhni-p0c-zone-a` (exact Zone A truck rule, = noise vs 0b), `nandhni-pbc-best-zone-a`, `nandhni-pb-sectors` (best + 13 Ghent filter edges, −78%), **`nandhni-final` = full plan (best + exact Zone A + Zone 30 Aurel Vlaicu + filters): −79% central waiting, mean trip unchanged**. Diverted traffic queues at Centura Est × DJ682 and Centura Nord × Calea Zimandului (decision 35).
- Filters / bans must be lane-level `disallow` (edge-level `allow` is overridden by package-0 lane rules; decision 32 bug).
- Scripts: `pmud_route_check.py` (model vs PMUD routes), `zone_a_check.py` / `zone_a_patch.py`, `zone30_vlaicu.py`, `through_traffic.py` + `sector_filters.py`, `street_status.py`, `city_stats.py`, `pkg_summary.py`, `costs.py`, `hubs.py`, `valhalla_isochrones.py` (host-side; needs container `valhalla-arad` on 127.0.0.1:8002, `docker start valhalla-arad`), `replay_record.sh` (reruns seed 1 with FCD into `analysis/out/replay/`, never touching real results) + `export_v3.py` (isochrones, PMUD check, costs, hubs, `webapp/replay.json`). Extras patches in `analysis/out/extras/`.
- App rebuild order now: `export_app.py`, `export_links.py`, `export_stats.py`, `export_act.py`, `export_v3.py`. Web app v3 published 2026-12-16 15:25 (version 1797427535-b53d). Test with headless Firefox using a profile inside the project (snap Firefox cannot use /tmp).
- Ana's reply: `reports/reply-for-ana-filled.md`.
- Buses: `analysis/gtfs2pt_run.py` (gtfs2pt with SUMO_HOME; image now has rtree), `analysis/pt_run.sh <scenario> <ref|final> <seed>` (separate model version, outputs in `analysis/out/pt/runs/`), `analysis/pt_compare.py`. No tram tracks in the lab network (decision 37). Web app v3.1 = version 1797428778-0688.

## Added 2026-12-16 (round 2: trams, junctions, sources, app v4)

- **baseline_with_trams = `nandhni-p0b-trams`**: OSM tram tracks (`analysis/out/trams/`) added as a scenario patch by `analysis/tram_scenario.py <new> <base> [--no-trams] [--ring] [--edge] [--tram-priority]` (keeps the 4 hand-tuned lights; regenerates adaptive lights). Transit vehicles: `pt_<key>_shifted.rou.xml` in `analysis/out/pt/`; runs with `analysis/pt_run.sh <scenario> <pt key> <seed> [<config scenario> [<car trips>]]`, then copy `analysis/out/pt/runs/<s>/seed-*` into `scenarios/<s>/out/`; compare with `analysis/pt_compare2.py`.
- Versions: `nandhni-final-ring` (+2 ring junctions), **`nandhni-final-ring2` (+5 edge junctions: average car trip −2.3 min, the best car result)**, `nandhni-final-trams`, `nandhni-final-ring-trams`, `nandhni-transit` (tram priority + doubled frequency on 23 lines + 3% fewer car trips, decision 41). `analysis/top_queues.py` lists the biggest remaining queues.
- Sources: `reports/Arad plan reference sources.md`; app list `analysis/out/refs.json`. Adaptive-light gains are an upper bound (untuned SUMO default lights).
- App rebuild: ALWAYS all five, in order: `export_app`, `export_links`, `export_stats`, `export_act`, `export_v3` (a subset breaks the page: export_app drops fields the others add). Web app v4 = version 1797434914-1024.
- Dead ends: `analysis/dead_ends.py <ref> <scenario>` (new dead ends, cut-off streets); `analysis/access_fix.py` (two-way access edges + turning points, iterate with `tram_scenario.py ... --access`; restate existing connections; new turns at lights `uncontrolled`). **The plan shown in the app is `nandhni-plan`** (full plan + 7 junctions + access fix: 0 streets cut off, 12 cul-de-sacs with turning space). App v4.1 = version 1797438745-56a3.

## Added 2026-12-16 (round 3: three modes, cycling, wellbeing, fair tests)

- **Memory rule:** run analysis Python under `systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 python3 ...` (an unbounded debug loop hit 48 GB on 22:52 and the OOM killer took VS Code and the session with it). Always guard predecessor-walks (`pred >= 0`). Simulations use ~0.65 GB each; run at most ~10 at once.
- **Container paths:** the lab container only mounts the project folder; scripts it runs must live under `lbs-course/` (not /tmp).
- `analysis/three_modes.py`: OSM full tags (`valhalla/custom_files/arad.osm.pbf` → `analysis/out/cycling/osm_lines.gpkg`, `osm_areas.gpkg`), simplified LTS, walk / calm bike / any bike / car reach of the six needs and of nature; homes attach only to connected network pieces ≥200 nodes. City (140,474): 70.5 / 85.3 / 98.7 / 99.8%.
- `analysis/bike_gaps.py`: 120 busy streets tested as protected lanes; greedy 12-street, 16.1 km package + 6.5 km greenway to Pădurea Ceala: calm all-six 85.3 → 94.3%. Maps: `analysis/cycling_map.py [--package]`.
- `analysis/wellbeing.py`: scorecard (WHO 300 m / 1 ha green 19.3%, 0.5 ha 24.7%; walking, calm cycling) + greedy new parks on open land (→ only 25.6%).
- Fair tests: `analysis/tuned_lights.py` → `nandhni-p0b-tuned` (Webster-retimed fixed lights); 10 seeds for 0b and plan; `nandhni-plan-d92` (8% fewer trips); `nandhni-plan-rares` (Petru Rareș road diet; `road_diet.py`, `road_diet_tls.py`, `actuate_ids.py` — carried-over programs fail on lane changes, let netconvert rebuild those lights).
- Research: `reports/Arad liveability and street closure evidence.md`.
- Web app v5.4–5.9: "Work in progress" panel at the top (update it and the team-doc Overview table with real `date` times), sections "On foot, by bike or by car", "Neighbourhood scorecard", "Why close streets: the evidence", "Cycling: join the pieces…", "How we got to the plan" (stage 8), PMUD demand check in "How sure we are". Image `webapp/cycling-plan.jpg`.
- GitHub copy: `~/Documents/uvt-gis/master/location-based-services-project` (rsync with its .gitignore; Nandhni commits with `--no-gpg-sign`, no co-author line).
