# Individual project by Bishant Gharti Chhetri
import pytest

from studentbank.experiments import aggregate_runs


def make_runs(tmp_path):
    runs = []
    for seed, score in [(21, 0.5), (42, 0.75), (84, 1.0)]:
        path = tmp_path / str(seed)
        path.mkdir()
        (path / "split_manifest.csv").write_text("fixed partition membership")
        metrics = dict.fromkeys(["accuracy", "precision_macro", "recall_macro", "f1_macro"], score)
        runs.append({"run_id": str(seed), "run_directory": str(path),
                     "metadata": {"config": {"training": {"seed": seed}}, "dataset_sha256": "same"},
                     "test_results": dict.fromkeys(["majority", "logistic_regression", "pytorch_mlp"], metrics)})
    return runs


def test_seed_study_uses_sample_standard_deviation(tmp_path):
    summary = aggregate_runs(make_runs(tmp_path))
    score = summary["results"]["pytorch_mlp"]["accuracy"]
    assert score["mean"] == pytest.approx(0.75)
    assert score["sample_std"] == pytest.approx(0.25)


@pytest.mark.parametrize("change", ["seed", "dataset", "split"])
def test_seed_study_rejects_invalid_comparisons(tmp_path, change):
    runs = make_runs(tmp_path)
    if change == "seed":
        runs[1]["metadata"]["config"]["training"]["seed"] = 21
    elif change == "dataset":
        runs[1]["metadata"]["dataset_sha256"] = "different"
    else:
        (tmp_path / "42/split_manifest.csv").write_text("different split")
    with pytest.raises(ValueError):
        aggregate_runs(runs)


@pytest.mark.parametrize("fails_on", [1, 2])
def test_git_timeout_preserves_known_provenance(monkeypatch, fails_on):
    import subprocess
    from studentbank.training import git_state

    calls = []

    def stalled_git(command, **kwargs):
        calls.append(command)
        assert 0 < kwargs["timeout"] <= 5
        if len(calls) == fails_on:
            raise subprocess.TimeoutExpired(command, kwargs["timeout"])
        return "known-revision\n"

    monkeypatch.setattr(subprocess, "check_output", stalled_git)
    state = git_state()
    assert state["revision"] == ("known-revision" if fails_on == 2 else None)
    assert state["working_tree_has_uncommitted_files"] is None
    assert state["collection_error"] == "TimeoutExpired"
