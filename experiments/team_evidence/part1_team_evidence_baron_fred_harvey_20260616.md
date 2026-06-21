# Part I Team Evidence: Baron / Fred / Harvey - 2026-06-16

Purpose: single report-facing provenance file for the Part I practical experiments used in the submission report. This replaces the earlier per-person/per-run markdown notes. Accuracy claims in the report are sourced from `results/*.csv`; W&B is used for run status, step and runtime provenance only.

## Source of Truth Files

- Full-test table source: `results/part1_full_test_results_20260615.csv`.
- Report-ready row source: `results/part1_report_ready_results_20260613.csv`.
- Scalar figure source: `results/part1_scalar_curves_20260615.csv` and `results/part1_screening_diagnostics_20260615.csv`.
- Full-test manifest: `07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2`, n=1319.
- Screening n=64 manifest: Baron's harvested R1/R3/R5/D4 rows match the canonical seed-0 manifest (`9aa1814e`), which is the first 64 rows of the full-test manifest. These screens informed selection and must not be treated as independent full-test evidence.
- Harvey deterministic baseline rerun source: the GitLab `tpu-2026` evidence directory `experiments/evidence/R-baseline-grpo-k2-spamnet31-s0-20260617_183846/`, imported at `2248025`. Its metadata records launch commit `7a77bce`; the imported snapshot came from teammate branch commit `cd1d0e7`. Those branch-only commits are not exposed as GitLab refs, but their training and evaluation scripts match the GitLab-reachable shared deterministic commit `57c6409`; the added manifest builder, metadata and evaluation artefacts are committed under `tpu-2026`.
- Harvey's deterministic RLOO metadata similarly records branch-only launch commits `71aab87` (K=2) and `e3d69a1` (K=8). Their training and evaluation scripts also match `57c6409`, and their complete metadata and per-prompt evaluation evidence are committed under `experiments/evidence/R7-rloo-k2-det-harvey-full-s0-20260611_102009/` and `experiments/evidence/R7-rloo-k8-det-harvey-full-s0-20260611_105132/` on GitLab `tpu-2026`.

## Headline Full-Test Results

| Run | Method | K | Step | Exact / 1319 | Accuracy | Paired delta vs base | Report use |
|---|---|---:|---:|---:|---:|---:|---|
| Base | base | -- | -- | 625 | 47.38% | -- | Reference. |
| Harvey deterministic GRPO K=2 | GRPO | 2 | 500 | 656 | 49.73% | +2.35 pp [-0.30,+5.00] | Selected baseline checkpoint; CI includes zero. |
| Harvey deterministic GRPO K=2 | GRPO | 2 | 3364 | 218 | 16.53% | -30.86 pp [-34.04,-27.82] | Final baseline checkpoint collapse. |
| Harvey RLOO K=2 | RLOO | 2 | 3364 | 59 | 4.47% | -42.91 pp [-45.72,-40.03] | Collapse evidence; 1111/1319 empty. |
| Harvey GRPO K=4 | GRPO | 4 | 2750 | 682 | 51.71% | +4.32 pp [+1.36,+7.20] | Completed K-sweep point; screen-selected checkpoint. |
| Baron R5 GRPO K=8 | GRPO | 8 | 3250/3364 | 740 | 56.10% | +8.72 pp [+5.99,+11.37] | Strongest completed GRPO result. |
| Harvey RLOO K=8 | RLOO | 8 | 3364 | 742 | 56.25% | +8.87 pp [+6.14,+11.68] | Highest exact count, but different estimator from R5. |
| Baron reward-rebalance K=8 | GRPO-reweight | 8 | 500/3364 | 704 | 53.37% | +5.99 pp [+3.26,+8.49] | Mechanism check for format/correctness imbalance. |
| Harvey GRPO K=16 capped | GRPO | 16 | 500 | 703 | 53.30% | +5.91 pp [+3.18,+8.64] | Last-good checkpoint only; memory stop after W&B step 678. |

## Screening / Supporting Evidence

