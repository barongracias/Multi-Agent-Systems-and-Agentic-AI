# Evidence: Fred Experiments, 2026-06-12

## Summary

Local evidence shows completed hard-medium GRPO runs R7 (K=2) and R8 (K=8), a completed hard-question mining pass, and an R9 two-stage RLOO K=8 run attempt. R8 has a report-usable final-checkpoint greedy eval on the shared 64-prompt manifest. R7 is usable only as a documented negative/collapse run unless a trained-checkpoint eval is added. R9 has usable stage-1 evidence at step 500, but the visible stage-2 attempt failed before training with a TFDS/protobuf cache error.

W&B was not queried directly in this audit. URLs below are taken from local logs and notes.

## Git State

- repo path: `/home/fredlawrence/tpu-2026`
- current branch: `fred`
- current HEAD: `a93ea9f387b8c5083607263daf157929482c50cb` (`hard data + runs + evals`)
- status: dirty. Modified: `experiments/README.md`, `scripts/config.py`, `scripts/rewards.py`, `scripts/train.py`. Untracked evidence/run-note files include this audit prompt, hard-medium evidence, R7/R8/R9 notes, and R9 launcher scripts.
- fetch: `git fetch --all --prune` was run after approval because `.git/FETCH_HEAD` is read-only in the sandbox. It updated `origin/harvey-grpo-k8-rerun` to `f3da2c8`.
- relevant branches: `fred`, `main`, `baron`, `origin/fred`, `origin/deterministic-platform`, `origin/coursework`, `origin/baron`, `origin/baron_k8`, `origin/harvey`, `origin/harvey-grpo-k8-rerun`, `origin/main`.
- relevant commits: `a93ea9f` current Fred evidence/code notes; `57c6409` deterministic-platform launch base for R7/R8/mining; `f3da2c8` latest Harvey rerun artifacts; `7ab0f1e` Baron branch; `8a0f7f2` Harvey branch.

## Experiment Register

| Run | Branch | Commit | Estimator | K | Seed | Steps | Status | Best exact | Final exact | W&B | Artefacts usable? |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | ---: | ---: | --- | --- |
| hard_mining_base_gsm8k_train_20260609_220117 | fred | 57c6409 | base probe | n/a | 0 | n/a | complete | n/a | n/a | none found locally | yes, for manifest provenance |
| R7-grpo-k2-hardmedium-20260610_102859 | fred | 57c6409 | GRPO | 2 | 0 | 3452 | complete; collapsed late | n/a | not evaluated as trained ckpt | 3v8bx0iz | partial; not report-ready for accuracy |
| R8-grpo-k8-hardmedium-20260610_131135 | fred | 57c6409 | GRPO | 8 | 0 | 3452 | complete | 46.88 | 46.88 | xnn69ylg | yes, with caveats |
| R9-rloo-k8-format-answer-full-20260612_131553 | fred | a93ea9f | RLOO | 8 | 0 | 500 stage 1; 3364 planned | stage 1 complete; stage 2 failed locally | 46.88 at stage 1 | n/a | 2f7wikq5, 7f9y4kyh | stage 1 only |

## Run Details

### hard_mining_base_gsm8k_train_20260609_220117

Identity/config/runtime:
- Run root: `/home/fredlawrence/tpu-runs/part-i/hard_mining_base_gsm8k_train_20260609_220117`
- Repo evidence: `experiments/evidence/hard_mining_base_gsm8k_train_20260609_220117/`
- Created: `2026-06-09T22:01:17.746597+00:00`
- Branch/commit: `fred`, `57c6409add0d81bbdb32ca7f4b3e176b4e044068`
- Dirty at launch: yes. Metadata records modified `agents/context.md`, `agents/report_notes.md`, `experiments/manifests/experiment_contract.md`, and untracked `scripts/mine_hard_examples.py`.
- Command: `/home/fredlawrence/venvs/tunix/bin/python scripts/mine_hard_examples.py`
- Platform: personal `federico-tpu` VM per user statement; exact TPU type/zone not found locally.

