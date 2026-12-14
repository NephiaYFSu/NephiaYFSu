"""Run from repository root with locally authorized input."""

import argparse, logging
from pathlib import Path
from importlib import import_module

p = argparse.ArgumentParser()
p.add_argument("project", choices=["care", "red", "retail", "market", "pixel"])
p.add_argument("input", type=Path)
p.add_argument("--out", type=Path, default=Path("results"))
args = p.parse_args()
args.out.mkdir(exist_ok=True, parents=True)
logging.basicConfig(level=logging.INFO)
logging.info("Running %s", args.project)
import_module("lab." + args.project).run(args.input, args.out)
logging.info("Finished %s", args.project)
