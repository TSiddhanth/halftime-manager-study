# Is There a Half-Time Manager? Second-Half Performance and Managerial Skill in European Football

*Working draft v0.3. All numbers from `halftime_skill/reports/`. v0.3 fixes a data bug: from 2022-23,
Understat stores home/away in a different column, and v0.2 credited every shot in 2022-23 to 2024-25 (27% of
matches) to the away team. The fix reverses v0.2's portability conclusion. v0.2 fixed a pairing bug in the
cross-club test. Every citation must be verified before submission; references are placeholders from memory.*

## Abstract (draft)

Commentators routinely credit managers with "changing the game at half-time". We test whether this reflects a
measurable, persistent managerial skill. Using 19,818 matches from Europe's five major leagues (2014/15–2024/25)
and shot-level expected goals (xG) split by half, we estimate each team's second-half net non-penalty xG relative
to a counterfactual that conditions on first-half performance, the half-time score, pre-match betting odds, the
team's own first-half level and red cards. Managers explain 0.1–0.6% of match-level variance in second-half
outperformance (SD of true effects 0.022–0.060 xG per half). A reliable estimate for a single manager would
take at least ~370 matches. The range reflects a bias we document: betting-odds strength controls absorb luck
from the manager's other matches. Within manager-seasons they reduce split-half consistency from 0.28
(previous-season control) to 0.02, so we bracket results between the two controls. The faint signal that
remains is attached to the manager, not the club. A manager's effect correlates across clubs (r = 0.22, 90%
CI 0.06–0.35, odds control; r = 0.24, 0.02–0.42, previous-season control), while the same club under
different managers shows no correlation (r = 0.03 and −0.13). Full portability is not rejected in any
specification. Half-time adjustment ability, as measurable in xG, is at most a small trait, far weaker than
media narratives imply. What little exists appears to travel with the manager.

## 1. Introduction
- The popular narrative (team talks, tactical switches) and why it matters: hiring, reputations, media analysis.
- Analogy: the "clutch hitting" debate in baseball. A widely believed skill whose year-to-year reliability turned
  out to be near zero.
- Contributions:
  1. A counterfactual design for second-half performance that separates score effects, team quality and
     regression to the mean.
  2. A reliability and portability framework (split-half, season-to-season, cross-club with a power check).
  3. Evidence that naive half-time rankings partly reward managing dominant teams.
  4. An open, reproducible pipeline built entirely from published bulk data.

## 2. Related work (verify all)
- Managerial impact on results: Bell, Brooks & Markham (2013); Muehlheusser, Schneemann & Sliwka (2016/2018);
  Bertrand & Schoar (2003) for the manager-versus-firm logic; Abowd, Kramarz & Margolis (1999) for identification
  from movers.
- Half-time and score effects: Berger & Pope (2011) on half-time deficits (basketball); Lago (2009) on match
  status; Dixon & Robinson (1998) on time-varying scoring rates.
- Second-half physical decline: Mohr, Krustrup & Bangsbo (2003).
- Reliability of sports skills and shrinkage: Efron & Morris; the sabermetrics clutch literature.

## 3. Data
- Understat shot-level xG (2014/15–2024/25, Big-5); Transfermarkt (managers, card and substitution minutes);
  football-data.co.uk (official half-time scores, closing odds). All published bulk files; no scraping.
- Linking without shared IDs: 99.97% of 19,828 matches linked across all three sources.
- Half assignment: Understat codes first-half stoppage time as minutes 45–48. The naive minute rule misassigns
  5.4% of matches' half-time goal counts. Shot order alone (96.3%), then constraining with the official HT score,
  pins every goal. Residual error is limited to non-goal shots in first-half stoppage time.
- Sample: 39,636 team-matches, 564 managers; 175 with ≥76 matches, 128 with ≥114.

## 4. Method

### 4.1 Counterfactual (stage 1)
One row per match (home perspective; away residual = −home residual, because the outcome is antisymmetric):

Y = 2H net npxG ~ team & opponent 1H npxG + HT state (−2..+2) × strength + strength² + P(over 2.5)
  + team & opponent own-season leave-one-out 1H net npxG + red cards by half + league-season FE.

- Strength = P(win) − P(loss) from closing odds (margin removed).
- The own-level term is essential. Without it, a dominant team's strong first half is partly read as luck,
  and its second half then looks like outperformance. Only first-half levels are used, because a second-half
  level would absorb the very effect being measured.
- R² = 0.27; residual SD σ = 0.749 net xG per half.

### 4.2 Manager effects (stage 2)
- Method-of-moments variance decomposition: τ² = Var(manager means) − mean(σ²/n).
- Reliability:
  - split-half (odd/even matches, Spearman-Brown)
  - consecutive seasons (≥19 matches each)
  - **cross-club** (first two spells of ≥38 matches)
  - same club under different managers (control)
- Power: simulate the cross-club correlation under full portability of τ², given the observed spell lengths.
- Empirical-Bayes shrinkage for the descriptive leaderboard.

## 5. Results

