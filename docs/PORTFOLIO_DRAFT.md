# StudentBank AI Smart Financial Assistant

FGCT6020 — Artificial Intelligence and Creativity

**ASSESSMENT WORKING DRAFT — NOT SUBMISSION-READY**

Prepared 24 November 2026 from the implemented software and recorded experiments. Student name and ID must be supplied before final export. This is an AI-assisted evidence draft, not a statement that the student has independently performed or understood all work. Complete the personal reflection, official AI declaration and missing evaluation evidence before submission.

## Abstract

StudentBank is a separate prototype that classifies fictional UK outgoing transactions and communicates spending through charts and a spoken summary. A small PyTorch classifier learns from description features, while Python calculates exact monetary totals. The prototype integrates CSV validation, prediction review cues, visualisation, local speech generation and reproducible experiment records. On an 80-row synthetic test split, both logistic regression and the neural model achieved perfect classification, but a later abbreviated merchant example was confidently misclassified. This contrast limits claims about generalisation. Offline audio generation is implemented; audible delivery, participant comprehension and a physical Raspberry Pi gadget remain unverified. The contribution is a transparent interaction prototype and documented evaluation process, not an established improvement in financial understanding.

## Background and project position

The creative challenge is to translate transaction rows into information a student can interpret through visual and spoken interaction. The project asks: **How can an AI-assisted spending interface communicate useful summaries while keeping the distinction between exact calculations and uncertain category predictions understandable?** A related empirical question is whether visual-plus-speech presentation improves comprehension compared with visual presentation alone. That question still requires participant evidence.

The project position is to combine classification with inspectable calculations and explicit playback controls. The intended contribution is the interaction between a data model, a visual interface and a future physical voice object. The scope uses fictional GBP spending and does not alter the original StudentBank mobile application. It does not provide personalised financial advice, connect to accounts or receive live payments.

The implementation extends isolated workshop training exercises through integration: strict file validation, grouping-aware evaluation, model persistence, integer-pence accounting, a dashboard, speech failure handling and automated checks. Whether this is sufficiently advanced for the module must be assessed against the rubric; adding a more complex model would not by itself demonstrate creative refinement or understanding.

## Literature review and contextual research

Mitchell et al. (2018/2019) propose model cards to communicate intended uses, evaluation procedures and limitations. For StudentBank, this supports placing the synthetic benchmark beside its known failure rather than presenting accuracy without context. A reporting document makes evidence inspectable, but does not make uncertain predictions correct [1].

Gebru et al. (2018, revised 2021) propose dataset documentation covering motivation, composition, creation and intended uses. This is relevant because StudentBank's apparent success depends on a highly constructed dataset. The data card identifies generator-assigned labels, artificial class balance and shared description templates, enabling readers to question what the test actually measures [2].

Crawford and Joler's *Anatomy of an AI System* examines Amazon Echo through human labour, data and material infrastructure. It broadens the proposed gadget evaluation beyond a convenient spoken response. StudentBank should account for development labour, hardware, energy and reuse, while acknowledging that its local prototype is much smaller and architecturally different from the cloud-connected Echo case. Local execution does not establish zero environmental impact [3].

Jansen et al. (2015) frame data physicalization as communicating and exploring data through physical representations. This supplies an adjacent creative precedent for questioning what a physical object contributes beyond a screen. StudentBank's speaker does not encode data through changing physical geometry, so it should not be described as an implemented data physicalization merely because it uses hardware. The relevant design question is whether the chosen medium contributes to understanding, which requires evaluation [4].

These sources were reviewed during the 24 November assessment revision, after the first implementation. They inform the current documentation, critique and proposed evaluation. The student should add sources actually used during earlier development, a concrete creative precedent they have examined, and their own account of how research changed decisions. Do not retrospectively invent research influence.

## Methodology

### Data and task definition

The generator creates 400 fictional outgoing GBP transactions: 80 each for groceries, transport, shopping, bills and entertainment. Fifty merchant groups each contribute eight records. The generated amounts are not a representative budget. No real banking records or participant data were collected. The data card records provenance, limits and checksum.

Descriptions alone enter the classifier. Category and merchant-group columns support evaluation but are excluded from prediction features. Input validation rejects malformed dates, non-GBP currency, duplicate identifiers and invalid amounts. Income, refunds and transfers are outside this positive-outgoing schema; treating them as spending would be misleading.

### Model and evaluation design

The default split is 240 training, 80 validation and 80 test rows. Merchant groups remain in a single partition, and preprocessing is fitted only on training descriptions. Character TF-IDF features feed a 64-unit hidden layer with ReLU and dropout, followed by five output logits. Adam and cross-entropy train the network. Validation macro F1 selects the checkpoint; lower validation loss breaks ties. Test labels are evaluated after checkpoint selection.

