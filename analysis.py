"""Reproduce the synthetic study. Run from the repository root."""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SEA, GOLD, RED, GRAY = "#142f49", "#007f78", "#c77b17", "#bd4961", "#637789"


def canvas(kicker, title):
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "text.color": INK,
            "axes.labelcolor": INK,
            "axes.titleweight": "bold",
            "axes.titlecolor": INK,
            "axes.titlepad": 14,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "#c7d4dc",
            "xtick.color": GRAY,
            "ytick.color": GRAY,
            "axes.axisbelow": True,
        }
    )
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 6))
    fig.subplots_adjust(left=0.093, right=0.95, top=0.70, bottom=0.18, wspace=0.33)
    fig.text(0.045, 0.92, kicker.upper(), color=SEA, weight="bold", fontsize=11)
    fig.text(0.95, 0.92, "SYNTHETIC DATA", color=GRAY, ha="right", fontsize=10)
    fig.text(0.045, 0.815, title, weight="bold", fontsize=21)
    for ax in (a, b):
        ax.grid(axis="y", color="#e6edf0")
    return fig, a, b


def finish(fig, note):
    fig.text(0.045, 0.032, note, fontsize=10, color=GRAY)
    fig.savefig("figure.png", dpi=135, facecolor="white")
    plt.close(fig)


from itertools import combinations


def simulate():
    rows = [
        ("Atlas", 4, 3, 22, 0.48),
        ("Birch", 2, 2, 11, 0.56),
        ("Cedar", 6, 4, 40, 0.33),
        ("Dune", 3, 1, 19, 0.39),
        ("Elm", 5, 3, 34, 0.37),
        ("Fern", 2, 1, 8, 0.7),
        ("Grove", 7, 5, 50, 0.31),
        ("Harbor", 4, 2, 27, 0.40),
    ]
    return pd.DataFrame(
        rows, columns=["project", "cost", "staff", "value", "probability"]
    )


def enumerate_options(d):
    options = []
    for k in range(len(d) + 1):
        for group in combinations(d.itertuples(index=False), k):
            ev = sum(p.value * p.probability for p in group)
            cost = sum(p.cost for p in group)
            options.append(
                (
                    ", ".join(p.project for p in group) or "Hold",
                    cost,
                    sum(p.staff for p in group),
                    ev,
                    ev - cost,
                )
            )
    return pd.DataFrame(
        options, columns=["projects", "cost", "staff", "expected", "net"]
    )


def select(options, budget, staff, discount=0):
    candidates = options[(options.cost <= budget) & (options.staff <= staff)].copy()
    if candidates.empty or not 0 <= discount <= 1:
        raise ValueError("Invalid scenario")
    candidates["score"] = candidates.expected * (1 - discount) - candidates.cost
    return candidates.sort_values(
        ["score", "cost", "staff", "projects"], ascending=[False, True, True, True]
    ).iloc[0]


def run():
    data = simulate()
    data.to_csv("data.csv", index=False)
    opts = enumerate_options(data)
    opts.to_csv("results.csv", index=False)
    fig, a, b = canvas(
        "07    /    R&D planning",
        "When does hiring create more value than extra budget?",
    )
    s = opts[opts.staff <= 8]
    a.scatter(s.cost, s.net, color="#b8cbd5", s=25)
    best = select(opts, 14, 8)
    a.scatter(best.cost, best.net, color=RED, s=80, zorder=5)
    a.axvline(14, ls=":", color=GRAY)
    a.set(
        title="Portfolios with up to 8 staff",
        xlabel="Required budget ($M)",
        ylabel="Expected net value ($M)",
    )
    x = list(range(6, 23))
    for n, c in [(6, INK), (8, SEA), (10, GOLD)]:
        b.step(
            x,
            [select(opts, k, n).score for k in x],
            where="post",
            color=c,
            label=f"{n} staff",
            lw=2.5,
        )
    b.legend(frameon=False)
    b.set(
        title="Best feasible choice at each budget",
        xlabel="Available budget ($M)",
        ylabel="Expected net value ($M)",
    )
    finish(
        fig,
        "Eight fictional research programs  •  256 combinations including no investment  •  The red point marks the $14M / 8 staff scenario.",
    )
    return pd.DataFrame(
        [select(opts, b, n) for b, n in [(14, 8), (15, 8), (14, 9), (16, 10)]]
    )


if __name__ == "__main__":
    print(run().to_string(index=False))
