# Evidence: BarbaraKoch Experiments, 2026-06-12

## Summary

Barbara ran five training runs across five branches, all on her own v6e-1 TPU VM
(`basia-tpu-06092034 / t1v-n-cf158ba8-w-0`, zone `us-east5-b`).  All five reached
`MAX_STEPS=3364` and exited cleanly.  Greedy 64-question GSM8K eval dumps exist for all
five at step 3364 (and partial sweeps for some), committed to `reward-length-bk` (four
runs) and `analysis-bk` (empty-penalty).  Bootstrap-CI JSONLs are in place for all
Barbara-owned runs.  Missing: team-owned comparison JSONLs (baseline `jgs4c6kl` @3364 and G8-rerun `4i8lcitv`
@3364). Empty-penalty W&B run ID resolved: `dsi65u1z`.

### Memory vs. Evidence Reconciliation

| Claim from memory | Evidence | Verdict |
|---|---|---|
| Branches: reward-length-bk, reward-length-on-g8-bk, empty-penalty-bk, kl-control-bk, analysis-bk | All confirmed in `git branch --all` and `git log --author=Barbara --all` | ✓ confirmed |
| Runs: jcp0b5cy, cyay16mj, oet2tfjd, 8rmv0hgg, empty-penalty (ID unknown) | All four IDs confirmed in wandb_url.txt / completion_summary.txt; empty-penalty ID absent from all local records | ✓ four confirmed; empty-penalty ID provenance-uncertain |
| W&B entity: felsomoye-university-of-cambridge | Confirmed in all wandb_url.txt files; config default is `milindsarkaryt-iiser-mohali` but `WANDB_ENTITY` was overridden in shell env at launch | ✓ confirmed (env override path) |
| W&B project: tunix | Confirmed in all URLs | ✓ confirmed |
| TPU VM: t1v-n-cf158ba8-w-0, basia-tpu-06092034, us-east5-b | Confirmed in multiple completion_summary.txt | ✓ confirmed |
| Unpushed work: length_g2_3364.jsonl not yet committed | Commit `0db613a` on origin/reward-length-bk shows it was already pushed | **memory wrong** — already pushed |

---

## Git State

- **repo path:** `/Users/basiakoch/tpu-2026` (Mac clone); runs produced on TPU VM
- **current branch:** `empty-penalty-bk`
- **current HEAD:** `2dac639` (Add empty_penalty reward and pre-register empty-penalty experiment)
- **status:** clean (no uncommitted changes)
- **relevant branches (Barbara-owned):**
  - `reward-length-bk` / `origin/reward-length-bk` — length-G2 + KL-beta experiments + eval suite; origin 2 commits ahead of local
  - `reward-length-on-g8-bk` — length-G8 experiment
  - `empty-penalty-bk` — empty-penalty reward experiment (current)
  - `kl-control-bk` — KL-beta experiments (merged into main via `70553cc`)
  - `analysis-bk` — analysis tooling + empty-penalty evals
  - `run-record-fixes-bk` — doc/record fixes (pushed to origin)
  - `backup/reward-length-bk-broken-c693d59` — local safety backup
- **key commits by Barbara:**
  - `0db613a` Add length_g2 jcp0b5cy @3364 eval dump (origin/reward-length-bk)
  - `ac51917` empty_penalty evals (real) (origin/analysis-bk)
  - `2eaba58` Record reward_length_g2_seed42 run
  - `35f9d2b` Fix run records and checkpoint artifacts (run-record-fixes-bk)
  - `09aea1d` Complete reward_length_g8bs1 run record
  - `4ca6c15` Complete kl_beta1e-6 run record

---

## Experiment Register

