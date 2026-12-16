import argparse
import xml.etree.ElementTree as ET
from pathlib import Path

from trafficlab import (
    BASELINE_NET,
    BASELINE_TRIPS,
    PATCH_KINDS,
    patch_file,
    run,
    scenario_dir,
    scenario_net,
    sumo_bin,
    write_json,
)

PATCH_OPTIONS = {"nod": "-n", "edg": "-e", "con": "-x", "tll": "-i"}


def sources(name: str) -> list:
    return [BASELINE_NET, BASELINE_TRIPS, scenario_dir(name) / "extra.trips.xml", *(patch_file(name, kind) for kind in PATCH_KINDS)]


def scenario_trips(name: str) -> Path:
    return scenario_net(name).parent / "trips.xml"


def is_stale(name: str) -> bool:
    built = [scenario_net(name), scenario_trips(name)]
    if not all(p.exists() for p in built):
        return True
    oldest = min(p.stat().st_mtime for p in built)
    return any(p.stat().st_mtime > oldest for p in sources(name))


def trip_ids(path: Path) -> list:
    return [t.get("id") for t in ET.parse(path).getroot().iter("trip")]


def route_trips(name: str, net: Path) -> None:
    extra = scenario_dir(name) / "extra.trips.xml"
    target = scenario_trips(name)
    run([
        sumo_bin("duarouter"), "-n", net, "--route-files", f"{BASELINE_TRIPS},{extra}", "--write-trips",
        "--ignore-errors", "--no-warnings", "--no-step-log", "-o", target,
    ])
    loaded = trip_ids(BASELINE_TRIPS) + trip_ids(extra)
    kept = set(trip_ids(target))
    dropped = [t for t in loaded if t not in kept]
    write_json(target.with_suffix(".json"), {"loaded": len(loaded), "routable": len(kept), "not_routable": dropped})
    print(f"trips: {len(kept)} routable, {len(dropped)} not routable of {len(loaded)}")


def build(name: str) -> Path:
    scenario_dir(name)
    net = scenario_net(name)
    net.parent.mkdir(exist_ok=True)
    patches = [arg for kind, opt in PATCH_OPTIONS.items() for arg in (opt, patch_file(name, kind))]
    result = run([sumo_bin("netconvert"), "-s", BASELINE_NET, *patches, "-o", net])
    warnings = [line for line in (result.stdout + result.stderr).splitlines() if line.startswith("Warning") and "locale" not in line]
    for line in warnings:
        print(line)
    print(f"built: {net} ({len(warnings)} warnings)")
    route_trips(name, net)
    return net


def ensure_built(name: str) -> Path:
    return build(name) if is_stale(name) else scenario_net(name)


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply a scenario's patches to the baseline network.")
    parser.add_argument("name")
    build(parser.parse_args().name)


if __name__ == "__main__":
    main()
