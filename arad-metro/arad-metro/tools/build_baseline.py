import argparse
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

import geopandas as gpd
from pyproj import Transformer
from shapely.geometry import Point

import new_scenario
from trafficlab import (
    BASELINE,
    BASELINE_NET,
    ENTRIES,
    SCENARIOS,
    STUDY_AREA_GPKG,
    allows_cars,
    read_net,
    run,
    sumo_bin,
    write_json,
)

ENTRY_TYPES = "highway.motorway,highway.trunk,highway.primary,highway.secondary,highway.tertiary"
ENTRY_BOUNDARY_DISTANCE_M = 500
METRIC_CRS = "EPSG:32634"
TO_METRIC = Transformer.from_crs("EPSG:4326", METRIC_CRS, always_xy=True)

NETCONVERT_OSM_OPTIONS = [
    "--geometry.remove",
    "--roundabouts.guess",
    "--ramps.guess",
    "--junctions.join",
    "--tls.guess-signals",
    "--tls.discard-simple",
    "--tls.join",
    "--tls.default-type", "static",
    "--edges.join",
    "--keep-edges.by-vclass", "passenger",
    "--remove-edges.isolated",
    "--osm.turn-lanes",
    "--osm.all-attributes",
    "--osm.extra-attributes", "ref",
    "--output.street-names",
    "--output.original-names",
    "--proj.utm",
]


def clip_osm(osm: Path, target: Path) -> Path:
    if osm.suffix != ".pbf":
        return osm
    if not shutil.which("osmium"):
        sys.exit("osmium not found; install osmium-tool to clip a .pbf file")
    area = gpd.read_file(STUDY_AREA_GPKG, layer="study_area")
    with tempfile.TemporaryDirectory() as tmp:
        polygon = Path(tmp) / "study_area.geojson"
        area.to_file(polygon, driver="GeoJSON")
        run(["osmium", "extract", "--overwrite", "-s", "smart", "-p", polygon, "-o", target, osm])
    return target


def import_osm(osm: Path) -> None:
    osm_dir = BASELINE / "osm"
    osm_dir.mkdir(parents=True, exist_ok=True)
    clipped = clip_osm(osm, osm_dir / "study-area.osm")
    result = run([sumo_bin("netconvert"), "--osm-files", clipped, "-o", BASELINE_NET, *NETCONVERT_OSM_OPTIONS])
    warnings = Counter(
        re.sub(r"'[^']*'", "'…'", line)
        for line in (result.stdout + result.stderr).splitlines()
        if line.startswith("Warning") and "locale" not in line
    )
    for line, count in warnings.most_common():
        print(f"{count:6d} x {line}")


def study_area():
    return gpd.read_file(STUDY_AREA_GPKG, layer="study_area").to_crs(METRIC_CRS).geometry.iloc[0]


def at_area_edge(node, net, area) -> bool:
    if area is None:
        return True
    point = Point(*TO_METRIC.transform(*net.convertXY2LonLat(*node.getCoord())))
    return not area.contains(point) or area.boundary.distance(point) <= ENTRY_BOUNDARY_DISTANCE_M


def is_dead_end(node, edge, incoming: bool) -> bool:
    if incoming:
        others = [e for e in node.getIncoming() if allows_cars(e) and e.getFromNode() != edge.getToNode()]
    else:
        others = [e for e in node.getOutgoing() if allows_cars(e) and e.getToNode() != edge.getFromNode()]
    return not others


def find_entries(entry_types: set, use_boundary: bool) -> list:
    net = read_net(BASELINE_NET)
    area = study_area() if use_boundary else None
    entries = []
    for edge in net.getEdges():
        if not allows_cars(edge) or (entry_types and edge.getType() not in entry_types):
            continue
        for direction, node, incoming in (("in", edge.getFromNode(), True), ("out", edge.getToNode(), False)):
            if is_dead_end(node, edge, incoming) and at_area_edge(node, net, area):
                entries.append(
                    {
                        "index": len(entries),
                        "direction": direction,
                        "edge": edge.getID(),
                        "type": edge.getType(),
                        "name": edge.getName(),
                        "ref": edge.getParam("ref", ""),
                    }
                )
    return entries


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the SUMO baseline network and its entries.")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--osm", type=Path, help="raw OSM file (.osm or .osm.pbf)")
    source.add_argument("--net", type=Path, help="existing SUMO network to use as baseline")
    parser.add_argument("--entry-types", default=ENTRY_TYPES, help="edge types that count as entries; empty for all")
    parser.add_argument("--no-boundary", action="store_true", help="accept dead ends anywhere as entries")
    parser.add_argument("--entries-only", action="store_true", help="recompute entries.json for the existing baseline")
    args = parser.parse_args()
    entry_types = {t for t in args.entry_types.split(",") if t}

    if args.entries_only:
        write_entries(entry_types, not args.no_boundary)
        return
    if not args.osm and not args.net:
        parser.error("give --osm, --net or --entries-only")

    if BASELINE_NET.exists() or (SCENARIOS / "baseline").exists():
        sys.exit(f"{BASELINE} or {SCENARIOS / 'baseline'} exists; remove them first")
    BASELINE_NET.parent.mkdir(parents=True, exist_ok=True)

    if args.osm:
        import_osm(args.osm)
    else:
        shutil.copyfile(args.net, BASELINE_NET)

    write_entries(entry_types, not args.no_boundary)
    new_scenario.create("baseline")
    print(f"baseline: {BASELINE_NET}")


def write_entries(entry_types: set, use_boundary: bool) -> None:
    entries = find_entries(entry_types, use_boundary)
    write_json(ENTRIES, entries)
    inbound = sum(1 for e in entries if e["direction"] == "in")
    print(f"entries: {inbound} in, {len(entries) - inbound} out -> {ENTRIES}")


if __name__ == "__main__":
    main()
