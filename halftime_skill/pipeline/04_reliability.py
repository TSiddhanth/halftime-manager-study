"""Step 4: Phase-1 go/no-go. Is 'second-half outperformance' a stable manager trait, or noise?

Tests (each with bootstrap CIs over managers):
  1. Variance decomposition (method of moments): SD of true manager effects (tau) vs match noise (sigma).
     Observed manager means vary partly from noise (sigma^2 / n); tau^2 = Var(means) - mean(sigma^2 / n).
  2. Split-half reliability: odd vs even matches for each manager, correlated across managers,
     Spearman-Brown corrected to full sample.
  3. Season-to-season: same manager, consecutive seasons.
  4. Cross-club (the key test): managers with two club spells -> does spell A predict spell B?
     If the effect were really the squad/bench, it would NOT carry across clubs.
  5. Same club, different managers: does the club predict itself across managers? (club/squad trait)
Then a provisional, empirical-Bayes-shrunk leaderboard (only meaningful if the tests pass).
"""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P, R = ROOT.parent / "data" / "processed", ROOT / "reports"
SUFFIX = "".join("_" + a.strip("-").replace("-", "") for a in sys.argv[1:])  # must match 03_model.py flags
RNG = np.random.default_rng(42)
B = 2000


def boot_corr(a: np.ndarray, b: np.ndarray) -> tuple[float, float, float]:
    r = np.corrcoef(a, b)[0, 1]
    idx = RNG.integers(0, len(a), (B, len(a)))
    rs = np.array([np.corrcoef(a[i], b[i])[0, 1] for i in idx])
    return r, *np.nanpercentile(rs, [5, 95])


def pair_corr(df: pd.DataFrame, unit: str, spell: str, min_n: int) -> tuple:
    """Correlate means of the first two qualifying spells (chronological) within each unit."""
    s = df.groupby([unit, spell]).agg(m=("resid", "mean"), n=("resid", "size"), d=("date", "min")).reset_index()
    s = s[s.n >= min_n].sort_values("d")
    two = s.groupby(unit).filter(lambda g: len(g) >= 2).groupby(unit).head(2)
    # align spell 1 and spell 2 by unit explicitly (groupby.first() is key-sorted, nth() keeps row order)
    a = two.groupby(unit).nth(0).set_index(unit).m
    b = two.groupby(unit).nth(1).set_index(unit).m
    a, b = a.align(b, join="inner")
    a, b = a.values, b.values
    nbar = two.n.mean()
    return (*boot_corr(a, b), len(a), nbar) if len(a) >= 10 else (np.nan, np.nan, np.nan, len(a), nbar)


