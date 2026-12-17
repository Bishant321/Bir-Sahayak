# Assessment verification — 24 November 2026

**Individual project by Bishant Gharti Chhetri**

## Clean checkout and environment

Source revision: `b1a55e370f540dd93a034799a8de452d995e4c7a`. A fresh local `git clone --no-hardlinks` was used with a newly created venv and dependencies installed from `requirements-lock.txt`. Python 3.14.3, macOS 26.3.1 ARM64. The environment did not inherit system site-packages. This was the same physical computer, not a classmate's machine or a Windows/Linux/Pi test.

| Check | Observed outcome |
| --- | --- |
| Pinned dependency installation | Completed successfully; full log retained |
| `python -m pip check` | Passed |
| `python -m pytest -q` in fresh checkout | 45 passed in 7.59 seconds |
| Saved-model CLI prediction | Tesco weekly groceries → groceries, 99.8% uncalibrated score |
| Three-seed training | All three runs completed; dataset and split checksums match |
| Dashboard checkpoint preservation | SHA-256 unchanged by seed study |
| Reloaded seed checkpoints | All three reproduced their saved test predictions; source hashes match |

Machine-readable evidence and command output: `experiments/assessment_20261124/`. The initial attempt to run tests in the older development venv stalled during import and was interrupted after 313 seconds, before any tests ran. It is not counted as a pass. The separate environment passed first against the workspace and then against the fresh checkout. No repair or root cause for the old-environment stall is claimed.

## Three training seeds on one fixed split

Study: `20261124T144710466279Z`. Training seeds: 21, 42, 84. Data/split seed: 42. All use the same 240/80/80 group-disjoint partitions and train-only feature fit. Reported spread is sample standard deviation (n−1 denominator), not a confidence interval.

| Model | Accuracy mean ± SD | Precision macro mean ± SD | Recall macro mean ± SD | F1 macro mean ± SD |
| --- | --- | --- | --- | --- |
| Majority | 0.200 ± 0.000 | 0.040 ± 0.000 | 0.200 ± 0.000 | 0.0667 ± 0.000 |
| Logistic regression | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| PyTorch MLP | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

Run IDs: `20261124T144717709632Z-seed21`, `20261124T144719270506Z-seed42`, `20261124T144720249577Z-seed84`. Full configurations, weights, features, learning curves, predictions and metrics are under `experiments/seed_studies/20261124T144710466279Z/`. `experiment_log.csv` includes the new runs.

The study started from committed source. Per-run Git dirty flags are true because the runner creates experiment configurations/outputs within the checkout; source checksums capture the executed Python files. Preserve these flags rather than relabelling the runs as wholly clean. The released dashboard remains the earlier seed-42 run, not a model selected by this study's test performance.

## Interpretation and unresolved evidence

The perfect learned-model scores remain a property of this easy synthetic fixture. Zero observed seed variability does not prove robustness, generalisation, calibrated probabilities or a benefit over logistic regression. The previously documented confidently wrong abbreviated Tesco probe remains relevant. This seed study is supporting Week 9 evidence; the assessment brief itself does not prescribe a seed count.

The assessment also needs creative research and critical reflection, the official AI declaration and the student's own understanding. No participant evaluation, audible listening assessment, Pi speaker demonstration, accessibility improvement or energy/carbon saving was measured here. A fresh install on the development computer does not replace the Week 9 swap-laptop exercise.
