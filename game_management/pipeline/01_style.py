"""Game-management style: how do managers change their team after half-time in each score state,
is that style a stable (portable) trait, and does it pay off in points?

Why split the outcome: the half-time-skill study used NET xG, which mixes two different things.
A team that is 1-0 up can lower its net xG by attacking less (deliberate control) or by conceding more
(losing control). Here each second-half component gets its own counterfactual residual:
  att2  = own npxG in 2H         (+ = attacks more than an average team in the same spot)
  def2  = npxG conceded in 2H    (+ = concedes more; lower is better)
  open2 = att2 + def2            (+ = more open game; - = game closed down)
  pts   = league points          (+ = more points than expected from the half-time position)
Residuals come from models fitted separately within each half-time state group (leading/level/trailing),
so a manager is compared only with other teams in the same situation.

Tests per state x component: variance of true manager effects, split-half reliability, cross-club portability.
Payoff test (cross-fitted to avoid shared match noise): does a manager's style in half of their leading
matches predict points added in the OTHER half?
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
P, R = ROOT.parent / "data" / "processed", ROOT / "reports"
RNG = np.random.default_rng(7)
B = 2000
GROUPS = {"leading": lambda s: s > 0, "level": lambda s: s == 0, "trailing": lambda s: s < 0}
COMPS = ["att2", "def2", "open2", "pts"]
LEVELS = "lvl_att1 + lvl_def1 + olvl_att1 + olvl_def1"
X_XG = f"npxg1 + onpxg1 + C(state) * strength + home + I(strength**2) + p_over25 + {LEVELS} + red1 + ored1 + red2 + ored2 + C(league_season)"
X_PTS = f"npxg1 + onpxg1 + C(state) * strength + home + I(strength**2) + {LEVELS} + red1 + ored1 + C(league_season)"  # 2H reds are part of the outcome


def prep() -> pd.DataFrame:
    t = pd.read_parquet(P / "team_matches.parquet")
    t = t.dropna(subset=["ht_gf", "ht_ga", "p_win", "p_loss", "p_over25", "manager", "team_id"]).copy()
    t["state"] = (t.ht_gf - t.ht_ga).clip(-2, 2).astype(int)
    t["strength"] = t.p_win - t.p_loss
    t["league_season"] = t.league + "_" + t.season.astype(str)
    g = t.groupby(["team_id", "season"])
    for c, lv in (("npxg1", "lvl_att1"), ("onpxg1", "lvl_def1")):  # own-season leave-one-out 1H levels
        t[lv] = (g[c].transform("sum") - t[c]) / (g[c].transform("count") - 1)
    opp = t[["match_id", "home", "lvl_att1", "lvl_def1"]].assign(home=1 - t.home) \
        .rename(columns={"lvl_att1": "olvl_att1", "lvl_def1": "olvl_def1"})
    t = t.merge(opp, on=["match_id", "home"])
    t["att2"], t["def2"], t["open2"] = t.npxg2, t.onpxg2, t.npxg2 + t.onpxg2
    t["pts"] = np.select([t.gf > t.ga, t.gf == t.ga], [3, 1], 0)
    return t.sort_values("date").reset_index(drop=True)


def residualise(t: pd.DataFrame) -> pd.DataFrame:
    parts = []
    for name, f in GROUPS.items():
        d = t[f(t.state)].copy()
        d["group"] = name
        for c in COMPS:
            fit = smf.ols(f"{c} ~ " + (X_PTS if c == "pts" else X_XG), data=d).fit()
            d[f"r_{c}"] = fit.resid
        parts.append(d)
    return pd.concat(parts).sort_values("date")


def corr_ci(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if len(a) < 10:
        return np.nan, np.nan, np.nan
    idx = RNG.integers(0, len(a), (B, len(a)))
    rs = [np.corrcoef(a[i], b[i])[0, 1] for i in idx]
    return np.corrcoef(a, b)[0, 1], *np.nanpercentile(rs, [5, 95])


def trait_stats(d: pd.DataFrame, col: str, min_n: int, min_spell: int) -> dict:
    sigma = d[col].std()
    m = d.groupby("manager")[col].agg(["mean", "size"])
    q = m[m["size"] >= min_n]
    tau2 = np.var(q["mean"], ddof=1) - np.mean(sigma ** 2 / q["size"])
    big = d[d.manager.isin(q.index)].copy()
    big["k"] = big.groupby("manager").cumcount() % 2
    sh = big.groupby(["manager", "k"])[col].mean().unstack()
    r_sh = corr_ci(sh[0], sh[1])
    s = d.groupby(["manager", "team_id"]).agg(mu=(col, "mean"), n=(col, "size"), first=("date", "min")).reset_index()
    s = s[s.n >= min_spell].sort_values("first")
    two = s.groupby("manager").filter(lambda g: len(g) >= 2).groupby("manager").head(2)
    a = two.groupby("manager").nth(0).set_index("manager").mu
    b = two.groupby("manager").nth(1).set_index("manager").mu
    a, b = a.align(b, join="inner")  # explicit alignment: first() is key-sorted, nth() keeps row order
    r_cc = corr_ci(a, b)
    return dict(sigma=sigma, tau=np.sqrt(max(tau2, 0)), tau2=tau2, n_mgr=len(q), split=r_sh,
                cross=r_cc, n_cross=two.manager.nunique())


def eb(m: pd.DataFrame, sigma: float, tau2: float) -> pd.Series:
    se2 = sigma ** 2 / m["size"]
    return m["mean"] * max(tau2, 1e-6) / (max(tau2, 1e-6) + se2)


def main() -> None:
    R.mkdir(parents=True, exist_ok=True)
    t = residualise(prep())
    t.to_parquet(P / "game_management_residuals.parquet", index=False)
    out = ["# Game-management style after half-time\n",
           f"{t.match_id.nunique():,} matches, {t.manager.nunique()} managers. Residuals compare each team with "
           "teams in the same half-time state, strength and first-half performance. Units: npxG per 2nd half "
           "(points for `pts`).\n",
           "Component key: `att2` own attack, `def2` xG conceded (lower = better), `open2` total openness, "
           "`pts` points added vs expectation.\n"]

    # 1. Is style a trait? (per state x component)
    rows, stats = [], {}
    for gname in GROUPS:
        d = t[t.group == gname]
        for c in COMPS:
            s = trait_stats(d, f"r_{c}", min_n=40, min_spell=25)
            stats[(gname, c)] = s
            rows.append(f"| {gname} | `{c}` | {s['tau']:.3f} | {s['tau'] ** 2 / (s['tau'] ** 2 + s['sigma'] ** 2):.1%} | "
                        f"{s['split'][0]:.2f} ({s['split'][1]:.2f}–{s['split'][2]:.2f}) | "
                        f"{s['cross'][0]:.2f} ({s['cross'][1]:.2f}–{s['cross'][2]:.2f}) | {s['n_mgr']} / {s['n_cross']} |")
    out += ["## 1. Is post-half-time style a stable manager trait?\n",
            "| HT state | component | SD true effect τ | ICC | split-half r (90% CI) | cross-club r (90% CI) | managers / movers |",
            "|---|---|---|---|---|---|---|", *rows,
            "", "Managers need ≥40 matches in that state; cross-club spells ≥25 matches in that state. "
            "A style trait should show split-half r > 0 and, if it belongs to the manager rather than the squad, "
            "cross-club r > 0.\n"]

    # 2. Does style pay off when leading? cross-fitted: style in odd matches vs points in even matches (and swap)
    lead = t[t.group == "leading"].copy()
    lead["k"] = lead.groupby("manager").cumcount() % 2
    cnt = lead.groupby("manager").size()
    lead = lead[lead.manager.isin(cnt[cnt >= 40].index)]
    half = lead.groupby(["manager", "k"])[["r_att2", "r_def2", "r_open2", "r_pts"]].mean().unstack()
    pay = []
    for c in ["r_att2", "r_def2", "r_open2"]:
        a = np.r_[half[(c, 0)], half[(c, 1)]]
        b = np.r_[half[("r_pts", 1)], half[("r_pts", 0)]]
        r, lo, hi = corr_ci(a, b)
        pay.append(f"| `{c[2:]}` | {r:.2f} | {lo:.2f} to {hi:.2f} |")
    out += ["## 2. When leading at half-time, does style predict points? (cross-fitted)\n",
            f"Managers with ≥40 leading matches: {half.shape[0]}. Style measured in one half of their matches, "
            "points in the other half, so shared match noise cannot create the correlation.\n",
            "| style measured | r with points added | 90% CI |", "|---|---|---|", *pay,
            "", "Negative r for `open2` would mean managers who close games down hold leads better.\n"]

    # 3. Manager profiles when leading (shrunk)
    prof = {}
    for c in COMPS:
        s = stats[("leading", c)]
        m = lead.groupby("manager")[f"r_{c}"].agg(["mean", "size"])
        prof[c] = eb(m, s["sigma"], s["tau2"])
    prof = pd.DataFrame(prof).join(lead.groupby("manager").size().rename("n_leading"))
    prof = prof.join(t.groupby("manager").team.agg(lambda x: ", ".join(x.value_counts().index[:2])))
    raw = lead.groupby("manager")[[f"r_{c}" for c in COMPS]].agg(["mean", "sem"])
    raw.columns = [f"{a[2:]}_{b}" for a, b in raw.columns]
    prof.join(raw).round(4).sort_values("open2_mean").to_csv(R / "leading_profiles.csv")
    out += ["## 3. Manager profiles when leading\n",
            "Shrunk estimates are all ≈ 0 because the estimated variance of true manager effects is ≈ 0, so "
            "**no stable leading-state style is detectable** with xG/points outcomes. Classifying managers by "
            "style would be classifying noise; raw means and SEs are in `leading_profiles.csv` for inspection only.\n"]
    if "Mikel Arteta" in raw.index:
        a = raw.loc["Mikel Arteta"]
        out += ["### Case: Mikel Arteta (Arsenal), raw means ± SE, leading at HT\n",
                *[f"- `{c}`: {a[f'{c}_mean']:+.3f} ± {a[f'{c}_sem']:.3f}" for c in COMPS], ""]
    out += ["## Validity warning\n",
            "Split-half and cross-fitted tests here are biased downward: odds-based strength controls absorb "
            "luck from the manager's other matches (see `leakage_check.md`). Cross-club tests are less exposed "
            "but have only 6–37 movers per state. Treat this report as inconclusive, not as evidence of no style.\n"]
    (R / "style_report.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
