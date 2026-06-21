#!/usr/bin/env python3
"""Regenerate the Part I training-curves / screening-diagnostics figure.

Reads the committed CSV sources and writes
report/figures/i3_training_curves_diagnostics.png.

Panels:
  (a) reward, 128-step rolling mean
  (b) actor KL, 128-step rolling mean
  (c) 64-prompt screening exact counts (+ R3 empty count on a second axis)
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
SCALARS = ROOT / "results" / "part1_scalar_curves_20260615.csv"
SCREEN = ROOT / "results" / "part1_screening_diagnostics_20260615.csv"
OUT = ROOT / "report" / "figures" / "i3_training_curves_diagnostics.png"

# One colour/marker per run, shared across all panels.
STYLE = {
    "R1 GRPO K=2":          dict(color="tab:blue",   marker="o"),
    "R3 RLOO K=2":          dict(color="tab:red",    marker="s"),
    "R5 GRPO K=8":          dict(color="tab:green",  marker="^"),
    "Reward rebalance K=8": dict(color="tab:purple", marker="D"),
}
ORDER = list(STYLE)

plt.rcParams.update({
    "font.size": 13,
    "axes.titlesize": 14,
    "axes.labelsize": 13,
    "legend.fontsize": 12,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
})

sc = pd.read_csv(SCALARS)
sd = pd.read_csv(SCREEN)

# Taller aspect than the original (h/w ~0.43 vs ~0.31) for legibility.
fig, (axA, axB, axC) = plt.subplots(1, 3, figsize=(13.0, 5.6))

def line_panel(ax, curve, ylabel, title):
    for lab in ORDER:
        s = sc[(sc.label == lab) & (sc.curve == curve)].sort_values("step")
        if len(s):
            ax.plot(s.step, s.rolling_mean_128, lw=1.8, **STYLE[lab])
    ax.set_xlabel("training step")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(True, alpha=0.3)

line_panel(axA, "reward", "reward", "(a) Reward, 128-step rolling mean")
line_panel(axB, "kl", "KL", "(b) Actor KL, 128-step rolling mean")

# Panel (c): exact counts, with R3 empty count on a secondary axis.
for lab in ORDER:
    s = sd[sd.series == lab].sort_values("step")
    if len(s):
        axC.plot(s.step, s.exact_n, lw=1.8, ms=7, **STYLE[lab])
axC.axhline(31, color="0.4", ls="--", lw=1.5, label="Base exact (31/64)")
axC.set_xlabel("checkpoint step")
axC.set_ylabel("exact / 64")
axC.set_ylim(0, 40)
axC.set_title("(c) Screening exact and empty counts")
axC.grid(True, alpha=0.3)

axC2 = axC.twinx()
r3 = sd[sd.series == "R3 RLOO K=2"].sort_values("step")
axC2.plot(r3.step, r3.empty_n, color="tab:red", ls=":", marker="x", ms=8, lw=1.8)
axC2.set_ylabel("R3 empty / 64")
axC2.set_ylim(0, 64)

# Shared legend across the top (run colours + base + R3 empty).
handles = [plt.Line2D([], [], lw=1.8, **STYLE[l]) for l in ORDER]
labels = list(ORDER)
handles.append(plt.Line2D([], [], color="0.4", ls="--", lw=1.5))
labels.append("Base exact (31/64)")
handles.append(plt.Line2D([], [], color="tab:red", ls=":", marker="x", lw=1.8))
labels.append("R3 empty count")
fig.legend(handles, labels, loc="upper center", ncol=3,
           frameon=False, bbox_to_anchor=(0.5, 1.02))

fig.tight_layout(rect=(0, 0, 1, 0.90))
fig.savefig(OUT, dpi=200, bbox_inches="tight")
print("wrote", OUT)
