# Phase 1 pilot: is second-half outperformance a manager trait? (spec: no2hreds)

Data: 17,094 matches, 34,188 team-matches, Big-5 leagues 2014/15–2024/25, 559 managers. Outcome: 2nd-half net non-penalty xG residual (match-level SD σ = 0.750).

## 1. How much do managers truly differ?

- Managers with ≥38 matches: 238
- SD of true manager effects τ = **0.040 net xG per 2nd half** (90% CI for τ²: [0.0004, 0.0027]; τ² estimate 0.0016)
- Over a 38-match season that is ±1.5 net xG for a 1-SD manager
- Share of match-level variance due to manager (ICC): 0.28%
- Matches needed for a manager estimate with reliability 0.7: **834**

## 2. Split-half reliability (odd vs even matches)

- Managers with ≥76 matches: 162
- r = **0.18** (90% CI 0.06 to 0.31); Spearman-Brown full-sample reliability = 0.31

## 3–5. Does it persist?

| Test | r | 90% CI | pairs |
|---|---|---|---|
| Same manager, consecutive seasons (≥19 matches each) | 0.11 | 0.04 to 0.17 | 491 |
| **Same manager, different clubs** (≥38 matches each) | 0.20 | 0.00 to 0.38 | 64 |
| Same club, different managers (≥38 matches each) | 0.07 | -0.09 to 0.26 | 80 |

Reading: a real manager skill should show positive r in rows 1–2, and row 2 > row 3 (it travels with the manager, not the club).

## Power check for the cross-club test

- Average spell length in the cross-club test: 77 matches
- If the whole manager effect travelled between clubs, expected r ≈ **0.18**
- Observed r = 0.20; probability of observing r this low under full portability (simulation): **0.579**
- Small probability = the test had the power to detect a portable skill and did not find one.

## Verdict

**GO (tentative):** there is detectable, persistent manager-level variance. Proceed to Phase 2 (crossed manager/team model, placebo break, window split).

## Diagnostics: does the effect still track team quality?

- corr(manager effect, average pre-match strength) = 0.05
- corr(manager effect, average 1st-half net xG) = 0.06
- Near 0 = the score is no longer a proxy for 'manages a dominant team'.

## Provisional leaderboard (shrunk; ≥114 matches; NOT final)

Effects are shrunk toward 0 in proportion to how noisy each manager's estimate is. Intervals that cross 0 mean we cannot tell the manager from average.

### Top 15

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Roberto De Zerbi | 223 | +0.074 | +0.023 to +0.125 | +2.8 | Sassuolo, Brighton, Marseille |
| Julian Nagelsmann | 224 | +0.055 | +0.004 to +0.106 | +2.1 | Hoffenheim, RasenBallsport Leipzig, Bayern Munich |
| Luis Enrique | 157 | +0.054 | -0.000 to +0.108 | +2.1 | Barcelona, Paris Saint Germain |
| Thomas Tuchel | 228 | +0.046 | -0.005 to +0.097 | +1.7 | Paris Saint Germain, Borussia Dortmund, Chelsea |
| Thomas Frank | 139 | +0.044 | -0.011 to +0.100 | +1.7 | Brentford |
| Paulo Fonseca | 157 | +0.039 | -0.015 to +0.094 | +1.5 | Lille, Roma, AC Milan |
| Siniša Mihajlović | 209 | +0.039 | -0.013 to +0.091 | +1.5 | Bologna, Torino, Sampdoria |
| Thiago Motta | 130 | +0.037 | -0.019 to +0.093 | +1.4 | Bologna, Spezia, Juventus |
| Claudio Ranieri | 237 | +0.035 | -0.016 to +0.085 | +1.3 | Leicester, Sampdoria, Roma |
| Peter Bosz | 123 | +0.034 | -0.023 to +0.090 | +1.3 | Bayer Leverkusen, Lyon, Borussia Dortmund |
| Abelardo | 121 | +0.031 | -0.025 to +0.087 | +1.2 | Alaves, Sporting Gijon, Espanyol |
| Andoni Iraola | 132 | +0.030 | -0.026 to +0.086 | +1.1 | Bournemouth, Rayo Vallecano |
| Peter Stöger | 122 | +0.030 | -0.026 to +0.086 | +1.1 | FC Cologne, Borussia Dortmund |
| Leonardo Jardim | 170 | +0.030 | -0.024 to +0.083 | +1.1 | Monaco |
| Patrick Vieira | 180 | +0.029 | -0.024 to +0.082 | +1.1 | Nice, Crystal Palace, Strasbourg |

### Bottom 10

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Mikel Arteta | 187 | -0.025 | -0.078 to +0.028 | -1.0 | Arsenal |
| Michel Der Zakarian | 278 | -0.025 | -0.074 to +0.023 | -1.0 | Montpellier, Nantes, Brest |
| Eddie Howe | 307 | -0.026 | -0.073 to +0.022 | -1.0 | Bournemouth, Newcastle United |
| Zinédine Zidane | 159 | -0.026 | -0.080 to +0.028 | -1.0 | Real Madrid |
| Florian Kohfeldt | 132 | -0.028 | -0.084 to +0.028 | -1.1 | Werder Bremen, Wolfsburg |
| Unai Emery | 342 | -0.033 | -0.080 to +0.013 | -1.3 | Aston Villa, Villarreal, Paris Saint Germain |
| Paulo Sousa | 115 | -0.038 | -0.095 to +0.018 | -1.5 | Fiorentina, Bordeaux, Salernitana |
| Eduardo Berizzo | 118 | -0.039 | -0.095 to +0.018 | -1.5 | Celta Vigo, Sevilla, Athletic Club |
| Antoine Kombouaré | 240 | -0.042 | -0.092 to +0.009 | -1.6 | Nantes, Guingamp, Lens |
| José Mourinho | 258 | -0.046 | -0.096 to +0.004 | -1.7 | Manchester United, Roma, Tottenham |

Managers whose 90% interval excludes 0: 2 above, 0 below, of 109.
