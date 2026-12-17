# StudentBank AI Smart Financial Assistant

**Individual project by Bishant Gharti Chhetri**

FGCT6020 — Artificial Intelligence and Creativity

**Assessment portfolio — computer prototype — 30 November 2026**

This portfolio reports the implemented software and recorded experiments. Development and writing were substantially AI-assisted, as disclosed in the methodology and accompanying AI-use statement. The assessed outcome is a computer prototype. Participant studies, audible listening evaluation and Raspberry Pi implementation are outside the delivered evidence.

{{STUDENT_DETAILS}}

## Abstract

StudentBank is a separate prototype that classifies fictional UK outgoing transactions and communicates spending through charts and a spoken summary. A small PyTorch classifier learns from description features, while Python calculates exact monetary totals. The prototype integrates CSV validation, prediction review cues, visualisation, local speech generation and reproducible experiment records. On an 80-row synthetic test split, both logistic regression and the neural model achieved perfect classification, but a later abbreviated merchant example was confidently misclassified. A final 30-case supported diagnostic subset produced 63.3% accuracy for both learned models. These contrasts limit claims about generalisation. Offline audio generation is implemented; audible delivery, participant comprehension and a physical Raspberry Pi gadget remain unverified. The contribution is a transparent interaction prototype and documented evaluation process, not an established improvement in financial understanding.

## Background and project position

The creative challenge is to translate transaction rows into information a student can interpret through visual and spoken interaction. The project asks: **How can an AI-assisted spending interface communicate useful summaries while keeping the distinction between exact calculations and uncertain category predictions understandable?** A related empirical question is whether visual-plus-speech presentation improves comprehension compared with visual presentation alone. That question still requires participant evidence.

The project position is to combine classification with inspectable calculations and explicit playback controls. The delivered contribution is the interaction between a data model, a visual interface and a user-controlled spoken summary. The scope uses fictional GBP spending and does not alter the original StudentBank mobile application. It does not provide personalised financial advice, connect to accounts or receive live payments.

The implementation extends isolated workshop training exercises through integration: strict file validation, grouping-aware evaluation, model persistence, integer-pence accounting, a dashboard, speech failure handling and automated checks. The technical contribution is the reproducible integration of training, inference, evaluation and multimodal interaction. Baseline comparisons examine whether the neural component adds measurable value.

## Literature review and contextual research

Mitchell et al. (2019) propose model cards to communicate intended uses, evaluation procedures and limitations. For StudentBank, this supports placing the synthetic benchmark beside its known failure rather than presenting accuracy without context. A reporting document makes evidence inspectable, but does not make uncertain predictions correct (Mitchell et al., 2019).

Gebru et al. (2021) propose dataset documentation covering motivation, composition, creation and intended uses. This is relevant because StudentBank's apparent success depends on a highly constructed dataset. The data card identifies generator-assigned labels, artificial class balance and shared description templates, enabling readers to question what the test actually measures (Gebru et al., 2021).

Crawford and Joler's *Anatomy of an AI System* examines Amazon Echo through human labour, data and material infrastructure. It broadens the proposed gadget evaluation beyond a convenient spoken response. StudentBank should account for development labour, hardware, energy and reuse, while acknowledging that its local prototype is much smaller and architecturally different from the cloud-connected Echo case. Local execution does not establish zero environmental impact (Crawford and Joler, 2018).

Jansen et al. (2015) frame data physicalization as communicating and exploring data through physical representations. This supplies an adjacent creative precedent for questioning what a physical object contributes beyond a screen. StudentBank's speaker does not encode data through changing physical geometry, so it should not be described as an implemented data physicalization merely because it uses hardware. The relevant design question is whether the chosen medium contributes to understanding, which requires evaluation (Jansen et al., 2015).

These sources were reviewed during the 24 November assessment revision, after the first implementation. They inform the current documentation, critique and proposed evaluation. They are later critical framing, not evidence of research undertaken before the original build. The physicalization paper is an adjacent interaction precedent; the Echo study provides a concrete voice-device critique. Neither establishes that StudentBank improves comprehension. In the final revision, the dataset and model reporting frameworks motivated an explicit separation of the original benchmark from a frozen diagnostic set, with authorship, selection limitations and errors recorded alongside the outcomes. This is a later research-informed methodological iteration, not a claim that the literature guided the initial build.

## Methodology

### Data and task definition

