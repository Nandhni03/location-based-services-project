import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from build_scenario import ensure_built, scenario_trips
from trafficlab import DEMAND_PARAMS, load_json, run, scenario_dir, sumo_bin

REROUTING_THREADS = ["--device.rerouting.threads", 4, "--routing-algorithm", "astar"]
RUN_MODES = {
    "full": {"seeds": "1,2,3", "drain_s": 3600, "folder": "", "sumo": REROUTING_THREADS},
    "quick": {"seeds": "1", "drain_s": 1800, "folder": "quick", "sumo": ["--mesosim", "--meso-junction-control", *REROUTING_THREADS]},
}

EDGEDATA_ADDITIONAL = """<additional>
    <edgeData id="edgedata" file="edgedata.xml" begin="{begin}" end="{end}" excludeEmpty="true"/>
</additional>
"""


def runs_dir(name: str, mode: str) -> Path:
    return scenario_dir(name) / "out" / RUN_MODES[mode]["folder"]


def write_config(name: str, seed: int, mode: str) -> Path:
    path = scenario_dir(name)
    net = ensure_built(name)
    params = load_json(DEMAND_PARAMS)
    scale = load_json(path / "scenario.json").get("demand_scale", 1.0)
    settings = RUN_MODES[mode]
    out = runs_dir(name, mode) / f"seed-{seed}"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / "edgedata.add.xml").write_text(EDGEDATA_ADDITIONAL.format(begin=params["begin"], end=params["end"]), encoding="utf-8")
    config = out / "run.sumocfg"
    run([
        sumo_bin("sumo"),
        "-n", net,
        "-r", scenario_trips(name),
        "--additional-files", out / "edgedata.add.xml",
        "--seed", seed,
        "--begin", params["begin"],
        "--end", params["end"] + settings["drain_s"],
        "--scale", scale,
        "--tripinfo-output", out / "tripinfo.xml",
        "--statistic-output", out / "stats.xml",
        "--summary-output", out / "summary.xml",
        "--time-to-teleport", 300,
        "--ignore-route-errors",
        "--device.rerouting.probability", 1,
        "--device.rerouting.period", 300,
        *settings["sumo"],
        "--no-step-log",
        "--no-warnings",
        "--save-configuration", config,
    ])
    return config


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a scenario headless, all seeds at once, or open it in sumo-gui.")
    parser.add_argument("name")
    parser.add_argument("--mode", choices=sorted(RUN_MODES), default="full", help="quick: mesoscopic, one seed, 30 min drain")
    parser.add_argument("--seeds", help="comma-separated seeds; default depends on --mode")
    parser.add_argument("--gui", action="store_true", help="open the first seed in sumo-gui instead of running")
    args = parser.parse_args()
    seeds = [int(s) for s in (args.seeds or RUN_MODES[args.mode]["seeds"]).split(",")]
    if args.gui:
        config = write_config(args.name, seeds[0], args.mode)
        subprocess.Popen([sumo_bin("sumo-gui"), "-c", str(config)])
        print(f"sumo-gui: {config}")
        return
    configs = {seed: write_config(args.name, seed, args.mode) for seed in seeds}
    processes = {seed: subprocess.Popen([str(sumo_bin("sumo")), "-c", str(config)]) for seed, config in configs.items()}
    print(f"running {args.mode} seeds {', '.join(map(str, seeds))} in parallel", flush=True)
    failed = [seed for seed, process in processes.items() if process.wait() != 0]
    for seed, config in configs.items():
        print(f"seed {seed}: {config.parent}" + (" FAILED" if seed in failed else ""))
    if failed:
        sys.exit(f"seeds failed: {', '.join(map(str, failed))}")


if __name__ == "__main__":
    main()
