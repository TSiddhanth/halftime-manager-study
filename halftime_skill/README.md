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
| SD of true manager effects (xG / half) | 0.025 | **0.022** | 0.060 | 0.040 |
| ICC | 0.11% | **0.09%** | 0.62% | 0.28% |
| Matches for reliability 0.7 | 2,046 | **2,668** | 373 | 834 |
| Split-half r | 0.19 | **0.18** (0.05 to 0.29) | 0.24 (0.06 to 0.41) | 0.18 |
| Consecutive seasons r | 0.13 | **0.09** | 0.12 | 0.11 |
| **Same manager, different clubs r** | 0.27 | **0.22** (0.06 to 0.35; 93) | 0.24 (0.02 to 0.42; 48) | 0.20 (0.00 to 0.38; 64) |
| Same club, different managers r | 0.02 | 0.03 | −0.13 | 0.07 |
| Expected r if fully portable | 0.08 | 0.06 | 0.31 | 0.18 |
| P(this low under full portability) | 0.97 | 0.93 | 0.27 | 0.58 |
| Managers with 90% interval excluding 0 | – | 0 of 128 | 9 of 81 (~8 by chance) | 2 of 109 |

**Conclusion:** half-time adjustment ability, measured in xG, is at most a small effect: 0.02–0.06 xG per
half, bracketed by a leaky odds control (biased down) and a previous-season control (biased up). What
signal exists follows the manager rather than the club. In every spec, same-manager-different-club
correlations exceed same-club-different-manager ones, and full portability is never rejected. The
leaderboard is not a skill ranking.

*Corrected Dec 2026.* Earlier versions mis-assigned home/away for 2022-23 to 2024-25 (27% of matches) and
reported "only 20–40% portable". That conclusion was an artefact of the bug.

## Next steps
1. Crossed random effects (manager + team-season + opponent).
2. Third strength bracket from squad market values.
3. Placebo break (minute 30/70) and window split (45–60' vs 60–90').
