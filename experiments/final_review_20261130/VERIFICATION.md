# Final verification — 30 November 2026

**Individual project by Bishant Gharti Chhetri**

## Environment and software checks

A fresh Python 3.14 virtual environment was created on the development Mac and populated from `requirements-lock.txt` and `requirements-docs.txt`. It is separate from the earlier environments, whose files were incomplete or stalled on import. This run uses the current workspace, not a new clone or another computer. The existing GitHub/local source revision before finalisation was `a8cdb3b961a4b1b8f9631a745bdf5db7875c005b`; uncommitted finalisation changes were tested and subsequently saved in Git. Exact packages, platform, command results and source hashes accompany this report.

| Check | Recorded outcome |
| --- | --- |
| Pinned dependency installation | Completed in a fresh environment |
| Dependency consistency | `pip check`: no broken requirements found |
| Automated test suite | **50 passed in 91.01 seconds** |
| Released checkpoint | SHA-256 matches the saved 20 November run; not retrained or replaced |
| Training fixture | SHA-256 matches the released model metadata |
| Diagnostic description overlap | No exact description duplicates with the original 400-row fixture |

Tests include dashboard behaviour, model reload, saved metric replay, validation, integer-pence calculations, speech controls, split separation and diagnostic metric accounting. Test doubles for speech do not establish audible output. Successful execution on this Mac does not establish Windows/Linux/Raspberry Pi portability.

## Frozen fictional diagnostics

Fixture: `experiments/diagnostic_cases.csv`, SHA-256 `e1c4af714c0e687ff4d7ad281bcbb2d9be01c521f4caf23eabd6d274b3fd7052`.

The AI coding assistant authored 40 cases after seeing the original generator and known failures: 30 supported descriptions (six per category), five ambiguous descriptions and five unsupported types. They were frozen before execution. Merchant-only labels are illustrative assumptions, not customer-validated annotations. This is a targeted exploratory test, not a blind or independent real-bank benchmark. No diagnostic case was used to train, select or tune the released model.

| Model | Correct supported cases | Accuracy | Macro F1 |
| --- | --- | --- | --- |
| Logistic regression | 19 / 30 | 0.6333 | 0.6377 |
| Released PyTorch MLP | 19 / 30 | 0.6333 | 0.6254 |

Logistic regression was refitted only on the original training partition using saved training-only features. All 30 supported cases enter accuracy, including flagged predictions. The neural policy flagged nine supported cases, while three of 21 unflagged predictions were wrong. It flagged five of ten ambiguous/unsupported descriptions; these cases have no five-class reference label and are not scored for classification accuracy. Description-only probes do not exercise CSV currency validation.

The new results expose a limitation hidden by the easy original fixture. They do not measure real-bank accuracy or prove that a revised threshold would solve errors. Full predictions, scores, per-class results and confusion matrices are in `diagnostics.json`. The original 100% synthetic benchmark is preserved and reported separately.

## Interpretation and submission limits

The assessed outcome is the computer prototype. No participant study, audible listening assessment, physical gadget demonstration, accessibility improvement or environmental saving was measured. The official university AI declaration remains a separate form for the student to complete and sign. Reflection text was prepared with AI assistance from documented project facts, without inventing personal testing or independent coding activity.

PDF exports have separate checksums and PDF verification reports in their output folders. Those checks cover required sections, source/export consistency, embedded screenshots, unresolved placeholders and the 1,200-word reflection limit. They do not replace the student's review or the university submission process.
