# Study 1: Is there a half-time manager?

Paper draft: [paper/draft.md](paper/draft.md). Main report: [reports/phase1_pilot.md](reports/phase1_pilot.md).

```bash
../.venv/bin/python pipeline/03_model.py [flags]        # counterfactual 2nd-half model -> residuals
../.venv/bin/python pipeline/04_reliability.py [flags]  # variance, reliability, cross-club + power check
```
Flags (pass the same ones to both): none = main spec (own-level control, odds strength);
`--prev-strength` = leakage-free strength; `--no-2h-reds`; `--league-mean` = v1 without own-level control.
Each flag combination writes its own `reports/*_<flags>.md`.

## Results

| | v1 league mean | **Main** | Prev-season strength | No 2H reds |
|---|---|---|---|---|
| SD of true manager effects (xG / half) | 0.088 | **0.065** | 0.073 | 0.067 |
| ICC | 1.3% | **0.7%** | 0.9% | 0.8% |
| Split-half r | 0.39 | **0.25** | 0.33 | 0.23 |
| Consecutive seasons r | 0.34 | **0.11** | 0.15 | 0.15 |
| **Same manager, different clubs r** | 0.09 | **0.08** (−0.10 to 0.24) | 0.15 (−0.17 to 0.40) | 0.09 |
| Same club, different managers r | 0.13 | 0.10 | −0.12 | 0.09 |
| Expected r if fully portable | 0.51 | 0.37 | 0.41 | 0.38 |
| P(this low under full portability) | < 0.001 | 0.004 | 0.026 | 0.010 |

**Conclusion:** half-time adjustment ability, measured in xG, is a small effect. A reliable estimate needs
about 300 matches, it is only weakly persistent, and only about 20–40% of it travels with the manager
(full portability is rejected in every spec). The leaderboard is not a skill ranking.

## Next steps
1. Crossed random effects (manager + team-season + opponent).
2. Third strength bracket from squad market values.
3. Placebo break (minute 30/70) and window split (45–60' vs 60–90').