Artefacts/metrics:
- Metadata: `experiments/evidence/hard_mining_base_gsm8k_train_20260609_220117/run_metadata.json`
- Summary: `experiments/evidence/hard_mining_base_gsm8k_train_20260609_220117/summary.md`
- Local outputs: `all_examples.csv`, `all_examples.jsonl`, `easy_examples.jsonl`, `medium_examples.jsonl`, `hard_examples.jsonl`, and per-example completions under the run root.
- Processed 7,473 GSM8K train examples: 3,637 easy, 1,990 medium, 1,846 hard, 0 skipped.
- Training manifest: `experiments/evidence/manifests/gsm8k_train_base_hard_medium.jsonl`, 3,836 rows.
- Eval manifest: `experiments/evidence/manifests/gsm8k_test_seed0_n64.jsonl`, 64 rows.

Caveats:
- W&B is not applicable/not found locally for this inference-only mining pass.
- The mining script itself was untracked at launch, but its current copy is present in the repo.

### R7-grpo-k2-hardmedium-20260610_102859

Identity/config/runtime:
- Nickname/run id: `R7-grpo-k2-hardmedium-20260610_102859`
- W&B: `https://wandb.ai/barongracias-university-of-cambridge/agentic-ai-coursework/runs/3v8bx0iz`
- Run root: `/home/fredlawrence/tpu-runs/part-i/R7-grpo-k2-hardmedium-20260610_102859`
- Branch/commit: `fred`, `57c6409add0d81bbdb32ca7f4b3e176b4e044068`
- Dirty launch status: not recorded in this run metadata; user states most runs launched from a dirty worktree.
- Launch timestamp: `2026-06-10T10:29:04.818488Z` in `ckpts/run_metadata.json`
- Estimator/K/seed: `ADV_ESTIMATOR=grpo`, `NUM_GENERATIONS=2`, `RUN_SEED=0`, `EVAL_SEED=0`
- Steps/checkpointing: `max_steps=3452`, `SAVE_INTERVAL_STEPS=250`, `MAX_TO_KEEP=20`
- Data: `DATA_SOURCE=manifest`; train manifest `/home/fredlawrence/tpu-runs/part-i/manifests/gsm8k_train_base_hard_medium.jsonl`
- Eval manifest: metadata has empty `eval_manifest`; later notes point to shared `/home/fredlawrence/tpu-runs/part-i/manifests/gsm8k_test_seed0_n64.jsonl`
- Platform: personal `federico-tpu` VM per user statement; exact TPU type/zone not found locally.

Artefacts:
- Metadata: `experiments/evidence/R7-grpo-k2-hardmedium-20260610_102859/run_metadata.json`
- Training log: `/home/fredlawrence/tpu-runs/part-i/R7-grpo-k2-hardmedium-20260610_102859/logs/train.log`
- TensorBoard event: `/home/fredlawrence/tpu-runs/part-i/R7-grpo-k2-hardmedium-20260610_102859/tensorboard/events.out.tfevents.1781087357.t1v-n-b6cf1858-w-0`
- Checkpoints retained under `ckpts/actor`: `1`, `250`, `500`, `750`, `1000`, `1250`, `1500`, `1750`, `2000`, `2250`, `2500`, `2750`, `3000`, `3250`, `3452`.
- Eval CSV copied to repo: `experiments/evidence/R7-grpo-k2-hardmedium-20260610_102859/r7_best_greedy.csv`

Metrics:
- `r7_best_greedy.csv`: exact `31/64` (48.44%), partial `31/64` (48.44%), format `1/64` (1.56%), empty `0/64`, restored step empty.
- Restore was not confirmed for this CSV: `requested_ckpt_dir=/tmp/content/ckpts/`, `resolved_ckpt_dir=/tmp/content/ckpts/`, `restored_step` empty.
- No trained R7 checkpoint eval was found locally.