The generator creates 400 fictional outgoing GBP transactions: 80 each for groceries, transport, shopping, bills and entertainment. Fifty merchant groups each contribute eight records. The generated amounts are not a representative budget. No real banking records or participant data were collected. The data card records provenance, limits and checksum.

Descriptions alone enter the classifier. Category and merchant-group columns support evaluation but are excluded from prediction features. Input validation rejects malformed dates, non-GBP currency, duplicate identifiers and invalid amounts. Income, refunds and transfers are outside this positive-outgoing schema; treating them as spending would be misleading.

Whole-fixture exploration is reproducible with `python src/explore_data.py`: it profiles missing/blank values, duplicates, types, class balance, amounts and dates, and exports labelled distribution, relationship and time-series charts. This analysis was added during the 25 November review; it was not used retrospectively to choose the released checkpoint. Its artificial patterns do not describe real student behaviour.

### Model and evaluation design

The default split is 240 training, 80 validation and 80 test rows. Merchant groups remain in a single partition, and preprocessing is fitted only on training descriptions. Training-only feature fitting follows the leakage guidance (Scikit-learn contributors, n.d.). Character TF-IDF features feed a 64-unit hidden layer with ReLU and dropout, followed by five output logits. Adam and cross-entropy train the network. Validation macro F1 selects the checkpoint; lower validation loss breaks ties. Test labels are evaluated after checkpoint selection.

The majority classifier supplies a basic reference. Logistic regression is a stronger learned baseline using the same features and rows. A three-seed follow-up varies training seeds 21, 42 and 84 while preserving data/split seed 42. It records mean and sample standard deviation without choosing the highest-scoring test seed or replacing the dashboard model. This tests variation in training, not changes in the data distribution.

### Interface and speech workflow

The system follows: fictional CSV → validation → description classifier → predicted category/review flag → exact monetary aggregation → charts, transcript and optional WAV speech. Monetary strings are parsed with Decimal and converted to integer pence. This separates calculation accuracy from classification uncertainty: a correct overall total can coexist with incorrect category totals.

Scores below 0.60 or descriptions with no recognised features trigger review. Scores are explicitly uncalibrated. The interface displays predicted labels, review counts, daily/category charts, model metrics and downloadable results. Speech uses fixed templates populated with verified amounts and dates, not a generative model. The user generates and then plays audio; the browser provides pause/seek, while the device controls volume. Changed summaries discard the previous recording.

### Reproducibility and development assistance

The recorded seeds, packaging and repeat-study follow the supplied reproducibility guidance (Gu, 2026/27) and PyTorch documentation (PyTorch contributors, n.d.). The repository includes configuration, pinned dependencies, data generation, state-dictionary weights, reconstructed TF-IDF vocabulary, split manifests, per-epoch history, test predictions and checksums. New training records include system/hardware information and Git state captured before output generation. The documentation distinguishes operating-system capabilities: macOS speech is implemented and file generation tested, while Linux/Raspberry Pi speech and Windows support are limited.

OpenAI Codex (2026), an AI coding assistant, generated substantial code, datasets, tests and documentation, executed training and supported debugging. Runtime classification uses the trained local model, not that coding assistant. The recorded student contribution is the project concept, intended audience and staged scope, followed by review and finalisation requests. Independent authorship of assistant-generated code or experiments is not claimed. Attribution is part of the method, not an optional appendix (UCA, 2026/27).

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

### Final diagnostic evaluation — 30 November 2026

The final evaluation used 40 additional fictional descriptions: 30 supported cases, balanced across five categories, plus five ambiguous and five unsupported cases. The coding assistant authored and froze them before execution after reviewing the original generator and known failures. The fixture is therefore targeted exploratory evidence, not a blind or independent real-bank benchmark. Merchant-only reference labels reflect illustrative assumptions rather than customer-validated ground truth. The original model, training data and review threshold were preserved. Logistic regression was refitted only on the released training partition using the saved vocabulary.

| Model | Supported cases correct | Accuracy | Macro F1 |
| --- | --- | --- | --- |
| Logistic regression | 19 / 30 | 0.6333 | 0.6377 |
| Released PyTorch MLP | 19 / 30 | 0.6333 | 0.6254 |