| | Naive (league-mean RTM) | **Main (own-level)** | Main, no 2H red cards |
|---|---|---|---|
| SD of true manager effects (xG / half) | 0.025 | **0.022** | 0.040 |
| ICC | 0.11% | **0.09%** | 0.28% |
| Matches for reliability 0.7 | 2,046 | **2,668** | 834 |
| Split-half r | 0.19 | **0.18** (0.05–0.29) | 0.18 |
| Consecutive seasons r | 0.13 | **0.09** (0.03–0.16) | 0.11 |
| Same manager, different clubs r | 0.27 | **0.22** (0.06–0.35) | 0.20 (0.00–0.38) |
| Same club, different managers r | 0.02 | 0.03 (−0.12–0.18) | 0.07 |
| corr(effect, 1H dominance) | 0.17 | 0.08 | 0.06 |

- **Portability:** under the odds control, the expected cross-club r under full portability is only 0.06,
  because τ² is tiny. The observed 0.22 exceeds it, so P(r ≤ observed | full portability) = 0.93. Full
  portability cannot be rejected. The same-club, different-manager correlation (0.03) is near zero, so the
  residual signature belongs to the manager, not the club. That observed r exceeds what τ² implies suggests
  the odds-based τ² is understated (see leakage below).
- **Odds leakage and bracketing.** Points residuals for leading teams show *negative* split-half reliability
  across managers, so managers' averages vary less than chance allows. Closing odds are set from past
  results, so a manager's lucky matches (and the reputation they create) raise expectations in his other
  matches. A random split within manager-seasons shows the size of the bias
  (`game_management/reports/leakage_check.md`). For 2nd-half net npxG, split-half r is 0.64 raw, 0.28 with
  previous-season strength, and 0.02 with own-match odds. We therefore re-estimate with strength =
  previous-season team strength difference (promoted teams dropped; 26,396 team-matches):

  | | Odds control (biased ↓) | Previous-season control (biased ↑) |
  |---|---|---|
  | τ (xG / half) | 0.022 | 0.060 |
  | Split-half r | 0.18 | 0.24 (0.06–0.41) |
  | Consecutive seasons r | 0.09 | 0.12 |
  | Same manager, different clubs r | 0.22 (93 managers) | 0.24 (0.02 to 0.42; 48) |
  | Same club, different managers r | 0.03 | −0.13 |
  | Expected r if fully portable | 0.06 | 0.31 |
  | P(r this low under full portability) | 0.93 | 0.27 |
  | corr(effect, 1H dominance) | 0.08 | 0.14 |

  The previous-season control leaves some current team quality in the residual, so the truth lies between
  the columns: τ between 0.02 and 0.06 xG per half. Both columns agree that the signal is portable and not
  club-specific.
- **Leaderboard:** 0 of 128 managers have 90% intervals excluding zero under the odds control. Under the
  previous-season control, 9 of 81 do, about the 8 expected by chance. The ranking carries no reliable
  information.
- **Artefact:** correcting regression to the mean halved the correlation between manager effect and
  first-half dominance (0.17 → 0.08) and cut season-to-season persistence (0.13 → 0.09). Naive half-time
  rankings partly reward managing good teams.

## 6. Discussion
- What remains is a weak, manager-specific signature. Candidates include in-game tactical changes,
  substitution patterns and communication at the break. Game-management style is examined in the companion
  study `game_management/`, which is inconclusive with outcome data.
- With at most ~2 xG per season of difference between a 1-SD manager and an average one, half-time
  adjustment is unlikely to matter much in hiring decisions.
- Implications: half-time narratives in media and hiring should be heavily discounted. Evaluate managers on
  multi-season, club-adjusted evidence.

## 7. Limitations
- xG measures chance quality, not everything a manager might change (e.g. fatigue, set-piece threat).
- Odds-based strength already prices in expected manager quality over a full match, but not its split by half.
- Movers are a selected group: managers who earn moves may differ, and spell starts and ends coincide with
  form shocks.
- Halves are not normalised for stoppage time (no minute-level ball-in-play data).
- The cross-club test covers only 48–93 managers, so its correlations are imprecise. The specifications are
  not fully internally consistent: under the odds control, cross-club r exceeds what the variance estimate
  implies.
- Data integrity: a schema change in the source files went undetected in v0.2. The loader now asserts a
  plausible home share of shots per season.
- No strength control is both leakage-free and complete. Squad market value (Transfermarkt) is a candidate
  third bracket: it doesn't learn from match luck the way odds do, though it still reacts to results over time.

## 8. Remaining work before submission
1. Crossed random effects (manager + team-season + opponent) as the primary estimator, with the
   method-of-moments results as a robustness check.
2. Placebo break (minute 30 / 70) and window split (45–60' vs 60–90'), which need shot-minute aggregates.
3. Bench-quality control and a squad-value strength bracket (Transfermarkt market values).
4. Pre-registration note: the analysis plan was fixed before inspecting rankings in v2; document honestly that
   v1 was inspected first.
5. Target venues: *Journal of Quantitative Analysis in Sports*, *Journal of Sports Analytics*, *Journal of
   Sports Economics*.
