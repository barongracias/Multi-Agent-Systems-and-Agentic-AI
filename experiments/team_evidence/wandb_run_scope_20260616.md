# W&B Run Scope - verified 2026-06-19

Purpose: report-facing scope record for the W&B project used in Part I. This file mirrors the coverage table in `part1_team_evidence_baron_fred_harvey_20260616.md` so each known W&B run is classified as included, supporting-only, debug, failed, superseded, or excluded with a reason. Accuracy claims are sourced from `results/*.csv`; W&B is used for run status, step and runtime provenance.

Project: `barongracias-university-of-cambridge/agentic-ai-coursework`.

| W&B run | State | Step | Runtime | Scope decision |
|---|---:|---:|---:|---|
| `D1-grpo-debug-seed0` | finished | 50 | 0h06m30s | Debug only. |
| `D2-rloo-debug-seed0` | finished | 50 | 0h06m26s | Debug only. |
| `R1-grpo-full-s0` | finished | 3364 | 4h14m41s | Included as K=2 GRPO baseline/control evidence. |
| `R3-rloo-full-s0-20260608_230810` | finished | 3364 | 5h48m24s | Included as RLOO K=2 collapse evidence. |
| `D3-grpo-k8-debug-20260609_094815` | finished | 50 | 0h08m57s | Debug only. |
| `D4-grpo-k8-medium-debug-20260609_100945` | finished | 500 | 1h00m09s | Supporting K=8 diagnostic only. |
| `R5-grpo-k8-full-s0-20260609_114832` | finished | 3364 | 6h52m13s | Included as main GRPO K=8 full-test result. |
| `wandb-permission-probe` | finished | n/a | 0h00m00s | Excluded: permission probe. |
| `scarlet-cloud-9` / `p6sx09d8` | finished | 3364 | 4h15m05s | Excluded: later GRPO K=2 training run without committed eval CSV/checkpoint table in the consolidated sources. |
| `R6-rloo-k8-full-s0-20260609_212314_non_det` | finished | 3364 | 7h39m52s | Superseded by deterministic R7 RLOO K=8. |
| `R6-rloo-k2-full-s0-20260609_220042_non_det` | finished | 3364 | 2h03m44s | Superseded by deterministic R7 RLOO K=2. |
| `R7-grpo-k2-hardmedium` | finished | 3452 | 1h27m28s | Supporting hard/medium context only. |
| `R8-grpo-k8-hardmedium` | finished | 3452 | 8h26m12s | Supporting negative/inconclusive hard/medium context. |
| `R7-rloo-k2-det-harvey-full-s0-20260611_102009` | finished | 3364 | 5h46m12s | Included as full-test RLOO K=2 collapse evidence. |
| `R7-rloo-k8-det-harvey-full-s0-20260611_105132` | finished | 3364 | 7h30m53s | Included as full-test RLOO K=8 evidence. |
| `R9-rloo-k8-format-answer-full-20260612_131553-stage1-format` | finished | 500 | 0h56m00s | Supporting stage-1 context only. |
| `R9-rloo-k8-format-answer-full-20260612_131553-stage2-answer` | finished | 3364 | 6h42m03s | Supporting only; no committed same-manifest full-test evidence. |
| `F-grpo-k8-full-s1-20260614` | crashed | 1918 | 4h02m08s | Failed seed replicate; not report-ready. |
| `fearless-planet-22` | finished | 20 | 0h08m17s | Excluded: short ad hoc/debug run. |
| `B-grpo-k8-rewardrebalance-s0-20260614` | finished | 3364 | 9h08m49s | Included as reward-rebalance full-test result. |
| `H-grpo-k4-full-s0-20260614` | failed | 3364 | 6h26m49s | Included; W&B failed state does not invalidate consolidated full-test evals. |
| `H-grpo-k16-smoke50-s0-20260614` | killed | 0 | 0h02m17s | Failed smoke attempt. |
| `H-grpo-k16-smoke50-s0-20260614-r2` | finished | 50 | 0h11m14s | Debug only. |
| `H-grpo-k16-cap2500-s0-20260614-r2` | failed | 678 | 2h08m27s | Included only as capped/last-good step-500 result. |
| `D1-grpo-debug-spamnet31-s0-20260617_180323` | crashed | n/a | 0h00m00s | Failed debug launch; no accuracy evidence. |
| `D1-grpo-debug-spamnet31-s0-20260617_180414` | finished | 50 | 0h06m14s | Debug only. |
| `R-baseline-grpo-k2-spamnet31-s0-20260617_183846` | finished | 3364 | 4h12m39s | Included as deterministic GRPO K=2 baseline full-test rerun; accuracy comes from committed per-prompt eval evidence, not W&B alone. |

The project was re-queried on 2026-06-19; all 27 runs then visible in W&B are classified above. Accuracy claims remain sourced from committed per-prompt evaluation evidence rather than W&B summaries alone.
