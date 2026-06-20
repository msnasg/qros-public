"""Public visual package for Quant Research OS (portfolio diagrams).

Self-contained: uses only rounded, narrative-level numbers hardcoded below — NO private data, NO
experiment artifacts, NO signal construction. Renders 8 publication-quality figures into this folder
as SVG + PNG with consistent styling.  Run:  python docs/assets/make_assets.py
"""
from __future__ import annotations
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent
INK = "#1b1f27"; MUTE = "#6b7280"; GRID = "#e5e7eb"
GREEN = "#1a9850"; RED = "#d73027"; AMBER = "#f0a202"; BLUE = "#2b6cb0"; PURPLE = "#6d28d9"
plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "axes.edgecolor": MUTE, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": INK, "ytick.color": INK, "axes.grid": True, "grid.color": GRID,
    "axes.spines.top": False, "axes.spines.right": False, "font.size": 11,
    "axes.titleweight": "bold", "axes.titlesize": 13,
})


def save(fig, stem):
    fig.tight_layout()
    fig.savefig(OUT / f"{stem}.png", dpi=300, bbox_inches="tight")
    fig.savefig(OUT / f"{stem}.svg", bbox_inches="tight")
    plt.close(fig); print("wrote", stem)


def research_journey_timeline():
    stages = ["Classic\nhypotheses", "Regime &\nstability", "Change-point\n& families",
              "Breakout\nfound", "Execution\nattribution", "Allocation &\nmeta-strategy",
              "Event-driven", "Execution\nreality"]
    colors = [RED, RED, AMBER, GREEN, AMBER, RED, AMBER, AMBER]
    fig, ax = plt.subplots(figsize=(13, 3.1))
    x = np.arange(len(stages))
    ax.plot(x, np.zeros_like(x), color=MUTE, lw=2, zorder=1)
    for xi, c in zip(x, colors):
        ax.scatter(xi, 0, s=480, color=c, zorder=3, edgecolor="white", linewidth=2)
    for xi, s in zip(x, stages):
        ax.text(xi, 0.17, s, ha="center", va="bottom", fontsize=9)
    ax.text(3, -0.24, "one real gross edge", ha="center", color=GREEN, fontsize=8)
    ax.text(7, -0.24, "capacity-limited, not deployable", ha="center", color=AMBER, fontsize=8)
    ax.set_ylim(-0.45, 0.55); ax.set_xlim(-0.6, len(stages) - 0.4); ax.axis("off")
    ax.set_title("Research Journey Timeline")
    save(fig, "research_journey_timeline")


def framework_evolution_map():
    nodes = {
        "Hypothesis\ntesting": (0.09, 0.82, RED), "Regime\nresearch": (0.30, 0.82, RED),
        "Stability\nresearch": (0.51, 0.82, RED), "Change-point\nresearch": (0.72, 0.82, AMBER),
        "Strategy-family\n(breakout found)": (0.88, 0.55, GREEN),
        "Execution\nattribution": (0.67, 0.55, AMBER), "Execution\nresearch": (0.46, 0.55, AMBER),
        "Capital\nallocation": (0.25, 0.55, RED), "Meta-strategy\n(un-schedulable)": (0.16, 0.28, RED),
        "Event-driven\nresearch": (0.45, 0.28, AMBER), "Execution Reality\n(capacity-limited)": (0.72, 0.28, BLUE),
    }
    fig, ax = plt.subplots(figsize=(12, 5.4))
    for txt, (x, y, c) in nodes.items():
        ax.add_patch(FancyBboxPatch((x - 0.085, y - 0.055), 0.17, 0.11, boxstyle="round,pad=0.01",
                                    fc=c, ec="white", lw=2, alpha=0.93, transform=ax.transAxes))
        ax.text(x, y, txt, ha="center", va="center", color="white", fontsize=7.6, transform=ax.transAxes)
    seq = list(nodes)
    for a, b in zip(seq, seq[1:]):
        xa, ya, _ = nodes[a]; xb, yb, _ = nodes[b]
        ax.add_patch(FancyArrowPatch((xa, ya), (xb, yb), arrowstyle="-|>", mutation_scale=14,
                                     color=MUTE, alpha=0.65, transform=ax.transAxes,
                                     connectionstyle="arc3,rad=0.1"))
    ax.axis("off"); ax.set_title("Framework Evolution Map")
    save(fig, "framework_evolution_map")


