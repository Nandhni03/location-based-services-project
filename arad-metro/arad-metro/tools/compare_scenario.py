import argparse
import statistics
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

from build_scenario import scenario_trips
from run_scenario import RUN_MODES, runs_dir
from trafficlab import BASELINE_NET, ENTRIES, load_json, read_net, scenario_dir, scenario_net, write_json

TOP_EDGES = 10
TRIP_METRICS = {
    "duration": "mean travel time (s)",
    "timeLoss": "mean time lost (s)",
    "waitingTime": "mean waiting time (s)",
    "routeLength": "mean route length (m)",
}


def seeds_of(name: str, mode: str) -> set:
    out = runs_dir(name, mode)
    runs = [p for p in out.glob("seed-*") if (p / "stats.xml").exists()] if out.exists() else []
    stale = [p.name for p in runs if (p / "stats.xml").stat().st_mtime < scenario_net(name).stat().st_mtime]
    if stale:
        sys.exit(f"{name}: {mode} runs {', '.join(sorted(stale))} are older than its build; run the scenario again")
    return {p.name for p in runs}


def read_run(run: Path) -> dict:
    trips = [t.attrib for t in ET.parse(run / "tripinfo.xml").getroot().iter("tripinfo")]
    stats = ET.parse(run / "stats.xml").getroot()
    vehicles = stats.find("vehicles").attrib
    teleports = stats.find("teleports").attrib
    edges = {}
    for interval in ET.parse(run / "edgedata.xml").getroot().iter("interval"):
        for edge in interval.iter("edge"):
            edges[edge.get("id")] = float(edge.get("waitingTime", 0))
    return {"trips": trips, "vehicles": vehicles, "teleports": int(teleports.get("total", 0)), "edge_waiting": edges}


def summarize(name: str, seeds: list, mode: str) -> dict:
    runs = [read_run(runs_dir(name, mode) / seed) for seed in seeds]
    routing = load_json(scenario_trips(name).with_suffix(".json"))
    summary = {
        "trips not routable": len(routing["not_routable"]),
        "trips completed": statistics.mean(len(r["trips"]) for r in runs),
        "vehicles not inserted": statistics.mean(int(r["vehicles"].get("waiting", 0)) for r in runs),
        "vehicles still running": statistics.mean(int(r["vehicles"].get("running", 0)) for r in runs),
        "teleports": statistics.mean(r["teleports"] for r in runs),
    }
    for key, label in TRIP_METRICS.items():
        summary[label] = statistics.mean(statistics.mean(float(t[key]) for t in r["trips"]) for r in runs if r["trips"])
    by_entry = defaultdict(list)
    for r in runs:
        for t in r["trips"]:
            group, _, rest = t["id"].partition(".")
            if group in ("in", "out"):
                by_entry[int(rest.split(".")[0])].append(float(t["duration"]))
    edge_waiting = defaultdict(float)
    for r in runs:
        for edge, waiting in r["edge_waiting"].items():
            edge_waiting[edge] += waiting / len(runs)
    return {
        "summary": summary,
        "entries": {k: statistics.mean(v) for k, v in by_entry.items()},
        "edge_waiting": edge_waiting,
    }


def entry_label(entry: dict) -> str:
    road = " ".join(p for p in (entry["ref"], entry["name"]) if p) or entry["edge"]
    return f"{entry['direction']} {road} ({entry['edge']})"


def delta(before: float, after: float) -> str:
    change = after - before
    percent = f" ({change / before:+.1%})" if before else ""
    return f"{change:+.1f}{percent}"


def render(name: str, against: str, seeds: list, mode: str, base: dict, scen: dict) -> tuple:
    net = read_net(BASELINE_NET)
    lines = [f"# {name} vs {against}", "", f"Run mode: {mode}", "", f"Seeds: {', '.join(seeds)}", "", "| metric | " + against + " | " + name + " | change |", "|---|---|---|---|"]
    for metric, before in base["summary"].items():
        after = scen["summary"][metric]
        lines.append(f"| {metric} | {before:.1f} | {after:.1f} | {delta(before, after)} |")

    lines += ["", "## Travel time by entry (s)", "", f"| entry | {against} | {name} | change |", "|---|---|---|---|"]
    entries = {e["index"]: e for e in load_json(ENTRIES)}
    entry_rows = []
    for index in sorted(set(base["entries"]) | set(scen["entries"])):
        before, after = base["entries"].get(index), scen["entries"].get(index)
        if before is None or after is None:
            lines.append(f"| {entry_label(entries[index])} | {before or '-'} | {after or '-'} | - |")
            continue
        lines.append(f"| {entry_label(entries[index])} | {before:.1f} | {after:.1f} | {delta(before, after)} |")
        entry_rows.append({"entry": entry_label(entries[index]), against: before, name: after})

    changes = []
    for edge in set(base["edge_waiting"]) | set(scen["edge_waiting"]):
        before, after = base["edge_waiting"].get(edge, 0.0), scen["edge_waiting"].get(edge, 0.0)
        street = net.getEdge(edge).getName() if net.hasEdge(edge) else ""
        changes.append((after - before, edge, street, before, after))
    changes.sort()
    for title, rows in (("More waiting", changes[::-1][:TOP_EDGES]), ("Less waiting", changes[:TOP_EDGES])):
        lines += ["", f"## {title}: vehicle-seconds of waiting per edge", "", f"| edge | street | {against} | {name} | change |", "|---|---|---|---|---|"]
        for change, edge, street, before, after in rows:
            if change:
                lines.append(f"| {edge} | {street or '-'} | {before:.0f} | {after:.0f} | {change:+.0f} |")

    data = {
        "scenario": name,
        "against": against,
        "mode": mode,
        "seeds": seeds,
        "summary": {m: {against: base["summary"][m], name: scen["summary"][m]} for m in base["summary"]},
        "entries": entry_rows,
        "edges": [{"edge": e, "street": s, against: b, name: a} for _, e, s, b, a in changes if a != b],
    }
    return "\n".join(lines) + "\n", data


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare a scenario's runs with another scenario's runs.")
    parser.add_argument("name")
    parser.add_argument("--against", default="baseline")
    parser.add_argument("--mode", choices=sorted(RUN_MODES), default="full")
    args = parser.parse_args()
    seeds = sorted(seeds_of(args.name, args.mode) & seeds_of(args.against, args.mode))
    if not seeds:
        sys.exit(f"no seed has {args.mode} runs in both {args.name} and {args.against}; run both with --mode {args.mode}")
    markdown, data = render(
        args.name, args.against, seeds, args.mode,
        summarize(args.against, seeds, args.mode), summarize(args.name, seeds, args.mode),
    )
    path = scenario_dir(args.name)
    (path / "compare.md").write_text(markdown, encoding="utf-8")
    write_json(path / "compare.json", data)
    print(markdown)
    print(f"written: {path / 'compare.md'}, {path / 'compare.json'}")


if __name__ == "__main__":
    main()
