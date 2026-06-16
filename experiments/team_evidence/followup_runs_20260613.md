# Follow-up TPU runs — 2026-06-13 (window closes Mon 15 June)

## Status update - 2026-06-15

Baron's side of this plan is complete. Task 0 harvested R1/R3/R5/D4 scalar and eval evidence into the `tpu-2026` fork, Experiment 1 ran as `B-grpo-k8-rewardrebalance-s0-20260614`, and the full-test n=1319 evaluation has been collated into the submission report. The headline result is now R5 GRPO K=8 on the full test set: 740/1319 exact, +8.72 percentage points over base with a paired bootstrap 95% CI of [+5.99,+11.37]. Reward-rebalance also beats base, 704/1319 and +5.99 pp, but does not beat R5.

The original action prompts below remain as historical run instructions. The current asks are narrower:

- Fred: send the GRPO K=8 seed-1 result if it exists, especially full-test eval CSVs on manifest SHA `07f0f0fc...`, scalar CSVs, run metadata, W&B URL/runtime, and whether the run completed.
- Harvey: K=4, capped K=16, and RLOO K=2/K=8 full-test evidence has been received from `origin/harvey-grpo-k8-rerun@7a77bce`; only send a further update if K=16 was continued/rerun beyond the step-500 last-good checkpoint.
- Baron: port the final code/evidence to GitLab and replace report repository links once the GitLab URL is known.

For Baron's consolidated result package, see `baron_results_handoff_20260615.md`.

---

**Who runs what (hand each person their line + the matching run instructions):**
- **Baron:** Task 0 (harvest, ~20 min) → then Experiment 1 (reward-rebalance GRPO K=8). Also does collation + GitLab afterwards.
- **Harvey:** Experiment 2 — K=4 full on VM 1 and K=16 capped on VM 2. *(If only one VM is free, run K=4 and let Fred take K=16.)*
- **Fred:** Experiment 3 — second-seed GRPO K=8 (seed 1). *(Optionally K=16 after it finishes if Harvey is single-VM.)*

Three new runs, one per team member's TPU, plus one no-compute harvest task. Each run is **team-owned** (Baron / Fred / Harvey), so it strengthens the report without borrowing any other team's results. Every run must capture the artefacts the report currently lacks: **per-step reward and KL scalars** (for the I.3(b) shared-axis training curves the report is still missing) and **per-prompt eval CSVs** (for paired McNemar / bootstrap CIs).

| # | Task | Owner / VM | Why it matters | Est. cost |
|---|---|---|---|---|
| 0 | Harvest existing-run artefacts (R1/R3/R5/D4) | **Baron** (no training) | The baseline curve (I.1(iii)), the shared-axis variant curves (I.3(b)) and the paired test on the headline R5 all need scalars/CSVs from runs that already exist on the TPU but are **not in the repo**. | ~20 min |
| 1 | Reward rebalance toward correctness, GRPO K=8 | **Baron** | Turns the report's central diagnosis (format over-optimisation) into a tested fix; potential first real improvement over base. | ~5–7 h |
| 2 | Group-size sweep: K=4 (full) + K=16 (step-capped) | **Harvey** (2 VMs) | Gives a 4-point K∈{2,4,8,16} curve that empirically tests the I.4 Q1 `K_eff=K−1` variance result. | ~5 h + ~3 h |
| 3 | Second seed of GRPO K=8 (seed 1) | **Fred** | Converts the single-seed headline into a 2-seed estimate; enables the uncertainty the PDF asks for. | ~5–7 h |

Today is 2026-06-13; a full run is ~5–9 h, so run Task 0 first (cheap), then launch the three runs in parallel and evaluate tomorrow. Wall-clock is **already sourced** for R1 (W&B runtime ≈ 4 h 15 m) and R5 (≈ 6 h 52 m); Task 0 only needs to fetch R3/D4 runtimes.

---

## Shared conventions (apply to every run)

**Base branch.** Branch from `deterministic-platform` (`57c6409`) in the `barongracias/tpu-2026` fork, which already has the reproducibility contract: `MODEL_REVISION`, `EVAL_SEED`/`EVAL_MANIFEST`, env-overridable paths, `run_metadata.json`, per-prompt eval CSV, and seed plumbing.

