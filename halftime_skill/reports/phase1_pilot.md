# Phase 1 pilot: is second-half outperformance a manager trait? (spec: own-level v2)

Data: 19,818 matches, 39,636 team-matches, Big-5 leagues 2014/15–2024/25, 564 managers. Outcome: 2nd-half net non-penalty xG residual (match-level SD σ = 0.749).

## 1. How much do managers truly differ?

- Managers with ≥38 matches: 274
- SD of true manager effects τ = **0.022 net xG per 2nd half** (90% CI for τ²: [-0.0004, 0.0014]; τ² estimate 0.0005)
- Over a 38-match season that is ±0.8 net xG for a 1-SD manager
- Share of match-level variance due to manager (ICC): 0.09%
- Matches needed for a manager estimate with reliability 0.7: **2,668**

## 2. Split-half reliability (odd vs even matches)

- Managers with ≥76 matches: 175
- r = **0.18** (90% CI 0.05 to 0.29); Spearman-Brown full-sample reliability = 0.30

## 3–5. Does it persist?

| Test | r | 90% CI | pairs |
|---|---|---|---|
| Same manager, consecutive seasons (≥19 matches each) | 0.09 | 0.03 to 0.16 | 543 |
| **Same manager, different clubs** (≥38 matches each) | 0.22 | 0.06 to 0.35 | 93 |
| Same club, different managers (≥38 matches each) | 0.03 | -0.12 to 0.18 | 101 |

Reading: a real manager skill should show positive r in rows 1–2, and row 2 > row 3 (it travels with the manager, not the club).

## Power check for the cross-club test

- Average spell length in the cross-club test: 78 matches
- If the whole manager effect travelled between clubs, expected r ≈ **0.06**
- Observed r = 0.22; probability of observing r this low under full portability (simulation): **0.931**
- Small probability = the test had the power to detect a portable skill and did not find one.

## Verdict

**GO (tentative):** there is detectable, persistent manager-level variance. Proceed to Phase 2 (crossed manager/team model, placebo break, window split).

## Diagnostics: does the effect still track team quality?

- corr(manager effect, average pre-match strength) = 0.10
- corr(manager effect, average 1st-half net xG) = 0.08
- Near 0 = the score is no longer a proxy for 'manages a dominant team'.

## Provisional leaderboard (shrunk; ≥114 matches; NOT final)

Effects are shrunk toward 0 in proportion to how noisy each manager's estimate is. Intervals that cross 0 mean we cannot tell the manager from average.

### Top 15

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Roberto De Zerbi | 259 | +0.030 | -0.003 to +0.062 | +1.1 | Sassuolo, Brighton, Marseille |
| Thomas Tuchel | 256 | +0.025 | -0.008 to +0.058 | +0.9 | Paris Saint Germain, Borussia Dortmund, Chelsea |
| Luis Enrique | 181 | +0.022 | -0.012 to +0.056 | +0.8 | Barcelona, Paris Saint Germain |
| Paulo Fonseca | 180 | +0.022 | -0.012 to +0.056 | +0.8 | Roma, Lille, AC Milan |
| Julian Nagelsmann | 243 | +0.021 | -0.012 to +0.055 | +0.8 | Hoffenheim, RasenBallsport Leipzig, Bayern Munich |
| Diego Martínez | 132 | +0.020 | -0.014 to +0.055 | +0.8 | Granada, Las Palmas, Espanyol |
| Thomas Frank | 152 | +0.019 | -0.015 to +0.053 | +0.7 | Brentford |
| Thiago Motta | 145 | +0.015 | -0.019 to +0.050 | +0.6 | Bologna, Spezia, Juventus |
| Siniša Mihajlović | 252 | +0.015 | -0.018 to +0.048 | +0.6 | Bologna, Torino, Sampdoria |
| Claudio Ranieri | 274 | +0.014 | -0.018 to +0.047 | +0.5 | Sampdoria, Leicester, Nantes |
| Adi Hütter | 204 | +0.014 | -0.020 to +0.048 | +0.5 | Eintracht Frankfurt, Monaco, Borussia M.Gladbach |
| Antonio Conte | 246 | +0.013 | -0.020 to +0.046 | +0.5 | Chelsea, Inter, Tottenham |
| Leonardo Jardim | 195 | +0.013 | -0.021 to +0.047 | +0.5 | Monaco |
| Stefano Pioli | 344 | +0.013 | -0.019 to +0.045 | +0.5 | AC Milan, Lazio, Fiorentina |
| Peter Stöger | 135 | +0.012 | -0.022 to +0.047 | +0.5 | FC Cologne, Borussia Dortmund |

### Bottom 10

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Steve Bruce | 122 | -0.011 | -0.046 to +0.023 | -0.4 | Newcastle United, Hull |
| Mauricio Pochettino | 299 | -0.012 | -0.044 to +0.021 | -0.4 | Tottenham, Paris Saint Germain, Chelsea |
| Florian Kohfeldt | 150 | -0.012 | -0.046 to +0.022 | -0.5 | Werder Bremen, Wolfsburg |
| Christophe Galtier | 313 | -0.012 | -0.045 to +0.020 | -0.5 | Lille, Saint-Etienne, Nice |
| Jorge Sampaoli | 114 | -0.013 | -0.047 to +0.022 | -0.5 | Sevilla, Marseille, Rennes |
| Martin Schmidt | 131 | -0.014 | -0.049 to +0.020 | -0.5 | Mainz 05, Augsburg, Wolfsburg |
| Paulo Sousa | 138 | -0.014 | -0.049 to +0.020 | -0.5 | Fiorentina, Bordeaux, Salernitana |
| José Mourinho | 301 | -0.018 | -0.050 to +0.015 | -0.7 | Roma, Manchester United, Tottenham |
| Unai Emery | 391 | -0.019 | -0.051 to +0.012 | -0.7 | Aston Villa, Villarreal, Sevilla |
| Eduardo Berizzo | 145 | -0.021 | -0.056 to +0.013 | -0.8 | Celta Vigo, Sevilla, Athletic Club |

Managers whose 90% interval excludes 0: 0 above, 0 below, of 128.