Caveats:
- Treat `r7_best_greedy.csv` as a base-reference/mixup artefact, not a trained R7 result.
- Training log ends with `Training finished`, but late log samples include empty responses; local notes describe collapse from around step 518.
- W&B warnings show repeated out-of-order step logging (`step 0` less than current step `3452`), so TensorBoard should be preferred for scalar curves.
- Report status: usable as a negative/collapse run only after TensorBoard scalar export and at least a trained salvage checkpoint eval such as step 250.

### R8-grpo-k8-hardmedium-20260610_131135

Identity/config/runtime:
- Nickname/run id: `R8-grpo-k8-hardmedium-20260610_131135`
- W&B: `https://wandb.ai/barongracias-university-of-cambridge/agentic-ai-coursework/runs/xnn69ylg`
- Run root: `/home/fredlawrence/tpu-runs/part-i/R8-grpo-k8-hardmedium-20260610_131135`
- Branch/commit: `fred`, `57c6409add0d81bbdb32ca7f4b3e176b4e044068`
- Dirty launch status: not recorded in this run metadata; user states most runs launched from a dirty worktree.
- Launch timestamp: `2026-06-10T13:11:40.249392Z` in `ckpts/run_metadata.json`
- Estimator/K/seed: `ADV_ESTIMATOR=grpo`, `NUM_GENERATIONS=8`, `RUN_SEED=0`, `EVAL_SEED=0`
- Steps/checkpointing: `max_steps=3452`, `SAVE_INTERVAL_STEPS=250`, `MAX_TO_KEEP=20`
- Data: `DATA_SOURCE=manifest`; train manifest `/home/fredlawrence/tpu-runs/part-i/manifests/gsm8k_train_base_hard_medium.jsonl`
- Eval manifest: final eval log confirms `/home/fredlawrence/tpu-runs/part-i/manifests/gsm8k_test_seed0_n64.jsonl`
- Platform: personal `federico-tpu` VM per user statement; exact TPU type/zone not found locally.

Artefacts:
- Metadata: `experiments/evidence/R8-grpo-k8-hardmedium-20260610_131135/run_metadata.json`
- Training log: `/home/fredlawrence/tpu-runs/part-i/R8-grpo-k8-hardmedium-20260610_131135/logs/train.log`
- Eval logs: `logs/eval_r8_step3452_greedy.log`, `logs/eval_best_greedy.log`
- TensorBoard event: `/home/fredlawrence/tpu-runs/part-i/R8-grpo-k8-hardmedium-20260610_131135/tensorboard/events.out.tfevents.1781097112.t1v-n-b6cf1858-w-0`
- Checkpoints retained under `ckpts/actor`: `1`, `250`, `500`, `750`, `1000`, `1250`, `1500`, `1750`, `2000`, `2250`, `2500`, `2750`, `3000`, `3250`, `3452`.
- Repo eval CSVs: `experiments/evidence/R8-grpo-k8-hardmedium-20260610_131135/r8_step3452_greedy.csv`, `experiments/evidence/R8-grpo-k8-hardmedium-20260610_131135/best_greedy.csv`

Metrics:
- Final trained eval, `r8_step3452_greedy.csv`: restored step `3452`; exact `30/64` (46.88%), partial `32/64` (50.00%), format `60/64` (93.75%), empty `0/64`; restore confirmed from `ckpts/actor`.
- Base/mixup eval, `best_greedy.csv`: exact `31/64` (48.44%), partial `31/64` (48.44%), format `1/64` (1.56%), empty `0/64`; `restored_step` empty, so not a trained checkpoint result.
- Base comparison on same 64-prompt eval sample exists via the mixup/base CSV.

