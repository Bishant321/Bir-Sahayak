# StudentBank — reflective commentary

**Individual project by Bishant Gharti Chhetri**

{{STUDENT_DETAILS}}

AI-assisted commentary based on the implemented project and recorded evidence. Development assistance is disclosed below and in the accompanying AI-use statement.

## Creative intention and outcome

My project aimed to make fictional student spending easier to interpret through AI classification, charts and spoken feedback. Its creative focus is the presentation of information: how an interface communicates useful patterns without hiding uncertainty. A spoken summary provides another way to access information, but a working voice feature does not establish improved understanding.

The delivered outcome is a computer prototype. It validates fictional transactions, suggests categories, calculates exact totals and generates visual and spoken summaries. The proposed Raspberry Pi gadget remains future work. Defining the final outcome this way makes the evaluation match the artefact actually produced. The physical object's usefulness cannot be established by software evidence alone.

## Research and creative decisions

The model-card framework supports showing intended uses and limitations beside performance results (Mitchell et al., 2019). Dataset documentation similarly makes the artificial data's construction visible (Gebru et al., 2021). These sources were incorporated during the later assessment review, so I treat them as critical framing rather than presenting them as the original inspiration for earlier code.

The research-to-practice connection is clearest in the final evaluation approach: document the data's assumptions, examine less explicit descriptions, preserve failures and limit the conclusions. This is more useful than presenting a perfect score without explaining what the benchmark measures.

Crawford and Joler's examination of Amazon Echo connects voice interaction with labour, infrastructure and material resources (2018). This challenges the assumption that an additional gadget is automatically worthwhile. The computer prototype provides a place to evaluate the interaction before committing to more hardware. Local execution also does not establish zero environmental impact; no energy saving was measured.

## Experimentation and technical limitations

The synthetic dataset made experimentation possible without exposing real banking records. However, it also shaped an artificially simple task. Merchant groups were separated across training, validation and test sets, while category-specific phrase templates remained shared. Both logistic regression and the neural model achieved perfect scores on the 80-row test set. Three training seeds reproduced that result, but this demonstrates consistency on one fixture rather than superiority of the neural architecture.

A saved probe, “TESCO EXPRESS 0831”, was classified as transport with a model score of approximately 97.8%, without a review flag. This is a central limitation: a high score can accompany an incorrect answer. Increasing model complexity would need evidence of benefit, while testing broader descriptions addresses a demonstrated weakness directly. The additional fictional diagnostic cases are assistant-authored and informed by known failures; they must not be presented as independent real-world validation. Both models correctly classified 19 of 30 supported cases (63.3%). The neural model left three supported-case errors unflagged and flagged only five of ten ambiguous or unsupported descriptions. This extends the failure evidence without changing the released model or disguising the original perfect benchmark.

The distinction between prediction and calculation also matters. Integer-pence arithmetic makes the overall total exact for the supplied amounts. Category totals can still be wrong because category membership is predicted. The interface and transcript communicate that distinction. Their effectiveness remains a design proposition until people are observed interpreting them.

## AI assistance and contribution

AI had two separate roles. The local trained classifier suggested spending categories at runtime. The coding assistant generated substantial code, fictional data, tests and written documentation, and executed experiments. Python calculated totals, while fixed templates produced summary text. Describing every output as generative AI would misrepresent the system.

My documented contribution was the concept, intended audience and staged scope, followed by requests for review and finalisation. I do not claim independent authorship of assistant-generated code or independent execution of assistant-run checks. The appropriate evidence is the disclosed workflow, inspectable implementation and recorded results. A polished repository alone cannot establish personal programming mastery.

The main methodological lesson is that different checks answer different questions. Automated tests can examine calculations, validation and saved-model behaviour. A valid WAV establishes file generation. Neither demonstrates that listeners understand the summary or that the system works reliably on a Raspberry Pi.

## Ethical and inclusive communication

Fictional data avoids exposing customer transactions during this project. Local processing reduces transmission to external services during use, but spoken information could still be overheard. Explicit playback and a written transcript give users control over presentation. A confident voice may nevertheless encourage trust in an incorrect category.

Accessibility cannot be inferred from adding audio. Hearing, language, pronunciation and interaction needs vary. No participant study or audible listening evaluation is recorded, so I cannot claim an accessibility or comprehension improvement. These limitations should shape future evaluation, including whether people understand review warnings and recognise that an unflagged prediction can still be wrong.

## Critical conclusion

The project succeeds as a documented integration of machine learning, exact calculations and visual/voice interaction. Its strongest contribution is making the relationship between those components inspectable. Its main weakness is the gap between functioning software and demonstrated benefit to students.

The next priorities are independently sourced descriptions, direct listening checks and a comparison of visual-only with visual-plus-speech interpretation. Hardware expansion should follow evidence that the interaction is useful. The final submission therefore presents the computer prototype and its measured limitations, with the physical gadget and user-benefit claims reserved for future work.

## References

Crawford, K. and Joler, V. (2018) *Anatomy of an AI System*. Available at: https://anatomyof.ai/ (Accessed: 30 November 2026).

Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J.W., Wallach, H., Daumé III, H. and Crawford, K. (2021) ‘Datasheets for Datasets’. *Communications of the ACM*. Available at: https://arxiv.org/abs/1803.09010 (Accessed: 30 November 2026).

Mitchell, M., Wu, S., Zaldivar, A., Barnes, P., Vasserman, L., Hutchinson, B., Spitzer, E., Raji, I.D. and Gebru, T. (2019) *Model Cards for Model Reporting*. FAT* 2019. Available at: https://arxiv.org/abs/1810.03993 (Accessed: 30 November 2026).

Development and writing assistance: OpenAI Codex coding assistant (2026), November project sessions. See the accompanying AI-use statement. The official university declaration must be completed separately.