| Run | Branch | Commit | Estimator | K | Seed | Steps | Status | Best exact | Final exact | W&B | Artefacts usable? |
|---|---|---|---|---:|---:|---:|---|---:|---:|---|---|
| kl_beta1e-6_g2_seed42 (`8rmv0hgg`) | kl-control-bk | `5e7d8f5` | GRPO | 2 | 42 | 3364 | completed | 51.56% (≈base) | 33/64 = 51.56% | [8rmv0hgg](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/8rmv0hgg) | yes |
| kl_beta032_g2_seed42 (`oet2tfjd`) | kl-control-bk | `5e7d8f5` | GRPO | 2 | 42 | 3364 | completed | 0% | 0/64 = 0.00% | [oet2tfjd](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/oet2tfjd) | yes |
| reward_length_g2_seed42 (`jcp0b5cy`) | reward-length-bk | `f50d731` | GRPO | 2 | 42 | 3364 | completed | ~4.7% | 3/64 = 4.69% | [jcp0b5cy](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/jcp0b5cy) | yes |
| reward_length_g8bs1_seed42 (`cyay16mj`) | reward-length-on-g8-bk | `89cde30` | GRPO | 8 | 42 | 3364 | completed | 50.00% | 32/64 = 50.00% | [cyay16mj](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/cyay16mj) | yes |
| empty_penalty_g2_seed42 (`dsi65u1z`) | empty-penalty-bk | `2dac639` | GRPO | 2 | 42 | 3364 | completed | 14.06% | 9/64 = 14.06% | [dsi65u1z](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/dsi65u1z) | yes |

---

## Run Details

### `8rmv0hgg` — kl_beta1e-6_g2_seed42

**Identity**
- Run nickname: kl_beta1e-6
- W&B run ID: `8rmv0hgg`
- Owner: Barbara Koch
- Branch: `kl-control-bk`
- Commit at launch: `5e7d8f5a665e16f01015172864b7a05fe824a114`
- Dirty worktree at launch: **clean** (verified in git_status_before.txt)
- W&B URL: https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/8rmv0hgg
- W&B artifact: `felsomoye-university-of-cambridge/tunix/kl_beta1e6_g2_seed42_checkpoint:latest`
- W&B artifact upload run: https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/p0y6k89y
- Local run root: `runs/2026-06-10_kl_beta1e-6_g2_seed42/` (on kl-control-bk)
- VM: `t1v-n-cf158ba8-w-0` / `basia-tpu-06092034` / `us-east5-b`

**Configuration**
- Estimator: GRPO
- NUM_GENERATIONS: 2
- SEED: 42 (data shuffle)
- MAX_STEPS: 3364 (= int(3738 × 1 × 0.9 × 1))
- BETA: **1e-6** (env override `BETA=1e-6`; effectively removes KL penalty)
- EPSILON: 0.2, LR: 3e-6, RANK/ALPHA: 64/64, bs: 1
- SAVE_INTERVAL_STEPS: 500, MAX_TO_KEEP: 4
- Launch command: `BETA=1e-6 WANDB_NAME=kl_beta1e-6_g2_seed42 python -u train.py` (via `~/launch_kl1.sh → ~/run_arm.sh`, tmux)
- WANDB_ENTITY: `felsomoye-university-of-cambridge` (env override; config default is `milindsarkaryt-iiser-mohali`)
- Reward functions: default (match_format_exactly, match_format_approximately, check_answer, check_numbers)

**Runtime**
- Start: 2026-06-10T20:35Z (approximate; W&B authoritative)
- End: 2026-06-11T00:50Z (train.log mtime)
- Wall-clock: ~4h15m (~12,363s per W&B)
- Status: completed; `Training finished.` in log
- TPU: v6e-1 (single chip)

**Artefacts**
- Run record: `runs/2026-06-10_kl_beta1e-6_g2_seed42/` (kl-control-bk)
- Checkpoints: `~/preserved/kl_beta1e6_content/ckpts/actor/{2000,2500,3000,3364}` (on VM basia)
- Train log: `~/preserved/kl_beta1e6_train.log` (on VM)

**Metrics** (all greedy, 64-question GSM8K test set, `analysis-bk` evaluate.py)

| Step | Exact acc | Partial acc | Format | Empty | N | Ckpt restored? |
|---:|---:|---:|---:|---:|---:|---|
| base (no LoRA) | 51.56% (33/64) | 53.12% | 6.25% | 0 | 64 | n/a |
| 3364 | **51.56% (33/64)** | 54.69% | **0.00%** | — | 64 | yes |

**Caveats**
- Format 0% at final step: policy collapsed to tagless outputs at same accuracy as base model. KL effectively absent (beta=1e-6) — confirms KL penalty is load-bearing for stability.
- No multi-step sweep eval committed yet (only @3364).
- Usable for final report: **yes** (collapse diagnostic confirmed; accuracy equals base).

---

### `oet2tfjd` — kl_beta032_g2_seed42

