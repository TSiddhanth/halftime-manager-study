"""Step 3: stage-1 counterfactual model -> match-level second-half residuals.

Question it answers for every team-match: given everything we knew at half-time, how much better or
worse was this team's second half than an average team in the same situation?

Outcome  Y = net non-penalty xG in the 2nd half (team npxG2 - opponent npxG2).
           Non-penalty because penalties are rare, large and mostly luck; net because the game is a contest.
Controls (all known at half-time, or mechanical):
  - team & opponent 1H npxG          -> regression to the mean (a bad 1st half partly bounces back for anyone)
  - HT goal difference state (-2..+2) x home, and x strength
                                      -> score effects (trailing teams attack, leading teams sit back)
  - strength = P(win) - P(loss) from closing odds, its square, P(over 2.5)
                                      -> team/opponent quality and expected tempo, as priced by the market
  - red cards by half for both teams  -> man-advantage effects (2H reds are post-half-time; see robustness flag)
  - league-season fixed effects       -> scoring environment and xG-model drift
Residual = Y - Y_hat: the match-level 'second-half outperformance' that stage 2 attributes to managers.
"""
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
P = ROOT.parent / "data" / "processed"
EXCLUDE_2H_REDS = "--no-2h-reds" in sys.argv  # robustness: drop matches with any 2nd-half red card
LEAGUE_MEAN = "--league-mean" in sys.argv     # v1 spec: no own-level control (regress toward the league mean)
SUFFIX = "".join("_" + a.strip("-").replace("-", "") for a in sys.argv[1:])

# Own-level control (v2): lvl1 = the team's leave-one-out first-half net npxG over the same season.
# Without it, a dominant team's strong 1st half is treated as partly luck and its 2nd half then
# looks like 'outperformance'. Only FIRST-half levels are used: a second-half level would absorb the
# very manager effect we are trying to measure.

# Fitted on one row per match (home perspective): the outcome is antisymmetric (away net = -home net),
# so the away team's residual is exactly minus the home residual. The intercept + league-season FE
# absorb home advantage (including the no-crowd COVID seasons).
FORMULA = ("y ~ npxg1 + onpxg1 + C(state) * strength + I(strength**2) + p_over25"
           " + red1 + ored1 + red2 + ored2 + C(league_season)")


def main() -> None:
    t = pd.read_parquet(P / "team_matches.parquet")
    t = t.dropna(subset=["ht_gf", "ht_ga", "p_win", "p_loss", "p_over25", "manager"]).copy()
    if EXCLUDE_2H_REDS:
        t = t[(t.red2 == 0) & (t.ored2 == 0)]
    t["y"] = t.npxg2 - t.onpxg2
    t["state"] = (t.ht_gf - t.ht_ga).clip(-2, 2).astype(int)
    t["strength"] = t.p_win - t.p_loss
    t["league_season"] = t.league + "_" + t.season.astype(str)
    t = t.dropna(subset=["team_id"])
    if "--prev-strength" in sys.argv:
        # Leakage-free strength: team's previous-season average odds strength minus opponent's. Match odds learn
        # from past results (incl. luck and manager reputation), which biases reliability tests downward.
        ps = t.groupby(["team_id", "season"]).strength.mean()
        prev = pd.Series([ps.get((a, s - 1), np.nan) for a, s in zip(t.team_id, t.season)], index=t.index)
        oprev = pd.Series([ps.get((a, s - 1), np.nan) for a, s in zip(t.opp_id, t.season)], index=t.index)
        t["strength"] = prev - oprev
        t = t.dropna(subset=["strength"])  # drops promoted teams (no previous top-flight season in data)
        t = t[t.match_id.map(t.match_id.value_counts()) == 2]
    t["net1"] = t.npxg1 - t.onpxg1
    g = t.groupby(["team_id", "season"]).net1
    t["lvl1"] = (g.transform("sum") - t.net1) / (g.transform("count") - 1)
    opp = t[["match_id", "home", "lvl1"]].assign(home=1 - t.home).rename(columns={"lvl1": "olvl1"})
    t = t.merge(opp, on=["match_id", "home"], how="inner")

    h = t[t.home == 1]
    formula = FORMULA if LEAGUE_MEAN else FORMULA + " + lvl1 + olvl1"
    fit = smf.ols(formula, data=h).fit(cov_type="HC1")
    r = pd.Series(fit.resid.values, index=h.match_id.values)
    t["resid"] = np.where(t.home == 1, 1, -1) * t.match_id.map(r)
    t["y_hat"] = t.y - t.resid
    t = t.dropna(subset=["resid"])

    keep = [k for k in fit.params.index if not k.startswith("C(league_season)")]
    print(fit.summary2().tables[1].loc[keep, ["Coef.", "Std.Err.", "P>|z|"]].round(3).to_string())
    print(f"R2 = {fit.rsquared:.3f}, residual SD = {t.resid.std():.3f}, n = {len(t)}")
    t.to_parquet(P / f"residuals{SUFFIX}.parquet", index=False)
    with open(ROOT / "reports" / f"stage1_coefficients{SUFFIX}.txt", "w") as f:
        f.write(fit.summary().as_text())


if __name__ == "__main__":
    main()
