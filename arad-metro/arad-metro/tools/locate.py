import argparse
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

from build_scenario import ensure_built
from trafficlab import add_osm_credit, allows_cars, fold, kmh, read_net

MAP_MARGIN_M = 300
KEY_CLASSES = ("passenger", "bus", "truck", "tram", "bicycle", "pedestrian")


def edge_row(edge) -> str:
    reverse = any(e.getToNode() == edge.getFromNode() for e in edge.getToNode().getOutgoing())
    return (
        f"{edge.getID()} | {edge.getName() or '-'} | {edge.getFromNode().getID()} -> {edge.getToNode().getID()} | "
        f"{edge.getLaneNumber()} lanes | {kmh(edge.getSpeed())} km/h | {edge.getLength():.0f} m | "
        f"{edge.getType() or '-'} | {'two-way' if reverse else 'one-way'}"
    )


def edges_named(net, query: str) -> list:
    wanted = fold(query)
    return [e for e in net.getEdges() if allows_cars(e) and wanted in fold(e.getName())]


def show_street(net, query: str):
    edges = edges_named(net, query)
    print("edge | name | from -> to | lanes | speed | length | type | direction")
    for edge in sorted(edges, key=lambda e: (e.getName(), e.getID())):
        print(edge_row(edge))
    return edges, []


def show_junction(net, street_a: str, street_b: str):
    nodes_a = {n for e in edges_named(net, street_a) for n in (e.getFromNode(), e.getToNode())}
    nodes_b = {n for e in edges_named(net, street_b) for n in (e.getFromNode(), e.getToNode())}
    shared = sorted(nodes_a & nodes_b, key=lambda n: n.getID())
    for node in shared:
        names = sorted({e.getName() for e in node.getIncoming() + node.getOutgoing() if e.getName()})
        print(f"{node.getID()} | {node.getType()} | {', '.join(names)}")
    return [], shared


def show_edge(net, edge_id: str):
    edge = net.getEdge(edge_id)
    print(edge_row(edge))
    for lane in edge.getLanes():
        allowed = [c for c in KEY_CLASSES if lane.allows(c)]
        print(f"  lane {lane.getIndex()}: allows {' '.join(allowed) or 'none of ' + ' '.join(KEY_CLASSES)}")
    for target, connections in edge.getOutgoing().items():
        for c in connections:
            tls = f" | tls {c.getTLSID()} link {c.getTLLinkIndex()}" if c.getTLSID() else ""
            print(f"  -> {target.getID()} ({target.getName() or '-'}) | {c.getDirection()} | lane {c.getFromLane().getIndex()}{tls}")
    return [edge], []


def show_node(net, node_id: str):
    node = net.getNode(node_id)
    tls = [t.getID() for t in net.getTrafficLights() if node in {c[0].getEdge().getToNode() for c in t.getConnections()}]
    print(f"{node.getID()} | {node.getType()} | tls {', '.join(tls) or '-'}")
    for edge in node.getIncoming():
        print(f"  in  {edge_row(edge)}")
    for edge in node.getOutgoing():
        print(f"  out {edge_row(edge)}")
    return [], [node]


def show_tls(net, tls_id: str):
    tls = net.getTLS(tls_id)
    links = sorted(tls.getConnections(), key=lambda c: c[2])
    print("link | from edge | to edge | direction")
    for in_lane, out_lane, index in links:
        conn = next(c for c in in_lane.getEdge().getConnections(out_lane.getEdge()) if c.getTLLinkIndex() == index)
        print(
            f"{index} | {in_lane.getEdge().getID()} ({in_lane.getEdge().getName() or '-'}) | "
            f"{out_lane.getEdge().getID()} ({out_lane.getEdge().getName() or '-'}) | {conn.getDirection()}"
        )
    for program_id, program in tls.getPrograms().items():
        print(f"program {program_id} offset {program._offset}")
        for i, phase in enumerate(program.getPhases()):
            print(f"  phase {i} | {phase.duration:g} s | {phase.state}")
    nodes = {in_lane.getEdge().getToNode() for in_lane, _, _ in links}
    return [], sorted(nodes, key=lambda n: n.getID())


def draw_map(net, edges: list, nodes: list, target: Path) -> None:
    shapes = [s for e in edges for s in [e.getShape()]] + [[n.getCoord()] for n in nodes]
    points = [p for shape in shapes for p in shape]
    if not points:
        sys.exit("nothing selected to draw")
    xs, ys = zip(*points)
    x0, x1, y0, y1 = min(xs) - MAP_MARGIN_M, max(xs) + MAP_MARGIN_M, min(ys) - MAP_MARGIN_M, max(ys) + MAP_MARGIN_M
    fig, ax = plt.subplots(figsize=(8, 8))
    context = [e.getShape() for e in net.getEdges() if allows_cars(e)]
    ax.add_collection(LineCollection(context, colors="#b0b0b0", linewidths=0.8))
    ax.add_collection(LineCollection([e.getShape() for e in edges], colors="#d62728", linewidths=2.5))
    for edge in edges:
        (ax_, ay), (bx, by) = edge.getShape()[-2], edge.getShape()[-1]
        ax.annotate("", xy=(bx, by), xytext=(ax_, ay), arrowprops={"arrowstyle": "->", "color": "#d62728"})
    for node in nodes:
        ax.plot(*node.getCoord(), "o", color="#1f77b4", markersize=8)
        ax.annotate(node.getID(), node.getCoord(), fontsize=7, xytext=(4, 4), textcoords="offset points")
    for edge in edges:
        ax.annotate(edge.getID(), edge.getShape()[len(edge.getShape()) // 2], fontsize=6, color="#d62728")
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    add_osm_credit(ax)
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=150, bbox_inches="tight")
    print(f"map: {target}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Find streets, junctions and traffic lights in a scenario network.")
    parser.add_argument("--scenario", default="baseline")
    parser.add_argument("--map", type=Path, help="write a PNG map of the selection")
    sub = parser.add_subparsers(dest="what", required=True)
    sub.add_parser("street").add_argument("name")
    junction = sub.add_parser("junction")
    junction.add_argument("street_a")
    junction.add_argument("street_b")
    sub.add_parser("edge").add_argument("id")
    sub.add_parser("node").add_argument("id")
    sub.add_parser("tls").add_argument("id")
    args = parser.parse_args()

    net = read_net(ensure_built(args.scenario))
    if args.what == "street":
        edges, nodes = show_street(net, args.name)
    elif args.what == "junction":
        edges, nodes = show_junction(net, args.street_a, args.street_b)
    elif args.what == "edge":
        edges, nodes = show_edge(net, args.id)
    elif args.what == "node":
        edges, nodes = show_node(net, args.id)
    else:
        edges, nodes = show_tls(net, args.id)
    if not edges and not nodes:
        sys.exit("no match")
    if args.map:
        draw_map(net, edges, nodes, args.map)


if __name__ == "__main__":
    main()
