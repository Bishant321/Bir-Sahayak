# StudentBank spending classifier — model card

**Individual project by Bishant Gharti Chhetri**

## Purpose and status

A coursework prototype that suggests one of five spending categories from a fictional UK transaction description. It supports a visual dashboard and deterministic spoken GBP summary. It is not a bank integration, general financial adviser, fraud detector or a validated accessibility aid. The physical Raspberry Pi gadget remains untested.

## Architecture and inputs

Character TF-IDF with 3–5 character n-grams, fitted on training descriptions only; the selected vocabulary has 1,290 features. A PyTorch MLP maps these to 64 hidden units, ReLU, dropout 0.15 and five logits. Labels are groceries, transport, shopping, bills and entertainment. This is a small feed-forward classifier, not a transformer or generative language model. Amounts and reference labels are not input features.

## Training and released checkpoint

The dashboard uses run `20261120T170006911961Z-seed42`. CPU, Python 3.14.3, PyTorch 2.15.0; Adam learning rate 0.003, batch size 32, maximum 40 epochs, patience 8. Validation macro F1 selects the checkpoint, with lower validation loss breaking ties. The chosen epoch was 40. Model-training/evaluation time was 2.136 seconds, excluding import/setup. Exact settings and environment are in `models/metadata.json`; feature reconstruction is in `models/features.json`. Load the local state dictionary with `weights_only=True`.

## Evaluation

The artificial fixture has 400 rows and a group-disjoint 240/80/80 split. Preprocessing is fitted on training rows. On the 80 held-out rows, majority accuracy was 0.20 and macro F1 0.0667; logistic regression and PyTorch both achieved accuracy and macro F1 1.00. There is no demonstrated neural advantage over logistic regression. Both fit the same training features and are assessed on the same test rows.

The repeat-seed study in `experiments/seed_studies/` holds data/split seed 42 fixed and varies training seeds 21, 42 and 84. Consult its `summary.json` for actual means, sample standard deviations and run IDs. It leaves the dashboard checkpoint unchanged and never chooses a seed based on test scores. This measures optimisation variability on an already-used synthetic benchmark, not new independent evaluation or cross-platform equivalence.

Measured 24 November: both learned models had mean accuracy and macro F1 **1.000 ± 0.000 sample SD**, across the three seeds. Majority mean accuracy was **0.200 ± 0.000** and macro F1 **0.0667 ± 0.000**. Full results and fresh-environment evidence are in `experiments/ASSESSMENT_VERIFICATION.md`. Zero variability on this fixture does not imply zero uncertainty outside it.

## Known failures and uncertainty

Shared category-specific phrases make the benchmark easy. The post-training probe `TESCO EXPRESS 0831` was incorrectly labelled transport at approximately 97.8%, without a review flag. Its intended reference label in that probe was groceries. Scores below 0.60 or zero recognised features trigger review, but this does not reliably detect unfamiliar merchants or unsupported transaction types. Softmax scores are uncalibrated. See `experiments/exploratory_predictions.json` for all seven probes.

No demographic attributes were collected; demographic fairness was not evaluated. No participant comprehension or accessibility improvement has been measured. No real-bank performance is claimed. New independent, ambiguous and abbreviated descriptions are needed before stronger conclusions.

## Final diagnostic evaluation — 30 November 2026

The additional assistant-authored fixture contains 30 supported descriptions and ten ambiguous/unsupported descriptions. Both learned models classified 19/30 supported cases correctly (63.33%); neural macro F1 was 0.6254 and logistic macro F1 0.6377. The neural review policy flagged nine supported cases but left three errors among 21 unflagged predictions. It flagged five of ten ambiguous/unsupported cases. Unsupported cases do not enter five-class accuracy.

This fixture was frozen before evaluation, with prior failures known to its author. It is fictional exploratory evidence, not independent real-bank validation. Some supported merchant-only labels are simplified assumptions. Description-only probes do not test CSV currency rejection. The released checkpoint and threshold were preserved; logistic regression used only the original training partition and saved features. Protocol, checksums, full predictions and category metrics: `experiments/final_review_20261130/`.

## Interaction, speech and controls

Python calculates totals with integer pence. Category totals inherit classification errors even when the overall sum is exact. Voice output uses deterministic text, includes the uncertainty distinction and requires explicit generation/playback. It does not take microphone input. A valid WAV has been generated on macOS; pronunciation and audible speaker delivery have not been evaluated. Windows lacks a speech adapter; the Linux adapter and Raspberry Pi need testing.

## Reproduction, licence and credit

Follow `README.md`; dependency versions are in `requirements-lock.txt`. Code and generated model/fixtures are supplied under the root MIT licence, subject to third-party dependency licences. Development used an AI coding assistant; see `docs/AI_USE_DISCLOSURE.md`. Reference: Mitchell et al. (2018 preprint; 2019 conference paper), *Model Cards for Model Reporting*, https://arxiv.org/abs/1810.03993. That reporting framework motivates this documentation; it does not validate the model's safety or quality.