All supported cases enter these metrics, including predictions flagged for review. Nine supported cases were flagged. Three of the 21 unflagged predictions were incorrect: `PRIMARK 0063`, `SPORTS DIRECT POS` and `VODAFONE LTD DD`. Only five of ten ambiguous/unsupported descriptions triggered review. Those ten cases have no five-class reference label and are excluded from classification accuracy. These description-only probes examine prediction/review behaviour, not the CSV currency-validation rules.

The drop from 100% on the original fixture to 63.3% on the new supported probes demonstrates sensitivity to wording and merchant cues within this limited exercise. It does not estimate population accuracy. Neither learned model shows an accuracy advantage here, and the neural model's macro F1 is slightly lower. Preserving the model after observing these results avoids turning this diagnostic set into tuning data. The appropriate next step is independently authored evaluation and research into review behaviour, not a claim that a different threshold has already solved confident errors.

Protocol, fixture checksum, individual predictions, per-class metrics and confusion matrices are recorded in `experiments/final_review_20261130/`. This later research-informed iteration makes the original data assumptions and the limits of the interface's review cue testable. It does not measure whether users understand that cue.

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
| 30 November | Frozen 40-case diagnostic set, fresh environment, 50 passing tests and final documentation | 63.3% supported-case accuracy for both learned models; limitations retained and computer-prototype scope finalised |

The chronology is based on repository records. Four actual app screenshots captured on 24 November are included in the PDF appendix with captions and capture provenance. The final diagnostic evaluation extends the assessment evidence on 30 November; it does not change the interface shown in these screenshots. No undocumented sketches, participant feedback or personal coding activity are claimed.

## Ethics, inclusion and professional implications

Fictional data avoids exposing actual customer transactions in this prototype. Local classification and speech avoid sending transaction text to a cloud model, but downloaded files and spoken output can still be shared or overheard. Explicit playback and a transcript provide control; they do not eliminate privacy risks in a future real-data application.

The artificial descriptions and fixed categories exclude many spending patterns. There is no demographic dataset and no group-fairness evaluation. Voice is an additional presentation mode, not proof of accessibility: hearing differences, language comprehension, speech pronunciation and screen-reader interaction require testing with appropriate users. A confident voice may increase trust in an incorrect prediction. The evaluation protocol therefore tests understanding of the distinction between exact totals and estimated categories.

Authorship includes the user's concept, assistant-generated implementation, open-source dependencies and research sources. The MIT repository licence does not claim ownership of merchant trademarks or third-party material. The official university AI declaration must disclose assistance. Hardware sustainability should include reuse, power measurement and repair choices if the Pi extension is built; no carbon or energy saving has been measured.

## Conclusion

StudentBank implements a functioning local classification and visual/voice software prototype with inspectable calculations. The available evidence supports reliable execution on the tested setup and exposes the limits of an easy synthetic benchmark. It does not establish the original user-benefit claim or complete the physical gadget.

Future development should use independently collected or authored descriptions, direct listening tests and a documented visual-versus-voice comprehension study. A Raspberry Pi version would require its own demonstration. The final scope prioritises an inspectable computer interaction over an unfinished hardware claim; the separate reflection evaluates this decision and its limitations.

## References

Crawford, K. and Joler, V. (2018) *Anatomy of an AI System: The Amazon Echo as an anatomical map of human labor, data and planetary resources*. SHARE Lab and AI Now Institute. Supplied map and publication, especially pp. 3 and 14. Available at: https://www.anatomyof.ai (Supplied copies reviewed: 24–25 November 2026).

Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J.W., Wallach, H., Daumé III, H. and Crawford, K. (2021) *Datasheets for Datasets*. Communications of the ACM. Available at: https://arxiv.org/abs/1803.09010 (Accessed: 25 November 2026).

Gu, G. (2026/27) *Week 9: Deep learning frameworks and reproducibility*. Supplied FGCT6020 slides, especially 43–46 and 54–64.

Jansen, Y., Dragicevic, P., Isenberg, P., Alexander, J., Karnik, A., Kildal, J., Subramanian, S. and Hornbæk, K. (2015) ‘Opportunities and Challenges for Data Physicalization’. In: *Proceedings of CHI 2015*, pp. 3227–3236. Available at: https://doi.org/10.1145/2702123.2702180 (Author manuscript reviewed: 24 November 2026, https://petra.isenberg.cc/publications/papers/Jansen_2015_OAC.pdf).

