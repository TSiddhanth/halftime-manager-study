# Phase 1 pilot: is second-half outperformance a manager trait? (spec: no2hreds)

Data: 17,094 matches, 34,188 team-matches, Big-5 leagues 2014/15–2024/25, 559 managers. Outcome: 2nd-half net non-penalty xG residual (match-level SD σ = 0.749).

## 1. How much do managers truly differ?

- Managers with ≥38 matches: 238
- SD of true manager effects τ = **0.067 net xG per 2nd half** (90% CI for τ²: [0.0026, 0.0066]; τ² estimate 0.0045)
- Over a 38-match season that is ±2.5 net xG for a 1-SD manager
- Share of match-level variance due to manager (ICC): 0.79%
- Matches needed for a manager estimate with reliability 0.7: **293**

## 2. Split-half reliability (odd vs even matches)

- Managers with ≥76 matches: 162
- r = **0.23** (90% CI 0.10 to 0.36); Spearman-Brown full-sample reliability = 0.38

## 3–5. Does it persist?

| Test | r | 90% CI | pairs |
|---|---|---|---|
| Same manager, consecutive seasons (≥19 matches each) | 0.15 | 0.06 to 0.23 | 491 |
| **Same manager, different clubs** (≥38 matches each) | 0.09 | -0.14 to 0.31 | 64 |
| Same club, different managers (≥38 matches each) | 0.09 | -0.07 to 0.25 | 80 |

Reading: a real manager skill should show positive r in rows 1–2, and row 2 > row 3 (it travels with the manager, not the club).

## Power check for the cross-club test

- Average spell length in the cross-club test: 77 matches
- If the whole manager effect travelled between clubs, expected r ≈ **0.38**
- Observed r = 0.09; probability of observing r this low under full portability (simulation): **0.010**
- Small probability = the test had the power to detect a portable skill and did not find one.

## Verdict

**GO (tentative):** there is detectable, persistent manager-level variance. Proceed to Phase 2 (crossed manager/team model, placebo break, window split).

## Diagnostics: does the effect still track team quality?

- corr(manager effect, average pre-match strength) = 0.11
- corr(manager effect, average 1st-half net xG) = 0.11
- Near 0 = the score is no longer a proxy for 'manages a dominant team'.

## Provisional leaderboard (shrunk; ≥114 matches; NOT final)

Effects are shrunk toward 0 in proportion to how noisy each manager's estimate is. Intervals that cross 0 mean we cannot tell the manager from average.

### Top 15

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Peter Bosz | 123 | +0.089 | +0.011 to +0.167 | +3.4 | Bayer Leverkusen, Lyon, Borussia Dortmund |
| Andoni Iraola | 132 | +0.087 | +0.010 to +0.164 | +3.3 | Bournemouth, Rayo Vallecano |
| Pep Guardiola | 385 | +0.087 | +0.032 to +0.141 | +3.3 | Manchester City, Bayern Munich |
| Leonardo Jardim | 170 | +0.086 | +0.015 to +0.158 | +3.3 | Monaco |
| Thomas Tuchel | 228 | +0.081 | +0.016 to +0.147 | +3.1 | Paris Saint Germain, Borussia Dortmund, Chelsea |
| Brendan Rodgers | 184 | +0.078 | +0.008 to +0.148 | +3.0 | Leicester, Liverpool |
| Luis Enrique | 157 | +0.075 | +0.002 to +0.149 | +2.9 | Barcelona, Paris Saint Germain |
| Julian Nagelsmann | 224 | +0.075 | +0.009 to +0.140 | +2.8 | Hoffenheim, RasenBallsport Leipzig, Bayern Munich |
| Siniša Mihajlović | 209 | +0.072 | +0.004 to +0.139 | +2.7 | Bologna, Torino, Sampdoria |
| Peter Stöger | 122 | +0.064 | -0.014 to +0.142 | +2.4 | FC Cologne, Borussia Dortmund |
| Claudio Ranieri | 237 | +0.058 | -0.007 to +0.123 | +2.2 | Leicester, Sampdoria, Roma |
| Jagoba Arrasate | 200 | +0.055 | -0.013 to +0.123 | +2.1 | Osasuna, Mallorca, Real Sociedad |
| Marco Giampaolo | 192 | +0.054 | -0.015 to +0.123 | +2.0 | Sampdoria, Empoli, Lecce |
| Niko Kovac | 214 | +0.052 | -0.015 to +0.119 | +2.0 | Eintracht Frankfurt, Wolfsburg, Monaco |
| Marco Baroni | 121 | +0.052 | -0.026 to +0.130 | +2.0 | Lecce, Verona, Lazio |

### Bottom 10

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Vincenzo Italiano | 163 | -0.046 | -0.118 to +0.027 | -1.7 | Fiorentina, Spezia, Bologna |
| José Mourinho | 258 | -0.052 | -0.115 to +0.011 | -2.0 | Manchester United, Roma, Tottenham |
| Florian Kohfeldt | 132 | -0.053 | -0.130 to +0.023 | -2.0 | Werder Bremen, Wolfsburg |
| Ralph Hasenhüttl | 260 | -0.055 | -0.118 to +0.008 | -2.1 | Southampton, RasenBallsport Leipzig, Wolfsburg |
| Antoine Kombouaré | 240 | -0.066 | -0.130 to -0.001 | -2.5 | Nantes, Guingamp, Lens |
| Massimiliano Allegri | 258 | -0.077 | -0.140 to -0.014 | -2.9 | Juventus |
| Eddie Howe | 307 | -0.079 | -0.138 to -0.019 | -3.0 | Bournemouth, Newcastle United |
| Míchel | 193 | -0.081 | -0.150 to -0.012 | -3.1 | Girona, Marseille, Malaga |
| Eduardo Berizzo | 118 | -0.088 | -0.167 to -0.009 | -3.3 | Celta Vigo, Sevilla, Athletic Club |
| Mikel Arteta | 187 | -0.157 | -0.227 to -0.088 | -6.0 | Arsenal |

Managers whose 90% interval excludes 0: 9 above, 6 below, of 109.
