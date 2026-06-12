# Team Branch And Evidence Audit 2026-06-11

## Scope

Audit of the local `../tpu-2026` fork, the submission repo, and the shared W&B project after the team moved from the original `coursework` branch to `deterministic-platform` and then to per-person experiment branches.

Commands/evidence used:
- `git fetch --all --prune` in `../tpu-2026`.
- `git branch -avv`, `git for-each-ref`, `git log --all`, `git diff --stat`, `git grep` across branch refs.
- `git pull --ff-only origin main` in this submission repo; already up to date.
- W&B GraphQL/API query for run names, states, summaries, file lists, and selected `output.log` startup config lines.

## Branch State

| Branch | Remote head | Verified state |
| --- | --- | --- |
| `origin/deterministic-platform` | `57c6409 determinism` | Base deterministic/reproducibility platform. |
| `origin/baron` | `57c6409 determinism` | Same commit as deterministic-platform; no branch-specific code/notes in Git. |
| `origin/baron_k8` | `57c6409 determinism` | Same commit as deterministic-platform; no branch-specific code/notes in Git. |
| `origin/fred` | `57c6409 determinism` | Same commit as deterministic-platform; no branch-specific code/notes in Git. |
| `origin/harvey` | `8a0f7f2 Enable RLOO K8 experiment on harvey` | One commit above upstream `324abbe`, not based on `57c6409`; relative to deterministic-platform it deletes `agents/` and `experiments/` and lacks some deterministic metadata/eval-manifest controls. |

Important: branch names alone do not verify experiment provenance. `baron`, `baron_k8`, and `fred` currently point to the same commit, so their actual differences are only in W&B run ids, env vars, TPU run roots, or unpushed local files.

## W&B Runs Verified

Project: `barongracias-university-of-cambridge/agentic-ai-coursework`.

| Intended experiment | W&B run | State | Startup config found in `output.log` | Notes |
| --- | --- | --- | --- | --- |
| Baron GRPO K=2 baseline | `p6sx09d8` / display `scarlet-cloud-9` | finished | `ADV_ESTIMATOR=grpo`, `NUM_GENERATIONS=2`, `MAX_STEPS=3364`, `RUN_SEED=0`, run root `/home/ext_barongracias_gmail_com/tpu-runs/part-i/R6-grpo-k2-baseline-s0-20260609_212708` | Exists in W&B, but not yet logged in submission repo with eval CSV/checkpoint table. |
| Baron GRPO K=8 | `R5-grpo-k8-full-s0-20260609_114832` | finished | `ADV_ESTIMATOR=grpo`, `NUM_GENERATIONS=8`, `MAX_STEPS=3364`, `RUN_SEED=0` | Already logged in submission repo from previous R5 notes; launch commit was pre-deterministic (`820fad6`), not `57c6409`. If `baron_k8` was meant to be a deterministic-platform rerun, that is not separately evidenced. |
| Harvey RLOO K=8 | `R6-rloo-k8-full-s0-20260609_212314` | finished | `ADV_ESTIMATOR=rloo`, `NUM_GENERATIONS=8`, `MAX_STEPS=3364`, `RUN_SEED=0`, run root `/home/harvey/tpu-runs/part-i/R6-rloo-k8-full-s0-20260609_212314` | W&B run exists; branch provenance is weaker because `origin/harvey` is not based on `deterministic-platform`. |
| Harvey RLOO K=2 | `R6-rloo-k2-full-s0-20260609_220042` | finished | `ADV_ESTIMATOR=rloo`, `NUM_GENERATIONS=2`, `MAX_STEPS=3364`, `RUN_SEED=0`, run root `/home/harvey/tpu-runs/part-i/R6-rloo-k2-full-s0-20260609_220042` | W&B run exists; same branch provenance caveat. |
| Fred hard-medium GRPO K=2 | `3v8bx0iz` / display `R7-grpo-k2-hardmedium` | finished | `ADV_ESTIMATOR=grpo`, `NUM_GENERATIONS=2`, `MAX_STEPS=3452`, `RUN_SEED=0`, `TRAIN_MANIFEST=/home/fredlawrence/tpu-runs/part-i/manifests/gsm8k_train_base_hard_medium.jsonl` | W&B run exists. However `TRAIN_MANIFEST` support/manifest is not present in pushed `origin/fred` code or submission repo artefacts. Summary metrics show zero KL/zero lengths and reward mean `-0.625`, so inspect logs/eval before using. |
| Fred hard-medium GRPO K=8 | `xnn69ylg` / display `R8-grpo-k8-hardmedium` | finished | `ADV_ESTIMATOR=grpo`, `NUM_GENERATIONS=8`, `MAX_STEPS=3452`, `RUN_SEED=0`, same `TRAIN_MANIFEST` path as R7 | W&B run exists and scalar summary looks healthier than R7. Manifest/code provenance still missing in Git. |
| Harvey hard-mining RLOO | not found | not verified | No W&B run with both `rloo` and hard/hardmedium naming was found in the first 100 project runs. | Treat as not done or not logged until Harvey provides a run id/evidence. |

## W&B Artefact/File Check

