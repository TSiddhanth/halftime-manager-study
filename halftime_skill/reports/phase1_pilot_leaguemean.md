# Phase 1 pilot: is second-half outperformance a manager trait? (spec: leaguemean)

Data: 19,818 matches, 39,636 team-matches, Big-5 leagues 2014/15–2024/25, 564 managers. Outcome: 2nd-half net non-penalty xG residual (match-level SD σ = 0.752).

## 1. How much do managers truly differ?

- Managers with ≥38 matches: 274
- SD of true manager effects τ = **0.025 net xG per 2nd half** (90% CI for τ²: [-0.0003, 0.0016]; τ² estimate 0.0006)
- Over a 38-match season that is ±1.0 net xG for a 1-SD manager
- Share of match-level variance due to manager (ICC): 0.11%
- Matches needed for a manager estimate with reliability 0.7: **2,046**

## 2. Split-half reliability (odd vs even matches)

- Managers with ≥76 matches: 175
- r = **0.19** (90% CI 0.06 to 0.31); Spearman-Brown full-sample reliability = 0.32

## 3–5. Does it persist?

| Test | r | 90% CI | pairs |
|---|---|---|---|
| Same manager, consecutive seasons (≥19 matches each) | 0.13 | 0.06 to 0.19 | 543 |
| **Same manager, different clubs** (≥38 matches each) | 0.27 | 0.10 to 0.40 | 93 |
| Same club, different managers (≥38 matches each) | 0.02 | -0.14 to 0.17 | 101 |

Reading: a real manager skill should show positive r in rows 1–2, and row 2 > row 3 (it travels with the manager, not the club).

## Power check for the cross-club test

- Average spell length in the cross-club test: 78 matches
- If the whole manager effect travelled between clubs, expected r ≈ **0.08**
- Observed r = 0.27; probability of observing r this low under full portability (simulation): **0.965**
- Small probability = the test had the power to detect a portable skill and did not find one.

## Verdict

**GO (tentative):** there is detectable, persistent manager-level variance. Proceed to Phase 2 (crossed manager/team model, placebo break, window split).

## Diagnostics: does the effect still track team quality?

- corr(manager effect, average pre-match strength) = 0.13
- corr(manager effect, average 1st-half net xG) = 0.17
- Near 0 = the score is no longer a proxy for 'manages a dominant team'.

## Provisional leaderboard (shrunk; ≥114 matches; NOT final)

Effects are shrunk toward 0 in proportion to how noisy each manager's estimate is. Intervals that cross 0 mean we cannot tell the manager from average.

### Top 15

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Thomas Tuchel | 256 | +0.036 | -0.000 to +0.073 | +1.4 | Paris Saint Germain, Borussia Dortmund, Chelsea |
| Julian Nagelsmann | 243 | +0.034 | -0.003 to +0.071 | +1.3 | Hoffenheim, RasenBallsport Leipzig, Bayern Munich |
| Luis Enrique | 181 | +0.033 | -0.005 to +0.071 | +1.3 | Barcelona, Paris Saint Germain |
| Roberto De Zerbi | 259 | +0.031 | -0.006 to +0.067 | +1.2 | Sassuolo, Brighton, Marseille |
| Thomas Frank | 152 | +0.029 | -0.009 to +0.068 | +1.1 | Brentford |
| Paulo Fonseca | 180 | +0.027 | -0.011 to +0.065 | +1.0 | Roma, Lille, AC Milan |
| Gian Piero Gasperini | 417 | +0.026 | -0.008 to +0.061 | +1.0 | Atalanta, Genoa |
| Diego Martínez | 132 | +0.022 | -0.017 to +0.061 | +0.8 | Granada, Las Palmas, Espanyol |
| Pep Guardiola | 410 | +0.022 | -0.013 to +0.056 | +0.8 | Manchester City, Bayern Munich |
| Adi Hütter | 204 | +0.020 | -0.017 to +0.058 | +0.8 | Eintracht Frankfurt, Monaco, Borussia M.Gladbach |
| Thiago Motta | 145 | +0.019 | -0.019 to +0.058 | +0.7 | Bologna, Spezia, Juventus |
| Stefano Pioli | 344 | +0.018 | -0.017 to +0.053 | +0.7 | AC Milan, Lazio, Fiorentina |
| Oliver Glasner | 187 | +0.017 | -0.021 to +0.055 | +0.6 | Wolfsburg, Eintracht Frankfurt, Crystal Palace |
| Claudio Ranieri | 274 | +0.017 | -0.020 to +0.053 | +0.6 | Sampdoria, Leicester, Nantes |
| Andoni Iraola | 152 | +0.017 | -0.022 to +0.055 | +0.6 | Rayo Vallecano, Bournemouth |

### Bottom 10

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Martin Schmidt | 131 | -0.014 | -0.053 to +0.025 | -0.5 | Mainz 05, Augsburg, Wolfsburg |
| Massimiliano Allegri | 302 | -0.014 | -0.050 to +0.022 | -0.5 | Juventus |
| Jorge Sampaoli | 114 | -0.014 | -0.053 to +0.025 | -0.5 | Sevilla, Marseille, Rennes |
| Christophe Galtier | 313 | -0.016 | -0.052 to +0.019 | -0.6 | Lille, Saint-Etienne, Nice |
| Mauricio Pochettino | 299 | -0.017 | -0.053 to +0.019 | -0.6 | Tottenham, Paris Saint Germain, Chelsea |
| Florian Kohfeldt | 150 | -0.018 | -0.057 to +0.021 | -0.7 | Werder Bremen, Wolfsburg |
| Unai Emery | 391 | -0.018 | -0.053 to +0.016 | -0.7 | Aston Villa, Villarreal, Sevilla |
| Paulo Sousa | 138 | -0.021 | -0.060 to +0.018 | -0.8 | Fiorentina, Bordeaux, Salernitana |
| José Mourinho | 301 | -0.024 | -0.060 to +0.012 | -0.9 | Roma, Manchester United, Tottenham |
| Eduardo Berizzo | 145 | -0.024 | -0.063 to +0.015 | -0.9 | Celta Vigo, Sevilla, Athletic Club |

Managers whose 90% interval excludes 0: 0 above, 0 below, of 128.