**Identity**
- Run nickname: kl_beta032
- W&B run ID: `oet2tfjd`
- Owner: Barbara Koch
- Branch: `kl-control-bk`
- Commit at launch: `5e7d8f5a665e16f01015172864b7a05fe824a114`
- Dirty worktree at launch: **CANNOT_RETRIEVE** (not captured at launch)
- W&B URL: https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/oet2tfjd
- W&B artifact: `felsomoye-university-of-cambridge/tunix/kl_beta032_g2_seed42_checkpoint:latest`
- W&B artifact upload run: https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/kfcc6z4m
- Local run root: `runs/2026-06-11_kl_beta032_g2_seed42/` (on run-record-fixes-bk)
- VM: `t1v-n-cf158ba8-w-0` / `basia-tpu-06092034` / `us-east5-b`

**Configuration**
- Estimator: GRPO
- NUM_GENERATIONS: 2
- SEED: 42
- MAX_STEPS: 3364
- BETA: **0.32** (env override; 4× baseline KL coefficient)
- EPSILON: 0.2, LR: 3e-6, RANK/ALPHA: 64/64, bs: 1
- Reward functions: default
- Note: run record directory exists on `run-record-fixes-bk` only (not merged to main)

**Runtime**
- Start: 2026-06-11T09:23:41Z (W&B created_at)
- End: 2026-06-11T10:30:27Z (W&B heartbeat)
- Wall-clock: ~1h07m (W&B runtime 4004.64s) — much shorter than other runs; consistent with very fast collapse at high BETA
- Status: completed (W&B state `finished`)

**Artefacts**
- Run record: `runs/2026-06-11_kl_beta032_g2_seed42/` (run-record-fixes-bk)
- Checkpoints: `~/preserved/kl_beta032_content/ckpts/actor/{2000,2500,3000,3364}` (VM basia)
- Train log: `~/preserved/kl_beta032_train.log` (VM)

**Metrics**

| Step | Exact acc | Partial acc | Format | N | Ckpt restored? |
|---:|---:|---:|---:|---:|---|
| base (no LoRA) | 51.56% (33/64) | 53.12% | 6.25% | 64 | n/a |
| 3364 | **0.00% (0/64)** | 0.00% | **0.00%** | 64 | yes |

**Caveats**
- Total collapse at final step: 0/64 accuracy, 0% format. Faster collapse than baseline (~1h vs ~4h) — consistent with tighter KL leash accelerating the empty-completion attractor.
- Dirty worktree at launch not captured: provenance of exact config slightly uncertain.
- No multi-step sweep eval.
- Usable for final report: **yes** (confirms high-beta accelerates collapse).

---

### `jcp0b5cy` — reward_length_g2_seed42

**Identity**
- Run nickname: length-G2
- W&B run ID: `jcp0b5cy`
- Owner: Barbara Koch
- Branch: `reward-length-bk`
- Commit at launch: `f50d731e3a3679fa9330120f30265bf88369e214`
- Dirty worktree at launch: **CANNOT_RETRIEVE** (not captured at launch)
- W&B URL: https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/jcp0b5cy
- W&B artifact: `felsomoye-university-of-cambridge/tunix/reward_length_g2_seed42_checkpoint:latest`
- W&B artifact upload run: https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/gy146naa
- Local run root: `runs/2026-06-11_reward_length_g2_seed42/` (reward-length-bk)
- VM: `t1v-n-cf158ba8-w-0` / `basia-tpu-06092034` / `us-east5-b`

**Configuration**
- Estimator: GRPO
- NUM_GENERATIONS: 2
- SEED: 42
- MAX_STEPS: 3364
- BETA: 0.08 (default), LR: 3e-6, RANK/ALPHA: 64/64, bs: 1
- Reward functions: default + **length_penalty** (LENGTH_TARGET=600, cap −1.0)
- One controlled change vs. baseline `jgs4c6kl`: adds length_penalty to REWARD_FNS

**Runtime**
- Start: 2026-06-11T11:30:20Z (W&B local run directory name)
- End: 2026-06-11T14:04Z (train.log mtime)
- Wall-clock: ~2h34m (W&B runtime 9276.7s)
- Status: completed; `Training finished.` in log