Caveats:
- Training log ends with `Training finished`.
- W&B warnings show repeated out-of-order step logging (`step 0` less than current step `3452`), so TensorBoard should be preferred for scalar curves.
- Earlier retained checkpoint evals such as 500/1500/2500 were not found locally; this limits best-checkpoint selection.
- Report status: currently usable for the final report as a final-checkpoint hard-medium GRPO K=8 result, with the caveat that final underperforms the local base reference on exact accuracy.

### R9-rloo-k8-format-answer-full-20260612_131553

Identity/config/runtime:
- Nickname/run id: `R9-rloo-k8-format-answer-full-20260612_131553`
- W&B stage 1: `https://wandb.ai/barongracias-university-of-cambridge/agentic-ai-coursework/runs/2f7wikq5`
- W&B stage 2: `https://wandb.ai/barongracias-university-of-cambridge/agentic-ai-coursework/runs/7f9y4kyh`
- Run root: `/home/fredlawrence/tpu-runs/part-i/R9-rloo-k8-format-answer-full-20260612_131553`
- Branch/commit: `fred`, `a93ea9f387b8c5083607263daf157929482c50cb`
- Dirty launch status: launch metadata does not include `git status`; current worktree has uncommitted reward-profile and launcher changes used by this run.
- Launch commit file: `/home/fredlawrence/tpu-runs/part-i/R9-rloo-k8-format-answer-full-20260612_131553/logs/launch_commit.txt`
- Estimator/K/seed: `ADV_ESTIMATOR=rloo`, `NUM_GENERATIONS=8`, `RUN_SEED=0`, `EVAL_SEED=0`
- Stage 1: `REWARD_PROFILE=format_heavy`, `MAX_STEPS_OVERRIDE=500`
- Stage 2: `REWARD_PROFILE=answer_heavy`, planned `MAX_STEPS_OVERRIDE=3364`
- Data: `DATA_SOURCE=tfds`, `NUM_BATCHES=3738`, run-local train/test data dirs.
- Eval manifest: `/home/fredlawrence/tpu-runs/part-i/manifests/gsm8k_test_seed0_n64.jsonl`
- Platform: personal `federico-tpu` VM per user statement; exact TPU type/zone not found locally.

Artefacts:
- Launch env: `logs/launch_env.txt`
- Stage 1 metadata: `logs/run_metadata_stage1_format.json`
- Current checkpoint metadata: `ckpts/run_metadata.json`, overwritten by stage 2 attempt and records `reward_profile=answer_heavy`
- Training logs: `logs/train_stage1_format.log`, `logs/train_stage2_answer.log`
- Eval CSVs: `eval/base_greedy.csv`, `eval/stage1_step500_greedy.csv`
- Eval logs: `logs/eval_base_greedy.log`, `logs/eval_stage1_step500_greedy.log`
- Summaries: `logs/base_summary.txt`, `logs/stage1_summary.txt`
- TensorBoard event: `/home/fredlawrence/tpu-runs/part-i/R9-rloo-k8-format-answer-full-20260612_131553/tensorboard/events.out.tfevents.1781270249.t1v-n-b6cf1858-w-0`
- Checkpoints retained under `ckpts/actor`: `1`, `250`, `500`.

Metrics:
- Base eval: exact `31/64` (48.44%), partial `31/64` (48.44%), format `1/64` (1.56%), empty `0/64`, no restore.
- Stage 1 step 500 eval: restored step `500`; exact `30/64` (46.88%), partial `36/64` (56.25%), format `60/64` (93.75%), empty `0/64`; restore confirmed from `ckpts/actor`.
- Stage 1 gate passed locally (`format=93.75%`, threshold `90%`; empty `0`, max `4`).

