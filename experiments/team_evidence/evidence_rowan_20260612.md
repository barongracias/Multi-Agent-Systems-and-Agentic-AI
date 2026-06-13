# Evidence: Rowan d'Auria Experiments, 2026-06-12

> Scope: audit of the five W&B run ids supplied for this pass —
> `dvsaxxyh`, `kosfzg6t`, `x4j7yhdp`, `xqbl406c`, `smuzmoal`.
> Inspect-only. Nothing was trained, evaluated, committed, pushed, or deleted.
> W&B **was** queried (read-only) via `wandb_scripts/check_wandb.py`
> (entity/project `felsomoye-university-of-cambridge/tunix`).

## Provenance statement (from memory, then verified)

Stated before inspecting files, then checked against git/W&B/run records:

| Claim (from memory) | Verdict | Evidence |
|---|---|---|
| Work was done on the `n-generations-{4,8,16}` and `reward-reweight` branches | **Confirmed** | `git branch --contains` on each run's commit |
| W&B entity/project = `felsomoye-university-of-cambridge/tunix` | **Confirmed** | every run URL + `check_wandb.py` default |
| Owner = Rowan (`rowandauria1@gmail.com`) | **Confirmed** | commit author on reward-reweight record; `CKPT_DIR=/home/ext_rowandauria1_gmail_com/...` in smuzmoal config |
| All five runs are seed 42 | **Confirmed for smuzmoal** (config `SEED:42`); **inferred** for the other four (default `config.SEED=42`, no per-run config logged) | `scripts/config.py:23`, smuzmoal W&B config |
| The k=8 "accident" run reproduced the K=8 baseline run | **Confirmed** — byte-identical W&B summaries | see `dvsaxxyh`/`kosfzg6t` below |
| k=4 (`x4j7yhdp`) was launched from a different VM/home (`/home/rowandauria/tpu-2026-fork`) | **Provenance-uncertain** — W&B training entry-point path differs from the others (`/home/ext_rowandauria1_gmail_com/...`); not reconcilable from local evidence | `runs/2026-06-10_k_4_seed42_completed/command.txt` |
| Two runs are unrecorded locally (`dvsaxxyh`, `kosfzg6t`) | **Confirmed** — no run folder, no eval CSV, run ids absent from every branch | `git grep` across all branches |

## Summary

Five runs, all GRPO on `google/gemma-3-1b-it` / GSM8K, seed 42, varying the GRPO
group size **K = NUM_GENERATIONS** (and, for the last, the reward design):

- **`dvsaxxyh`** "Baseline with K = 8" — FINISHED. K=8 reference run. No local
  record/eval/checkpoints. W&B summary is **byte-identical** to `kosfzg6t`.
- **`kosfzg6t`** "k=8 (was meant to be 16 — accident)" — FINISHED. Intended K=16
  but ran with the K=8 config; being deterministic (seed 42, same commit) it
  reproduced `dvsaxxyh` exactly. No local record/eval/checkpoints.
- **`x4j7yhdp`** "k=4 (fixed i think)" — FINISHED, but **checkpoint dir was
  deleted → no eval possible**. Recorded under `runs/2026-06-10_k_4_seed42_completed`.
- **`xqbl406c`** "k=16 (fixed i think)" — **FAILED (OOM, ~step 2991)**. The
  step-2500 intermediate checkpoint was evaluated: **exact 56.25%**.
  Recorded under `runs/2026-06-10_k_16_run1_seed42_failed`.
- **`smuzmoal`** "k=16 updated reward" — FINISHED. Despite the name this is
  **K=8 with the re-weighted reward** (config `NUM_GENERATIONS:8`, 4950 steps).
  Checkpoints 3500/4000/4500/4950 preserved locally; **eval not yet run**.
  Record on branch `reward-reweight` (`runs/2026-06-11_k_8_reweighted_reward_seed42_completed`).

**Currently usable for report claims:** only **`xqbl406c`** (one evaluated
checkpoint, exact 56.25%, restore confirmed) — and only with the caveat that its
own base-model comparison on the same sample is missing. Everything else is
either un-evaluated, has lost its checkpoints, or has unconfirmed accuracy
attribution.

## Git State

- repo path: `/home/ext_rowandauria1_gmail_com/tpu-2026`
- current branch: `n-generations-8`
- current HEAD: `a88734519afc77ad1ca05f2b67a2007536752768` ("upload figs and data")
- status: dirty — ` M scripts/chat.py`; untracked `.claude/`,
  `analysis/plot_baseline_from_wandb.py`, `docs/rowan/I1_baseline_report.md`,
  `docs/rowan/collation-prompt.md`. (No run launched from current HEAD; this is
  the audit worktree.)
