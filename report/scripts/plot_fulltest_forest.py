#!/usr/bin/env python3
"""Build the Part I full-test paired-delta forest plot."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = ROOT / "results" / "part1_full_test_results_20260615.csv"
OUT_PATH = ROOT / "report" / "figures" / "i3_fulltest_delta_forest.png"


def short_label(row: dict[str, str]) -> str:
    run = row["run"]
    method = row["method"]
    k = row["k"]
    step = row["selected_step"]

    if run.startswith("R-baseline-grpo-k2"):
        return f"GRPO K=2 Harvey step {step}"
    if run.startswith("R7-rloo-k2"):
        return f"RLOO K=2 Harvey step {step}"
    if run.startswith("H-grpo-k4"):
        return f"GRPO K=4 Harvey step {step}"
    if run.startswith("R5-grpo-k8"):
        return f"GRPO K=8 Baron step {step}"
    if run.startswith("R7-rloo-k8"):
        return f"RLOO K=8 Harvey step {step}"
    if run.startswith("B-grpo-k8-rewardrebalance"):
        return f"Reward reweight K=8 Baron step {step}"
    if run.startswith("H-grpo-k16"):
        return f"GRPO K=16 Harvey capped step {step}"
    return f"{method} K={k} step {step}"


def row_colour(method: str) -> str:
    if method == "RLOO":
        return "#0072B2"
    if method == "GRPO-reweight":
        return "#CC79A7"
    return "#D55E00"


def row_marker(row: dict[str, str]) -> str:
    if row["run"].startswith("H-grpo-k16"):
        return "^"
    if row["selected_step"] == "3364":
        return "s"
    return "o"


def main() -> None:
    with CSV_PATH.open(newline="") as handle:
        rows = [row for row in csv.DictReader(handle) if row["run"] != "base"]

    rows.reverse()
    labels = [short_label(row) for row in rows]
    y = list(range(len(rows)))
    delta = [float(row["paired_delta_pp"]) for row in rows]
    lo = [float(row["delta_ci_lo_pp"]) for row in rows]
    hi = [float(row["delta_ci_hi_pp"]) for row in rows]
    left_err = [d - low for d, low in zip(delta, lo)]
    right_err = [high - d for d, high in zip(delta, hi)]

    fig, ax = plt.subplots(figsize=(7.25, 5.4))
    ax.axvline(0, color="#444444", linewidth=1.0, linestyle="--", zorder=0)
    ax.axvspan(-0.5, 0.5, color="#EEEEEE", alpha=0.55, zorder=-1)

    for idx, row in enumerate(rows):
        colour = row_colour(row["method"])
        ax.errorbar(
            delta[idx],
            y[idx],
            xerr=[[left_err[idx]], [right_err[idx]]],
            fmt=row_marker(row),
            markersize=5.8,
            markerfacecolor=colour,
            markeredgecolor="black",
            markeredgewidth=0.35,
            ecolor=colour,
            elinewidth=1.4,
            capsize=3,
            zorder=2,
        )
        ax.text(
            13.2,
            y[idx],
            f"{row['exact_n']}/{row['denominator']}",
            va="center",
            ha="left",
            fontsize=7.8,
            color="#222222",
        )

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.2)
    ax.set_xlabel("Paired delta vs base (percentage points, 95% bootstrap CI)")
    ax.set_xlim(-48, 22.0)
    ax.set_ylim(-0.7, len(rows) - 0.3)
    ax.grid(axis="x", color="#DDDDDD", linewidth=0.8)
    ax.set_title("Full-test paired deltas on the fixed GSM8K manifest", fontsize=11)

    legend = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#D55E00",
               markeredgecolor="black", markersize=6, label="GRPO / selected or early"),
        Line2D([0], [0], marker="s", color="w", markerfacecolor="#D55E00",
               markeredgecolor="black", markersize=6, label="Final step 3364"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#0072B2",
               markeredgecolor="black", markersize=6, label="RLOO"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#CC79A7",
               markeredgecolor="black", markersize=6, label="Reward reweight"),
        Line2D([0], [0], marker="^", color="w", markerfacecolor="#D55E00",
               markeredgecolor="black", markersize=6, label="Last-good capped"),
    ]
    ax.legend(handles=legend, loc="lower left", fontsize=7.4, frameon=True)
    fig.tight_layout()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PATH, dpi=240)
    plt.close(fig)


if __name__ == "__main__":
    main()