The majority classifier supplies a basic reference. Logistic regression is a stronger learned baseline using the same features and rows. A three-seed follow-up varies training seeds 21, 42 and 84 while preserving data/split seed 42. It records mean and sample standard deviation without choosing the highest-scoring test seed or replacing the dashboard model. This tests variation in training, not changes in the data distribution.

### Interface and speech workflow

The system follows: fictional CSV → validation → description classifier → predicted category/review flag → exact monetary aggregation → charts, transcript and optional WAV speech. Monetary strings are parsed with Decimal and converted to integer pence. This separates calculation accuracy from classification uncertainty: a correct overall total can coexist with incorrect category totals.

Scores below 0.60 or descriptions with no recognised features trigger review. Scores are explicitly uncalibrated. The interface displays predicted labels, review counts, daily/category charts, model metrics and downloadable results. Speech uses fixed templates populated with verified amounts and dates, not a generative model. The user generates and then plays audio; the browser provides pause/seek, while the device controls volume. Changed summaries discard the previous recording.

### Reproducibility and development assistance

The repository includes configuration, pinned dependencies, data generation, state-dictionary weights, reconstructed TF-IDF vocabulary, split manifests, per-epoch history, test predictions and checksums. New training records include system/hardware information and Git state captured before output generation. The documentation distinguishes operating-system capabilities: macOS speech is implemented and file generation tested, while Linux/Raspberry Pi speech and Windows support are limited.

An AI coding assistant generated substantial code, datasets, tests and documentation, executed training and supported debugging. Runtime classification uses the trained local model, not that coding assistant. The student supplied the concept and staged scope; the level of independent implementation and understanding must be documented in the reflection and declaration. Attribution is part of the method, not an optional appendix [5].

## Results and analysis

### Classification evidence

The selected dashboard run is `20261120T170006911961Z-seed42`, with checkpoint epoch 40 and 16 held-out rows per category.

| Model | Accuracy | Macro precision | Macro recall | Macro F1 |
| --- | --- | --- | --- | --- |
| Majority class | 0.200 | 0.040 | 0.200 | 0.0667 |
| Logistic regression | 1.000 | 1.000 | 1.000 | 1.000 |
| PyTorch MLP | 1.000 | 1.000 | 1.000 | 1.000 |

These results show no measured neural advantage over logistic regression. The phrase templates are shared across partitions even though merchants are held out. The small, balanced artificial fixture therefore supports only a restricted teaching result. It is not evidence of real-bank accuracy or an unbiased model.

The saved exploratory probe `TESCO EXPRESS 0831` received the incorrect suggestion transport at approximately 97.8%, without review. This is more informative about a deployment limitation than repeating the perfect benchmark: abbreviation and missing category cues can produce confidently wrong answers. Seven probes are an exploratory check, not a representative independent dataset. The model was not tuned to repair those individual examples.

The new seed study and clean-environment verification are reported in `experiments/ASSESSMENT_VERIFICATION.md`, including exact run IDs and limitations. Reusing the same benchmark for variability checks does not create a new final test set. Stronger evaluation should freeze independently authored descriptions before further tuning.

### Verified totals and audio evidence

The sample totals £22,082.25 across 400 outgoing transactions. Bills is the largest predicted group at £7,370.85. These artificial totals demonstrate calculations and presentation, not typical student expenditure. The 20 November WAV generation produced 504,430 frames at 22,050 Hz, approximately 22.88 seconds, recorded in `voice_verification.json`. This verifies file generation only. It does not establish intelligibility, audible delivery, reliable Pi output or improved comprehension.

### Iteration and documented decisions

| Development stage | Recorded change or finding | Consequence |
| --- | --- | --- |
| Earlier CSV assistant | Original general data-cleaning project retained in `archive/` | Historical context; its metrics do not describe StudentBank |
| 18 November | StudentBank classifier, baseline comparison, dashboard and recorded probes | Strong artificial scores accompanied by a clear generalisation failure |
| 20 November | Offline voice generation, transcript, playback controls and tests | Computer prototype demonstrated file generation; physical gadget still pending |
| 20 November | Complete pipeline rerun and GitHub save | Preserved run evidence and source version |
| 24 November | Assessment/Week 9 review, seed study, fresh environment, cards and portfolio preparation | Stronger reproducibility and clearer separation of evidence from aspirations |

The chronology is based on repository records and this development session. It is not a substitute for the student's explanation of why choices were made. Screenshots, sketches and genuine personal decision notes are still needed to strengthen the creative-process evidence.

## Ethics, inclusion and professional implications

Fictional data avoids exposing actual customer transactions in this prototype. Local classification and speech avoid sending transaction text to a cloud model, but downloaded files and spoken output can still be shared or overheard. Explicit playback and a transcript provide control; they do not eliminate privacy risks in a future real-data application.

