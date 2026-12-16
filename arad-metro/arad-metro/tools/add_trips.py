import argparse
import random
import sys
import xml.etree.ElementTree as ET

from build_demand import EdgeSampler, trip
from trafficlab import DEMAND_PARAMS, allows_cars, load_json, read_net, scenario_dir

from build_scenario import ensure_built


def main() -> None:
    parser = argparse.ArgumentParser(description="Append generated trips to a scenario's extra.trips.xml.")
    parser.add_argument("name")
    parser.add_argument("--label", required=True, help="kebab-case label, used as the trip id prefix")
    parser.add_argument("--from-edges", help="comma-separated origin edges; random when absent")
    parser.add_argument("--to-edges", help="comma-separated destination edges; random when absent")
    parser.add_argument("--count", type=int, required=True)
    parser.add_argument("--begin", type=float)
    parser.add_argument("--end", type=float)
    parser.add_argument("--truck-share", type=float, default=0.0)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    if not args.from_edges and not args.to_edges:
        sys.exit("give --from-edges, --to-edges or both")

    params = load_json(DEMAND_PARAMS)
    begin = params["begin"] if args.begin is None else args.begin
    end = params["end"] if args.end is None else args.end
    net = read_net(ensure_built(args.name))
    rng = random.Random(args.seed)
    car_edges = sorted((e for e in net.getEdges() if allows_cars(e)), key=lambda e: e.getID())
    sampler = EdgeSampler(car_edges, rng)

    def pool(ids):
        if not ids:
            return lambda: sampler.pick().getID()
        edges = ids.split(",")
        missing = [e for e in edges if not net.hasEdge(e)]
        if missing:
            sys.exit(f"edges not in the scenario network: {missing}")
        return lambda: rng.choice(edges)

    origin, destination = pool(args.from_edges), pool(args.to_edges)
    path = scenario_dir(args.name) / "extra.trips.xml"
    tree = ET.parse(path)
    root = tree.getroot()
    prefix = f"extra.{args.label}."
    if any(t.get("id", "").startswith(prefix) for t in root.iter("trip")):
        sys.exit(f"trips labelled {args.label} exist; use another label or remove them")
    trips = []
    for k in range(args.count):
        o, d = origin(), destination()
        while o == d:
            d = destination()
        vtype = "truck" if rng.random() < args.truck_share else "car"
        trips.append(trip(f"{prefix}{k}", vtype, rng.uniform(begin, end), o, d))
    for _, line in sorted(trips):
        root.append(ET.fromstring(line))
    ET.indent(tree, space="    ")
    tree.write(path, encoding="UTF-8", xml_declaration=True)
    print(f"added {len(trips)} trips labelled {args.label} -> {path}")


if __name__ == "__main__":
    main()