def alpha_discovery_funnel():
    rows = [("Ideas / hypotheses tested", "many classic + cross-sectional", BLUE, 1.0),
            ("Real gross edge found", "long-gamma / breakout-style", GREEN, 0.6),
            ("Net level recovered", "turnover cut + passive execution", AMBER, 0.5),
            ("Walk-forward stable (≥3/4)", "fails — only ~1/4 windows", RED, 0.26),
            ("Deployable", "none yet", RED, 0.1)]
    fig, ax = plt.subplots(figsize=(8.5, 5))
    for i, (title, sub, c, w) in enumerate(rows):
        y = len(rows) - i - 1
        ax.add_patch(FancyBboxPatch((0.5 - w / 2, y), w, 0.82, boxstyle="round,pad=0.01",
                                    fc=c, ec="white", lw=2, alpha=0.92))
        ax.text(0.5, y + 0.41, f"{title}\n{sub}", ha="center", va="center", color="white", fontsize=9)
    ax.set_xlim(0, 1); ax.set_ylim(-0.2, len(rows)); ax.axis("off")
    ax.set_title("Alpha Discovery Funnel")
    save(fig, "alpha_discovery_funnel")


def research_decision_tree():
    fig, ax = plt.subplots(figsize=(11, 5.6))
    nodes = {
        "Persistent edge?": (0.5, 0.92, AMBER), "Regimes carry it?": (0.5, 0.74, AMBER),
        "Transitions carry it?": (0.5, 0.56, AMBER), "Survives costs?": (0.5, 0.38, AMBER),
        "Passive exec + capacity?": (0.5, 0.20, AMBER),
    }
    leaves = {
        "NO → classic edges fail": (0.85, 0.92, RED), "NO → non-stationary": (0.85, 0.74, RED),
        "YES (gross) → breakout": (0.85, 0.56, GREEN), "NO (net) → cost wall": (0.85, 0.38, RED),
        "CAPACITY-LIMITED\n(WF-fragile)": (0.85, 0.20, BLUE),
    }
    for txt, (x, y, c) in {**nodes, **leaves}.items():
        ax.add_patch(FancyBboxPatch((x - 0.13, y - 0.05), 0.26, 0.10, boxstyle="round,pad=0.01",
                                    fc=c, ec="white", lw=2, alpha=0.92, transform=ax.transAxes))
        ax.text(x, y, txt, ha="center", va="center", color="white", fontsize=8, transform=ax.transAxes)
    ny = list(nodes.values())
    for i in range(len(ny) - 1):
        ax.add_patch(FancyArrowPatch((0.5, ny[i][1] - 0.05), (0.5, ny[i + 1][1] + 0.05),
                                     arrowstyle="-|>", mutation_scale=13, color=MUTE, transform=ax.transAxes))
    for (nx, lx) in zip(nodes.values(), leaves.values()):
        ax.add_patch(FancyArrowPatch((0.63, nx[1]), (0.72, lx[1]), arrowstyle="-|>",
                                     mutation_scale=12, color=MUTE, alpha=0.7, transform=ax.transAxes))
    ax.axis("off"); ax.set_title("Research Decision Tree")
    save(fig, "research_decision_tree")


def execution_cost_waterfall():
    # rounded narrative numbers: gross ~1.5 -> net ~0.2 (illustrative, before passive/turnover fixes)
    g, net = 1.5, 0.2
    seq = [("− Spread", -0.15), ("− Market impact", -0.30), ("− Turnover / fees", -0.85)]
    fig, ax = plt.subplots(figsize=(9.5, 5))
    ax.bar(0, g, 0.6, color=GREEN); ax.text(0, g + 0.03, f"{g:.1f}", ha="center", fontsize=9)
    run = g
    cols = [AMBER, RED, PURPLE]
    for i, ((lab, dv), c) in enumerate(zip(seq, cols), 1):
        ax.bar(i, dv, 0.6, bottom=run, color=c)
        ax.text(i, run + dv - 0.07, f"{dv:.2f}", ha="center", color="white", fontsize=8)
        run += dv
    ax.bar(len(seq) + 1, net, 0.6, color=BLUE); ax.text(len(seq) + 1, net + 0.03, f"{net:.1f}", ha="center", fontsize=9)
    ax.axhline(0, color=INK, lw=1)
    ax.set_xticks(range(len(seq) + 2))
    ax.set_xticklabels(["Gross\n(before cost)"] + [s[0] for s in seq] + ["Realized\nnet"])
    ax.set_ylabel("quality score (Sharpe, illustrative)")
    ax.set_title("Execution Cost Waterfall — most of the gross edge is lost to turnover")
    save(fig, "execution_cost_waterfall")


