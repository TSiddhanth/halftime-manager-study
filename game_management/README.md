# Study 2: Game-management style after half-time

Do managers systematically change attack (`att2`), defence (`def2`) and openness (`open2`) after half-time
depending on the score, is that a stable trait, and does it pay off in points?

```bash
../.venv/bin/python pipeline/01_style.py          # -> reports/style_report.md, reports/leading_profiles.csv
../.venv/bin/python pipeline/02_leakage_check.py  # -> reports/leakage_check.md
```

## What we found
- **No detectable stable style** with xG/points outcomes. Estimated manager variance is ≈ 0 in every
  half-time state and component, and split-half reliabilities are ≈ 0 or negative.
- **This is not evidence that style doesn't exist.** The negative reliabilities exposed *odds leakage*:
  odds learn from a manager's other results, which biases these tests downward. Within manager-seasons, the
  consistency of 2nd-half net xG is 0.28 with a previous-season control but 0.02 with own-match odds
  (`leakage_check.md`). Cross-club tests avoid that, but have only 6–37 movers per state.
- *Corrected Dec 2026:* an earlier version highlighted Arteta as a "sit back when leading" outlier. That
  profile came from the home/away data bug (2022-23 to 2024-25). On corrected data his leading-state
  numbers are unremarkable (attack −0.03 ± 0.07, defence +0.02 ± 0.05).

## What it needs to work
1. **Behavioural, not outcome, measures of style:** possession share, field tilt, defensive line height,
   tempo when leading. These need event data: StatsBomb open data (2015/16 Big-5) or the Wyscout public
   dataset (2017/18).
2. **Leakage-free strength controls** (previous-season or squad value), as in Study 1.
3. **Shot-minute aggregates** to see *when* teams switch off (45–60' vs 75–90').
