# Individual project by Bishant Gharti Chhetri
"""Summarise repeated training while checking that data and partitions match."""
import hashlib
from pathlib import Path
from statistics import mean, stdev


def aggregate_runs(runs):
    if len(runs) < 3:
        raise ValueError("Use at least three runs with distinct training seeds.")
    seeds = [run["metadata"]["config"]["training"]["seed"] for run in runs]
    if len(set(seeds)) != len(seeds):
        raise ValueError("Training seeds must be distinct.")
    datasets = {run["metadata"]["dataset_sha256"] for run in runs}
    splits = {hashlib.sha256((Path(run["run_directory"]) / "split_manifest.csv").read_bytes()).hexdigest()
              for run in runs}
    if len(datasets) != 1 or len(splits) != 1:
        raise ValueError("Hold dataset and split membership fixed across the seed study.")
    results = {}
    for model in ("majority", "logistic_regression", "pytorch_mlp"):
        results[model] = {}
        for metric in ("accuracy", "precision_macro", "recall_macro", "f1_macro"):
            values = [run["test_results"][model][metric] for run in runs]
            results[model][metric] = {"mean": mean(values), "sample_std": stdev(values), "values": values}
    return {"training_seeds": seeds, "dataset_sha256": datasets.pop(), "split_sha256": splits.pop(),
            "run_ids": [run["run_id"] for run in runs], "results": results,
            "interpretation": "Variability across training seeds on one fixed synthetic split; not a confidence interval or independent real-world evaluation. No seed is selected using test scores."}
