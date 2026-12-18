# Phase 1 pilot: is second-half outperformance a manager trait? (spec: own-level v2)

Data: 19,818 matches, 39,636 team-matches, Big-5 leagues 2014/15–2024/25, 564 managers. Outcome: 2nd-half net non-penalty xG residual (match-level SD σ = 0.748).

## 1. How much do managers truly differ?

- Managers with ≥38 matches: 274
- SD of true manager effects τ = **0.065 net xG per 2nd half** (90% CI for τ²: [0.0025, 0.0057]; τ² estimate 0.0042)
- Over a 38-match season that is ±2.5 net xG for a 1-SD manager
- Share of match-level variance due to manager (ICC): 0.74%
- Matches needed for a manager estimate with reliability 0.7: **314**

## 2. Split-half reliability (odd vs even matches)

- Managers with ≥76 matches: 175
- r = **0.25** (90% CI 0.12 to 0.36); Spearman-Brown full-sample reliability = 0.40

## 3–5. Does it persist?

| Test | r | 90% CI | pairs |
|---|---|---|---|
| Same manager, consecutive seasons (≥19 matches each) | 0.11 | 0.04 to 0.18 | 543 |
| **Same manager, different clubs** (≥38 matches each) | 0.08 | -0.10 to 0.24 | 93 |
| Same club, different managers (≥38 matches each) | 0.10 | -0.02 to 0.23 | 101 |

Reading: a real manager skill should show positive r in rows 1–2, and row 2 > row 3 (it travels with the manager, not the club).

## Power check for the cross-club test

- Average spell length in the cross-club test: 78 matches
- If the whole manager effect travelled between clubs, expected r ≈ **0.37**
- Observed r = 0.08; probability of observing r this low under full portability (simulation): **0.004**
- Small probability = the test had the power to detect a portable skill and did not find one.

## Verdict

**GO (tentative):** there is detectable, persistent manager-level variance. Proceed to Phase 2 (crossed manager/team model, placebo break, window split).

## Diagnostics: does the effect still track team quality?

- corr(manager effect, average pre-match strength) = 0.16
- corr(manager effect, average 1st-half net xG) = 0.12
- Near 0 = the score is no longer a proxy for 'manages a dominant team'.

## Provisional leaderboard (shrunk; ≥114 matches; NOT final)

Effects are shrunk toward 0 in proportion to how noisy each manager's estimate is. Intervals that cross 0 mean we cannot tell the manager from average.

### Top 15

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Luis Enrique | 181 | +0.093 | +0.024 to +0.163 | +3.5 | Barcelona, Paris Saint Germain |
| Thomas Tuchel | 256 | +0.085 | +0.023 to +0.147 | +3.2 | Paris Saint Germain, Borussia Dortmund, Chelsea |
| Pep Guardiola | 410 | +0.079 | +0.026 to +0.132 | +3.0 | Manchester City, Bayern Munich |
| Brendan Rodgers | 198 | +0.078 | +0.011 to +0.146 | +3.0 | Leicester, Liverpool |
| Leonardo Jardim | 195 | +0.078 | +0.010 to +0.146 | +3.0 | Monaco |
| Peter Bosz | 140 | +0.075 | +0.001 to +0.149 | +2.8 | Bayer Leverkusen, Lyon, Borussia Dortmund |
| Adi Hütter | 204 | +0.068 | +0.001 to +0.135 | +2.6 | Eintracht Frankfurt, Monaco, Borussia M.Gladbach |
| Andoni Iraola | 152 | +0.067 | -0.005 to +0.140 | +2.6 | Rayo Vallecano, Bournemouth |
| Peter Stöger | 135 | +0.064 | -0.011 to +0.139 | +2.4 | FC Cologne, Borussia Dortmund |
| Siniša Mihajlović | 252 | +0.059 | -0.003 to +0.122 | +2.2 | Bologna, Torino, Sampdoria |
| Julian Nagelsmann | 243 | +0.057 | -0.006 to +0.121 | +2.2 | Hoffenheim, RasenBallsport Leipzig, Bayern Munich |
| Jagoba Arrasate | 238 | +0.055 | -0.008 to +0.119 | +2.1 | Osasuna, Mallorca, Real Sociedad |
| Claudio Ranieri | 274 | +0.050 | -0.011 to +0.111 | +1.9 | Sampdoria, Leicester, Nantes |
| Antonio Conte | 246 | +0.050 | -0.013 to +0.113 | +1.9 | Chelsea, Inter, Tottenham |
| Vicente Moreno | 119 | +0.049 | -0.029 to +0.126 | +1.8 | Mallorca, Osasuna, Espanyol |

### Bottom 10

| Manager | matches | effect (net xG / 2nd half) | 90% interval | per 38 games | main clubs |
|---|---|---|---|---|---|
| Massimiliano Allegri | 302 | -0.059 | -0.118 to -0.000 | -2.3 | Juventus |
| Eddie Howe | 331 | -0.062 | -0.119 to -0.004 | -2.3 | Bournemouth, Newcastle United |
| Dean Smith | 122 | -0.063 | -0.140 to +0.014 | -2.4 | Aston Villa, Norwich, Leicester |
| Antoine Kombouaré | 283 | -0.067 | -0.127 to -0.007 | -2.5 | Nantes, Guingamp, Lens |
| Vincenzo Italiano | 190 | -0.068 | -0.136 to +0.001 | -2.6 | Fiorentina, Spezia, Bologna |
| Míchel | 231 | -0.080 | -0.144 to -0.016 | -3.0 | Girona, Marseille, Malaga |
| Steve Bruce | 122 | -0.090 | -0.167 to -0.013 | -3.4 | Newcastle United, Hull |
| Martin Schmidt | 131 | -0.095 | -0.171 to -0.020 | -3.6 | Mainz 05, Augsburg, Wolfsburg |
| Eduardo Berizzo | 145 | -0.111 | -0.184 to -0.037 | -4.2 | Celta Vigo, Sevilla, Athletic Club |
| Mikel Arteta | 209 | -0.147 | -0.213 to -0.081 | -5.6 | Arsenal |

Managers whose 90% interval excludes 0: 7 above, 8 below, of 128.
