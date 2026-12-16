# To-do list (approved by Nandhni 2026-12-16 14:21, run without asking)

Status: [ ] open · [~] running · [x] done · [-] skipped (reason in PROGRESS_LOG.md)

## A. Check the model against real Arad data
- [x] 1. Repoint walking-index script to Zizi's data in `other/for-nandhni/`
- [x] 2. Model check: PMUD's 4 measured car routes (14/24/18/18 min) vs model (original and 0b)
- [x] 3. Truck check: our no-truck zone vs HCL 303/2016 Zone A (122 streets); rebuild if gaps matter
- [x] 4. Zone 30 includes Calea Aurel Vlaicu; school streets match Zizi's school list

## B. New simulations (full runs, 3 repeats)
- [x] 5. Best package: A + all lights adaptive + Traian transit-only + car-free Revoluției
- [x] 6. Fewer cars: best package at −15% and −25% demand
- [x] 7. Ghent-style sectors, judged on the PMUD counting streets
- [x] 8. Heavy trucks on the official council transit route (replaces parked ring scenario)
- [x] 9. Park-and-ride at the 3 PMUD terminals, as a labelled what-if (10% / 20% switch)

## C. Walking, cycling, public transport
- [x] 10. Real stop frequencies (GTFS) in the 15-minute index
- [x] 11. Neighbourhood hubs: zones without school/doctor ranked by residents
- [x] 12. Mureș riverside path, south-bank link, Gai–Grădiște link: residents gaining access
- [x] 13. Valhalla isochrones (walk, bike, car) per neighbourhood, run locally in Docker
- [x] 14. Street status change: which streets change role (main / collector / local by traffic) per scenario

## D. Costs, outputs, sharing
- [x] 15. Cost vs result per package (PMUD costs, time saved in lei, order of magnitude)
- [x] 16. Fill in Ana's reply form
- [x] 17. Readable result maps for every new scenario
- [x] 18. Design study: best planning/optimisation web tools; redesign the web app (structure, maps, explanations grouped logically)
- [x] 19. Simulation replay in the web app (vehicles moving, recorded from SUMO, replaces sumo-gui which cannot run in a browser)
- [x] 20. Republish web app; update team doc tabs, log, CLAUDE.md (continuously)
- [x] 21. Report draft and slide outline as team doc tabs

## E. Last
- [x] 22. Simulated trams and buses in the traffic model from the CTP GTFS (gtfs2pt), as a separate model version so earlier results stay comparable

# Round 2 (requested by Nandhni 2026-12-16 16:34; run without asking)
- [x] R1. `baseline_with_trams`: OSM tram tracks as a scenario patch on 0b (shared junctions with roads), CTP trams + buses from GTFS
- [x] R2. Ring junction upgrade (Centura Est × DJ682, Centura Nord × Calea Zimandului)
- [x] R3. Transit package: frequency + signal priority; car→transit shift from published elasticities (cited)
- [x] R4. Runs with trams + buses: today, full plan, full plan + ring, full plan + ring + transit (3 seeds each)
- [x] R5. Deep research: reference sources (books, papers, compendia) for every method and idea used
- [x] R6. Web app v4: new opening (state of the city + value), neighbourhoods-first elegant map, customisable explorer (measures + layers checkboxes → matching simulation), pan/zoom on neighbourhood map, proportional resident symbols in "Where to act"
- [x] R7. Log, team doc, CLAUDE.md, report draft updated
