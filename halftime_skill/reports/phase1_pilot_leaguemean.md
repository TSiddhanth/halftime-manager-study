# Phase 1 pilot: is second-half outperformance a manager trait? (spec: leaguemean)

Data: 19,818 matches, 39,636 team-matches, Big-5 leagues 2014/15–2024/25, 564 managers. Outcome: 2nd-half net non-penalty xG residual (match-level SD σ = 0.762).

## 1. How much do managers truly differ?

- Managers with ≥38 matches: 274
- SD of true manager effects τ = **0.088 net xG per 2nd half** (90% CI for τ²: [0.0052, 0.0104]; τ² estimate 0.0078)
- Over a 38-match season that is ±3.3 net xG for a 1-SD manager
- Share of match-level variance due to manager (ICC): 1.32%
- Matches needed for a manager estimate with reliability 0.7: **175**

## 2. Split-half reliability (odd vs even matches)

- Managers with ≥76 matches: 175
- r = **0.39** (90% CI 0.26 to 0.51); Spearman-Brown full-sample reliability = 0.57

## 3–5. Does it persist?

| Test | r | 90% CI | pairs |
|---|---|---|---|
| Same manager, consecutive seasons (≥19 matches each) | 0.34 | 0.25 to 0.42 | 543 |
| **Same manager, different clubs** (≥38 matches each) | 0.09 | -0.13 to 0.30 | 93 |
| Same club, different managers (≥38 matches each) | 0.13 | -0.03 to 0.29 | 101 |

Reading: a real manager skill should show positive r in rows 1–2, and row 2 > row 3 (it travels with the manager, not the club).

## Power check for the cross-club test

- Average spell length in the cross-club test: 78 matches
- If the whole manager effect travelled between clubs, expected r ≈ **0.51**
- Observed r = 0.09; probability of observing r this low under full portability (simulation): **0.000**
- Small probability = the test had the power to detect a portable skill and did not find one.

## Verdict

**GO (tentative):** there is detectable, persistent manager-level variance. Proceed to Phase 2 (crossed manager/team model, placebo break, window split).

## Diagnostics: does the effect still track team quality?

- corr(manager effect, average pre-match strength) = 0.26
- corr(manager effect, average 1st-half net xG) = 0.39
- Near 0 = the score is no longer a proxy for 'manages a dominant team'.

## Provisional leaderboard (shrunk; ≥114 matches; NOT final)

Effects are shrunk toward 0 in proportion to how noisy each manager's estimate is. Intervals that cross 0 mean we cannot tell the manager from average.

### Top 15

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Pep Guardiola | 410 | +0.141 | +0.084 to +0.198 | +5.4 | Manchester City, Bayern Munich |
| Luis Enrique | 181 | +0.140 | +0.061 to +0.218 | +5.3 | Barcelona, Paris Saint Germain |
| Thomas Tuchel | 256 | +0.134 | +0.065 to +0.203 | +5.1 | Paris Saint Germain, Borussia Dortmund, Chelsea |
| Julian Nagelsmann | 243 | +0.115 | +0.045 to +0.186 | +4.4 | Hoffenheim, RasenBallsport Leipzig, Bayern Munich |
| Andoni Iraola | 152 | +0.102 | +0.018 to +0.185 | +3.9 | Rayo Vallecano, Bournemouth |
| Leonardo Jardim | 195 | +0.100 | +0.024 to +0.177 | +3.8 | Monaco |
| Arsène Wenger | 152 | +0.096 | +0.012 to +0.179 | +3.6 | Arsenal |
| Niko Kovac | 252 | +0.095 | +0.025 to +0.164 | +3.6 | Eintracht Frankfurt, Wolfsburg, Monaco |
| Luca Gotti | 127 | +0.094 | +0.005 to +0.182 | +3.6 | Udinese, Spezia, Lecce |
| Peter Bosz | 140 | +0.082 | -0.004 to +0.167 | +3.1 | Bayer Leverkusen, Lyon, Borussia Dortmund |
| Brendan Rodgers | 198 | +0.077 | +0.001 to +0.152 | +2.9 | Leicester, Liverpool |
| Ronald Koeman | 171 | +0.068 | -0.012 to +0.148 | +2.6 | Southampton, Barcelona, Everton |
| Peter Stöger | 135 | +0.068 | -0.019 to +0.154 | +2.6 | FC Cologne, Borussia Dortmund |
| Maurizio Sarri | 332 | +0.066 | +0.004 to +0.128 | +2.5 | Napoli, Lazio, Empoli |
| Marco Silva | 209 | +0.064 | -0.010 to +0.139 | +2.4 | Fulham, Everton, Watford |

### Bottom 10

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Dean Smith | 122 | -0.081 | -0.170 to +0.008 | -3.1 | Aston Villa, Norwich, Leicester |
| Míchel | 231 | -0.084 | -0.156 to -0.012 | -3.2 | Girona, Marseille, Malaga |
| Paco Jémez | 114 | -0.096 | -0.187 to -0.005 | -3.6 | Rayo Vallecano, Las Palmas, Granada |
| Florian Kohfeldt | 150 | -0.098 | -0.181 to -0.014 | -3.7 | Werder Bremen, Wolfsburg |
| Martin Schmidt | 131 | -0.100 | -0.187 to -0.013 | -3.8 | Mainz 05, Augsburg, Wolfsburg |
| Steve Bruce | 122 | -0.105 | -0.194 to -0.016 | -4.0 | Newcastle United, Hull |
| Vincenzo Italiano | 190 | -0.107 | -0.184 to -0.030 | -4.1 | Fiorentina, Spezia, Bologna |
| Eduardo Berizzo | 145 | -0.114 | -0.199 to -0.029 | -4.3 | Celta Vigo, Sevilla, Athletic Club |
| Eddie Howe | 331 | -0.127 | -0.189 to -0.064 | -4.8 | Bournemouth, Newcastle United |
| Mikel Arteta | 209 | -0.229 | -0.303 to -0.154 | -8.7 | Arsenal |

Managers whose 90% interval excludes 0: 11 above, 13 below, of 128.
