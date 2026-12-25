"""Reproduce the study analysis. Run from the repository root."""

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
    fig.text(0.95, 0.92, "STUDY DATA", color=GRAY, ha="right", fontsize=10)
    fig.text(0.045, 0.815, title, weight="bold", fontsize=21)
    for ax in (a, b):
        ax.grid(axis="y", color="#e6edf0")
    return fig, a, b


def finish(fig, note):
    fig.text(0.045, 0.032, note, fontsize=10, color=GRAY)
    fig.savefig("figure.png", dpi=135, facecolor="white")
    plt.close(fig)


def counts(x):
    if not x.date.dt.year.eq(x.year).all() or x.duplicated(["year", "entry"]).any():
        raise ValueError("Check dates or keys")
    return pd.crosstab(x.year, x.date.dt.quarter).reindex(
        columns=[1, 2, 3, 4], fill_value=0
    )


def run():
    x = pd.read_csv("data.csv", parse_dates=["date"])
    r = counts(x)
    r.columns = ["Q1", "Q2", "Q3", "Q4"]
    r["total"] = r.sum(axis=1)
    r["q4_pct"] = 100 * r.Q4 / r.total
    r.to_csv("results.csv")
    fig, a, b = canvas(
        "07    /    R&D strategy", "When did FDA novel drug approvals occur?"
    )
    a.bar_label(a.bar(r.index.astype(str), r.total, color=INK, width=0.6), padding=4)
    a.set(title="Annual CDER approvals", ylabel="Novel drugs", ylim=(0, 65))
    for y, c in zip(r.index, [GOLD, SEA, INK]):
        b.plot(r.columns[:4], r.loc[y].iloc[:4], marker="o", label=y, color=c, lw=2)
    b.set(title="Quarterly volume", ylabel="Novel drugs", ylim=(0, 26))
    b.legend(frameon=False, ncol=3)
    finish(
        fig,
        "FDA / CDER 2022–2024    •    Calendar quarters use the approval date. Counts exclude submissions that did not receive approval.",
    )
    return r


if __name__ == "__main__":
    print(run().head())
