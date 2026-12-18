# Game-management style after half-time

19,818 matches, 564 managers. Residuals compare each team with teams in the same half-time state, strength and first-half performance. Units: npxG per 2nd half (points for `pts`).

Component key: `att2` own attack, `def2` xG conceded (lower = better), `open2` total openness, `pts` points added vs expectation.

## 1. Is post-half-time style a stable manager trait?

| HT state | component | SD true effect τ | ICC | split-half r (90% CI) | cross-club r (90% CI) | managers / movers |
|---|---|---|---|---|---|---|
| leading | `att2` | 0.025 | 0.2% | -0.09 (-0.26–0.08) | 0.27 (-0.23–0.57) | 101 / 27 |
| leading | `def2` | 0.000 | 0.0% | 0.01 (-0.19–0.21) | -0.24 (-0.44–-0.06) | 101 / 27 |
| leading | `open2` | 0.000 | 0.0% | -0.01 (-0.18–0.18) | 0.23 (-0.19–0.50) | 101 / 27 |
| leading | `pts` | 0.000 | 0.0% | -0.34 (-0.50–-0.15) | -0.27 (-0.57–0.05) | 101 / 27 |
| level | `att2` | 0.020 | 0.1% | -0.02 (-0.17–0.14) | -0.28 (-0.54–0.08) | 151 / 37 |
| level | `def2` | 0.002 | 0.0% | 0.07 (-0.07–0.23) | -0.14 (-0.41–0.14) | 151 / 37 |
| level | `open2` | 0.000 | 0.0% | -0.03 (-0.17–0.11) | 0.07 (-0.26–0.35) | 151 / 37 |
| level | `pts` | 0.000 | 0.0% | -0.17 (-0.32–-0.02) | -0.11 (-0.42–0.22) | 151 / 37 |
| trailing | `att2` | 0.000 | 0.0% | -0.19 (-0.32–-0.04) | nan (nan–nan) | 112 / 6 |
| trailing | `def2` | 0.018 | 0.1% | -0.09 (-0.30–0.11) | nan (nan–nan) | 112 / 6 |
| trailing | `open2` | 0.033 | 0.2% | 0.01 (-0.24–0.23) | nan (nan–nan) | 112 / 6 |
| trailing | `pts` | 0.034 | 0.2% | -0.02 (-0.18–0.12) | nan (nan–nan) | 112 / 6 |

Managers need ≥40 matches in that state; cross-club spells ≥25 matches in that state. A style trait should show split-half r > 0 and, if it belongs to the manager rather than the squad, cross-club r > 0.

## 2. When leading at half-time, does style predict points? (cross-fitted)

Managers with ≥40 leading matches: 101. Style measured in one half of their matches, points in the other half, so shared match noise cannot create the correlation.

| style measured | r with points added | 90% CI |
|---|---|---|
| `att2` | -0.16 | -0.26 to -0.06 |
| `def2` | 0.13 | 0.00 to 0.26 |
| `open2` | -0.05 | -0.16 to 0.06 |

Negative r for `open2` would mean managers who close games down hold leads better.

## 3. Manager profiles when leading

Shrunk estimates are all ≈ 0 because the estimated variance of true manager effects is ≈ 0, so **no stable leading-state style is detectable** with xG/points outcomes. Classifying managers by style would be classifying noise; raw means and SEs are in `leading_profiles.csv` for inspection only.

### Case: Mikel Arteta (Arsenal), raw means ± SE, leading at HT

- `att2`: -0.143 ± 0.052
- `def2`: +0.125 ± 0.074
- `open2`: -0.018 ± 0.081
- `pts`: -0.000 ± 0.079

## Validity warning

Split-half and cross-fitted tests here are biased downward: odds-based strength controls absorb luck from the manager's other matches (see `leakage_check.md`). Cross-club tests are less exposed but have only 6–37 movers per state. Treat this report as inconclusive, not as evidence of no style.
