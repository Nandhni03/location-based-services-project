"""Clip Geofabrik's Romania free GeoPackage to the Arad metro area.

Adapted from traffic-lab/tools/extract_timisoara_metro.py: same layers, same
study_area layer, a different list of communes and motorway junctions.

Usage: python extract_arad_metro.py <romania-latest-free.gpkg> <arad-metro.gpkg>
"""

import sys
from pathlib import Path

import geopandas as gpd
import pyogrio
from shapely.geometry import MultiPoint
from shapely.ops import unary_union

# Arad and the four communes chosen for this dataset.
METRO_COMMUNES = [
    "Arad",
    "Fântânele",
    "Livada",
    "Vladimirescu",
    "Zimandu Nou",
]

# Motorway junctions outside the communes whose ramps are added to the area, as
# with A1 × DN69A for Timișoara. The ramps here carry no ref in OpenStreetMap, so
# a junction is given as (road it connects to the A1, commune it lies in): every
# group of connected ramps in that commune within RAMP_TO_ROAD_M of that road.
MOTORWAY_JUNCTIONS = [
    ("DN7", "Pecica"),
]
RAMP_TO_ROAD_M = 200
# A junction outside the communes is joined to them by corridors along the A1 and
# along the crossing road, from the junction to where each road first enters the
# communes: a strip CORRIDOR_HALF_WIDTH_M wide on each side of the road, taken
# within CORRIDOR_ENVELOPE_M of the line from the junction to that entry point.
CORRIDOR_HALF_WIDTH_M = 25
CORRIDOR_ENVELOPE_M = 1000
METRIC_CRS = "EPSG:3844"

ADMIN_LAYER = "gis_osm_adminareas_a_free"
ROADS_LAYER = "gis_osm_roads_free"
REGION_BBOX = (20.8, 45.9, 21.9, 46.5)


def has_ref(refs: gpd.pd.Series, ref: str) -> gpd.pd.Series:
    return refs.fillna("").str.split(";").apply(lambda parts: ref in parts)


def corridor(road, junction, communes):
    """Strip along road from the junction to the nearest point where road enters communes."""
    entries = road.intersection(communes.boundary)
    entry = min(getattr(entries, "geoms", [entries]), key=lambda p: p.distance(junction))
    envelope = MultiPoint([*junction.exterior.coords, entry.coords[0]]).convex_hull.buffer(CORRIDOR_ENVELOPE_M)
    strip = road.intersection(envelope).buffer(CORRIDOR_HALF_WIDTH_M)
    parts = [part for part in getattr(strip, "geoms", [strip]) if part.intersects(junction)]
    joined = unary_union(parts)
    if not joined.intersects(communes):
        sys.exit("corridor does not reach the communes; widen CORRIDOR_ENVELOPE_M")
    return joined


def load_motorway_junctions(source: Path, admin: gpd.GeoDataFrame, communes) -> gpd.GeoSeries:
    roads = gpd.read_file(source, layer=ROADS_LAYER, bbox=REGION_BBOX).to_crs(METRIC_CRS)
    admin = admin.to_crs(METRIC_CRS)
    communes = gpd.GeoSeries([communes], crs=METRIC_CRS)
    ramps = roads[roads.fclass == "motorway_link"]
    motorway = roads[roads.fclass == "motorway"].geometry.union_all()
    groups = gpd.GeoSeries([ramps.geometry.union_all().buffer(1)], crs=METRIC_CRS).explode()
    shapes = {}
    for ref, commune in MOTORWAY_JUNCTIONS:
        road = roads[has_ref(roads.ref, ref) & ~roads.fclass.isin(["motorway", "motorway_link"])].geometry.union_all()
        area = admin[(admin.fclass == "admin_level8") & (admin.name == commune)].geometry.union_all()
        found = groups[groups.centroid.within(area) & (groups.distance(road) <= RAMP_TO_ROAD_M)]
        if found.empty:
            sys.exit(f"no motorway_link ramps near {ref} in {commune} in {ROADS_LAYER}")
        junction = ramps[ramps.intersects(found.union_all())]
        hull = junction.geometry.union_all().convex_hull
        target = communes.iloc[0]
        shapes[ref] = unary_union([hull, corridor(motorway, hull, target), corridor(road, hull, target)])
        print(f"A1 × {ref} ({commune}): {len(junction)} ramps, joined along A1 and {ref}")
    return gpd.GeoSeries(shapes, crs=METRIC_CRS)


def load_study_area(source: Path) -> gpd.GeoDataFrame:
    admin = gpd.read_file(source, layer=ADMIN_LAYER, bbox=REGION_BBOX)
    communes = admin[(admin.fclass == "admin_level8") & admin.name.isin(METRO_COMMUNES)]
    missing = set(METRO_COMMUNES) - set(communes.name)
    if missing:
        sys.exit(f"communes not found in {ADMIN_LAYER}: {sorted(missing)}")
    metric = communes.to_crs(METRIC_CRS).geometry.union_all()
    junctions = load_motorway_junctions(source, admin, metric).to_crs(communes.crs)
    area = communes.geometry.union_all().union(junctions.union_all())
    return gpd.GeoDataFrame(
        {
            "name": ["Arad metro"],
            "communes": [", ".join(sorted(communes.name))],
            "motorway_junctions": [", ".join(f"A1 × {ref}" for ref in junctions.index)],
        },
        geometry=[area],
        crs=communes.crs,
    )


def main(source: Path, target: Path) -> None:
    if target.exists():
        sys.exit(f"{target} exists; remove it first")
    target.parent.mkdir(parents=True, exist_ok=True)

    study_area = load_study_area(source)
    area = study_area.geometry.iloc[0]
    study_area.to_file(target, layer="study_area", driver="GPKG")

    for layer, _ in pyogrio.list_layers(source):
        features = gpd.read_file(source, layer=layer, bbox=area.bounds)
        features = features[features.intersects(area)]
        features.to_file(target, layer=layer, driver="GPKG")
        print(f"{layer}: {len(features)}")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