Caveats:
- Visible stage 2 log fails before training with `AttributeError: 'google._upb._message.FieldDescriptor' object has no attribute 'label'` while constructing TFDS `gsm8k` from the run-local train data dir.
- No stage 2 checkpoint beyond step 500 and no final eval were found locally.
- A prior R9 root, `/home/fredlawrence/tpu-runs/part-i/R9-rloo-k8-format-answer-full-20260612_131040`, exists with base evidence and stage-1 log output, but the richer/continued root is `131553`.
- The sandbox process view cannot prove whether a host-side training process is still live; no live R9 process was visible inside the sandbox.
- Report status: stage 1 can support a formatting-gate claim only; it cannot support final two-stage RLOO accuracy claims yet.

## Hard-Question Mining

- Hard-question mining was used for R7 and R8.
- Method: frozen base `google/gemma-3-1b-it@dcc83ea841ab6100d6b47a070329e1ba4cf78752` on GSM8K train, one greedy completion plus 8 sampled standard completions at seeds `0..7`.
- Source baseline: base model, no LoRA checkpoint restore.
- Manifest path: `experiments/evidence/manifests/gsm8k_train_base_hard_medium.jsonl`; local source path `/home/fredlawrence/tpu-runs/part-i/manifests/gsm8k_train_base_hard_medium.jsonl`.
- Number of questions: 3,836 hard+medium train examples; shared eval manifest has 64 test prompts.
- Criteria for hard: greedy incorrect and zero correct sampled completions. Criteria for medium: greedy incorrect but at least one sampled completion correct. Easy examples were excluded.
- Branch/commit containing code: current pushed Fred branch `a93ea9f` includes `scripts/mine_hard_examples.py`; mining metadata records launch commit `57c6409` with the script untracked.
- Runs using manifest: R7 GRPO K=2 hard-medium and R8 GRPO K=8 hard-medium. The GRPO R9 hard-medium plan exists, but no completed GRPO R9 run root was found locally.

## Missing Evidence Checklist

- R7 trained-checkpoint eval CSV, especially a salvage eval at `ckpts/actor/250`.
- R7 TensorBoard scalar export or summarized collapse evidence for reward/KL/completion length.
- R8 earlier retained checkpoint evals, for example 500, 1500, and 2500, if best-checkpoint selection is needed.
- TensorBoard scalar exports for R8 and R9, or explicit event-file consumption in the plotting pipeline.
- R9 stage 2 successful training/evals, or an explicit note that the TFDS/protobuf failure ended the run.
- Exact TPU type and zone for the personal `federico-tpu` VM.
- Direct W&B runtime/status confirmation, if W&B access is needed; this audit used only local logs and notes.
- Dirty worktree status at R7/R8 launch; current metadata does not record it.

## Report-Ready Claims

- Fred produced a hard+medium GSM8K train manifest with 3,836 examples selected from 7,473 train examples using a frozen base-model probe.
- The shared held-out eval manifest contains 64 GSM8K test prompts.
- R8 GRPO K=8 hard-medium completed to step 3452 and restored successfully for final greedy eval on the shared 64-prompt manifest.
- R8 final trained checkpoint achieved exact `30/64` (46.88%), partial `32/64` (50.00%), format `60/64` (93.75%), empty `0/64`.
- The available base/reference eval on the same 64 prompts is exact `31/64` (48.44%), partial `31/64` (48.44%), format `1/64` (1.56%), empty `0/64`.
- R9 RLOO K=8 two-stage run stage 1 restored at step 500 and achieved exact `30/64` (46.88%), partial `36/64` (56.25%), format `60/64` (93.75%), empty `0/64`.

## Not Yet Report-Ready

- R7 trained accuracy or best checkpoint, because the only copied CSV is a base/mixup eval with no restored step.
- R7 collapse severity as a plotted diagnostic, until TensorBoard scalars are exported or consumed.
- Any claim that hard-medium GRPO K=2 was better/worse than K=8 on trained accuracy; R7 trained eval is missing.
- Any claim that R9 two-stage reward scheduling improves final accuracy; stage 2 failed locally and has no final eval.
- Any W&B runtime or final remote status claim; W&B was not queried directly in this audit.