- Baron R1 GRPO K=2 reached step 3364 but degraded: best retained 24/64, final 12/64, base 31/64 on the same seed-0-draw screen.
- Harvey deterministic GRPO K=2 rerun used the fixed n=64 manifest: step 500 and 1250 tied at 30/64, step 500 was selected by lowest-step tie-break, and final step 3364 was 12/64.
- Baron R3 RLOO K=2 collapsed: best retained 6/64, final 1/64, with many empty responses.
- Baron D4 GRPO K=8 500-step diagnostic reached 34/64 with no empty responses, justifying the full R5 run.
- Fred hard/medium GRPO K=8 finished at 30/64 on n=64, so it is negative/inconclusive context rather than a headline result.
- Fred R9 two-stage RLOO K=8 stage 2 reached W&B step 3364, but no committed same-manifest full-test/per-prompt evidence is available here, so it is excluded from the headline table.
- Fred GRPO K=8 seed-1 crashed at W&B step 1918 after 4h02m, so no across-seed variability claim is made.

## W&B Coverage Audit

Project: `barongracias-university-of-cambridge/agentic-ai-coursework`.

| W&B run | State | Step | Runtime | Coverage decision |
|---|---:|---:|---:|---|
| `D1-grpo-debug-seed0` | finished | 50 | 0h06m30s | Smoke/debug only. |
| `D2-rloo-debug-seed0` | finished | 50 | 0h06m26s | Smoke/debug only. |
| `R1-grpo-full-s0` | finished | 3364 | 4h14m41s | Captured as K=2 GRPO baseline/control. |
| `R3-rloo-full-s0-20260608_230810` | finished | 3364 | 5h48m24s | Captured as RLOO K=2 collapse evidence. |
| `D3-grpo-k8-debug-20260609_094815` | finished | 50 | 0h08m57s | K=8 smoke/debug only. |
| `D4-grpo-k8-medium-debug-20260609_100945` | finished | 500 | 1h00m09s | K=8 diagnostic only. |
| `R5-grpo-k8-full-s0-20260609_114832` | finished | 3364 | 6h52m13s | Captured as main GRPO K=8 full-test result. |
| `wandb-permission-probe` | finished | n/a | 0h00m00s | Excluded: permission probe. |
| `scarlet-cloud-9` / `p6sx09d8` | finished | 3364 | 4h15m05s | Excluded: later GRPO K=2 training run without committed eval CSV/checkpoint table in the consolidated sources. |
| `R6-rloo-k8-full-s0-20260609_212314_non_det` | finished | 3364 | 7h39m52s | Excluded: non-deterministic predecessor, superseded by R7. |
| `R6-rloo-k2-full-s0-20260609_220042_non_det` | finished | 3364 | 2h03m44s | Excluded: non-deterministic predecessor, superseded by R7. |
| `R7-grpo-k2-hardmedium` | finished | 3452 | 1h27m28s | Supporting hard/medium context only. |
| `R8-grpo-k8-hardmedium` | finished | 3452 | 8h26m12s | Negative/inconclusive hard/medium context. |
| `R7-rloo-k2-det-harvey-full-s0-20260611_102009` | finished | 3364 | 5h46m12s | Captured as full-test RLOO K=2 collapse evidence. |
| `R7-rloo-k8-det-harvey-full-s0-20260611_105132` | finished | 3364 | 7h30m53s | Captured as full-test RLOO K=8 evidence. |
| `R9-rloo-k8-format-answer-full-20260612_131553-stage1-format` | finished | 500 | 0h56m00s | Supporting stage-1 context only. |
| `R9-rloo-k8-format-answer-full-20260612_131553-stage2-answer` | finished | 3364 | 6h42m03s | Supporting only; no committed same-manifest full-test evidence. |
| `F-grpo-k8-full-s1-20260614` | crashed | 1918 | 4h02m08s | Failed seed replicate; not report-ready. |
| `fearless-planet-22` | finished | 20 | 0h08m17s | Excluded: short ad hoc/debug run. |
| `B-grpo-k8-rewardrebalance-s0-20260614` | finished | 3364 | 9h08m49s | Captured as reward-rebalance full-test result. |
| `H-grpo-k4-full-s0-20260614` | failed | 3364 | 6h26m49s | Captured; W&B failed state does not invalidate consolidated full-test evals. |
| `H-grpo-k16-smoke50-s0-20260614` | killed | 0 | 0h02m17s | Excluded: failed smoke attempt. |
| `H-grpo-k16-smoke50-s0-20260614-r2` | finished | 50 | 0h11m14s | Smoke/debug only. |
| `H-grpo-k16-cap2500-s0-20260614-r2` | failed | 678 | 2h08m27s | Captured as capped/last-good step-500 result only. |
| `R-baseline-grpo-k2-spamnet31-s0-20260617_183846` | not re-queried | 3364 | not recorded here | Captured as deterministic GRPO K=2 baseline full-test rerun; metadata and full-eval CSVs are in the TPU evidence directory. |

