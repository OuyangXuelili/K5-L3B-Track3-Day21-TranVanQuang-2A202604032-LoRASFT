# LAB 21 - Report

Group: Tran Van Quang (2A202604032) | Machine: Google Colab T4 | Adapter: live trained by the group
Track: free custom data and benchmark | Model: Qwen/Qwen3-0.6B
Repo: K5-L3B-Track3-Day21-TranVanQuang-2A202604032-LoRASFT | Contributions: see TEAM.md
Adapter and GGUF artifacts: adapters/ and out/ in the notebook

## 1 - Mask audit

Loss is applied only to the final assistant tool call. System, user and tool-response text remains context; the A-0002 sample has 37/1194 supervised tokens and the inference prefix matches the training text.

## 2 - Train

Config: r=16, alpha=32, target modules q_proj/k_proj/v_proj/o_proj, learning rate 0.0002, one epoch. The run used 1,040 rows after reading 1,058 rows, verdict filtering to 782 and deduplication to 727; training took 11.4 minutes.

Loss reduction only describes optimization on the training set; dev evaluation is used for the quality conclusion.

## 3 - Same dev task IDs, k=3

| run | prompt | pass^k | tokens per solved |
|---|---|---:|---:|
| base best | few | 0.87 | 432 |
| adapted | zero | 0.93 | 129 |
| SQL regression, base to adapted | few | 0.13 to 0.00 | |

The adapted model improves the custom contract from 0.87 to 0.93 pass^k and uses fewer tokens per solved item. SQL is a held-out regression contract; its score falls from 0.13 to 0.00, so the result is a limitation as well as a measurement.

## 4 - Export

| file | size MB | pass^k |
|---|---:|---:|
| HF adapted before export | - | 0.93 |
| custom-f16.gguf | 1198.2 | 0.93 |
| custom-Q8_0.gguf | 639.4 | 0.93 |
| custom-Q4_K_M.gguf | 396.7 | 0.93 |

All exported files keep the same task IDs and include the GGUF chat template. Q4_K_M is smaller while matching the HF pass^k in this measurement.

## 5 - Uncertainty

The measurement uses one seed, one T4 GPU, 30 dev items and k=3 generations. One base few-shot run hit CUDA OOM and is recorded in the notebook; the reported free-track run completed and is labelled live. Results may differ on another model or machine.
