# StudentBank coursework review — 25 November 2026

**Individual project by Bishant Gharti Chhetri**

## Review basis and scope

This review covers all 26 named coursework resources: 16 PDFs, six Word documents, three PowerPoint slide decks and the CNN notebook. The table below is the definitive file inventory. The supplied FGCT6020 assessment brief governs the final portfolio structure. Teaching exercises and the earlier CSV-assistant proposal are supporting context, not additional compulsory features of the revised StudentBank application. Original files remain in Downloads; they are not redistributed in the project.

The active project is a text classifier, exact GBP aggregation, a Streamlit dashboard and a computer speech prototype. No supplied assessment instruction requires a Raspberry Pi, CNN, transformer, Claude API, SQL feature, mobile rewrite or a particular participant count. The original student-benefit and physical-gadget aims remain only partly demonstrated.

## Supplied-material inventory and application

| Supplied file | Relevant content | Application or limitation |
| --- | --- | --- |
| FGCT6020 Assessment Brief.pdf (5 pp.) | Portfolio structure, research/making/evaluation, LO1–3, attribution, reflection and submission | Structured documentation, reflection draft under 1,200 words, supporting AI-use statement, evidence appendix. Official declaration and personal review remain outstanding. |
| Workshop1.pdf (31 pp.) | Week 2: Git, profiling, 2–3 labelled exploratory charts and tensors (pp. 4, 17–24) | Versioned project, reusable exploration script with distribution, relationship and trend charts; tensors in training. Artificial data is explicitly identified. This is not a claim to have completed the original real-dataset classroom exercise. |
| Workshop2.pdf (34 pp.) | Training-only preprocessing, fixed splits, baselines, accuracy/precision/recall/F1/confusion (pp. 8–12, 31) | Group-disjoint split, train-only TF-IDF, majority/logistic/PyTorch comparison and full metrics. No unsupported regression experiment claimed. |
| workshop (1).pdf (29 pp.) | Frameworks, requirements/config/log; one-sentence exercise p. 27 and feasibility p. 28 | PyTorch, lock file, YAML, run log; scope and feasibility answers below. |
| workshop (2).pdf (29 pp.) | Same extracted slide content as workshop (1).pdf | Same mapping; not a separate experiment or additional requirements. |
| Week 9 Deep Learning Frameworks and Reproducibility.pptx (67 slides) | Seeds, provenance, packaging, model card, three runs, fresh environment, swap-laptop test (43–64) | Three measured seeds, saved models/features/config, cards, lock and recorded clean-environment check. Another person's/different-machine setup is still unperformed. |
| AI4Creativity_Week7_NLP_and_generative_systems.pptx (84 slides) | Text representations, NLP/generation and roles in creative interaction (slide 73) | Description features and a suggestion role; separate runtime classification from assistant-generated development. Does not require a generative model. |
| Session3_PreSession_Homework_Brief.docx | Week 4 preparation: 300–400-word baseline critique, image-classification prediction; optional CNN | Existing commentary critically examines split assumptions, metrics and next changes. Original Week 3 regression results and pre-session predictions were not supplied, so completion of that historical homework is not asserted. |
| Slides.pdf (27 pp.) | CNN augmentation, overfitting, specific experimental questions | Applied principles of held-out evaluation and a focused model comparison; no image augmentation claimed. |
| workshop_4.pdf (21 pp.) | Images, convolution, pooling, loss and CNN implementation | Background for choosing architectures. StudentBank uses text TF-IDF/MLP, not image data. |
| workshop_tasks(1).pdf (2 pp.) | Explicitly ungraded CNN/CIFAR-10 tasks; evaluation and portfolio notes | Validation curves, per-class metrics and limitations transfer to this project. No CIFAR exercise is fabricated or added to the app. |
| AI4Creativity - Week 4 CNNs and Computer Vision.pptx (66 slides) | CNNs, softmax, cross-entropy, transfer learning and creative examples | Explain logits, loss and uncertainty; a CNN is not required for the selected text task. |
| cnn.ipynb | Supplied MNIST handwritten-digit CNN example | Reference notebook only, not part of StudentBank training or claimed original work. |
| chapter_1.pdf (23 pp.) | AI/creativity, co-creation, bias, privacy, attribution (18–23) | Distinguish intent from measured benefit; disclose assistance and uncertainty in portfolio. |
| chapter_2(1).pdf (23 pp.) | ML, inference, losses and interactive visualisation | Trained model plus interactive charts; separate prediction from verified calculation. |
| chapter_3(1).pdf (39 pp.) | Neural-network training and evaluation foundations | Cross-entropy, Adam, validation checkpoint selection and metric reporting are implemented. |
| chapter_3_supplementary(1).pdf (16 pp.) | Gradient descent and backpropagation | Explain the training loop; no claim that source code proves personal understanding. |
| Project Idea Worksheet.docx | Optional ideation prompts: tasks, inputs, outputs and users | CSV/text input → category suggestions → charts/transcript/audio for students. |
| Project inspiration.docx | Examples of chatbots, creative and interactive work | Inspiration list, not mandatory integrations. Listed historical dates are not reproduced as verified research facts. |
| Project report template - AI for Creativity (1).docx | Context, implementation, experimentation, critique, LLM disclosure and bibliography | Map these contents into the final brief's explicit headings; retain AI disclosure and references. |
| Project Resources.docx | Optional datasets and NLP libraries | No requirement to add unused NLTK/transformer packages. Synthetic generator and existing dependencies are documented. |
| Computer Science Yr3 research-2026-NT.pdf (44 pp.) | Source evaluation and Harvard referencing, especially pp. 19–25, 36 | Corrected portfolio/commentary to author-date citations, alphabetical references and full author lists for cited papers. |
| ai-anatomy-map.pdf (1 large-format map) | Labour, extraction, infrastructure and disposal around Echo | Visual reference for the gadget's wider material context. Dense map text was not reliably extracted; reviewed the available rendered map and companion publication. |
| ai-anatomy-publication.pdf | Crawford/Joler's explanation of the map | Ethical critique of material, labour and data costs; no unmeasured environmental saving claimed. |
| Workshop.pdf (17 pp.) | Week 7 SPA/Blazor/PWA delivery exercises | Separate web/mobile teaching content. Does not impose C#/Blazor or PWA conversion on FGCT6020 StudentBank. |
| AI_Data_Assistant_Project_Summary.docx | Earlier Claude/SQL/CSV-cleaning concept | Superseded by the user's explicit StudentBank remake. Its 40-prompt, 30-question and imputation experiments do not evaluate the new classifier. Archived work remains labelled separately. |

