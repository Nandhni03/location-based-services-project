# Arad traffic lab

Students change the street network of the Arad metro area and measure the effect on traffic in SUMO. Every change is a scenario compared against a fixed baseline.

## Layout

| Path | Content |
|---|---|
| `baseline/net/baseline.net.xml` | SUMO network of Arad, Fântânele, Livada, Vladimirescu, Zimandu Nou and the A1 × DN7 junction in Pecica, built from OpenStreetMap |
| `baseline/net/entries.json` | Roads entering and leaving the area |
| `baseline/demand/` | Baseline trips and their parameters (`demand.json`) |
| `scenarios/baseline/` | The baseline as a scenario with no changes, and its runs |
| `scenarios/<student>-<change>/` | One student scenario: patch files, extra trips, results, report |
| `tools/` | Scripts the skills run |
| `data/arad-metro.gpkg` | Map layers of the area and the `study_area` outline |
| `ATTRIBUTION.md` | OpenStreetMap credit and licence |
| `LBS2026/` | Source material: OUG 195/2002, its regulation, Legea 350/2001, road signs |

## Scenario folder

| File | Content |
|---|---|
| `scenario.md` | The change, why, expected effect, in the student's words |
| `patch.nod.xml`, `patch.edg.xml`, `patch.con.xml`, `patch.tll.xml` | netconvert patches applied on top of the baseline network |
| `extra.trips.xml`, `scenario.json` | Added trips and `demand_scale` |
| `build/` | Patched network and routed trips |
| `out/seed-<n>/` | One full SUMO run per seed |
| `out/quick/seed-<n>/` | One quick (mesoscopic) SUMO run per seed |
| `compare.md`, `compare.json`, `figures/`, `report.md` | Results, maps and the submission |

## Workflow

`/new-scenario` → `/locate` → `/edit-street`, `/edit-junction`, `/edit-signals`, `/edit-demand` → `/check-scenario` → `/run-scenario` → `/compare-scenario` → `/visualize-scenario` → `/report-scenario`

`/build-baseline` and `/build-demand` are for the instructor.

## Rules

- Run every script with `.venv/bin/python tools/<script>.py`.
- Write only inside the student's own `scenarios/<name>/` folder.
- Never edit `baseline/`, `scenarios/baseline/`, `tools/`, `data/`, `LBS2026/`, `ATTRIBUTION.md`, `.claude/` or this file.
- Never change the baseline network: every change is a patch in the scenario.
- Confirm the place on a `/locate` map with the student before any edit.
- Take traffic volumes and trip rates from the student; never invent them.
- Leave conclusions about results to the student.
- Speeds follow OUG 195/2002 art. 49: 30–130 km/h for cars, 50 km/h in town unless signed.