def main() -> None:
    t = pd.read_parquet(P / f"residuals{SUFFIX}.parquet").sort_values("date")
    sigma = t.resid.std()
    out = [f"# Phase 1 pilot: is second-half outperformance a manager trait? (spec: {SUFFIX.strip('_') or 'own-level v2'})\n",
           f"Data: {t.match_id.nunique():,} matches, {len(t):,} team-matches, Big-5 leagues 2014/15–2024/25, "
           f"{t.manager.nunique()} managers. Outcome: 2nd-half net non-penalty xG residual "
           f"(match-level SD σ = {sigma:.3f}).\n"]

    # 1. variance decomposition
    m = t.groupby("manager").resid.agg(["mean", "size"])
    q = m[m["size"] >= 38]
    def tau2(d):
        return np.var(d["mean"], ddof=1) - np.mean(sigma ** 2 / d["size"])
    t2 = tau2(q)
    boots = [tau2(q.iloc[RNG.integers(0, len(q), len(q))]) for _ in range(B)]
    lo, hi = np.percentile(boots, [5, 95])
    tau = np.sqrt(max(t2, 0))
    icc = max(t2, 0) / (max(t2, 0) + sigma ** 2)
    n70 = 0.7 / 0.3 * sigma ** 2 / t2 if t2 > 0 else np.inf
    out += ["## 1. How much do managers truly differ?\n",
            f"- Managers with ≥38 matches: {len(q)}",
            f"- SD of true manager effects τ = **{tau:.3f} net xG per 2nd half** "
            f"(90% CI for τ²: [{lo:.4f}, {hi:.4f}]; τ² estimate {t2:.4f})",
            f"- Over a 38-match season that is ±{tau * 38:.1f} net xG for a 1-SD manager",
            f"- Share of match-level variance due to manager (ICC): {icc:.2%}",
            f"- Matches needed for a manager estimate with reliability 0.7: **{n70:,.0f}**\n"]

    # 2. split-half
    big = t.groupby("manager").filter(lambda g: len(g) >= 76).copy()
    big["k"] = big.groupby("manager").cumcount() % 2
    sh = big.groupby(["manager", "k"]).resid.mean().unstack()
    r, l, h = boot_corr(sh[0].values, sh[1].values)
    sb = 2 * r / (1 + r)
    out += ["## 2. Split-half reliability (odd vs even matches)\n",
            f"- Managers with ≥76 matches: {len(sh)}",
            f"- r = **{r:.2f}** (90% CI {l:.2f} to {h:.2f}); Spearman-Brown full-sample reliability = {sb:.2f}\n"]

    # 3-5. season-to-season, cross-club, same club different manager
    t["mseason"] = t.manager + "|" + t.season.astype(str)
    ms = t.groupby(["manager", "season"]).resid.agg(["mean", "size"]).reset_index()
    ms = ms[ms["size"] >= 19]
    nxt = ms.assign(season=ms.season - 1).merge(ms, on=["manager", "season"], suffixes=("_next", ""))
    r3 = boot_corr(nxt["mean"].values, nxt["mean_next"].values)
    r4 = pair_corr(t, "manager", "team_id", 38)
    r5 = pair_corr(t, "team_id", "manager", 38)
    out += ["## 3–5. Does it persist?\n",
            "| Test | r | 90% CI | pairs |", "|---|---|---|---|",
            f"| Same manager, consecutive seasons (≥19 matches each) | {r3[0]:.2f} | {r3[1]:.2f} to {r3[2]:.2f} | {len(nxt)} |",
            f"| **Same manager, different clubs** (≥38 matches each) | {r4[0]:.2f} | {r4[1]:.2f} to {r4[2]:.2f} | {r4[3]} |",
            f"| Same club, different managers (≥38 matches each) | {r5[0]:.2f} | {r5[1]:.2f} to {r5[2]:.2f} | {r5[3]} |",
            "", "Reading: a real manager skill should show positive r in rows 1–2, and row 2 > row 3 "
            "(it travels with the manager, not the club).\n"]

    # power check: what cross-club r would we expect if ALL manager variance (tau^2) were portable?
    # Each spell mean has reliability n*tau^2 / (n*tau^2 + sigma^2); with equal-length spells the expected
    # correlation between two spells of a fully portable trait equals that reliability.
    rel_spell = r4[4] * max(t2, 0) / (r4[4] * max(t2, 0) + sigma ** 2)
    sims = []
    for _ in range(B):  # simulated null-of-full-portability: true effect shared across both spells
        u = RNG.normal(0, tau, r4[3])
        a = u + RNG.normal(0, sigma / np.sqrt(r4[4]), r4[3])
        b = u + RNG.normal(0, sigma / np.sqrt(r4[4]), r4[3])
        sims.append(np.corrcoef(a, b)[0, 1])
    p_full = np.mean(np.array(sims) <= r4[0])
    out += ["## Power check for the cross-club test\n",
            f"- Average spell length in the cross-club test: {r4[4]:.0f} matches",
            f"- If the whole manager effect travelled between clubs, expected r ≈ **{rel_spell:.2f}**",
            f"- Observed r = {r4[0]:.2f}; probability of observing r this low under full portability "
            f"(simulation): **{p_full:.3f}**",
            "- Small probability = the test had the power to detect a portable skill and did not find one.\n"]

    # verdict
    go = (l > 0) and (r4[0] > 0 if not np.isnan(r4[0]) else False)
    out += ["## Verdict\n",
            ("**GO (tentative):** there is detectable, persistent manager-level variance. Proceed to Phase 2 "
             "(crossed manager/team model, placebo break, window split)." if go else
             "**NO-GO / WEAK:** manager-level second-half outperformance is not reliably distinguishable from noise "
             "at these sample sizes. That is itself a publishable finding; see the Phase-2 options in the README."), ""]

    # provisional leaderboard (empirical Bayes shrinkage)
    lb = m[m["size"] >= 114].copy()
    se2 = sigma ** 2 / lb["size"]
    tt = max(t2, 1e-6)
    lb["shrunk"] = lb["mean"] * tt / (tt + se2)
    lb["sd"] = np.sqrt(tt * se2 / (tt + se2))
    lb["lo90"], lb["hi90"] = lb.shrunk - 1.645 * lb.sd, lb.shrunk + 1.645 * lb.sd
    lb["per_season"] = lb.shrunk * 38
    clubs = t.groupby("manager").team.agg(lambda x: ", ".join(x.value_counts().index[:3]))
    lb = lb.join(clubs).sort_values("shrunk", ascending=False)
    t["net1"] = t.npxg1 - t.onpxg1
    prof = t.groupby("manager").agg(avg_strength=("strength", "mean"), avg_net1=("net1", "mean"))
    j = lb.join(prof)
    out += ["## Diagnostics: does the effect still track team quality?\n",
            f"- corr(manager effect, average pre-match strength) = {j.shrunk.corr(j.avg_strength):.2f}",
            f"- corr(manager effect, average 1st-half net xG) = {j.shrunk.corr(j.avg_net1):.2f}",
            "- Near 0 = the score is no longer a proxy for 'manages a dominant team'.\n"]
    lb.round(4).to_csv(R / f"provisional_leaderboard{SUFFIX}.csv")
    fmt = lambda d: [f"| {i} | {row['size']} | {row.shrunk:+.3f} | {row.lo90:+.3f} to {row.hi90:+.3f} | {row.per_season:+.1f} | {row.team} |"
                     for i, row in d.iterrows()]
    hdr = ["| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |", "|---|---|---|---|---|---|"]
    out += ["## Provisional leaderboard (shrunk; ≥114 matches; NOT final)\n",
            "Effects are shrunk toward 0 in proportion to how noisy each manager's estimate is. "
            "Intervals that cross 0 mean we cannot tell the manager from average.\n",
            "### Top 15\n", *hdr, *fmt(lb.head(15)), "", "### Bottom 10\n", *hdr, *fmt(lb.tail(10)), "",
            f"Managers whose 90% interval excludes 0: {(lb.lo90 > 0).sum()} above, {(lb.hi90 < 0).sum()} below, of {len(lb)}.\n"]

    (R / f"phase1_pilot{SUFFIX}.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
