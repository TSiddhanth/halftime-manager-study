"""Leakage check: do odds-based strength controls 'learn' from the very results being evaluated?

Symptom found in 01_style.py: points residuals for leading teams have NEGATIVE split-half reliability
across managers (random splits included), i.e. managers' averages vary less than chance alone allows.
Hypothesis: betting odds are set from past results, including luck, so a manager's lucky matches raise
the expected points of his other matches, pushing their residuals down.

Test: within manager-seasons, compare random split-half correlations when strength comes from
  (A) the match's own closing odds (can absorb this season's luck), vs
  (B) the team's previous-season average odds strength (cannot).
If (A) < 0 and (B) is about 0 or positive, leakage is confirmed.
"""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("style", HERE / "01_style.py")
style = importlib.util.module_from_spec(spec)
spec.loader.exec_module(style)
RNG = np.random.default_rng(11)


def split_r(d: pd.DataFrame, col: str, unit: str, min_n: int, reps: int = 200) -> tuple:
    c = d.groupby(unit)[col].transform("size")
    b = d[c >= min_n]
    rs = []
    for _ in range(reps):
        k = RNG.integers(0, 2, len(b))
        x = b.assign(k=k).groupby([unit, "k"])[col].mean().unstack().dropna()
        rs.append(np.corrcoef(x[0], x[1])[0, 1])
    return np.mean(rs), b[unit].nunique()


def main() -> None:
    t = style.prep()
    ps = t.groupby(["team_id", "season"]).strength.mean()
    t["prev_str"] = [ps.get((tid, s - 1), np.nan) for tid, s in zip(t.team_id, t.season)]
    o = t[["match_id", "home", "prev_str"]].assign(home=1 - t.home).rename(columns={"prev_str": "prev_ostr"})
    t = t.merge(o, on=["match_id", "home"]).dropna(subset=["prev_str", "prev_ostr"])
    t["mseason"] = t.manager + "|" + t.season.astype(str)
    t["y_net"] = t.npxg2 - t.onpxg2
    lines = ["# Leakage check (random split-half within manager-seasons)\n",
             "| outcome | strength control | mean split-half r | units |", "|---|---|---|---|"]
    cases = [("leading: points", t[t.state > 0], "pts", 8),
             ("all: 2H net npxG", t, "y_net", 30)]
    for label, d, y, mn in cases:
        d = d.copy()
        for name, f in (("none (raw)", None), ("own match odds", "C(state)*strength + home"),
                        ("previous-season strength", "C(state)*prev_str + prev_ostr + home")):
            d["r"] = d[y] if f is None else smf.ols(f"{y} ~ {f}" + (" + npxg1 + onpxg1" if y == "y_net" else ""), data=d).fit().resid
            r, n = split_r(d, "r", "mseason", mn)
            lines.append(f"| {label} | {name} | {r:+.3f} | {n} |")
    out = "\n".join(lines) + "\n"
    (HERE.parent / "reports" / "leakage_check.md").write_text(out)
    print(out)


if __name__ == "__main__":
    main()
