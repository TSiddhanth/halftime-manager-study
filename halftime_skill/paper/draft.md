# Is There a Half-Time Manager? Second-Half Performance and Managerial Skill in European Football

*Working draft v0.2. All numbers from `halftime_skill/reports/`. v0.2 fixes a pairing bug in the cross-club
test (spell means were misaligned across managers), which had produced the earlier r = −0.03. Every citation must be
verified before submission; references are placeholders from memory.*

## Abstract (draft)

Commentators routinely credit managers with "changing the game at half-time". We test whether this reflects a
measurable, persistent managerial skill. Using 19,818 matches from Europe's five major leagues (2014/15–2024/25)
and shot-level expected goals (xG) split by half, we estimate each team's second-half net non-penalty xG relative
to a counterfactual that conditions on first-half performance, the half-time score, pre-match betting odds, the
team's own first-half level and red cards. Managers explain about 0.7% of match-level variance in second-half
outperformance (SD of true effects ≈ 0.065 xG per half). A reliable estimate for a single manager would take
about 314 matches. Roughly half of the naive "half-time effect" is a regression-to-the-mean artefact that
favours managers of dominant teams. We also identify a second bias: betting-odds strength controls absorb
luck and reputation from the manager's other matches, pushing reliability estimates down. Bracketing
the cross-club correlation between an odds-based control (r = 0.08, 90% CI −0.10 to 0.24) and a
previous-season control (r = 0.15, 90% CI −0.17 to 0.40), both specifications reject full portability of
the manager effect (p = 0.004 and p = 0.026). Point estimates put the portable share at roughly 20–40%. Half-time adjustment ability, as measurable in xG, is at most a
small trait that only partly travels with the manager. It is far weaker than media narratives imply.

## 1. Introduction
- The popular narrative (team talks, tactical switches) and why it matters: hiring, reputations, media analysis.
- Analogy: the "clutch hitting" debate in baseball. A widely believed skill whose year-to-year reliability turned
  out to be near zero.
- Contributions:
  1. A counterfactual design for second-half performance that separates score effects, team quality and
     regression to the mean.
  2. A reliability and portability framework (split-half, season-to-season, cross-club with a power check).
  3. Evidence that naive half-time rankings mostly reward managing dominant teams.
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
- R² = 0.56; residual SD σ = 0.748 net xG per half.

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
| SD of true manager effects (xG / half) | 0.088 | **0.065** | 0.067 |
| ICC | 1.3% | **0.74%** | 0.79% |
| Matches for reliability 0.7 | 175 | **314** | ~300 |
| Split-half r | 0.39 | **0.25** (0.12–0.36) | 0.23 |
| Consecutive seasons r | 0.34 | **0.11** (0.04–0.18) | 0.15 |
| Same manager, different clubs r | 0.09 | **0.08** (−0.10–0.24) | 0.09 |
| Same club, different managers r | 0.13 | 0.10 (−0.02–0.23) | 0.09 |
| corr(effect, 1H dominance) | 0.39 | 0.12 | 0.11 |

- **Portability:** expected cross-club r under full portability ≈ 0.37 (mean spell 78 matches); observed 0.08;
  P(r ≤ observed | full portability) = 0.004. The point estimate implies ~20% of τ² is portable. The
  same-club, different-manager correlation (0.10) is just as large, so the residual signature belongs as
  much to the club (squad, bench, fitness regime) as to the manager.
- **Odds leakage and bracketing.** Points residuals for leading teams show *negative* split-half reliability
  across managers, even with random splits (−0.12) and career halves (−0.21), so managers' averages vary
  less than chance allows. Closing odds are set from past results, so a manager's lucky matches (and the
  reputation they create) raise expectations in his other matches. Within seasons the effect is small
  (`game_management/reports/leakage_check.md`); across seasons and clubs it biases reliability downward.
  We therefore re-estimate with strength = previous-season team strength difference (promoted teams
  dropped; 26,396 team-matches):

  | | Odds control (biased ↓) | Previous-season control (biased ↑) |
  |---|---|---|
  | τ (xG / half) | 0.065 | 0.073 |
  | Split-half r | 0.25 | 0.33 |
  | Consecutive seasons r | 0.11 | 0.15 |
  | Same manager, different clubs r | 0.08 (93 managers) | 0.15 (−0.17 to 0.40; 48) |
  | Expected r if fully portable | 0.37 | 0.41 |
  | P(r this low under full portability) | 0.004 | 0.026 |
  | corr(effect, 1H dominance) | 0.12 | 0.21 |

  The previous-season control leaves some current team quality in the residual (note the higher correlation
  with dominance), so the truth lies between the two columns: roughly 20–40% of τ² portable. The gap between
  the columns is modest, so leakage matters more for within-manager reliability than for the cross-club test.
- **Leaderboard:** 15 of 128 managers have 90% intervals excluding zero. About 13 would be expected by chance
  alone, so the ranking carries little information beyond a few outliers.
- **Artefact:** correcting regression to the mean cut τ by a quarter, cut season-to-season persistence by
  two-thirds, and dropped the correlation with first-half dominance from 0.39 to 0.12. Naive half-time rankings
  mostly reward managing good teams.

## 6. Discussion
- What remains is a weak, club-specific signature. Candidates: squad depth and bench quality, fitness regimes,
  and deliberate game-management choices (see companion study `game_management/`).
- Large negative outliers (e.g. Arteta's Arsenal, −0.15) are not necessarily poor adjustment. Lower second-half
  xG difference can be a deliberate trade for control when ahead.
- Implications: half-time narratives in media and hiring should be heavily discounted. Evaluate managers on
  multi-season, club-adjusted evidence.

## 7. Limitations
- xG measures chance quality, not everything a manager might change (e.g. fatigue, set-piece threat).
- Odds-based strength already prices in expected manager quality over a full match, but not its split by half.
- Movers are a selected group: managers who earn moves may differ, and spell starts and ends coincide with
  form shocks.
- Halves are not normalised for stoppage time (no minute-level ball-in-play data).
- The cross-club test covers only 48–93 managers; a small portable effect cannot be ruled out.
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