def capacity_curve():
    caps = np.array([1e4, 1e5, 1e6, 5e6, 1e7, 5e7])
    passive = [1.4, 1.4, 1.3, 0.9, 0.6, -0.8]
    aggressive = [0.8, 0.7, 0.5, 0.0, -0.3, -1.4]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(caps, passive, "-o", color=GREEN, lw=3, label="passive execution")
    ax.plot(caps, aggressive, "-o", color=RED, lw=2, label="aggressive (crossing)")
    ax.axhline(0, color=INK, lw=1)
    ax.axvline(1e7, color=MUTE, ls=":", lw=1.5)
    ax.text(1.1e7, 1.0, "capacity\nceiling", fontsize=8, color=MUTE)
    ax.set_xscale("log"); ax.set_xlabel("capital deployed (USD, log scale)")
    ax.set_ylabel("net quality score (illustrative)")
    ax.set_title("Capacity Curve — net-positive only at modest capital")
    ax.legend(frameon=False, fontsize=10)
    save(fig, "capacity_curve")


def market_structure_evolution():
    fig, ax = plt.subplots(figsize=(11, 3.4))
    beats = [("Assumed:\nstable regimes", RED), ("Found:\nnon-stationary", AMBER),
             ("Reframed:\nevent field", BLUE), ("Constraint:\ncost + liquidity", AMBER),
             ("Reality:\ncapacity-limited niche", PURPLE)]
    x = np.linspace(0.08, 0.92, len(beats))
    for xi, (txt, c) in zip(x, beats):
        ax.add_patch(FancyBboxPatch((xi - 0.085, 0.38), 0.17, 0.26, boxstyle="round,pad=0.01",
                                    fc=c, ec="white", lw=2, alpha=0.92, transform=ax.transAxes))
        ax.text(xi, 0.51, txt, ha="center", va="center", color="white", fontsize=8.5, transform=ax.transAxes)
    for i in range(len(x) - 1):
        ax.add_patch(FancyArrowPatch((x[i] + 0.086, 0.51), (x[i + 1] - 0.086, 0.51),
                                     arrowstyle="-|>", mutation_scale=16, color=MUTE, transform=ax.transAxes))
    ax.axis("off"); ax.set_title("Market Structure — Evolution of Understanding")
    save(fig, "market_structure_evolution")


def event_driven_research_map():
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    bands = ["LOW\n(calm)", "MID", "HIGH\n(event)"]; x = np.arange(3)
    breakout = [-0.1, 0.9, 1.0]
    others = {"family B": [-1.0, -1.5, -1.5], "family C": [0.7, 0.4, -0.6], "family D": [0.3, -0.6, -1.1]}
    ax.plot(x, breakout, "-o", lw=3, color=GREEN, label="long-gamma / breakout (MONOTONIC)")
    for name, ys in others.items():
        ax.plot(x, ys, "--o", lw=1.4, color=MUTE, alpha=0.8, label=name)
    ax.axhline(0, color=MUTE, lw=1)
    ax.set_xticks(x); ax.set_xticklabels(bands)
    ax.set_ylabel("gross quality score (illustrative)")
    ax.set_title("Event-Driven Research — only one family rises with event intensity")
    ax.legend(fontsize=8.5, frameon=False, loc="lower left")
    save(fig, "event_driven_research_map")


if __name__ == "__main__":
    research_journey_timeline(); framework_evolution_map(); alpha_discovery_funnel()
    research_decision_tree(); execution_cost_waterfall(); capacity_curve()
    market_structure_evolution(); event_driven_research_map()
    print("\nAll public assets ->", OUT)
