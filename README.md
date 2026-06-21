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

## AI/LLM usage

I have used Codex (ChatGPT) and Claude Code to support me across this work, primarily in the following areas:

- Providing advice and usage support for libraries such as Tunix, JAX and `tqdm`.
- Generating boilerplate code for plotting, testing and scripting.
- Helping organise shared task lists and experiment hand-offs.
- Reviewing and auditing project structure for completeness, consistency, accuracy and best practices in software engineering.