**Artefacts**
- Run record: `runs/2026-06-11_reward_length_g2_seed42/` (reward-length-bk)
- Checkpoints: `~/preserved/length_g2_content/ckpts/actor/{2000,2500,3000,3364}` (VM basia)
- Train log: `~/preserved/length_g2_train.log` (VM)
- Eval dump: `runs/eval_dumps/length_g2_3364.jsonl` (origin/reward-length-bk, commit `0db613a`)

**Metrics**

| Step | Exact acc | Partial acc | Format | N | Ckpt restored? |
|---:|---:|---:|---:|---:|---|
| base (no LoRA) | 51.56% (33/64) | 53.12% | 6.25% | 64 | n/a |
| 3364 | **4.69% (3/64)** | 4.69% | **3.12%** | 64 | yes |

**Caveats**
- Near-total collapse at step 3364 (3.12% format = ~2 structured outputs from 64). Length penalty prevented length blowup (max ~249 chars vs. baseline ~471) but could not see the empty attractor (empty completion has length 0, so penalty = 0), and run collapsed around step 2750.
- No sweep evals (500/2000/2500/3000) committed yet; only @3364.
- Dirty worktree at launch: not captured — provenance-uncertain.
- Usable for final report: **yes** (confirms length penalty alone cannot prevent G=2 collapse).

---

### `cyay16mj` — reward_length_g8bs1_seed42

**Identity**
- Run nickname: length-G8
- W&B run ID: `cyay16mj`
- Owner: Barbara Koch
- Branch: `reward-length-on-g8-bk`
- Commit at launch: `89cde305128d7e4a9ecd0b7f36b7e2dbb0a8b452`
- Dirty worktree at launch: **clean** (verified in git_status_before.txt; prior uncommitted bs=1 edit on n-generations-8 was discarded with `git checkout -- scripts/config.py` before switching branches)
- W&B URL: https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/cyay16mj
- W&B artifact: `felsomoye-university-of-cambridge/tunix/reward_length_g8bs1_seed42_checkpoint:latest`
- W&B artifact upload run: https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/f8g3j4ks
- Local run root: `runs/2026-06-10_reward_length_g8bs1_seed42/` (reward-length-on-g8-bk)
- VM: `t1v-n-cf158ba8-w-0` / `basia-tpu-06092034` / `us-east5-b`

**Configuration**
- Estimator: GRPO
- NUM_GENERATIONS: **8**
- SEED: 42
- MAX_STEPS: 3364
- BETA: 0.08, LR: 3e-6, RANK/ALPHA: 64/64
- TRAIN_MICRO_BATCH_SIZE: **1** (reduced from 2 to fix RESOURCE_EXHAUSTED OOM on v6e-1 with G=8 and long completions)
- Reward functions: default + **length_penalty** (LENGTH_TARGET=600, cap −1.0)
- Two changes vs. G8 base (4i8lcitv): adds length_penalty; reduces micro-batch 2→1. Not directly comparable to original G8 bs=2 plan.

**Runtime**
- Start: 2026-06-10T09:30Z (approximate; W&B authoritative)
- End: 2026-06-10T16:33Z (train.log mtime)
- Wall-clock: ~7h (~19,024s per W&B)
- Status: completed; reached MAX_STEPS, exit code 0

**Artefacts**
- Run record: `runs/2026-06-10_reward_length_g8bs1_seed42/` (reward-length-on-g8-bk)
- Checkpoints:
  - Matched-step (step 500): `~/preserved/length/actor/500` (VM basia)
  - Final sweep: `~/preserved/length_final/actor/{2000,2500,3000,3364}` (VM basia)
- G8+bs=1 control (no penalty, same VM, stopped @500): `~/content/ckpts/actor/500`
- Train log: `~/preserved/length_train.log` (VM)
- Eval dumps: `runs/eval_dumps/length_500.jsonl`, `runs/eval_dumps/length_3364.jsonl` (origin/reward-length-bk)

**Metrics**

| Step | Exact acc | Partial acc | Format | N | Ckpt restored? |
|---:|---:|---:|---:|---:|---|
| base (no LoRA) | 51.56% (33/64) | 53.12% | 6.25% | 64 | n/a |
| G8+bs1 control @500 | 59.38% (38/64) | 64.06% | 89.06% | 64 | yes |
| 500 | 48.44% (31/64) | 53.12% | 89.06% | 64 | yes |
| 3364 | **50.00% (32/64)** | 51.56% | **95.31%** | 64 | yes |

