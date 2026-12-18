# Phase 1 pilot: is second-half outperformance a manager trait? (spec: prevstrength)

Data: 13,198 matches, 26,396 team-matches, Big-5 leagues 2014/15–2024/25, 476 managers. Outcome: 2nd-half net non-penalty xG residual (match-level SD σ = 0.761).

## 1. How much do managers truly differ?

- Managers with ≥38 matches: 190
- SD of true manager effects τ = **0.060 net xG per 2nd half** (90% CI for τ²: [0.0015, 0.0059]; τ² estimate 0.0036)
- Over a 38-match season that is ±2.3 net xG for a 1-SD manager
- Share of match-level variance due to manager (ICC): 0.62%
- Matches needed for a manager estimate with reliability 0.7: **373**

## 2. Split-half reliability (odd vs even matches)

- Managers with ≥76 matches: 132
- r = **0.24** (90% CI 0.06 to 0.41); Spearman-Brown full-sample reliability = 0.39

## 3–5. Does it persist?

| Test | r | 90% CI | pairs |
|---|---|---|---|
| Same manager, consecutive seasons (≥19 matches each) | 0.12 | 0.05 to 0.20 | 373 |
| **Same manager, different clubs** (≥38 matches each) | 0.24 | 0.02 to 0.42 | 48 |
| Same club, different managers (≥38 matches each) | -0.13 | -0.29 to 0.05 | 63 |

Reading: a real manager skill should show positive r in rows 1–2, and row 2 > row 3 (it travels with the manager, not the club).

## Power check for the cross-club test

- Average spell length in the cross-club test: 73 matches
- If the whole manager effect travelled between clubs, expected r ≈ **0.31**
- Observed r = 0.24; probability of observing r this low under full portability (simulation): **0.272**
- Small probability = the test had the power to detect a portable skill and did not find one.

## Verdict

**GO (tentative):** there is detectable, persistent manager-level variance. Proceed to Phase 2 (crossed manager/team model, placebo break, window split).

## Diagnostics: does the effect still track team quality?

- corr(manager effect, average pre-match strength) = 0.15
- corr(manager effect, average 1st-half net xG) = 0.14
- Near 0 = the score is no longer a proxy for 'manages a dominant team'.

## Provisional leaderboard (shrunk; ≥114 matches; NOT final)

Effects are shrunk toward 0 in proportion to how noisy each manager's estimate is. Intervals that cross 0 mean we cannot tell the manager from average.

### Top 15

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Paulo Fonseca | 153 | +0.092 | +0.022 to +0.163 | +3.5 | Roma, Lille, AC Milan |
| Julian Nagelsmann | 214 | +0.087 | +0.023 to +0.152 | +3.3 | Hoffenheim, RasenBallsport Leipzig, Bayern Munich |
| Thomas Tuchel | 225 | +0.085 | +0.021 to +0.149 | +3.2 | Paris Saint Germain, Borussia Dortmund, Chelsea |
| Thiago Motta | 122 | +0.080 | +0.006 to +0.155 | +3.1 | Bologna, Spezia, Juventus |
| Vincenzo Italiano | 128 | +0.080 | +0.006 to +0.154 | +3.0 | Fiorentina, Bologna |
| Nuno Espírito Santo | 131 | +0.078 | +0.004 to +0.151 | +3.0 | Wolverhampton Wanderers, Nottingham Forest, Valencia |
| Peter Bosz | 119 | +0.074 | -0.001 to +0.149 | +2.8 | Bayer Leverkusen, Lyon, Borussia Dortmund |
| Roberto De Zerbi | 193 | +0.072 | +0.005 to +0.138 | +2.7 | Sassuolo, Brighton, Marseille |
| Oliver Glasner | 161 | +0.065 | -0.005 to +0.135 | +2.5 | Eintracht Frankfurt, Wolfsburg, Crystal Palace |
| Marcelino | 206 | +0.060 | -0.005 to +0.126 | +2.3 | Villarreal, Valencia, Athletic Club |
| Antonio Conte | 206 | +0.057 | -0.008 to +0.123 | +2.2 | Chelsea, Inter, Tottenham |
| Leonardo Jardim | 134 | +0.057 | -0.016 to +0.130 | +2.2 | Monaco |
| Adi Hütter | 176 | +0.056 | -0.013 to +0.124 | +2.1 | Eintracht Frankfurt, Monaco, Borussia M.Gladbach |
| Carlo Ancelotti | 257 | +0.048 | -0.014 to +0.109 | +1.8 | Real Madrid, Everton, Napoli |
| Siniša Mihajlović | 183 | +0.047 | -0.021 to +0.114 | +1.8 | Bologna, Torino, AC Milan |

### Bottom 10

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Zinédine Zidane | 154 | -0.038 | -0.109 to +0.032 | -1.5 | Real Madrid |
| Unai Emery | 298 | -0.039 | -0.098 to +0.019 | -1.5 | Aston Villa, Villarreal, Paris Saint Germain |
| Jagoba Arrasate | 160 | -0.041 | -0.111 to +0.029 | -1.6 | Osasuna, Mallorca |
| Quique Sánchez Flores | 137 | -0.042 | -0.115 to +0.031 | -1.6 | Espanyol, Getafe, Sevilla |
| Mikel Arteta | 176 | -0.048 | -0.117 to +0.020 | -1.8 | Arsenal |
| Bruno Génésio | 228 | -0.049 | -0.113 to +0.015 | -1.9 | Lyon, Rennes, Lille |
| Florian Kohfeldt | 130 | -0.052 | -0.125 to +0.022 | -2.0 | Werder Bremen, Wolfsburg |
| José Mourinho | 223 | -0.065 | -0.129 to -0.001 | -2.5 | Roma, Manchester United, Tottenham |
| Antoine Kombouaré | 213 | -0.069 | -0.134 to -0.004 | -2.6 | Nantes, Guingamp, Dijon |
| Paulo Sousa | 117 | -0.072 | -0.147 to +0.003 | -2.7 | Fiorentina, Bordeaux, Salernitana |

Managers whose 90% interval excludes 0: 7 above, 2 below, of 81.