The artificial descriptions and fixed categories exclude many spending patterns. There is no demographic dataset and no group-fairness evaluation. Voice is an additional presentation mode, not proof of accessibility: hearing differences, language comprehension, speech pronunciation and screen-reader interaction require testing with appropriate users. A confident voice may increase trust in an incorrect prediction. The evaluation protocol therefore tests understanding of the distinction between exact totals and estimated categories.

Authorship includes the user's concept, assistant-generated implementation, open-source dependencies and research sources. The MIT repository licence does not claim ownership of merchant trademarks or third-party material. The official university AI declaration must disclose assistance. Hardware sustainability should include reuse, power measurement and repair choices if the Pi extension is built; no carbon or energy saving has been measured.

## Conclusion

StudentBank implements a functioning local classification and visual/voice software prototype with inspectable calculations. The available evidence supports reliable execution on the tested setup and exposes the limits of an easy synthetic benchmark. It does not establish the original user-benefit claim or complete the physical gadget.

The next substantive improvements are independent descriptive data, direct listening tests, a documented visual-versus-voice comprehension study and, if retained in the final scope, a recorded Raspberry Pi demonstration. The final portfolio should explain any reduced hardware scope and evaluate the delivered computer prototype honestly. The student's personal learning and critical reflection remain separate required evidence.

## References

1. Mitchell, M. et al. (2018 preprint; 2019 conference publication). *Model Cards for Model Reporting*. https://arxiv.org/abs/1810.03993. Reviewed 24 November 2026.
2. Gebru, T. et al. (2018, revised 2021). *Datasheets for Datasets*. https://arxiv.org/abs/1803.09010. Reviewed 24 November 2026.
3. Crawford, K. and Joler, V. (2018). *Anatomy of an AI System: The Amazon Echo as an anatomical map of human labor, data and planetary resources*. SHARE Lab and AI Now Institute. Supplied map and publication, especially publication pp. 3 and 14. https://www.anatomyof.ai.
4. Jansen, Y., Dragicevic, P., Isenberg, P., Alexander, J., Karnik, A., Kildal, J., Subramanian, S. and Hornbæk, K. (2015). *Opportunities and Challenges for Data Physicalization*. CHI '15, pp. 3227–3236. https://doi.org/10.1145/2702123.2702180. Author manuscript: https://petra.isenberg.cc/publications/papers/Jansen_2015_OAC.pdf.
5. UCA (2026/27). *FGCT6020 Assessment Brief*, supplied PDF, pp. 1–5. Requirements and learning outcomes; not an external research finding.
6. Gu, G. (2026/27). *Week 9: Deep learning frameworks and reproducibility*, supplied FGCT6020 slides, especially slides 43–46 and 54–64.
7. PyTorch contributors. *Learn the Basics; Reproducibility; Serialization semantics*. Technical references used by the implementation: https://docs.pytorch.org/tutorials/beginner/basics/intro.html; https://docs.pytorch.org/docs/stable/notes/randomness.html; https://docs.pytorch.org/docs/stable/notes/serialization.html.
8. Scikit-learn contributors. *Common pitfalls and recommended practices*. Preprocessing/data-leakage reference: https://scikit-learn.org/stable/common_pitfalls.html.
9. OpenAI Codex coding assistant (2026). Development conversations and generated/revised implementation, tests and documentation for StudentBank. Scope is detailed in `docs/AI_USE_DISCLOSURE.md`; no model identifier is asserted where not recorded.

## Appendices and evidence index

Implementation repository: https://github.com/Bishant321/Bir-Sahayak. Dependency repositories: https://github.com/pytorch/pytorch; https://github.com/scikit-learn/scikit-learn; https://github.com/pandas-dev/pandas; https://github.com/numpy/numpy; https://github.com/streamlit/streamlit; https://github.com/plotly/plotly.py; https://github.com/yaml/pyyaml; https://github.com/pytest-dev/pytest. Optional PDF export uses ReportLab (https://www.reportlab.com/) and Python-Markdown (https://github.com/Python-Markdown/markdown), separately from the application environment.

Code: `app.py`, `src/train.py`, `src/predict.py`, `src/run_seed_study.py`, `src/studentbank/`. Data and model: `DATA_CARD.md`, `MODEL_CARD.md`, `data/sample_transactions.csv`, `models/`. Evidence: `experiment_log.csv`, `experiments/runs/`, `experiments/seed_studies/`, `experiments/exploratory_predictions.json`, `experiments/voice_verification.json`, `experiments/ASSESSMENT_VERIFICATION.md`. Outputs: classified CSV and summary WAV in `dist/`. The old CSV assistant is historical work in `archive/`, not the active implementation.

Add genuine screenshots of the overview, an incorrect prediction, the evaluation screen and the voice controls. Caption each with date, dataset and what it demonstrates. Add student-selected conversation/prompt excerpts that show actual decisions; do not fabricate a prompt log. Attach the official AI declaration and final reflection separately. This draft does not include participant results, a filmed Pi demonstration, the official declaration or the student's identity details.
