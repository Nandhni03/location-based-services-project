import argparse
import sys
import xml.etree.ElementTree as ET

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import TwoSlopeNorm

from build_scenario import ensure_built
from trafficlab import BASELINE_NET, add_osm_credit, allows_cars, load_json, patch_file, read_net, scenario_dir

CHANGE_MARGIN_M = 1000


def patched_ids(name: str) -> tuple:
    edges = {e.get("id") for e in ET.parse(patch_file(name, "edg")).getroot() if e.get("id")}
    edges |= {c.get(k) for c in ET.parse(patch_file(name, "con")).getroot() for k in ("from", "to") if c.get(k)}
    nodes = {n.get("id") for n in ET.parse(patch_file(name, "nod")).getroot() if n.get("id")}
    tls = {t.get("id") for t in ET.parse(patch_file(name, "tll")).getroot() if t.get("id")}
    return edges, nodes, tls


def base_axes(net):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.add_collection(LineCollection([e.getShape() for e in net.getEdges() if allows_cars(e)], colors="#c8c8c8", linewidths=0.5))
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    add_osm_credit(ax)
    return fig, ax


def zoom(ax, points, net) -> None:
    if not points:
        (x0, y0), (x1, y1) = net.getBBoxXY()
        ax.set_xlim(x0, x1)
        ax.set_ylim(y0, y1)
        return
    xs, ys = zip(*points)
    ax.set_xlim(min(xs) - CHANGE_MARGIN_M, max(xs) + CHANGE_MARGIN_M)
    ax.set_ylim(min(ys) - CHANGE_MARGIN_M, max(ys) + CHANGE_MARGIN_M)


def change_points(name: str, baseline, scenario) -> list:
    edges, nodes, tls = patched_ids(name)
    points = []
    for net in (baseline, scenario):
        points += [p for e in edges if net.hasEdge(e) for p in net.getEdge(e).getShape()]
        points += [net.getNode(n).getCoord() for n in nodes | tls if net.hasNode(n)]
    return points


def draw_changes(name: str, baseline, scenario, target) -> None:
    edges, nodes, tls = patched_ids(name)
    fig, ax = base_axes(baseline)
    deleted = [baseline.getEdge(e).getShape() for e in edges if baseline.hasEdge(e) and not scenario.hasEdge(e)]
    changed = [scenario.getEdge(e).getShape() for e in edges if scenario.hasEdge(e) and baseline.hasEdge(e)]
    added = [scenario.getEdge(e).getShape() for e in edges if scenario.hasEdge(e) and not baseline.hasEdge(e)]
    ax.add_collection(LineCollection(deleted, colors="#d62728", linewidths=2.5, linestyles="dashed", label="removed"))
    ax.add_collection(LineCollection(changed, colors="#ff7f0e", linewidths=2.5, label="changed"))
    ax.add_collection(LineCollection(added, colors="#2ca02c", linewidths=2.5, label="added"))
    for node_id in sorted(nodes | tls):
        if scenario.hasNode(node_id):
            ax.plot(*scenario.getNode(node_id).getCoord(), "o", color="#1f77b4", markersize=7)
            ax.annotate(node_id, scenario.getNode(node_id).getCoord(), fontsize=7, xytext=(4, 4), textcoords="offset points")
    zoom(ax, change_points(name, baseline, scenario), baseline)
    ax.legend(loc="lower right")
    ax.set_title(f"{name}: changes against baseline")
    fig.savefig(target, dpi=150, bbox_inches="tight")
    print(f"map: {target}")


def draw_waiting(name: str, baseline, scenario, target, zoom_points) -> None:
    compare = scenario_dir(name) / "compare.json"
    if not compare.exists():
        sys.exit(f"missing {compare}; run compare_scenario.py first")
    data = load_json(compare)
    against = data["against"]
    rows = [(r["edge"], r[name] - r[against]) for r in data["edges"]]
    shapes, values = [], []
    for edge, change in rows:
        net = scenario if scenario.hasEdge(edge) else baseline
        if net.hasEdge(edge):
            shapes.append(net.getEdge(edge).getShape())
            values.append(change)
    if not values:
        sys.exit("no edge changed its waiting time")
    limit = sorted(abs(v) for v in values)[int(0.95 * (len(values) - 1))] or max(abs(v) for v in values)
    fig, ax = base_axes(baseline)
    lines = LineCollection(shapes, cmap="RdBu_r", norm=TwoSlopeNorm(0, -limit, limit), linewidths=2)
    lines.set_array(values)
    ax.add_collection(lines)
    fig.colorbar(lines, ax=ax, shrink=0.6, label=f"waiting vehicle-seconds, {name} minus {against}")
    zoom(ax, zoom_points, baseline)
    ax.set_title(f"{name}: change in waiting time against {against}")
    fig.savefig(target, dpi=150, bbox_inches="tight")
    print(f"map: {target}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Draw a scenario's changes and its change in waiting time.")
    parser.add_argument("name")
    parser.add_argument("--whole", action="store_true", help="draw the waiting map over the whole network")
    args = parser.parse_args()
    figures = scenario_dir(args.name) / "figures"
    figures.mkdir(exist_ok=True)
    baseline = read_net(BASELINE_NET)
    scenario = read_net(ensure_built(args.name))
    draw_changes(args.name, baseline, scenario, figures / "changes.png")
    points = [] if args.whole else change_points(args.name, baseline, scenario)
    draw_waiting(args.name, baseline, scenario, figures / "waiting-change.png", points)


if __name__ == "__main__":
    main()