**Caveats**
- Run is NOT directly comparable to Funmi's G8-rerun `4i8lcitv` (which used bs=2). The micro-batch change is documented.
- Control was stopped at step 500 only; no step 2000/3364 control checkpoint exists.
- Bootstrap CI JSONLs available for steps 500 and 3364.
- Usable for final report: **yes**, with caveat about bs confound when comparing to team G8 rerun.

---

### `dsi65u1z` — empty_penalty_g2_seed42

**Identity**
- Run nickname: empty-penalty
- W&B run ID: `dsi65u1z` (confirmed from `scripts/wandb/run-20260611_204036-dsi65u1z/files/wandb-summary.json`: git commit `2dac639`, host `t1v-n-cf158ba8-w-0`, `rewards/eval/score/min: -4.5` = empty_penalty active)
- Owner: Barbara Koch
- Branch: `empty-penalty-bk`
- Commit at launch: `2dac639` (Add empty_penalty reward and pre-register empty-penalty experiment)
- Dirty worktree at launch: unknown (no run record directory created)
- W&B URL: https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/dsi65u1z
- Local run root: **no run record directory** (neither in `empty-penalty-bk` nor `analysis-bk` runs/)
- VM: `t1v-n-cf158ba8-w-0` / `basia-tpu-06092034` / `us-east5-b` (confirmed in wandb-summary.json)

**Configuration**
- Estimator: GRPO
- NUM_GENERATIONS: 2
- SEED: 42
- MAX_STEPS: 3364
- BETA: 0.08, LR: 3e-6, RANK/ALPHA: 64/64, bs: 1
- Reward functions: default + **empty_penalty** (EMPTY_THRESHOLD=20 chars, EMPTY_PENALTY=−2.0)
- REWARD_FNS = [match_format_exactly, match_format_approximately, check_answer, check_numbers, **empty_penalty**]

**Runtime**
- Start: 2026-06-11T20:40:36Z (wandb-summary.json `startedAt`)
- End: ~2026-06-12T02:57Z (start + runtime)
- Wall-clock: 22592s ≈ **6h16m** (wandb-summary.json `_wandb.runtime`)
- Status: **confirmed completed** — `_step: 3364` in wandb-summary.json; step 2000 and 3364 checkpoints both eval'd successfully

**Artefacts**
- Run record directory: **missing**
- Checkpoints: location unknown; inferred to be on VM basia (eval was run there)
- No preserved checkpoint path recorded
- Eval dumps (committed to `analysis-bk`, commits `26b1c3f` and `ac51917`):
  - `runs/eval_dumps/empty_penalty_2000.jsonl` / `.log`
  - `runs/eval_dumps/empty_penalty_3364.jsonl` / `.log`
- Note: first eval attempt (`26b1c3f`) failed (FileNotFoundError on ckpt path); corrected in `ac51917`

**Metrics**

| Step | Exact acc | Partial acc | Format | N | Ckpt restored? |
|---:|---:|---:|---:|---:|---|
| base (no LoRA) | 51.56% (33/64) | 53.12% | 6.25% | 64 | n/a |
| 2000 | 6.25% (4/64) | 7.81% | 32.81% | 64 | yes |
| 3364 | **14.06% (9/64)** | 17.19% | **39.06%** | 64 | yes |

**Caveats**
- **W&B run ID unknown** — training curves, KL, reward, and completion-length diagnostics are inaccessible without it. This is the primary missing artefact.
- No run record directory. No command.txt, config_snapshot.py, git_status_before.txt, timing, or wandb_url.txt.
- 14.06% final accuracy vs. 4.69% for length-G2 and 0% for kl_beta032 suggests the penalty marginally delayed collapse (format 39% vs 3%), but the run still collapsed well below the G8 control (50%).
- Eval JSONLs are present and bootstrap-CI-ready.
- Usable for report accuracy claim: **conditionally** — eval artefact exists and is credible; interpretation of training dynamics requires W&B curves.

---

## Hard-Question Mining

Not used. All runs trained on the full GSM8K training split (TFDS, shuffle seed 42, 90% train fraction). No hard-question manifest was created or referenced by any of Barbara's runs.

---

## Missing Evidence Checklist