For the inspected runs, W&B normal files include `config.yaml`, `output.log`, `requirements.txt`, `wandb-metadata.json`, `wandb-summary.json`, and zero-byte artifact manifest entries. I did not find per-prompt eval CSVs, run metadata JSON, checkpoint summaries, or hard-example manifests uploaded as normal W&B files.

The `config.yaml` files do not contain the useful run config because the training script did not pass a structured config to `wandb.init`. The useful config was recovered from printed startup lines in `output.log`.

## Submission Repo Evidence Check

The submission repo currently contains notes for the original Baron-run sequence through R5:
- D1/D2 debug.
- R1 GRPO K=2 full and R3 RLOO K=2 full from the original `coursework` workflow.
- D4 medium K=8 diagnostic.
- R5 full GRPO K=8 result.

It does not yet contain run notes, eval CSVs, hard-example manifests, or summary tables for:
- Baron deterministic GRPO K=2 baseline run `p6sx09d8` / `R6-grpo-k2-baseline-s0-20260609_212708`.
- Fred R7/R8 hard-medium runs.
- Harvey RLOO K=2 and K=8 runs.

## Oversights/Risks

1. `origin/fred`, `origin/baron`, and `origin/baron_k8` are identical to `deterministic-platform`, so branch refs alone do not prove the branch-specific experiments.
2. Fred's hard-medium runs used `TRAIN_MANIFEST`, but pushed code does not include `TRAIN_MANIFEST` support and the JSONL manifest is not archived. This is a reproducibility gap.
3. Harvey's branch is not based on `deterministic-platform`; it lacks the agents/experiment notes and appears to miss some deterministic controls (`MODEL_REVISION`, `EVAL_MANIFEST`, richer metadata). Results may still be usable, but report wording must disclose or avoid overclaiming deterministic comparability until checked.
4. W&B scalar summaries are not enough for the report. We need per-prompt eval CSVs for bootstrap/paired uncertainty and exact checkpoint selection.
5. No hard-mined RLOO run is verified. If Harvey ran it, we need the W&B run id, startup config, hard manifest path, eval CSVs, and summary table.
6. Run numbering is overloaded (`R6` appears for Baron GRPO K=2 and Harvey RLOO runs). Use descriptive names in the report rather than only R-numbers.
7. R7 hard-medium K=2 looks suspicious from W&B summary (`actor/eval/kl=0`, mean lengths 0, reward mean `-0.625`). Verify whether it failed, collapsed, or was evaluated incorrectly before using it.

## Required Before Collation/Analysis

Ask each teammate to provide or push/link:
- Exact branch commit used for each run (`git rev-parse HEAD`).
- `run_metadata.json` from each `$RUN_ROOT/ckpts/`.
- Eval CSVs for base and every evaluated checkpoint, especially the selected/best checkpoint.
- A compact per-checkpoint eval summary table: exact, partial, format, empty.
- TensorBoard scalar export or W&B run id for reward/KL/length curves.
- For hard-mining: the `gsm8k_train_base_hard_medium.jsonl` manifest, the mining script/commit, selection rule, source split, model/checkpoint used to define hard examples, prompt ids/hashes, and counts.

## Recommended Next Step

Do not start more TPU runs yet. First collate the missing artefacts and create a single analysis dataset in the submission repo. If hard-mined RLOO truly was not run, decide after collation whether it is worth one more run; otherwise the report already has enough experimental variety but lacks reproducible evidence packaging.

## Addendum 2026-06-12: branch movements supersede parts of this audit

A re-fetch of `../tpu-2026` shows two changes since the table above was written:

1. `origin/fred` now points at `a93ea9f` ("hard data + runs + evals"), not `57c6409`. It adds `scripts/mine_hard_examples.py`, `run_r7_grpo_k2_hardmedium.sh`, `run_r8_grpo_k8_hardmedium.sh`, `TRAIN_MANIFEST` support in `config.py`/`data.py`/`train.py`, and Fred's agents notes. This resolves risk 2 for the mining CODE; the JSONL manifests themselves are still only on Fred's VM and remain a gap.
2. A new branch `origin/harvey-grpo-k8-rerun` exists at `d4e0224`, based on `deterministic-platform`. Its notes confirm: the R6 RLOO K=8/K=2 pair launched from non-deterministic `harvey` @ `8a0f7f2` (as suspected above), and deterministic R7 RLOO reruns were launched 2026-06-11 (K=2 `R7-rloo-k2-det-harvey-full-s0-20260611_102009` from `71aab87` on Harvey's VM; K=8 `R7-rloo-k8-det-harvey-full-s0-20260611_105132` from `e3d69a1` on the shared VM), both with `run_metadata.json`, `EVAL_SEED=0`, pinned `MODEL_REVISION`.

Treat Harvey items as PENDING VERIFICATION, not missing: R6 lacks evals/metadata, R7 is in flight. Fred's notes also document that the previously suspicious R7 hard-medium K=2 run collapsed (empty completions from ~step 518; W&B final eval display unreliable, TensorBoard is source of truth) and that R8 hard-medium K=8 has a trained final eval (30/64 exact at step 3452, CSV on Fred's VM); the two `best_greedy.csv` files are byte-identical base `--no-restore` evals and must not be reported as trained results.

The concrete asks per teammate are in `../tpu-2026/agents/team_actions_fred_harvey_20260612.md`.
