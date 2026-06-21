# Multi-Agent Systems and Agentic AI Coursework

This repository is for the Multi-Agent Systems and Agentic AI practical examination. The authoritative assignment brief is `agentic_coursework.pdf`.

## Scope

- Part I: reproduce, understand, and attempt a principled improvement to the GRPO finetuning baseline for `google/gemma-3-1b-it` on GSM8K, then answer the individual GRPO theory questions.
- Part II: read, diagram, critique, and propose improvements to the frozen `cmbagent_lg` adaptive-planning implementation.

## Repository Layout

- `agentic_coursework.pdf`: assignment brief and source of truth for requirements.
- `report/`: LaTeX report source and generated PDF. Tracked for submission; only LaTeX build artefacts are ignored (see `report/.gitignore`).
- `external/`: ignored local checkouts of external sources. Current local checkouts are `tpu-2026` on `main`, `cmbagent_lg` on `adaptive-planning`, and `tunix` at the inspected git HEAD used for Tunix source references.
- `experiments/`: run metadata, runbooks, comparison notes, controlled experiment manifests, and evidence plans.
- `logs/`: training, evaluation, and W&B/TensorBoard/JSONL logs or links to accessible logs.
- `results/`: processed run artefacts, figures, and tables used by the report.
- `data/`: local data/cache notes only; avoid committing large downloaded datasets unless required.
- `part2/`: notes and diagrams for the adaptive-planning study.

## AI/LLM usage

I have used Codex (ChatGPT) and Claude Code to support me across this work, primarily in the following areas:

- Providing advice and usage support for libraries such as Tunix, JAX and `tqdm`.
- Generating boilerplate code for plotting, testing and scripting.
- Helping organise shared task lists and experiment hand-offs.
- Reviewing and auditing project structure for completeness, consistency, accuracy and best practices in software engineering.