## Full CSV Snapshot

```csv
run,method,k,seed,selected_step,exact_n,denominator,accuracy_pct,ci_lo_pct,ci_hi_pct,paired_delta_pp,delta_ci_lo_pp,delta_ci_hi_pp,manifest_sha256,source
base,base,,0,,625,1319,47.38,44.73,50.11,,,,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
R-baseline-grpo-k2-spamnet31-s0-20260617_183846,GRPO,2,0,500,656,1319,49.73,47.01,52.39,2.35,-0.30,5.00,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
R-baseline-grpo-k2-spamnet31-s0-20260617_183846,GRPO,2,0,3364,218,1319,16.53,14.56,18.50,-30.86,-34.04,-27.82,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
R7-rloo-k2-det-harvey-full-s0,RLOO,2,0,500,562,1319,42.61,39.95,45.26,-4.78,-7.66,-1.82,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
R7-rloo-k2-det-harvey-full-s0,RLOO,2,0,3364,59,1319,4.47,3.34,5.61,-42.91,-45.72,-40.03,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
H-grpo-k4-full-s0-20260614,GRPO,4,0,2750,682,1319,51.71,49.05,54.36,4.32,1.36,7.20,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
H-grpo-k4-full-s0-20260614,GRPO,4,0,3364,681,1319,51.63,49.05,54.36,4.25,1.67,6.90,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
R5-grpo-k8-full-s0,GRPO,8,0,3250,740,1319,56.10,53.37,58.83,8.72,5.99,11.37,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
R5-grpo-k8-full-s0,GRPO,8,0,3364,740,1319,56.10,53.45,58.76,8.72,5.91,11.45,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
R7-rloo-k8-det-harvey-full-s0,RLOO,8,0,2000,722,1319,54.74,52.08,57.47,7.35,4.62,10.16,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
R7-rloo-k8-det-harvey-full-s0,RLOO,8,0,3364,742,1319,56.25,53.53,58.91,8.87,6.14,11.68,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
B-grpo-k8-rewardrebalance-s0-20260614,GRPO-reweight,8,0,500,704,1319,53.37,50.72,56.10,5.99,3.26,8.49,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
B-grpo-k8-rewardrebalance-s0-20260614,GRPO-reweight,8,0,3364,704,1319,53.37,50.64,56.10,5.99,3.03,8.79,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
H-grpo-k16-cap2500-s0-20260614-r2,GRPO,16,0,500,703,1319,53.30,50.57,56.03,5.91,3.18,8.64,07f0f0fc10580dee941b6f921a3986854a8b0b74529d9bb952662d5daaea6bb2,part1_team_evidence_baron_fred_harvey_20260616.md
```

## Report-Ready Row Snapshot