- relevant branches: `n-generations-4`, `n-generations-8`, `n-generations-16`,
  `n-generations-8-rerun` (remote), `reward-reweight`, plus `baseline-fls`.
- relevant commits:
  - `1db3d25` `Merge branch 'main' into n-generations-4` → **x4j7yhdp** launch commit
  - `17c90d5` `set NUM_GENERATIONS = 16` (n-generations-16) → **xqbl406c** launch commit
  - `24583db` `increase number of batches to 5500` (reward-reweight) → **smuzmoal** launch commit
  - `37847c1` `new reward structure and k=8` (reward-reweight) → reward change behind smuzmoal
  - **dvsaxxyh / kosfzg6t**: launch commit not captured locally (no run record); config not logged to W&B.

## Experiment Register

| Run | Branch | Commit | Estimator | K | Seed | Steps | Status | Best exact | Final exact | W&B | Artefacts usable? |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | ---: | ---: | --- | --- |
| dvsaxxyh "Baseline K=8" | n-generations-8 (inferred) | not captured | GRPO | 8 | 42 (inferred) | ~3364 | finished | n/a (no eval) | n/a | [link](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/dvsaxxyh) | No — no eval, no local ckpt |
| kosfzg6t "k=8 accident" | intended n-gen-16, ran K=8 | not captured | GRPO | 8 | 42 (inferred) | ~3364 | finished | n/a (no eval) | n/a | [link](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/kosfzg6t) | No — duplicate of dvsaxxyh; no eval |
| x4j7yhdp "k=4" | n-generations-4 | 1db3d25 | GRPO | 4 | 42 (inferred) | 3364 | finished | n/a (ckpt deleted) | n/a | [link](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/x4j7yhdp) | No — checkpoint deleted |
| xqbl406c "k=16" | n-generations-16 | 17c90d5 | GRPO | 16 | 42 (inferred) | 2991 (OOM) | **failed** | **56.25%** (step 2500) | n/a (no final ckpt) | [link](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/xqbl406c) | Partial — 1 evaluated intermediate ckpt |
| smuzmoal "k=16 updated reward" (actually K=8) | reward-reweight | 24583db | GRPO | 8 | 42 | 4950 | finished | pending (no eval yet) | pending | [link](https://wandb.ai/felsomoye-university-of-cambridge/tunix/runs/smuzmoal) | Pending — ckpts local, eval not run |

*Steps for dvsaxxyh/kosfzg6t inferred from `MAX_STEPS=3364` of the default K=2/K=8
schedule and matching `_runtime`; not directly read from a per-run record.*

## Run Details

### dvsaxxyh — "Baseline with K = 8"
**Identity.** id `dvsaxxyh`; owner Rowan; entity/project `felsomoye-university-of-cambridge/tunix`; branch `n-generations-8` (inferred — K=8 is that branch's variable); commit **not captured** (no run record, no W&B config); W&B URL above; **no local run root**; created **2026-06-09T11:08:43Z**, heartbeat 2026-06-09T18:33:28Z.
**Configuration.** Estimator GRPO; **K (NUM_GENERATIONS) = 8** (per run name; config not logged); seed 42 (inferred default); other hyperparameters not logged for this run. Dataset GSM8K/TFDS (default). No reward changes. Greedy eval preset is the team default.
**Runtime/platform.** v6e-1 (team standard; not explicitly logged); W&B `_runtime` = **26 684 s ≈ 7 h 24 m**; **completed** (state FINISHED).
**Artefacts.** None local: no `run_metadata.json`, no training log, no eval CSV, no checkpoint dir under `~/checkpoints/`. Only the W&B run summary.
**Metrics.** No `evaluate.py` accuracy recorded (evaluate.py does not log to W&B). W&B final-eval scalars: `rewards/eval/mean=1.9082`, `rewards/eval/score/mean=7.6328`, `rewards/eval/match_format_exactly=2.8516`, `rewards/eval/check_answer=1.5283`, `actor/eval/kl=0.1064`. Checkpoint restore: n/a (no ckpt). Base comparison on same sample: not present.
**Caveats.** **W&B summary is byte-identical to `kosfzg6t`** (same KL/loss/all reward components). These same eval-reward values (1.908 / 7.633) also match the G=8 rerun **`4i8lcitv`** (`runs/2026-06-10_n-generations-8-rerun`), whose **step-3364 checkpoint evaluated to exact 59.38% / format 95.31%** (base 48.44%). This is strong evidence the three are the same deterministic K=8 policy, **but accuracy cannot be formally attributed to `dvsaxxyh`** without a same-checkpoint eval — mark **provenance-uncertain**. **Not usable now**; could become a report-ready K=8 point if a checkpoint is recovered and evaluated, or if the link to `4i8lcitv` is formally accepted.

### kosfzg6t — "k=8 (was meant to be 16 — accident)"
**Identity.** id `kosfzg6t`; owner Rowan; same entity/project; **intended** K=16 but ran with the K=8 config; commit not captured; created **2026-06-09T21:06:25Z**, heartbeat 2026-06-10T04:31:04Z; no local run root.
**Configuration.** GRPO; **effective K = 8** (the K=16 change was not applied); seed 42 (inferred); config not logged.
**Runtime/platform.** `_runtime` = **26 678 s ≈ 7 h 24 m**; **completed** (FINISHED).
**Artefacts.** None local; W&B summary only.
**Metrics.** Identical to `dvsaxxyh` (KL 0.1064, eval reward 1.9082, eval score 7.6328, format-exact 2.8516, …).
**Caveats.** This run is the **clearest determinism check in the set**: a "should-have-been-K=16" launch that, because the config edit didn't take, reproduced `dvsaxxyh` to the bit (seed 42, identical code → identical metrics). Useful as a *reproducibility* note, **not** as an independent data point. No eval, no checkpoints. **Not usable** as a separate result.

### x4j7yhdp — "k=4 (fixed i think)"
**Identity.** id `x4j7yhdp`; owner Rowan; branch `n-generations-4`; commit **`1db3d253...`** (`git_commit.txt`); W&B URL above; local run root `runs/2026-06-10_k_4_seed42_completed/`; created **2026-06-10T08:35:08Z**, end **15:12:55Z**.
**Configuration.** GRPO; **K = 4**; seed 42 (inferred); save interval 500, max-to-keep 4 (team default); GSM8K/TFDS; no reward changes; greedy eval preset.
**Runtime/platform.** Wall-clock **6 h 37 m 47 s**; final step **3364**; **completed** (FINISHED). Training entry point recorded as **`/home/rowandauria/tpu-2026-fork/scripts/train.py`** — a *different* home/path from the other runs (`/home/ext_rowandauria1_gmail_com/...`), so this run may have been launched on a different VM/account — **provenance-uncertain**.
**Artefacts.** Run record present (`command.txt`, `completion_summary.txt`, `git_commit.txt`, `status.txt`, times). **No checkpoint** — `NOTE.md`: *"checkpoint dir was accidentally deleted, so cannot re-run eval on this model."* No eval CSV/log; `eval_summary.txt` = CANNOT_RETRIEVE. No W&B config (config-logging feature post-dates this run).
**Metrics.** W&B final scalars: `rewards/eval/mean=1.6166`, `rewards/eval/score/mean=6.4664`, `match_format_exactly=2.4626`, `check_answer=1.1335`, `actor/eval/kl=0.2958`. **No accuracy** (no eval; checkpoint gone). Restore: impossible. Base comparison: none.
**Caveats.** Lost checkpoint = **terminal** for this run's accuracy claim. The K=4 eval-reward (1.617) is lower than the K=8 eval-reward (1.908), a directional hint only. **Not usable** beyond the training-reward curve.

### xqbl406c — "k=16 (fixed i think)"
**Identity.** id `xqbl406c`; owner Rowan; branch `n-generations-16`; commit **`17c90d5...`** (`set NUM_GENERATIONS = 16`); W&B URL above; local run root `runs/2026-06-10_k_16_run1_seed42_failed/`; created **2026-06-10T08:39:32Z**, end **16:41:34Z**.
**Configuration.** GRPO; **K = 16**; seed 42 (inferred); save interval **500**, max-to-keep **4**; GSM8K/TFDS; no reward change; **greedy** eval preset. Checkpoint dir `/tmp/tunix-n-gen-16_10-06/ckpts/` (a partial copy survives at `~/checkpoints/tunix-n-gen-16_10-06/` with steps 1000/1500/2000).
**Runtime/platform.** Wall-clock **8 h 02 m 02 s**; final step **2991**; **FAILED — out of memory** between steps 2.5k–3k (`NOTE.md`: re-launches never passed ~3k, so no final checkpoint exists).
**Artefacts.** Full failed-run record incl. `eval_summary.txt`, `lora_eval.log`, `training_curves.txt`, `completion_summary.txt`, `failure` notes. Evaluated checkpoint: **`/tmp/tunix-n-gen-16_10-06/ckpts/actor/2500`** (intermediate, step 2500). No W&B config logged.
**Metrics (step 2500, greedy, 64 examples).** **correct = 36/64 → exact 56.25%, partial 59.38%, format 92.19%.** **Checkpoint restore confirmed** (eval ran from the restored step-2500 ckpt). **Base comparison on the same sample is MISSING** (`eval_summary.txt` base section = CANNOT_RETRIEVE). W&B final-eval scalars (last logged ≈ step 2991): `rewards/eval/mean=1.9490`, `score/mean=7.7961`, `actor/eval/kl=0.1956`.
**Caveats.** Run is `failed`; the *final* checkpoint never existed, so the report can only cite the **step-2500 intermediate**. Missing same-sample base eval weakens any "K=16 vs base" claim. The locally-surviving checkpoints (1000/1500/2000) do **not** include the evaluated 2500 (that was in `/tmp`, likely gone). **Usable now** for a single "K=16 @ step 2500 = 56.25% exact" data point, with the base-comparison caveat.

### smuzmoal — "k=16 updated reward" (actually K=8 + re-weighted reward)
**Identity.** id `smuzmoal`; owner Rowan; branch `reward-reweight`; record commit **`24583db`** (`increase number of batches to 5500`); reward change in **`37847c1`** (`new reward structure and k=8`); W&B URL above; local record `runs/2026-06-11_k_8_reweighted_reward_seed42_completed/` (on `reward-reweight`, not on `main`); created **2026-06-11T14:32:20Z**, end **21:40:41Z**.
**Configuration (logged to W&B — the only run with full config).** GRPO; **NUM_GENERATIONS = 8** (name "k=16" is a misnomer; same misnomer in `CKPT_DIR=.../11-06_rowan-k-16-reweighted-reward`); **SEED = 42**; `MAX_STEPS = 4950`, `NUM_BATCHES = 5500`, `SAVE_INTERVAL_STEPS = 500`, `MAX_TO_KEEP = 4`; `BETA = 0.08`; `LEARNING_RATE = 3e-6`; `RANK = ALPHA = 64`; `TEMPERATURE = 0.9`; `MAX_GRAD_NORM = 0.1`; `DATA_SOURCE = tfds`, `MODEL_ID = google/gemma-3-1b-it`. **Reward change**: re-weighted reward (motivation in `docs/rowan/reward-hacking-format-vs-accuracy.md` on the same branch — densify `check_answer`, stop over-paying format). The W&B reward decomposition reflects this (`rewards/eval/check_answer=3.350`, `match_format_exactly=0.463`, scale now /6.5 not /10).
**Runtime/platform.** Wall-clock **7 h 08 m 21 s**; final step **4950**; **completed** (FINISHED). Tensorboard dir under the checkpoint root.
**Artefacts.** **Checkpoints present locally**: `~/checkpoints/11-06_rowan-k-16-reweighted-reward/ckpts/actor/{3500,4000,4500,4950}` (max-to-keep 4). W&B history exported: `wandb_scripts/data/wandb_smuzmoal_{history.csv,summary.json,config.json,metadata.json}`. Run record exists but **`eval_summary.txt`, `base_eval.log`, `lora_eval.log` = CANNOT_RETRIEVE** — eval has not been run.
**Metrics.** **No accuracy yet.** W&B final-eval reward scalars only (new reward scale): `rewards/eval/score/mean=4.596` (max 6.5), `check_answer=3.350`, `match_format_exactly=0.463`, `actor/eval/kl=0.1800`. Restore: not yet attempted. Base comparison: none yet.
**Caveats.** Best-positioned run for a *new* result: it both completed and **retains evaluable checkpoints**, so accuracy is recoverable by running `scripts/evaluate.py` on steps 3500–4950 + the base wrapper (same 64-example greedy protocol). Until then it is **report-ready later, not now**. Cross-run reward numbers are **not comparable** to the other four because the reward function changed.

## Hard-Question Mining

**Not used by any of these five runs.** None reference a hard-question manifest;
no `manifests/` directory exists; configs show standard GSM8K/TFDS with the
default 90/10 split and first-64-batch eval. (Hard-mining-adjacent work in the
fork — `origin/reward-length-*`, `origin/analysis-bk` degenerate-group
diagnostic — is other team members' and outside this audit's run set.)

- mining method: n/a
- source baseline: n/a
- manifest path: none
- number of questions: n/a
- criteria for "hard": n/a
- branch/commit containing code: n/a
- runs using the manifest: none of the five

## Missing Evidence Checklist

1. **dvsaxxyh / kosfzg6t**: launch commit hash, per-run config, and any
   checkpoint. No run-record folder exists for either — create one, or confirm
   they are superseded by the recorded G=8 rerun `4i8lcitv`.
2. **dvsaxxyh / kosfzg6t accuracy**: an `evaluate.py` run on a restored
   checkpoint (none present locally) — or a formal decision to attribute
   `4i8lcitv`'s 59.38% to them on determinism grounds.
3. **x4j7yhdp (K=4)**: checkpoint is deleted → accuracy is **unrecoverable**
   unless the run is repeated. Record this as a permanent gap.
4. **xqbl406c (K=16)**: same-sample **base-model** eval at step 2500; confirm
   whether the evaluated `/tmp/.../actor/2500` checkpoint still exists anywhere
   (local copy only has 1000/1500/2000).
5. **smuzmoal (K=8 re-weighted)**: run `evaluate.py` on the retained
   checkpoints (3500/4000/4500/4950) + base wrapper; populate `eval_summary.txt`,
   `base_eval.log`, `lora_eval.log`.
6. **All five**: TPU type/zone, raw training logs, and exit codes are
   `CANNOT_RETRIEVE` from W&B; capture from the VM if still available.
7. **x4j7yhdp host**: reconcile the `/home/rowandauria/tpu-2026-fork` training
   path vs. the `ext_rowandauria1_gmail_com` host used elsewhere.

## Report-Ready Claims

- **K=16 (`xqbl406c`), step-2500 intermediate checkpoint, greedy 64-example
  GSM8K eval: exact 56.25%, partial 59.38%, format 92.19% (36/64); restore
  confirmed.** (Caveat: run failed OOM before a final checkpoint; no same-sample
  base eval recorded.) — `runs/2026-06-10_k_16_run1_seed42_failed/eval_summary.txt`
- **`kosfzg6t` reproduces `dvsaxxyh` bit-for-bit**, demonstrating deterministic
  GRPO under seed 42 (an "intended-K=16" launch that ran the K=8 config). Usable
  as a reproducibility statement, not as a result.
- **smuzmoal training completed (4950 steps, K=8, re-weighted reward) with
  checkpoints retained** — provenance/runtime/config are fully documented; only
  the eval is outstanding.

## Not Yet Report-Ready

- **K=8 accuracy (`dvsaxxyh`/`kosfzg6t`)**: very likely ≈ **59.38% exact** by
  identity with the G=8 rerun `4i8lcitv`, but **not formally evaluated for these
  ids** — needs a same-checkpoint eval or an accepted determinism argument.
- **K=4 accuracy (`x4j7yhdp`)**: promising training run but **checkpoint deleted**
  → blocked.
- **Re-weighted-reward effect (`smuzmoal`)**: the central improvement hypothesis
  (densify correctness, cap format) — needs the checkpoint sweep evaluated before
  any "fixed reward hacking" claim.
- **K-sweep trend (K=4 vs 8 vs 16)**: W&B eval-*reward* hints K=8 ≳ K=16 ≳ K=4,
  but accuracy is missing for K=4 and K=8 and only one intermediate point exists
  for K=16 — not yet a defensible curve.

---

**File created:** `agents/evidence_rowan_dauria_20260612.md`

**Top missing artefacts:**
1. `evaluate.py` accuracy for **smuzmoal** (checkpoints exist — fully recoverable).
2. Same-sample **base** eval + confirmation the step-2500 checkpoint survives for **xqbl406c**.
3. Run-record + checkpoint (or formal `4i8lcitv` attribution) to give **dvsaxxyh/kosfzg6t** a real accuracy number.
4. Acknowledgement that **x4j7yhdp (K=4)** accuracy is unrecoverable (checkpoint deleted).

**Can these runs support final-report claims now?** Only **one**: `xqbl406c`'s
step-2500 K=16 result (exact 56.25%, restore confirmed), and only with its
base-comparison caveat. `smuzmoal` is the strongest *near-term* prospect — it
just needs an eval pass on its retained checkpoints. The K=8 baseline accuracy is
effectively in hand via the determinism link to `4i8lcitv` (59.38%) but is not
yet formally attributable to these run ids.