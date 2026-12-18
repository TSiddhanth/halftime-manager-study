# Phase 1 pilot: is second-half outperformance a manager trait? (spec: prevstrength)

Data: 13,198 matches, 26,396 team-matches, Big-5 leagues 2014/15–2024/25, 476 managers. Outcome: 2nd-half net non-penalty xG residual (match-level SD σ = 0.753).

## 1. How much do managers truly differ?

- Managers with ≥38 matches: 190
- SD of true manager effects τ = **0.073 net xG per 2nd half** (90% CI for τ²: [0.0030, 0.0078]; τ² estimate 0.0053)
- Over a 38-match season that is ±2.8 net xG for a 1-SD manager
- Share of match-level variance due to manager (ICC): 0.93%
- Matches needed for a manager estimate with reliability 0.7: **249**

## 2. Split-half reliability (odd vs even matches)

- Managers with ≥76 matches: 132
- r = **0.33** (90% CI 0.16 to 0.47); Spearman-Brown full-sample reliability = 0.50

## 3–5. Does it persist?

| Test | r | 90% CI | pairs |
|---|---|---|---|
| Same manager, consecutive seasons (≥19 matches each) | 0.15 | 0.07 to 0.24 | 373 |
| **Same manager, different clubs** (≥38 matches each) | 0.15 | -0.17 to 0.40 | 48 |
| Same club, different managers (≥38 matches each) | -0.12 | -0.32 to 0.08 | 63 |

Reading: a real manager skill should show positive r in rows 1–2, and row 2 > row 3 (it travels with the manager, not the club).

## Power check for the cross-club test

- Average spell length in the cross-club test: 73 matches
- If the whole manager effect travelled between clubs, expected r ≈ **0.41**
- Observed r = 0.15; probability of observing r this low under full portability (simulation): **0.026**
- Small probability = the test had the power to detect a portable skill and did not find one.

## Verdict

**GO (tentative):** there is detectable, persistent manager-level variance. Proceed to Phase 2 (crossed manager/team model, placebo break, window split).

## Diagnostics: does the effect still track team quality?

- corr(manager effect, average pre-match strength) = 0.22
- corr(manager effect, average 1st-half net xG) = 0.21
- Near 0 = the score is no longer a proxy for 'manages a dominant team'.

## Provisional leaderboard (shrunk; ≥114 matches; NOT final)

Effects are shrunk toward 0 in proportion to how noisy each manager's estimate is. Intervals that cross 0 mean we cannot tell the manager from average.

### Top 15

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Thomas Tuchel | 225 | +0.117 | +0.049 to +0.185 | +4.5 | Paris Saint Germain, Borussia Dortmund, Chelsea |
| Adi Hütter | 176 | +0.096 | +0.022 to +0.169 | +3.6 | Eintracht Frankfurt, Monaco, Borussia M.Gladbach |
| Peter Bosz | 119 | +0.091 | +0.009 to +0.174 | +3.5 | Bayer Leverkusen, Lyon, Borussia Dortmund |
| Leonardo Jardim | 134 | +0.081 | +0.001 to +0.160 | +3.1 | Monaco |
| Julian Nagelsmann | 214 | +0.078 | +0.009 to +0.147 | +3.0 | Hoffenheim, RasenBallsport Leipzig, Bayern Munich |
| Brendan Rodgers | 135 | +0.076 | -0.003 to +0.156 | +2.9 | Leicester, Liverpool |
| Pep Guardiola | 318 | +0.074 | +0.014 to +0.134 | +2.8 | Manchester City, Bayern Munich |
| Sebastian Hoeneß | 128 | +0.067 | -0.013 to +0.148 | +2.6 | VfB Stuttgart, Hoffenheim |
| Antonio Conte | 206 | +0.064 | -0.006 to +0.134 | +2.4 | Chelsea, Inter, Tottenham |
| Luis Enrique | 121 | +0.063 | -0.019 to +0.145 | +2.4 | Barcelona, Paris Saint Germain |
| Niko Kovac | 221 | +0.060 | -0.009 to +0.128 | +2.3 | Eintracht Frankfurt, Wolfsburg, Monaco |
| Siniša Mihajlović | 183 | +0.054 | -0.019 to +0.126 | +2.0 | Bologna, Torino, AC Milan |
| Diego Simeone | 320 | +0.053 | -0.007 to +0.113 | +2.0 | Atletico Madrid |
| Nuno Espírito Santo | 131 | +0.049 | -0.031 to +0.130 | +1.9 | Wolverhampton Wanderers, Nottingham Forest, Valencia |
| Maurizio Sarri | 248 | +0.045 | -0.021 to +0.111 | +1.7 | Napoli, Lazio, Chelsea |

### Bottom 10

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Ralph Hasenhüttl | 193 | -0.045 | -0.116 to +0.027 | -1.7 | Southampton, Wolfsburg, RasenBallsport Leipzig |
| Paulo Sousa | 117 | -0.045 | -0.128 to +0.038 | -1.7 | Fiorentina, Bordeaux, Salernitana |
| Carlo Ancelotti | 257 | -0.047 | -0.112 to +0.018 | -1.8 | Real Madrid, Everton, Napoli |
| Imanol Alguacil | 218 | -0.055 | -0.123 to +0.014 | -2.1 | Real Sociedad |
| Rolando Maran | 158 | -0.060 | -0.136 to +0.016 | -2.3 | Chievo, Cagliari, Genoa |
| Florian Kohfeldt | 130 | -0.065 | -0.145 to +0.016 | -2.5 | Werder Bremen, Wolfsburg |
| José Mourinho | 223 | -0.066 | -0.134 to +0.002 | -2.5 | Roma, Manchester United, Tottenham |
| Míchel | 125 | -0.098 | -0.179 to -0.017 | -3.7 | Girona, Marseille, Malaga |
| Antoine Kombouaré | 213 | -0.113 | -0.183 to -0.044 | -4.3 | Nantes, Guingamp, Dijon |
| Mikel Arteta | 176 | -0.119 | -0.193 to -0.046 | -4.5 | Arsenal |

Managers whose 90% interval excludes 0: 6 above, 3 below, of 81.
