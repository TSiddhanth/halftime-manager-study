"""Headline figures for the portfolio README / write-up. Run after both studies' pipelines.

fig1_portability.png  cross-club correlation (observed, 90% CI) vs what full portability would produce
fig2_movers.png       each manager who changed clubs: 2nd-half effect at club A vs club B
fig3_own_mean.png     manager effect vs how dominant their teams are in 1st halves, before/after the fix
"""
from pathlib import Path
import re

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P, REP, OUT = ROOT / "data" / "processed", ROOT / "halftime_skill" / "reports", ROOT / "figures"
BLUE, ORANGE, INK, INK2, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "savefig.dpi": 200,
                     "savefig.bbox": "tight", "figure.facecolor": "white"})


def parse(report: Path) -> dict:
    s = report.read_text()
    m = re.search(r"\*\*Same manager, different clubs\*\* .*?\| (-?[\d.]+) \| (-?[\d.]+) to (-?[\d.]+) \| (\d+)", s)
    e = re.search(r"expected r ≈ \*\*(-?[\d.]+)\*\*", s)
    return dict(r=float(m[1]), lo=float(m[2]), hi=float(m[3]), n=int(m[4]), exp=float(e[1]))


def fig1() -> None:
    specs = [("Odds strength control\n(biased down)", parse(REP / "phase1_pilot.md")),
             ("Previous-season control\n(biased up)", parse(REP / "phase1_pilot_prevstrength.md"))]
    fig, ax = plt.subplots(figsize=(7, 2.8))
    for i, (lab, d) in enumerate(specs):
        y = len(specs) - 1 - i
        ax.plot([d["lo"], d["hi"]], [y, y], color=BLUE, lw=2, solid_capstyle="round")
        ax.plot(d["r"], y, "o", ms=9, color=BLUE, mec="white", mew=2)
        ax.plot(d["exp"], y, "D", ms=8, color=ORANGE, mec="white", mew=2)
        ax.annotate(f"observed {d['r']:+.2f}  (n={d['n']})", (d["r"], y), xytext=(0, 10),
                    textcoords="offset points", ha="center", color=INK, fontsize=9)
        ax.annotate(f"if fully portable {d['exp']:.2f}", (d["exp"], y), xytext=(0, -16),
                    textcoords="offset points", ha="center", color=INK, fontsize=9)
    ax.axvline(0, color=INK2, lw=0.8)
    ax.set_yticks(range(len(specs)), [s[0] for s in specs][::-1], color=INK)
    ax.set_ylim(-0.7, len(specs) - 0.3)
    ax.set_xlim(-0.35, 0.6)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Correlation of a manager's 2nd-half effect at club A with club B (90% CI)")
    ax.set_title("What little half-time 'skill' exists travels with the manager", loc="left", color=INK, fontsize=12)
    fig.savefig(OUT / "fig1_portability.png")


def spells(t: pd.DataFrame, min_n=38) -> pd.DataFrame:
    s = t.groupby(["manager", "team_id"]).agg(m=("resid", "mean"), n=("resid", "size"), d=("date", "min"), team=("team", "first")).reset_index()
    s = s[s.n >= min_n].sort_values("d")
    two = s.groupby("manager").filter(lambda g: len(g) >= 2).groupby("manager").head(2)
    a, b = two.groupby("manager").nth(0).set_index("manager"), two.groupby("manager").nth(1).set_index("manager")
    return a[["m", "team"]].join(b[["m", "team"]], lsuffix="_a", rsuffix="_b")


def fig2() -> None:
    d = spells(pd.read_parquet(P / "residuals.parquet"))
    r = np.corrcoef(d.m_a, d.m_b)[0, 1]
    fig, ax = plt.subplots(figsize=(5.2, 5))
    ax.scatter(d.m_a, d.m_b, s=40, color=BLUE, edgecolor="white", linewidth=1.5, alpha=0.9)
    ax.axhline(0, color=INK2, lw=0.8); ax.axvline(0, color=INK2, lw=0.8)
    lim = np.abs(np.r_[d.m_a, d.m_b]).max() * 1.1
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
    for name in d.reindex(d.m_a.abs().add(d.m_b.abs()).sort_values().index[-4:]).index:
        ax.annotate(name, (d.loc[name, "m_a"], d.loc[name, "m_b"]), xytext=(5, 4), textcoords="offset points", fontsize=8, color=INK)
    ax.set_xlabel("2nd-half effect at first club (net xG per half)")
    ax.set_ylabel("2nd-half effect at second club")
    ax.set_title(f"{len(d)} managers who changed clubs: r = {r:+.2f}", loc="left", color=INK, fontsize=12)
    fig.savefig(OUT / "fig2_movers.png")


def fig3() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharey=True)
    for ax, (f, title) in zip(axes, [("residuals_leaguemean.parquet", "Before: regress to the league mean"),
                                     ("residuals.parquet", "After: regress to the team's own level")]):
        t = pd.read_parquet(P / f)
        t["net1"] = t.npxg1 - t.onpxg1
        g = t.groupby("manager").agg(eff=("resid", "mean"), dom=("net1", "mean"), n=("resid", "size"))
        g = g[g.n >= 114]
        r = np.corrcoef(g.dom, g.eff)[0, 1]
        ax.scatter(g.dom, g.eff, s=22, color=BLUE, edgecolor="white", linewidth=1, alpha=0.9)
        b = np.polyfit(g.dom, g.eff, 1)
        xs = np.linspace(g.dom.min(), g.dom.max(), 2)
        ax.plot(xs, np.polyval(b, xs), color=INK2, lw=1.2, ls="--")
        ax.axhline(0, color=INK2, lw=0.8)
        ax.set_title(f"{title}\nr = {r:+.2f}", loc="left", color=INK, fontsize=10)
        ax.set_xlabel("Average 1st-half net xG of manager's teams")
    axes[0].set_ylabel("Manager's 2nd-half effect\n(net xG per half, raw mean)")
    fig.suptitle("Comparing teams with their own level removes a dominance bias", x=0.01, y=1.08, ha="left", color=INK, fontsize=12)
    fig.savefig(OUT / "fig3_own_mean.png")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    fig1(); fig2(); fig3()
    print("figures written to", OUT)
