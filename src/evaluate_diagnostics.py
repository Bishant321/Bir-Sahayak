# Individual project by Bishant Gharti Chhetri
"""Evaluate a frozen, assistant-authored diagnostic set without updating the model.

These are fictional probes authored after earlier failures were known. They are
not an independent real-bank test set or participant evidence.
"""
import argparse
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from sklearn.linear_model import LogisticRegression

from studentbank.model import Predictor
from studentbank.settings import ROOT, CATEGORIES
from studentbank.training import evaluate_predictions, grouped_split
from studentbank.transactions import load_transactions


def score_cases(cases, predictions):
    if len(cases) != len(predictions):
        raise ValueError("Every diagnostic case needs exactly one prediction.")
    supported = [(c, p) for c, p in zip(cases, predictions) if c["kind"] == "supported"]
    other = [(c, p) for c, p in zip(cases, predictions) if c["kind"] != "supported"]
    expected = [CATEGORIES.index(c["expected_category"]) for c, _ in supported]
    if not supported:
        raise ValueError("At least one supported case is required for classification metrics.")
    actual = [CATEGORIES.index(p["predicted_category"]) for _, p in supported]
    unflagged = [(c, p) for c, p in supported if not p["needs_review"]]
    return {
        "supported": evaluate_predictions(expected, actual),
        "supported_review_count": sum(p["needs_review"] for _, p in supported),
        "supported_unflagged_errors": sum(c["expected_category"] != p["predicted_category"] for c, p in unflagged),
        "supported_unflagged_count": len(unflagged),
        "ambiguous_or_unsupported_count": len(other),
        "ambiguous_or_unsupported_review_count": sum(p["needs_review"] for _, p in other),
        "note": "All supported cases enter accuracy, including flagged predictions. Ambiguous/unsupported cases have no five-class ground truth; report review behaviour separately.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=ROOT / "experiments/diagnostic_cases.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "experiments/final_review_20261130/diagnostics.json")
    args = parser.parse_args()
    raw = args.cases.read_bytes()
    cases = list(csv.DictReader(raw.decode("utf-8").splitlines()))
    if not cases or len({c["case_id"] for c in cases}) != len(cases):
        raise ValueError("Diagnostic cases must be nonempty with unique IDs.")
    for case in cases:
        if case["kind"] not in {"supported", "ambiguous", "unsupported"}:
            raise ValueError("Unknown case kind.")
        if (case["kind"] == "supported") != (case["expected_category"] in CATEGORIES):
            raise ValueError("Only supported cases must have a reference category.")
        if not case["description"].strip() or len(case["description"]) > 200:
            raise ValueError("Invalid diagnostic description.")
    if {c["expected_category"] for c in cases if c["kind"] == "supported"} != set(CATEGORIES):
        raise ValueError("Include supported examples from all five categories.")
    model_directory = ROOT / "models"
    model_hash_before = hashlib.sha256((model_directory / "model.pt").read_bytes()).hexdigest()
    predictor = Predictor(model_directory)
    data_path = ROOT / predictor.metadata["config"]["data"]["path"]
    data_raw = data_path.read_bytes()
    if hashlib.sha256(data_raw).hexdigest() != predictor.metadata["dataset_sha256"]:
        raise ValueError("Training data no longer matches the released model.")
    frame = load_transactions(data_raw)
    if set(frame.description.str.casefold()) & {c["description"].casefold() for c in cases}:
        raise ValueError("Diagnostic descriptions must not duplicate fixture descriptions.")
    split = grouped_split(frame, predictor.metadata["config"]["data"])
    train = frame.iloc[split["train"]]
    linear = LogisticRegression(max_iter=1000, random_state=predictor.metadata["config"]["training"]["seed"])
    linear.fit(predictor.vectorizer.transform(train.description), [CATEGORIES.index(c) for c in train.category])
    descriptions = [c["description"] for c in cases]
    predictions = predictor.predict(descriptions)
    linear_predictions = linear.predict(predictor.vectorizer.transform(descriptions))
    supported_indices = [i for i, c in enumerate(cases) if c["kind"] == "supported"]
    result = {
        "evaluated_utc": datetime.now(timezone.utc).isoformat(),
        "provenance": "Assistant-authored fictional diagnostic descriptions; frozen before this evaluation. Earlier model failures were known during authorship. No real-bank data, participant evidence or model tuning.",
        "cases_sha256": hashlib.sha256(raw).hexdigest(),
        "evaluator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "model_sha256": model_hash_before,
        "run_id": predictor.metadata["run_id"],
        "case_count": len(cases),
        "pytorch_mlp": score_cases(cases, predictions),
        "logistic_regression_supported": evaluate_predictions(
            [CATEGORIES.index(cases[i]["expected_category"]) for i in supported_indices],
            [int(linear_predictions[i]) for i in supported_indices]),
        "baseline_note": "Logistic regression refitted using released training partitions and saved training-only vocabulary; no diagnostic cases used for fitting or selection.",
        "cases": [{**case, **prediction, "logistic_prediction": CATEGORIES[int(linear_predictions[i])]}
                  for i, (case, prediction) in enumerate(zip(cases, predictions))],
    }
    if hashlib.sha256((model_directory / "model.pt").read_bytes()).hexdigest() != model_hash_before:
        raise RuntimeError("Released checkpoint changed during evaluation.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "cases": len(cases),
                      "mlp_accuracy": result["pytorch_mlp"]["supported"]["accuracy"],
                      "logistic_accuracy": result["logistic_regression_supported"]["accuracy"]}))


if __name__ == "__main__":
    main()
