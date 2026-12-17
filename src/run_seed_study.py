# Individual project by Bishant Gharti Chhetri
"""Repeat training without replacing the dashboard's selected model."""
import argparse
import copy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

import yaml

from studentbank.experiments import aggregate_runs
from studentbank.settings import ROOT, read_config
from studentbank.training import train


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, nargs="+", default=[21, 42, 84])
    args = parser.parse_args()
    if len(args.seeds) < 3 or len(set(args.seeds)) != len(args.seeds):
        parser.error("Provide at least three distinct training seeds.")
    study_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    destination = ROOT / "experiments/seed_studies" / study_id
    destination.mkdir(parents=True)
    selected = ROOT / "models/model.pt"
    before = hashlib.sha256(selected.read_bytes()).hexdigest()
    runs = []
    for seed in args.seeds:
        config = copy.deepcopy(read_config())
        config["training"]["seed"] = seed
        config["paths"]["model_directory"] = str(destination / f"seed-{seed}")
        config["paths"]["experiment_directory"] = str(destination / "runs")
        config_path = destination / f"seed-{seed}.yaml"
        # Persist portable paths in the recipe and training metadata.
        config["paths"] = {key: str(Path(value).relative_to(ROOT)) for key, value in config["paths"].items()}
        config_path.write_text(yaml.safe_dump(config, sort_keys=False))
        print(f"Training seed {seed}; data/split seed stays {config['data']['seed']}", flush=True)
        runs.append(train(config_path))
    summary = aggregate_runs(runs)
    summary["study_id"] = study_id
    summary["selected_model_unchanged"] = hashlib.sha256(selected.read_bytes()).hexdigest() == before
    if not summary["selected_model_unchanged"]:
        raise RuntimeError("Seed study unexpectedly changed the dashboard model.")
    (destination / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    print(f"Saved: {destination.relative_to(ROOT)}/summary.json")


if __name__ == "__main__":
    main()