1. ~~**Empty-penalty W&B run ID**~~ — **resolved**: `dsi65u1z`, confirmed from `scripts/wandb/run-20260611_204036-dsi65u1z/files/wandb-summary.json`.
2. **Empty-penalty run record directory** — no command.txt, config_snapshot.py, git_status_before/after, start/end times, or checkpoint path.
3. **Dirty-worktree status at launch** for `oet2tfjd` (kl_beta032) and `jcp0b5cy` (length-G2) — `CANNOT_RETRIEVE` recorded in both run records.
4. **Baseline `jgs4c6kl` @3364 eval JSONL** — checkpoint on Funmi's VM; needed for bootstrap CI of the baseline comparison point. (Old `lora_eval.log` gives scalar only: 2/64 = 3.12%.)
5. **G8-rerun `4i8lcitv` @3364 eval JSONL** — checkpoint on Funmi's VM (`/tmp/content_n_generations_8_rerun/`; potentially volatile). Needed for bootstrap CI of the main comparison run.
6. **Multi-step sweep evals** for `oet2tfjd`, `8rmv0hgg`, `jcp0b5cy` — only step 3364 has a JSONL; steps 2000/2500/3000 checkpoints are preserved but not evaluated.

---

## Report-Ready Claims

All backed by committed eval dumps (`runs/eval_dumps/`) on `origin/reward-length-bk` and `origin/analysis-bk`:

1. **Base model (no LoRA):** 33/64 = 51.56% exact, 6.25% format — confirmed reference point.
2. **kl_beta032 total collapse:** 0/64 = 0.00%, format 0% at step 3364; wall-clock ~1h07m (fastest of all runs — supports "high beta accelerates collapse" claim).
3. **kl_beta1e-6 collapses to base level:** 33/64 = 51.56%, format 0% — accuracy equals base model, confirming KL penalty is necessary for non-trivial training.
4. **length-G2 near-collapses:** 3/64 = 4.69%, format 3.12% at step 3364 — length penalty alone cannot prevent G=2 collapse.
5. **length-G8 remains stable:** 32/64 = 50.00%, format 95.31% at step 3364; 31/64 at step 500 — run did not collapse, format learned (95%), but accuracy gains modest (reward-hacking format over correctness). Format-accuracy divergence is visible across the two eval steps.
6. **empty-penalty partially delays collapse:** 9/64 = 14.06% at step 3364, format 39% — better than length-G2 (4.69%) and beta=1e-6 (51.56% but format 0%), worse than length-G8 (50%, format 95%). Supports hypothesis that penalty delays but does not prevent G=2 collapse.
7. **G8+bs=1 control @step 500:** 38/64 = 59.38%, format 89.06% — matched-step baseline for the length-G8 comparison (length-G8 @500: 31/64, 48.44%).

---

## Not Yet Report-Ready

1. **Training dynamics for empty-penalty** (collapse onset step, KL trajectory, completion length vs. step) — requires W&B curves; run ID unknown.
2. **Bootstrap CIs on all runs** — JSONLs exist for Barbara's runs; waiting on baseline `jgs4c6kl` and G8-rerun `4i8lcitv` JSONLs from Funmi before running `analysis/bootstrap_eval_ci.py`.
3. **Collapse onset step comparison** (baseline ~2700 vs length-G2 ~2750 vs empty-penalty) — needs W&B curves; training logs not committed.
4. **Multi-step accuracy trajectory** for kl_beta1e-6, kl_beta032, length-G2 — checkpoints preserved, evals not yet run.
5. **Degenerate-group fraction diagnostic** — `analysis/advantage_diagnostic.py` exists on `analysis-bk`; requires W&B history or training logs.

---

*File created: `agents/evidence_BarbaraKoch_20260612.md`*

**Top missing artefacts:**
1. Empty-penalty W&B run ID (blocks all training-dynamic claims for that experiment)
2. Baseline @3364 JSONL (blocks bootstrap CI for the primary comparison point)
3. G8-rerun @3364 JSONL (blocks bootstrap CI for the main G8 comparison)

**Can Barbara's runs currently support final report claims?**
Yes — all five runs have final-step eval dumps, are committed and pushed, and cover the core collapse-mechanism story. The report can be written now for accuracy comparisons and collapse diagnostics (format vs. accuracy divergence). Bootstrap CIs and W&B training curves need the three missing items above before the uncertainty column of the comparison table is complete.