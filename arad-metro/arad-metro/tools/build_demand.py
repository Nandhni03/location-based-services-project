import argparse
import bisect
import itertools
import math
import random
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

from trafficlab import (
    BASELINE_NET,
    BASELINE_TRIPS,
    DEMAND_PARAMS,
    ENTRIES,
    allows_cars,
    load_json,
    read_net,
    run,
    sumo_bin,
    write_json,
)

DEFAULT_PARAMS = {
    "seed": 42,
    "begin": 0,
    "end": 3600,
    "internal_trips_per_hour": 6000,
    "internal_min_distance_m": 500,
    "entry_vehicles_per_hour": {
        "highway.motorway": 1200,
        "highway.trunk": 800,
        "highway.primary": 500,
        "highway.secondary": 250,
        "highway.tertiary": 120,
        "": 200,
    },
    "entry_overrides": {},
    "truck_share": 0.08,
}

VTYPES = [
    '<vType id="car" vClass="passenger"/>',
    '<vType id="truck" vClass="truck"/>',
]


class EdgeSampler:
    def __init__(self, edges, rng: random.Random):
        self.edges = edges
        self.rng = rng
        self.cumulative = list(itertools.accumulate(e.getLength() for e in edges))

    def pick(self):
        return self.edges[bisect.bisect(self.cumulative, self.rng.random() * self.cumulative[-1])]


def midpoint(edge):
    (x1, y1), (x2, y2) = edge.getFromNode().getCoord(), edge.getToNode().getCoord()
    return (x1 + x2) / 2, (y1 + y2) / 2


def trip(trip_id: str, vtype: str, depart: float, origin: str, destination: str) -> tuple:
    return depart, (
        f"<trip id={quoteattr(trip_id)} type={quoteattr(vtype)} depart=\"{depart:.2f}\" "
        f"from={quoteattr(origin)} to={quoteattr(destination)} departLane=\"best\" departSpeed=\"max\"/>"
    )


def entry_volume(entry: dict, params: dict) -> int:
    hours = (params["end"] - params["begin"]) / 3600
    overrides = params["entry_overrides"]
    if entry["edge"] in overrides:
        return round(overrides[entry["edge"]] * hours)
    per_type = params["entry_vehicles_per_hour"]
    return round(per_type.get(entry["type"], per_type[""]) * hours)


def generate(params: dict) -> list:
    rng = random.Random(params["seed"])
    net = read_net(BASELINE_NET)
    car_edges = sorted((e for e in net.getEdges() if allows_cars(e)), key=lambda e: e.getID())
    sampler = EdgeSampler(car_edges, rng)
    begin, end = params["begin"], params["end"]

    def depart() -> float:
        return rng.uniform(begin, end)

    def vtype() -> str:
        return "truck" if rng.random() < params["truck_share"] else "car"

    trips = []
    internal = round(params["internal_trips_per_hour"] * (end - begin) / 3600)
    for k in range(internal):
        origin = sampler.pick()
        destination = sampler.pick()
        while origin == destination or math.dist(midpoint(origin), midpoint(destination)) < params["internal_min_distance_m"]:
            destination = sampler.pick()
        trips.append(trip(f"int.{k}", vtype(), depart(), origin.getID(), destination.getID()))

    for entry in load_json(ENTRIES):
        for k in range(entry_volume(entry, params)):
            other = sampler.pick().getID()
            if entry["direction"] == "in":
                trips.append(trip(f"in.{entry['index']}.{k}", vtype(), depart(), entry["edge"], other))
            else:
                trips.append(trip(f"out.{entry['index']}.{k}", vtype(), depart(), other, entry["edge"]))
    return sorted(trips)


def write_trips(path: Path, trips: list) -> None:
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', "<routes>", *("    " + v for v in VTYPES)]
    lines += ["    " + line for _, line in trips]
    lines.append("</routes>")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate the baseline demand from baseline/demand/demand.json.")
    parser.parse_args()
    if not BASELINE_NET.exists():
        sys.exit(f"baseline network missing: {BASELINE_NET}")
    if not DEMAND_PARAMS.exists():
        write_json(DEMAND_PARAMS, DEFAULT_PARAMS)
        print(f"wrote default parameters: {DEMAND_PARAMS}")
    params = load_json(DEMAND_PARAMS)
    trips = generate(params)
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / "raw.trips.xml"
        write_trips(raw, trips)
        run([
            sumo_bin("duarouter"), "-n", BASELINE_NET, "--route-files", raw, "--write-trips",
            "--ignore-errors", "--no-warnings", "--no-step-log", "-o", BASELINE_TRIPS,
        ])
    kept = BASELINE_TRIPS.read_text(encoding="utf-8").count("<trip ")
    print(f"trips: {kept} routable of {len(trips)} generated -> {BASELINE_TRIPS}")


if __name__ == "__main__":
    main()
