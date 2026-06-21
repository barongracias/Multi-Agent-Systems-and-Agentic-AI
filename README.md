# Multi-Agent Systems and Agentic AI — Coursework

Individual submission for the practical examination. The brief is `agentic_coursework.pdf`.

- **Part I** — reproduce, understand, and improve the GRPO finetuning baseline
  (`gemma-3-1b-it` on GSM8K), plus the individual theory questions.
- **Part II** — diagram and critique the frozen `cmbagent_lg` adaptive-planning branch.

## Layout

- `report/` — LaTeX source and the submitted `main.pdf`.
- `results/` — per-run CSVs (accuracy, bootstrap CIs, training scalars) used by the report.
- `experiments/` — run metadata, with the consolidated cross-team provenance in `team_evidence/`.
- `logs/wandb/` — links to the W&B runs.

Part I training code, full training/evaluation logs, and per-prompt evaluations live on the
`tpu-2026` branch of this repository, linked from the report.

## AI assistance

I used ChatGPT (Codex) and Claude Code for library and usage help, plotting and scripting
boilerplate, and reviewing project structure. I remain responsible for all submitted work.
