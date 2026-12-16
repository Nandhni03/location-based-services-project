import argparse
import sys

from build_scenario import build, scenario_trips
from trafficlab import BASELINE_NET, allows_cars, kmh, load_json, read_net, scenario_dir

MIN_SPEED_KMH = 30
MAX_SPEED_KMH = 130
TOWN_SPEED_KMH = 50


def check_speeds(net, baseline) -> list:
    errors = []
    for edge in net.getEdges():
        if not allows_cars(edge):
            continue
        speed = kmh(edge.getSpeed())
        before = kmh(baseline.getEdge(edge.getID()).getSpeed()) if baseline.hasEdge(edge.getID()) else None
        if before == speed:
            continue
        if not MIN_SPEED_KMH <= speed <= MAX_SPEED_KMH:
            errors.append(f"speed {speed} km/h on {edge.getID()} is outside {MIN_SPEED_KMH}-{MAX_SPEED_KMH} km/h")
        notice = " (above 50 km/h in town needs police approval, art. 49(2))" if speed > TOWN_SPEED_KMH else ""
        print(f"speed change: {edge.getID()} {before if before is not None else 'new'} -> {speed} km/h{notice}")
    return errors


def check_signals(net) -> list:
    errors = []
    for tls in net.getTrafficLights():
        links = {index for _, _, index in tls.getConnections()}
        for program_id, program in tls.getPrograms().items():
            green = {i for phase in program.getPhases() for i, c in enumerate(phase.state) if c in "Gg"}
            never = sorted(links - green)
            if never:
                errors.append(f"tls {tls.getID()} program {program_id}: links {never} never get green")
    return errors


def check_trips(name: str) -> list:
    report = load_json(scenario_trips(name).with_suffix(".json"))
    return [f"extra trip {t} cannot be routed" for t in report["not_routable"] if t.startswith("extra.")]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a scenario and check it before a run.")
    parser.add_argument("name")
    name = parser.parse_args().name
    scenario_dir(name)
    net = read_net(build(name))
    baseline = read_net(BASELINE_NET)
    errors = check_speeds(net, baseline) + check_signals(net) + check_trips(name)
    for error in errors:
        print(f"ERROR {error}")
    if errors:
        sys.exit(f"{len(errors)} errors")
    print("check passed")


if __name__ == "__main__":
    main()
