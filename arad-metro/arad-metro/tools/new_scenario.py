import argparse
import sys

from trafficlab import PATCH_KINDS, SCENARIO_NAME, SCENARIOS, patch_file, write_json

SCENARIO_MD = """# {name}

## Change

## Why

## Expected effect
"""


def create(name: str) -> None:
    if not SCENARIO_NAME.match(name):
        sys.exit(f"scenario name must be lowercase kebab-case: {name}")
    path = SCENARIOS / name
    if path.exists():
        sys.exit(f"scenario exists: {path}")
    path.mkdir(parents=True)
    for kind, root in PATCH_KINDS.items():
        patch_file(name, kind).write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<{root}>\n</{root}>\n', encoding="utf-8")
    (path / "extra.trips.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<routes>\n</routes>\n', encoding="utf-8")
    write_json(path / "scenario.json", {"name": name, "demand_scale": 1.0})
    (path / "scenario.md").write_text(SCENARIO_MD.format(name=name), encoding="utf-8")
    print(f"scenario: {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a scenario folder with empty patches.")
    parser.add_argument("name", help="kebab-case, e.g. ana-popescu-bega-one-way")
    create(parser.parse_args().name)


if __name__ == "__main__":
    main()