**Eval manifest (critical for comparability).** Every eval — base and every checkpoint — must use the committed manifest `gsm8k_test_seed0_n64.jsonl` with SHA-256 `9aa1814e295e155f4735c9302a7f9c28c6aaa2319074e053a5888e3f3b2448b0`. This is the same 64 prompts as Harvey's R7 runs, so the new runs are directly comparable to the existing table. **Also run a base `--no-restore` eval on this manifest on each VM** — this finally gives a same-manifest base for non-Baron runs.

**Fixed controls.** `MODEL_REVISION=dcc83ea841ab6100d6b47a070329e1ba4cf78752`, `EVAL_SEED=0`, `SAVE_INTERVAL_STEPS=250`, `MAX_TO_KEEP=20`, persistent run-local `CKPT_DIR`/`INTERMEDIATE_CKPT_DIR`/`TENSORBOARD_DIR`/`TRAIN_DATA_DIR`/`TEST_DATA_DIR` under `$RUN_ROOT`, `WANDB_ENTITY=barongracias-university-of-cambridge`, `WANDB_PROJECT=agentic-ai-coursework`. Do **not** point any artefact at `/tmp`.

**Artefact checklist (every run must produce all of these):**
1. `ckpts/run_metadata.json` (records estimator, K, seed, commit, reward profile, manifest).
2. `eval/base_greedy.csv` — base `--no-restore` per-prompt CSV on the manifest.
3. `eval/<run>_step<NNNN>_greedy.csv` — per-prompt CSV for **every** retained checkpoint (every 250 steps), with `restored_step` populated.
4. `eval/<run>_summary.md` — per-checkpoint table: step, exact/64, partial, format, empty.
5. `scalars/<run>_scalars.csv` — per-step `rewards/train/mean`, the four reward components, `actor/train/kl`, `actor/eval/kl`, `completions/*/mean_length`, `pg_clipfrac`, exported from the TensorBoard event file (snippet below).
6. `logs/launch_commit.txt` — `git rev-parse HEAD` of the launch commit.

