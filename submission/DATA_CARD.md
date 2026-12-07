# Data card - free track

## Training data

- **Source:** A group-authored set of logistics tool trajectories built for this lab's free track. The records use synthetic shipment, hub and vehicle identifiers and do not contain personal data.
- **License and permission:** The group created the examples for this coursework and has permission to use them for the lab submission; no external restricted dataset is redistributed.
- **Examples and rows:** 1,040 training rows after filtering and deduplication; 1,118,648 total tokens; 34,400 supervised tokens (3.08%). The source read 1,058 rows, retained 782 after verdict filtering and deduplicated to 727 records before the training expansion.
- **Cleaning:** Invalid verdicts, duplicate trajectories and records with malformed tool calls were removed. System and tool-response spans remain context and are excluded from supervised loss.

## Benchmark

- **What it measures:** Correct tool selection and argument formatting for the custom logistics contract, because both operational correctness and valid tool-call structure matter for deployment.
- **Source and size:** A held-out benchmark of 30 task IDs from the same group-authored corpus; the scorer uses the custom contract and k=3 generations per item.
- **PASS threshold:** A run passes when the contract scorer accepts the generated tool call and its required arguments; pass^k is the fraction of items whose three generations all pass.
- **Held-out evidence:** The split is by task ID/group. Train-to-benchmark overlap is exact / near / group = 0 / 0 / 0.
- **Scorer blind spots:** A semantically useful answer can fail when formatting or an argument is slightly different from the contract. Conversely, a syntactically valid tool call can pass while still requiring external state validation.

## Regression

- **Untrained contract:** The SQL contract is evaluated as a regression check and is excluded from training. Its base-to-adapted pass^k changes from 0.13 to 0.00, which is recorded as a limitation.
