# Game-management style after half-time

19,818 matches, 564 managers. Residuals compare each team with teams in the same half-time state, strength and first-half performance. Units: npxG per 2nd half (points for `pts`).

Component key: `att2` own attack, `def2` xG conceded (lower = better), `open2` total openness, `pts` points added vs expectation.

## 1. Is post-half-time style a stable manager trait?

| HT state | component | SD true effect τ | ICC | split-half r (90% CI) | cross-club r (90% CI) | managers / movers |
|---|---|---|---|---|---|---|
| leading | `att2` | 0.020 | 0.1% | -0.00 (-0.17–0.17) | 0.45 (0.04–0.66) | 101 / 27 |
| leading | `def2` | 0.000 | 0.0% | -0.00 (-0.17–0.17) | -0.15 (-0.40–0.11) | 101 / 27 |
| leading | `open2` | 0.000 | 0.0% | -0.01 (-0.18–0.18) | 0.24 (-0.19–0.51) | 101 / 27 |
| leading | `pts` | 0.000 | 0.0% | -0.34 (-0.50–-0.15) | -0.29 (-0.58–0.05) | 101 / 27 |
| level | `att2` | 0.003 | 0.0% | -0.00 (-0.14–0.14) | -0.02 (-0.30–0.26) | 151 / 37 |
| level | `def2` | 0.010 | 0.0% | -0.01 (-0.17–0.14) | 0.29 (-0.02–0.56) | 151 / 37 |
| level | `open2` | 0.000 | 0.0% | -0.03 (-0.17–0.11) | 0.07 (-0.26–0.34) | 151 / 37 |
| level | `pts` | 0.000 | 0.0% | -0.16 (-0.30–-0.01) | -0.13 (-0.41–0.20) | 151 / 37 |
| trailing | `att2` | 0.012 | 0.1% | 0.03 (-0.16–0.21) | nan (nan–nan) | 112 / 6 |
| trailing | `def2` | 0.026 | 0.2% | 0.03 (-0.20–0.25) | nan (nan–nan) | 112 / 6 |
| trailing | `open2` | 0.031 | 0.2% | 0.00 (-0.25–0.23) | nan (nan–nan) | 112 / 6 |
| trailing | `pts` | 0.036 | 0.2% | -0.02 (-0.18–0.13) | nan (nan–nan) | 112 / 6 |

Managers need ≥40 matches in that state; cross-club spells ≥25 matches in that state. A style trait should show split-half r > 0 and, if it belongs to the manager rather than the squad, cross-club r > 0.

## 2. When leading at half-time, does style predict points? (cross-fitted)

Managers with ≥40 leading matches: 101. Style measured in one half of their matches, points in the other half, so shared match noise cannot create the correlation.

| style measured | r with points added | 90% CI |
|---|---|---|
| `att2` | -0.08 | -0.19 to 0.03 |
| `def2` | 0.03 | -0.09 to 0.15 |
| `open2` | -0.05 | -0.16 to 0.07 |

Negative r for `open2` would mean managers who close games down hold leads better.

## 3. Manager profiles when leading

Shrunk estimates are all ≈ 0 because the estimated variance of true manager effects is ≈ 0, so **no stable leading-state style is detectable** with xG/points outcomes. Classifying managers by style would be classifying noise; raw means and SEs are in `leading_profiles.csv` for inspection only.

### Case: Mikel Arteta (Arsenal), raw means ± SE, leading at HT

- `att2`: -0.034 ± 0.069
- `def2`: +0.015 ± 0.047
- `open2`: -0.020 ± 0.081
- `pts`: -0.016 ± 0.079

## Validity warning

Split-half and cross-fitted tests here are biased downward: odds-based strength controls absorb luck from the manager's other matches (see `leakage_check.md`). Cross-club tests are less exposed but have only 6–37 movers per state. Treat this report as inconclusive, not as evidence of no style.
