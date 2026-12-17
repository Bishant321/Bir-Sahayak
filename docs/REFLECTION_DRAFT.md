# StudentBank — reflective commentary draft

**Individual project by Bishant Gharti Chhetri**

**AI-assisted working draft. Review for personal accuracy before submission.** {{STUDENT_DETAILS}} This commentary is grounded in recorded project evidence; it does not claim unrecorded personal learning, participant feedback or hardware testing. The student should revise it to reflect their own understanding and contribution. This notice is not part of the proposed commentary.

## Creative intention and scope

StudentBank began with the aim of making simulated spending easier to understand through classification, visualisation and a voice-enabled gadget. The creative challenge was to translate rows of transaction data into a useful interaction, while keeping uncertainty visible. A spoken summary could make the information convenient to access, but convenience is not equivalent to understanding. The project's central claim therefore needs evaluation through actual interpretation tasks, not only a working interface.

The implemented outcome is a computer prototype. It loads fictional transactions, suggests categories, calculates totals, produces charts and generates a spoken summary. The Raspberry Pi extension remains unfinished. This distinction matters because the original proposal included a physical object. The current outcome demonstrates the software interaction, but cannot yet establish the value, reliability or usability of that object in a student's environment.

## Research and creative decisions

The later assessment review helped frame the project as a relationship between research, making and critical evaluation. Mitchell et al.'s model-card approach supports communicating intended uses and limitations, while Gebru et al.'s dataset documentation approach makes the construction of the artificial data explicit (Mitchell et al., 2019; Gebru et al., 2021). These sources informed the reporting revision after implementation; they should not be presented as the original inspiration for decisions already made.

Crawford and Joler's analysis of Amazon Echo expands the discussion beyond the immediate voice interaction to labour, data and material resources (Crawford and Joler, 2018). For StudentBank, this raises questions about who produced the software, what assumptions shaped the data, and whether an additional gadget is justified. A small local model reduces dependence on cloud processing during use, but its computer, future speaker and development tools still have material and energy costs. No environmental saving has been measured.

## Methodology and experimentation

Using fictional transactions made early development possible without exposing real bank records. However, the generator assigned categories and used category-specific phrases. The data therefore tested a simplified problem shaped by its own construction. Holding merchant groups apart was a useful precaution, but shared phrase templates still made the task easy. This shows why a technically correct split can remain insufficient for a strong generalisation claim.

Both logistic regression and the PyTorch model achieved perfect scores on the 80-row synthetic test set. Three different training seeds reproduced that result, with zero observed standard deviation. This establishes consistency on that fixture, not superiority of the neural network or reliability on unfamiliar statements. The simpler learned baseline remained equally effective. A more elaborate architecture would require an evidence-based justification rather than being treated as progress by itself.

The abbreviated description “TESCO EXPRESS 0831” exposed a stronger limitation: the model suggested transport at approximately 97.8%, without flagging review. This failure undermines the assumption that a high score means a trustworthy answer. The review threshold catches some uncertain predictions but does not identify every confident error. Independent descriptions, frozen before further tuning, would provide more useful evaluation than repeatedly demonstrating success on familiar templates.

## AI assistance, verification and authorship

AI played two distinct roles. The runtime classifier predicted categories; the coding assistant generated substantial implementation, synthetic data, tests and documentation. Python performed the money calculations, while fixed templates produced explanations. It would be misleading to describe every system output as generative AI, or to present assistant-generated development as independent student coding.

The project has recorded checks rather than relying only on generated code appearing plausible. A new environment and fresh local checkout passed 45 tests, and saved checkpoints reproduced their predictions. An earlier test attempt stalled during imports and was stopped; it was not counted as successful. These records support software reproducibility on the development Mac. They do not establish portability to every operating system or prove that the student understands every component. That understanding and the student's own changes must be addressed honestly in the final commentary and declaration.

## Ethical and inclusive communication

Separating integer-pence totals from predicted categories is a useful design decision. The overall amount can be arithmetically correct while the category breakdown is wrong. The transcript states this distinction, and audio requires explicit generation and playback. Nevertheless, a confident voice may make an uncertain category feel authoritative. Evaluation should therefore check whether listeners understand uncertainty, not simply whether they can repeat a total.

Fictional data and local processing reduce some exposure in the prototype, but future spoken financial information could be overheard. Voice is also not automatically accessible: hearing, language, pronunciation and interface needs differ. A visual transcript offers another route to information, yet no accessibility benefit has been measured. Testing should include comfortable volume, stopping playback, unfamiliar descriptions and comprehension of review warnings, using appropriate consent and minimal personal data.

## Outcome and further development

The strongest outcome is an inspectable integration of classification, calculations and multimodal presentation. The main limitation is the distance between functioning software and demonstrated benefit to students. The recorded evidence illustrates that repeated accuracy, valid audio files and passing tests answer different questions; none substitutes for a user study or a physical demonstration.

Further work should prioritise independent descriptions and direct listening/comprehension tests before extra interface features. A Raspberry Pi demonstration would need recorded setup details and observed speaker behaviour. If that extension is not completed, the final submission should justify the computer-prototype scope. The student's final revision should add specific personal decisions, independently verified learning and changes actually made, rather than inventing a complete development narrative.

## References

Crawford, K. and Joler, V. (2018) *Anatomy of an AI System: The Amazon Echo as an anatomical map of human labor, data and planetary resources*. SHARE Lab and AI Now Institute. Supplied map and publication, especially pp. 3 and 14. Available at: https://www.anatomyof.ai (Supplied copies reviewed: 24–25 November 2026).

Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J.W., Wallach, H., Daumé III, H. and Crawford, K. (2021) *Datasheets for Datasets*. Communications of the ACM. Available at: https://arxiv.org/abs/1803.09010 (Accessed: 25 November 2026).

Mitchell, M., Wu, S., Zaldivar, A., Barnes, P., Vasserman, L., Hutchinson, B., Spitzer, E., Raji, I.D. and Gebru, T. (2019) *Model Cards for Model Reporting*. FAT* 2019. Available at: https://arxiv.org/abs/1810.03993 (Accessed: 25 November 2026).

Development assistance: OpenAI Codex coding assistant (2026). This commentary and implementation were AI-assisted; see `AI_USE_DISCLOSURE.md` and the official declaration to be completed by the student.