**TensorBoard scalar export snippet** (run after training, in the run's venv):
```python
import csv, glob
from tensorboard.backend.event_processing.event_accumulator import EventAccumulator
ev = sorted(glob.glob(f"{RUN_ROOT}/tensorboard/events.out.tfevents.*"))[-1]
acc = EventAccumulator(ev, size_guidance={"scalars": 0}); acc.Reload()
tags = acc.Tags()["scalars"]
with open(f"{RUN_ROOT}/scalars/{RUN_ID}_scalars.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["tag","step","value"])
    for t in tags:
        for e in acc.Scalars(t): w.writerow([t, e.step, e.value])
```

**Results file for collation.** Each run writes one markdown file into `experiments/team_evidence/` named `result_<run-id>_<owner>_20260613.md`, following the template at the bottom. Baron collates these into the register and CSV.

**Git rules.** Commit code/launcher changes, the results markdown, and **lightweight evidence** under `experiments/evidence/<run-id>/` — per-prompt eval CSVs (64 rows, a few KB each), the exported scalar CSV, `run_metadata.json`, and summaries (these are the "logs accessible from the repo" the brief requires). **Never** commit checkpoints, raw TensorBoard `events.out.*` binaries, `.env`, or full `$HOME/tpu-runs` trees. Do not push unless Baron asks. No AI/tooling references in any committed file.

---

## Task 0 — Harvest existing-run artefacts (no training) — Baron's VM

**Goal.** Copy into the repo the scalars and per-prompt CSVs from the already-completed runs (R1, R3, R5, D4) that live on Baron's TPU but are not yet local. This is what makes the I.1(iii) baseline curve, the I.3(b) shared-axis curves and the paired test on R5 buildable; without it those deliverables stay blocked even after the three new runs finish.

**Important provenance note.** R1/R3/R5/D4 were evaluated with Baron's seed-0 *draw* (empty `EVAL_MANIFEST`), so their base and per-checkpoint CSVs share one common sample and are valid for a paired base-vs-R5 test. They are **not** on the committed `gsm8k_test_seed0_n64.jsonl` manifest used by the new runs — keep them clearly labelled as the seed-0-draw sample, separate from the manifest evals, and do not pool the two in one paired test.

### Run instructions (Baron's VM)
```
You are on Baron's TPU VM (/home/ext_barongracias_gmail_com) in a clone of
github.com/barongracias/tpu-2026. NO training — copy and export only.

Existing run roots under /home/ext_barongracias_gmail_com/tpu-runs/part-i/:
  R1-grpo-full-s0-20260608_165231
  R3-rloo-full-s0-20260608_230810
  R5-grpo-k8-full-s0-20260609_114832
  D4-grpo-k8-medium-debug-20260609_100945

For each run:
1. Export TensorBoard scalars to scalars/<run>_scalars.csv using the snippet in the
   runbook (tags incl. rewards/train/mean, the four reward components, actor/train/kl,
   actor/eval/kl, completions/*/mean_length, pg_clipfrac, advantage/nonzero_frac if
   present). R5 has no scalar export yet, so this is essential for it.
2. Copy the per-prompt eval CSVs (base_greedy*.csv and every *_step*_greedy.csv) and
   any eval summary into experiments/evidence/<run-id>/eval/ in the repo.
3. Copy ckpts/run_metadata.json (where present) into experiments/evidence/<run-id>/.
4. Fetch each run's W&B _runtime (R1 and R5 already known: ~4h15m, ~6h52m; record
   R3 and D4 too) via the W&B API or run overview.
5. Write experiments/team_evidence/result_existing-runs-harvest_baron_20260613.md
   listing, per run, exactly which files were copied, the scalar tags present, and
   the W&B runtime. Commit the lightweight evidence files + this markdown. Do not push.

Do NOT copy checkpoints or raw events.out.* binaries. Keep these runs labelled as the
seed-0-draw eval sample (empty EVAL_MANIFEST), distinct from the committed-manifest
evals produced by the new runs.
```

---

## Experiment 1 — Reward rebalance toward correctness (GRPO K=8) — Baron's VM

**Goal.** Down-weight the two format-shaping rewards and up-weight the correctness reward, at the stable K=8 setting, to test whether the format-over-optimisation pathology the report diagnoses can be fixed.

**Why.** I.3 currently diagnoses the reward pathology but never fixes it. A successful rebalance is the first genuinely positive, mechanism-driven improvement; a null result is a clean, in-scope negative. The PDF explicitly permits "change its weight".

**Reward change.** Prefer an env-controlled weighting so the default baseline reward is unchanged. Target weights: format terms ×0.3, `check_answer` ×2.0, `check_numbers` ×1.0 (a moderate, defensible shift, not a wholesale redesign).

### Run instructions (Baron's VM)
```
You are on Baron's TPU VM in a clone of github.com/barongracias/tpu-2026.
Goal: run one full GRPO K=8 training run with a reward profile that down-weights
format and up-weights correctness, then evaluate it, on the shared eval manifest.

1. git fetch; create and check out branch `baron-reward-rebalance-k8` from
   `deterministic-platform` (57c6409). Record `git rev-parse HEAD`.
2. Inspect scripts/rewards.py and scripts/config.py for an existing reward-weight
   or REWARD_PROFILE mechanism (Fred's R9 added one on the `fred` branch). If a
   committed env knob exists, reuse it. If not, add a MINIMAL env-weighted reward:
   read REWARD_FORMAT_WEIGHT (default 1.0), REWARD_ANSWER_WEIGHT (default 1.0),
   REWARD_NUMBER_WEIGHT (default 1.0); multiply the corresponding reward function
   outputs; default values must leave the baseline reward identical. Record the
   weights in run_metadata.json. py_compile the changed scripts.
3. Launch training with: ADV_ESTIMATOR=grpo, NUM_GENERATIONS=8, RUN_SEED=0,
   EVAL_SEED=0, MODEL_REVISION=dcc83ea841ab6100d6b47a070329e1ba4cf78752,
   MAX_STEPS (full, ~3364), SAVE_INTERVAL_STEPS=250, MAX_TO_KEEP=20,
   REWARD_FORMAT_WEIGHT=0.3, REWARD_ANSWER_WEIGHT=2.0, REWARD_NUMBER_WEIGHT=1.0,
   EVAL_MANIFEST=<committed gsm8k_test_seed0_n64.jsonl>, run-local persistent dirs,
   WANDB project/entity as in the shared conventions. Run id e.g.
   `B-grpo-k8-rewardrebalance-s0-<date>`.
4. After training: eval the base with --no-restore on the manifest, then eval every
   retained checkpoint (--ckpt-dir $RUN_ROOT/ckpts --step N --output-csv ...).
5. Export TensorBoard scalars to scalars/<run>_scalars.csv (snippet in the runbook).
6. Write experiments/team_evidence/result_<run-id>_baron_20260613.md using the
   template at the bottom of followup_runs_20260613.md, with the per-checkpoint
   table, base score, best/final exact, empty counts, manifest SHA, commit, and the
   exact reward weights used. Commit only code + the results markdown. Do not push.
Verify before launch: JAX sees the TPU; the reward weights default to the baseline
when unset; the manifest SHA matches 9aa1814e...; checkpoints write to a persistent
path, not /tmp.
```

---

## Experiment 2 — Group-size sweep K=4 and K=16 — Harvey's VMs

**Goal.** Add K=4 (full) and K=16 (step-capped) to the existing K∈{2,8} GRPO points, on the same code/manifest, to plot accuracy / empty-rate / advantage spread against K.

**Why.** The I.4 Q1 derivation predicts `K_eff = K−1` and variance falling with K; the report currently asserts the K=2→K=8 trend from two points. A 4-point sweep turns Figure 1 into a direct empirical test of the theory — the strongest theory↔practice link available, and a direction the PDF explicitly suggests ("sweep the group size K"). K=16 is memory-heavy (a prior K=16 attempt OOM'd late), so cap its steps.

### Run instructions (Harvey's VMs)
```
You are on Harvey's TPU VM(s) in a clone of github.com/barongracias/tpu-2026.
Goal: run GRPO at K=4 (full) and K=16 (step-capped) on the shared eval manifest, to
extend the existing K=2 and K=8 GRPO points into a group-size sweep.

1. git fetch; create branch `harvey-ksweep` from `deterministic-platform` (57c6409).
   Record git HEAD. No code change is needed (NUM_GENERATIONS is an env knob).
2. Run A (K=4, full), on VM 1: ADV_ESTIMATOR=grpo, NUM_GENERATIONS=4, RUN_SEED=0,
   EVAL_SEED=0, MODEL_REVISION=dcc83ea..., full MAX_STEPS (~3364),
   SAVE_INTERVAL_STEPS=250, MAX_TO_KEEP=20, EVAL_MANIFEST=<manifest>, persistent
   run-local dirs. Run id `H-grpo-k4-full-s0-<date>`.
3. Run B (K=16, step-capped), on VM 2 (shared Boris VM): same as above but
   NUM_GENERATIONS=16 and MAX_STEPS_OVERRIDE=2500 (cap to avoid the known late OOM;
   if OOM still occurs, reduce TRAIN_MICRO_BATCH_SIZE before reducing the cap).
   Run id `H-grpo-k16-cap2500-s0-<date>`. Report it honestly to its last good step.
4. For each run: base --no-restore eval on the manifest, then eval every retained
   checkpoint; export TensorBoard scalars; capture the per-group advantage/nonzero
   fraction scalar if Tunix logs it (advantage/nonzero_frac), since it is the direct
   empirical proxy for the K_eff argument.
5. Write one results markdown per run into experiments/team_evidence/
   (result_H-grpo-k4-..._harvey_20260613.md and result_H-grpo-k16-..._harvey_...md)
   using the template. Commit results markdown only. Do not push.
Verify before launch: K=16 does not OOM in the first 50 steps (run a quick
MAX_STEPS_OVERRIDE=50 smoke test first); manifest SHA matches; persistent paths.
```

---

## Experiment 3 — Second seed of GRPO K=8 (seed 1) — Fred's VM

**Goal.** Repeat the best config (Baron R5: GRPO K=8) with `RUN_SEED=1` on the same code and manifest.

**Why.** The headline K=8 result is single-seed and within the Wilson interval of base. A second seed gives the multi-seed estimate the PDF asks for in I.3(a) and lets the report state stability across seeds rather than from one run.

### Run instructions (Fred's VM)
```
You are on Fred's TPU VM in a clone of github.com/barongracias/tpu-2026.
Goal: reproduce the GRPO K=8 configuration at a second seed.

1. git fetch; create branch `fred-grpo-k8-s1` from `deterministic-platform`
   (57c6409). Record git HEAD. No code change needed.
2. Launch: ADV_ESTIMATOR=grpo, NUM_GENERATIONS=8, RUN_SEED=1, EVAL_SEED=0,
   MODEL_REVISION=dcc83ea..., full MAX_STEPS (~3364), SAVE_INTERVAL_STEPS=250,
   MAX_TO_KEEP=20, EVAL_MANIFEST=<manifest>, persistent run-local dirs. Run id
   `F-grpo-k8-full-s1-<date>`. Keep EVAL_SEED=0 so the eval prompt set is identical
   to seed-0 runs; only the training seed changes.
3. After training: base --no-restore eval on the manifest, then eval every retained
   checkpoint; export TensorBoard scalars.
4. Write experiments/team_evidence/result_F-grpo-k8-full-s1-..._fred_20260613.md
   using the template. Commit results markdown only. Do not push.
Verify before launch: RUN_SEED is threaded into data shuffle, rollout, and the
GRPOLearner (check run_metadata.json records run_seed=1); manifest SHA matches;
persistent paths.
```

---

## Results markdown template (one per run)

```markdown
# Result: <run-id> (<owner>) — 2026-06-13

- Experiment: <reward-rebalance K=8 | K-sweep K=4 | K-sweep K=16 | GRPO K=8 seed 1>
- Branch / commit: <branch> / <git HEAD>
- Estimator / K / seed: <grpo|rloo> / <K> / <RUN_SEED>; EVAL_SEED=0
- Reward weights (if changed): format=<>, answer=<>, number=<> (default 1/1/1)
- Eval manifest SHA-256: 9aa1814e295e155f4735c9302a7f9c28c6aaa2319074e053a5888e3f3b2448b0
- W&B run URL: <url>
- W&B runtime (_runtime): <h m s>
- Run root (not committed): <path>
- MAX_STEPS / actual final step: <> / <>  (note OOM/cap if any)

## Base (--no-restore, same manifest)
exact <>/64, partial <>/64, format <>/64, empty <>/64

## Retained-checkpoint eval
| Step | Exact | Partial | Format | Empty | restored_step confirmed |
|---:|---:|---:|---:|---:|---|
| 250 | | | | | yes |
| ... | | | | | |
| final | | | | | yes |

Best retained: <>/64 at step <>.  Final: <>/64 at step <>.

## Scalars exported
- File: scalars/<run-id>_scalars.csv
- Tags present: <list, incl. reward mean, reward components, actor/train/kl,
  actor/eval/kl, completion length, pg_clipfrac, advantage/nonzero_frac if available>

## Artefact paths (committed where lightweight)
- run_metadata.json: <path>
- base CSV / per-checkpoint CSVs: <paths>
- summary: <path>

## One-line outcome
<e.g. "reward rebalance lifted best retained to X/64 vs base 31/64" or
"K=4 best Y/64, sits between K=2 and K=8 as predicted" or
"seed-1 K=8 best Z/64, consistent with seed-0 35/64">
```

## What Baron collates afterwards

1. Append the new rows to `results/part1_report_ready_results_20260613.csv` (and the trajectory-points CSV) with their Wilson CIs.
2. Build the **I.1(iii) baseline reward + KL curve** from R1's harvested scalars (Task 0), and the **I.3(b) shared-axis mean-reward and KL training curves** for baseline + variants from all scalar CSVs (R1/R3/R5 + new runs). These are the two required-figure gaps.
3. Run the **paired McNemar / bootstrap** test now that per-prompt CSVs exist: base-vs-R5 on Baron's seed-0-draw sample (from Task 0), and base-vs-reward-rebalance and base-vs-K8-seed1 on the committed manifest (from the new runs). Do not pool the two samples.
4. Decide whether the reward-rebalance result changes the I.3 headline from "K=8 is more stable" to "we diagnosed and fixed a reward pathology", and whether the second seed lets the K=8 claim be stated across seeds.

## Report-readiness checklist (TPU component)

| Report item | Source | Status after these tasks |
|---|---|---|
| I.1(i) commit + steps + wall-clock | R1 metadata + W&B runtime | **Done** (wall-clock now in report) |
| I.1(ii) base/finetuned accuracy, split, seed | existing R1 eval | **Done** |
| I.1(iii) baseline reward + KL curve | Task 0 (R1 scalars) | Buildable after Task 0 |
| I.2 mapping | source reading | **Done** |
| I.3(a) table + uncertainty | existing table + Task 0/new per-prompt CSVs → bootstrap; Fred seed-1 | CIs done; paired/second-seed after Task 0 + Exp 3 |
| I.3(b) shared-axis reward/KL curves | Task 0 + new-run scalars | Buildable after Task 0 + runs |
| I.3(c) diagnostic plot | `i3_trajectories.png` | **Done** |
| I.3 improvement story | Exp 1 (reward rebalance) ± Exp 2 (K-sweep) | Decided after runs |

**Not a TPU task, but required to submit the TPU work:** port the code fork + the committed `experiments/evidence/` logs to the team **GitLab** repository and swap the report's repository link (the brief says GitLab is the submission). This can be done in parallel with the runs and is the last packaging step once artefacts are collated.
