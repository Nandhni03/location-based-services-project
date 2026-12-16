import argparse
import shutil
import sys
import tempfile
from pathlib import Path

from build_scenario import build
from trafficlab import BASELINE_NET, PATCH_KINDS, patch_file, python_tool, scenario_dir

NETEDIT_NET = "netedit.net.xml"


def main() -> None:
    parser = argparse.ArgumentParser(description="Turn a network saved from netedit into the scenario's patch files.")
    parser.add_argument("name")
    name = parser.parse_args().name
    edited = scenario_dir(name) / NETEDIT_NET
    if not edited.exists():
        sys.exit(f"missing {edited}; save the network from netedit there first")
    with tempfile.TemporaryDirectory() as tmp:
        prefix = Path(tmp) / "diff"
        python_tool("net/netdiff.py", BASELINE_NET, edited, prefix)
        for kind, root in PATCH_KINDS.items():
            produced = Path(f"{prefix}.{kind}.xml")
            if produced.exists():
                shutil.copyfile(produced, patch_file(name, kind))
            else:
                patch_file(name, kind).write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<{root}>\n</{root}>\n', encoding="utf-8")
    edited.unlink()
    build(name)


if __name__ == "__main__":
    main()
