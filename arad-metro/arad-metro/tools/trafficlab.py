import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import sumo
import sumolib

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "baseline"
BASELINE_NET = BASELINE / "net" / "baseline.net.xml"
ENTRIES = BASELINE / "net" / "entries.json"
DEMAND_PARAMS = BASELINE / "demand" / "demand.json"
BASELINE_TRIPS = BASELINE / "demand" / "baseline.trips.xml"
SCENARIOS = ROOT / "scenarios"
STUDY_AREA_GPKG = ROOT / "data" / "arad-metro.gpkg"

SUMO_HOME = Path(sumo.SUMO_HOME)
os.environ["SUMO_HOME"] = str(SUMO_HOME)
PATCH_KINDS = {"nod": "nodes", "edg": "edges", "con": "connections", "tll": "tlLogics"}
SCENARIO_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
OSM_CREDIT = "Map data © OpenStreetMap contributors, ODbL"


def sumo_bin(name: str) -> str:
    return str(SUMO_HOME / "bin" / name)


def sumo_tool(relative: str) -> str:
    return str(SUMO_HOME / "tools" / relative)


def run(cmd: list, **kwargs) -> subprocess.CompletedProcess:
    print("$ " + " ".join(str(c) for c in cmd), flush=True)
    result = subprocess.run([str(c) for c in cmd], text=True, capture_output=True, **kwargs)
    if result.returncode != 0:
        sys.stderr.write(result.stdout[-4000:] + result.stderr[-4000:])
        sys.exit(f"command failed with exit code {result.returncode}")
    return result


def python_tool(relative: str, *args) -> subprocess.CompletedProcess:
    return run([sys.executable, sumo_tool(relative), *args])


def scenario_dir(name: str) -> Path:
    path = SCENARIOS / name
    if not path.is_dir():
        sys.exit(f"scenario not found: {path}")
    return path


def scenario_net(name: str) -> Path:
    return SCENARIOS / name / "build" / "net.xml"


def patch_file(name: str, kind: str) -> Path:
    return SCENARIOS / name / f"patch.{kind}.xml"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def read_net(path: Path):
    return sumolib.net.readNet(str(path), withInternal=False, withPrograms=True, withConnections=True)


def fold(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text or "") if not unicodedata.combining(c)).casefold()


def allows_cars(edge) -> bool:
    return edge.allows("passenger")


def kmh(speed_ms: float) -> float:
    return round(speed_ms * 3.6, 1)


def add_osm_credit(ax) -> None:
    ax.text(
        0.01, 0.01, OSM_CREDIT, transform=ax.transAxes, fontsize=7, ha="left", va="bottom",
        bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.8, "pad": 2},
    )