Mitchell, M., Wu, S., Zaldivar, A., Barnes, P., Vasserman, L., Hutchinson, B., Spitzer, E., Raji, I.D. and Gebru, T. (2019) *Model Cards for Model Reporting*. FAT* 2019. Available at: https://arxiv.org/abs/1810.03993 (Accessed: 25 November 2026).

OpenAI Codex coding assistant (2026) *StudentBank development conversations and generated/revised code, tests and documentation*. November. Private development record; assistance described in `docs/AI_USE_DISCLOSURE.md`.

PyTorch contributors (n.d.) *Learn the Basics; Reproducibility; Serialization semantics*. Available at: https://docs.pytorch.org/tutorials/beginner/basics/intro.html; https://docs.pytorch.org/docs/stable/notes/randomness.html; https://docs.pytorch.org/docs/stable/notes/serialization.html (Accessed: 24 November 2026).

Scikit-learn contributors (n.d.) *Common pitfalls and recommended practices*. Available at: https://scikit-learn.org/stable/common_pitfalls.html (Accessed: 24 November 2026).

UCA (2026/27) *FGCT6020 Assessment Brief*. Supplied PDF, pp. 1–5.

## Appendices and evidence index

Implementation repository: https://github.com/Bishant321/Bir-Sahayak. Dependency repositories: https://github.com/pytorch/pytorch; https://github.com/scikit-learn/scikit-learn; https://github.com/pandas-dev/pandas; https://github.com/numpy/numpy; https://github.com/streamlit/streamlit; https://github.com/plotly/plotly.py; https://github.com/yaml/pyyaml; https://github.com/pytest-dev/pytest. Optional PDF export uses ReportLab (https://www.reportlab.com/) and Python-Markdown (https://github.com/Python-Markdown/markdown), separately from the application environment.

Code: `app.py`, `src/train.py`, `src/predict.py`, `src/run_seed_study.py`, `src/studentbank/`. Data and model: `DATA_CARD.md`, `MODEL_CARD.md`, `data/sample_transactions.csv`, `models/`. Evidence: `experiment_log.csv`, `experiments/runs/`, `experiments/seed_studies/`, `experiments/exploratory_predictions.json`, `experiments/voice_verification.json`, `experiments/ASSESSMENT_VERIFICATION.md`, `experiments/final_review_20261130/`, `experiments/diagnostic_cases.csv`. Outputs: classified CSV and summary WAV in `dist/`. The old CSV assistant is historical work in `archive/`, not the active implementation.

The PDF appendix includes four real app screenshots from `docs/evidence/`, captured on 24 November 2026. The capture manifest records hashes and confirms no audio playback, participant study or hardware test. `docs/COURSEWORK_REVIEW.md` maps every supplied teaching document to the project. `docs/REFLECTION.md` provides the separate AI-assisted reflective commentary. The official AI declaration must still be obtained and completed; this supporting pack does not include one. Personalised PDFs include student details locally; public exports omit them.


### Learning outcomes and recorded scope decisions

| Learning outcome | Evidence in this portfolio | Limit |
| --- | --- | --- |
| LO1: AI context, concepts and processes | Background/literature, description features, model architecture, research questions and critique | Conceptual discussion is supported by code and measured outputs; AI-assisted prose alone does not establish independent mastery. |
| LO2: programming workflows and presentation | Modular Python, configuration, Git history, reproducible checks, charts and documented interface | Reproducibility has been assessed on the development Mac; a different-machine trial remains future work. |
| LO3: refined and ethical programming/ML practice | Group-aware evaluation, baselines, exact calculations, explicit playback, failure analysis and attribution | No demonstrated participant benefit or real-bank generalisation. |

These are evidence locations against the brief (UCA, 2026/27:4), not separately weighted marks or a grade prediction.

The following excerpts are from the user's supplied development conversation, not a reconstructed experiment log. Their dates are not asserted where absent from the record.

| Recorded user request | Observed development consequence |
| --- | --- |
| “My project takes simulated UK banking transaction data and uses AI to classify spending and generate financial insights” | Replaced the general CSV-cleaning focus with the separate StudentBank classification prototype. The remainder of the proposal identifies visual/spoken output and a planned gadget. |
| “now run all” | Assistant-executed training and checks were recorded; this is not evidence that the student independently executed them. |
| “check everything according to pdf i have provided all see and correct them” | The 25 November document map, reference corrections, exploratory evidence and updated PDF exports. |

The full private conversation remains with the student. No participant feedback, independent coding claim or missing development timestamp is inferred from these excerpts.