## Week 7 feasibility answers

1. **Can the data be obtained now?** Yes: `data/sample_transactions.csv` and its seeded generator are included. They contain artificial transactions, not customer data.
2. **Is a pretrained model being adapted?** No. This prototype trains a small classifier from scratch and compares it with logistic regression. The feasibility prompt is not evidence that a pretrained model was used or a mandate to add one.
3. **Will it train on available compute?** Recorded runs completed on the development Mac CPU. Raspberry Pi training/install compatibility has not been measured.
4. **Smallest working version?** Load a fictional CSV, predict categories, calculate GBP totals and generate a computer speech summary with visual controls.
5. **What is cut first?** OLED, conversation and live notifications are stretch goals; the physical gadget remains a later extension rather than a falsely completed deliverable.

## Corrections made in this review

- Added a reproducible data profile and three labelled exploratory charts, explicitly dated as later analysis rather than pre-training decisions.
- Prevented indefinite Git-provenance collection during training; a timeout records unknown state and preserves any known revision. Added regression checks.
- Converted mixed numbered/author-date citations to consistent Harvard-style author-date references in the portfolio and commentary.
- Included all four real app screenshots in the documentation PDF, with captions, dates and hash checks against the capture manifest.
- Exported the actual reflection draft, suggested Q&A answers, supporting AI statement and this review alongside the existing guide/checklist.
- Used the supplied name and student ID only in local personalised PDFs; public source drafts remain anonymous.
- Confirmed the downloaded `studentbank_metrics.json` matches the released model metrics, run `20261120T170006911961Z-seed42`.

## What the evidence supports

The recorded model benchmark, seed study, validation checks, exact totals and software interface are working prototype evidence. The current workspace passed **47 tests in 70.52 seconds** (45 existing tests plus two Git timeout cases), using the previously created clean environment. This regression run is not a new clone or a different-machine test, and does not prove personal mastery, real-world accuracy or user benefit. Both learned models score perfectly on an easy synthetic test; the known high-score Tesco error remains documented. No training results were altered to conceal it.

Fresh-environment verification on the same Mac is not the Week 9 swap-laptop exercise. Actual participant/listening tests and a physical Raspberry Pi demonstration remain unrecorded. A different-machine test would strengthen reproducibility; a real comprehension study would address the original user-benefit question. The brief does not make either a fixed participant count or hardware mandatory.

## Submission checks still requiring the student

Review the AI-assisted reflection for personal accuracy and explain the implementation in your own words. Obtain and complete the official AI declaration from myUCA; the supporting statement is not that form. Check the separate rubric, upload limits and portal instructions, which were not among the named files. Submit documentation and reflection PDFs through myUCA/Turnitin by **18 December 2026, 15:00 GMT**. Personalised filenames use the required surname/ID pattern. Draft labels remain until these checks are resolved; software completion alone does not certify assessment quality or readiness.