```csv
owner,run,method,k,seed,checkpoint_type,step,exact_n,partial_n,format_n,empty_n,denominator,source,use
Baron,base_greedy_seed0,base,,0,base,,31,31,1,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,internal base reference
Baron,R1-grpo-full-s0,GRPO,2,0,best_retained,2000,24,26,28,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,K2 GRPO negative/best
Baron,R1-grpo-full-s0,GRPO,2,0,final,3364,12,12,23,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,K2 GRPO final degradation
Harvey,R-baseline-grpo-k2-spamnet31-s0-20260617_183846,GRPO,2,0,best_retained,500,30,32,50,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,deterministic K2 GRPO rerun selected checkpoint
Harvey,R-baseline-grpo-k2-spamnet31-s0-20260617_183846,GRPO,2,0,final,3364,12,12,23,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,deterministic K2 GRPO rerun final degradation
Baron,R3-rloo-full-s0,RLOO,2,0,best_retained,2500,6,7,16,45,64,part1_team_evidence_baron_fred_harvey_20260616.md,K2 RLOO collapse/best
Baron,R3-rloo-full-s0,RLOO,2,0,final,3364,1,1,5,58,64,part1_team_evidence_baron_fred_harvey_20260616.md,K2 RLOO final empty collapse
Harvey,R7-rloo-k2-det-harvey-full-s0,RLOO,2,0,best_retained,500,30,31,53,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,deterministic RLOO K2 early checkpoint
Harvey,R7-rloo-k2-det-harvey-full-s0,RLOO,2,0,final,3364,1,1,5,58,64,part1_team_evidence_baron_fred_harvey_20260616.md,deterministic RLOO K2 final collapse
Baron,R5-grpo-k8-full-s0,GRPO,8,0,best_retained,3250,35,36,55,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,main positive internal GRPO K8 result
Baron,R5-grpo-k8-full-s0,GRPO,8,0,final,3364,32,33,56,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,conservative GRPO K8 final point
Harvey,R7-rloo-k8-det-harvey-full-s0,RLOO,8,0,best_retained,2000,35,36,58,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,RLOO K8 stabilised best checkpoint
Harvey,R7-rloo-k8-det-harvey-full-s0,RLOO,8,0,final,3364,26,29,54,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,RLOO K8 final degradation
Fred,R8-hard-medium-grpo-k8,GRPO hard-medium,8,0,final,3452,30,32,60,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,hard-medium curriculum negative/inconclusive
Baron,B-grpo-k8-rewardrebalance-s0-20260614,GRPO-reweight,8,0,best_retained,500,34,34,49,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,n64 screening reward-rebalance best (fixed n64 manifest)
Baron,B-grpo-k8-rewardrebalance-s0-20260614,GRPO-reweight,8,0,final,3364,32,32,45,0,64,part1_team_evidence_baron_fred_harvey_20260616.md,n64 screening reward-rebalance final (fixed n64 manifest)
Baron,base_full,base,,0,base,,625,,,,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test base reference 47.38pct CI 44.73-50.11 (fixed full manifest hash 07f0f0fc)
Harvey,R-baseline-grpo-k2-spamnet31-s0-20260617_183846,GRPO,2,0,best_retained,500,656,688,1038,0,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test deterministic K2 GRPO selected +2.35pp CI crosses zero
Harvey,R-baseline-grpo-k2-spamnet31-s0-20260617_183846,GRPO,2,0,final,3364,218,240,469,0,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test deterministic K2 GRPO final -30.86pp vs base
Baron,R5-grpo-k8-full-s0,GRPO,8,0,best_retained,3250,740,,,,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test R5 56.10pct CI 53.37-58.83 paired +8.72pp CI +5.99-+11.37
Baron,R5-grpo-k8-full-s0,GRPO,8,0,final,3364,740,,,,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test R5 final 56.10pct paired +8.72pp
Baron,B-grpo-k8-rewardrebalance-s0-20260614,GRPO-reweight,8,0,best_retained,500,704,,,,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test reward-rebalance 53.37pct CI 50.72-56.10 paired +5.99pp CI +3.26-+8.49
Baron,B-grpo-k8-rewardrebalance-s0-20260614,GRPO-reweight,8,0,final,3364,704,,,,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test reward-rebalance final 53.37pct paired +5.99pp
Harvey,R7-rloo-k2-det-harvey-full-s0,RLOO,2,0,best_retained,500,562,599,1211,0,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test RLOO K2 early below base
Harvey,R7-rloo-k2-det-harvey-full-s0,RLOO,2,0,final,3364,59,72,161,1111,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test RLOO K2 severe final empty collapse
Harvey,H-grpo-k4-full-s0-20260614,GRPO,4,0,best_retained,2750,682,712,1104,0,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test GRPO K4 selected +4.32pp vs base
Harvey,H-grpo-k4-full-s0-20260614,GRPO,4,0,final,3364,681,712,1097,0,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test GRPO K4 final +4.25pp vs base
Harvey,R7-rloo-k8-det-harvey-full-s0,RLOO,8,0,best_retained,2000,722,764,1242,0,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test RLOO K8 selected +7.35pp vs base
Harvey,R7-rloo-k8-det-harvey-full-s0,RLOO,8,0,final,3364,742,770,1203,0,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test RLOO K8 final +8.87pp vs base; highest exact among current same-manifest rows
Harvey,H-grpo-k16-cap2500-s0-20260614-r2,GRPO,16,0,last_good,500,703,729,1100,0,1319,part1_team_evidence_baron_fred_harvey_20260616.md,full-test GRPO K16 capped last-good +5.91pp; OOM after scalar step 678
```

## Submission Inclusion Policy

Keep this file plus `results/*.csv` for report provenance. Earlier per-person markdown files and external-team evidence files were useful during exploration, but are not needed for the final submission because the report uses only Baron/Fred/Harvey evidence and the consolidated CSV tables above.
