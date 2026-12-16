# Package A + companion fix: adaptive traffic lights (proposal, waiting for confirmation)

**Change:** package A combined (0b + square & Gheorghe Lazăr closed + school streets + Zone 30) plus 4 traffic lights switched from fixed timing to adaptive (SUMO "actuated": green is extended while cars keep arriving, cut short when the approach is empty). Same phases and safety rules; only the green lengths adapt.

1. Bd. Dragalina × Str. Nicolae Bălcescu (`joinedS_1835556113_6439426820`). Also fixes a model error: the two stop lines 20 m apart run as one program, and northbound Dragalina's green at the first line meets red at the second (links 8, 9 red in phase 4). Those links get yielding green in that phase too.
2. Bd. Revoluției × Str. Horia (`GS_5150023241`).
3. Str. Andrei Șaguna × Mărășești × Andrényi Károly (`joinedS_132312031_5174315671`).
4. Piața Spitalului × Calea Victoriei × Banu Mărăcine (`joinedS_132309698_6431847912`).

**Why:** in package A combined, central waiting rose 14 h (+21%); most of it is queues backing up from these 4 lights (analysis/central_edges.py, analysis/signal_hotspots.py). Adaptive signals are Phase A measure "adaptive signals on bridge corridors" in Gabriela's strategy; decision 25.

**Expected effect:** part of the +14 h removed; residential and school gains of package A kept.

Map: figures/proposal-map.png
