# StudentBank — suggested reflection questions and answers

**Individual project by Bishant Gharti Chhetri**

AI-assisted draft based on the recorded project, prepared 25 November 2026. These answers explain the work; they do not certify personal learning or independent coding. Review before using them in a submission or presentation.

{{STUDENT_DETAILS}}

## 1. What is the project and why was it chosen?

My project is StudentBank AI Smart Financial Assistant. It uses simulated UK transactions to suggest spending categories and present GBP summaries through charts and speech. The intended audience is students. The creative question is whether a clear visual and spoken interaction can make spending easier to interpret while showing that AI category suggestions can be wrong. The physical Raspberry Pi gadget is a proposed extension; the delivered version is a computer prototype.

## 2. What changed from the original idea?

The earlier idea was a general CSV assistant using an LLM for cleaning and SQL requests. The revised project focuses on transaction classification with a trained PyTorch model. This gives the prototype a narrower, measurable AI task. Speech generation now works on the development computer. OLED output, live incoming-payment notifications and conversational banking remain future work.

## 3. How does the AI work?

The classifier reads transaction descriptions. Character TF-IDF converts the text into numerical features. A small neural network predicts one of five categories: groceries, transport, shopping, bills or entertainment. Amounts and reference labels are not classifier inputs. Python calculates money in integer pence, and fixed templates produce summary text. The app does not use a runtime LLM or a bank connection.

## 4. What was checked, and what do the results mean?

The coding assistant ran automated checks and recorded the results. The dataset has 240 training, 80 validation and 80 test rows, with separate merchant groups. Logistic regression and the neural network both achieved 100% accuracy on the synthetic test set; a majority baseline achieved 20%. Three training seeds produced the same scores. This demonstrates consistency on an easy artificial benchmark, not real-bank accuracy or an advantage for the neural model.

## 5. What was the most useful failure?

The description “TESCO EXPRESS 0831” was predicted as transport at about 97.8%, although the intended category was groceries. It was not flagged for review. This shows that a high model score can still be wrong. Shared category phrases make the generated test set too easy to establish broader reliability. Independent descriptions and calibrated uncertainty are more valuable next steps than simply adding more network layers.

## 6. How did research inform the work?

Later assessment preparation used model cards and dataset documentation to make provenance and limitations explicit. The Anatomy of an AI System reading prompted discussion of labour, data, materials and energy behind a voice gadget. These sources informed the review after the initial implementation. They should not be described as research that caused earlier design decisions. Full references are in the portfolio and commentary.

## 7. What was my contribution and how was AI used?

I supplied the StudentBank concept, intended audience, proposed gadget and staged scope. An AI coding assistant generated substantial code, fictional data, tests and documentation, and executed the recorded checks. The trained transaction classifier is separate from that development assistance. Any statement about code I independently changed or knowledge I personally gained needs to reflect work I can explain and demonstrate.

## 8. Has it been tested with people or on a Raspberry Pi?

There is no recorded participant study or Raspberry Pi test in this project evidence. The software generates a valid WAV and displays a paused audio player, but that does not establish pronunciation quality or physical speaker reliability. Those tests must be performed and recorded before claiming them as completed.

## 9. What is the main lesson supported by the evidence?

Correct calculations, high classification scores, passing software tests and useful user experiences are different claims. Each needs its own evidence. An exact total can be displayed alongside an incorrect category, and working speech does not automatically improve accessibility. This is an evidence-based conclusion; any claim about my personal learning should be checked against my own understanding.

## 10. What should happen next?

Freeze an independently authored evaluation set before further tuning, inspect errors by category, and conduct consent-based listening and comprehension tests. Then verify the Raspberry Pi installation and speaker operation if the gadget remains in scope. Before submission, review the commentary, complete the official university AI declaration and check the required PDFs in myUCA.
