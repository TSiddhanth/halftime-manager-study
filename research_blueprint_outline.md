# Half-Time Managerial Impact: Research Blueprint (Outline v0.1)

*Status: outline only. No code yet. Literature references are from memory and must be checked before citing.*

---

## 0. One-paragraph summary

We estimate, for each manager, how their team's **second-half performance differs from what we would expect given the first half**, after adjusting for score state, team and opponent strength, red cards, venue, and regression to the mean. We then test whether that difference is a **stable trait** (it repeats across seasons and clubs) or mostly noise. Only if it is stable do the rankings mean anything. Managers get one headline score plus category scores, always shown with uncertainty intervals.

---

## 1. Framing the research question

**Challenge to the original framing:** we cannot isolate "what happened at half-time." What we observe is everything from the 46th minute onward: the interval, the 46' substitutions, later substitutions, in-game instructions and the opponent's own changes. Name the estimand honestly.

- **Primary question (RQ1):** Do managers differ persistently in their teams' *second-half performance relative to expectation*, net of game state, team quality and the opposition?
- **RQ2 (the half-time specific part):** Is that effect concentrated at the interval (45–60') or spread over the half (60–90', i.e. substitutions and in-game management)?
- **RQ3:** Along which dimensions (attack, suppression, territory, intensity, substitutions) do these differences show up?
- **RQ4:** Is "half-time adjustment skill" separate from general managerial quality, or just a restatement of it?

**Working name for the estimand:** *Second-Half Adjustment Effect (SHAE)*. "Half-time impact" is reserved for the 45–60' window.

**Null result is a valid result.** Baseball's "clutch hitting" debate is the model here: a skill that everyone believes in may turn out to be mostly noise. Plan the paper so that "the effect is small and unstable" is still publishable.

---

## 2. Measuring change: core principles

1. **Change relative to expectation, not raw change.** Raw 2H minus 1H is mostly game state plus regression to the mean.
2. **Net, not one-sided.** Measure Team minus Opponent (e.g. xG difference) because it's a contest: one side's improvement is partly the other's decline.
3. **Per-minute or per-possession rates.** Halves differ in length (stoppage time) and in how much each side has the ball.
4. **Volume vs. efficiency.** Every metric gets labelled with what it is:
   - *Volume:* doing more of something (shots, pressures)
   - *Efficiency:* doing it better (xG per shot, success rate of pressures)
   - *Outcome:* the result (goals, win probability)
5. **Effects on the opponent count.** Suppressing the opponent is as important as your own output.

---

## 3. Metric catalogue (by dimension)

Key: [V] volume, [E] efficiency, [O] outcome. ⚠ = likely to mislead, see notes.

### 3.1 Outcome layer (available for decades)
- Goal difference per half, using the half-time score [O]
- **Win Probability Added in the 2H (WPA₂ₕ):** win probability at full time minus win probability at half time, from an in-game model built on the half-time score and pre-match odds. *Good candidate for the main outcome measure.* [O]
- Points won or lost from half-time position compared with expected [O]

### 3.2 Chance creation and prevention
- Net xG per minute (2H minus 1H residual) [O/E]
- Opponent xG per opponent possession: *opposition suppression* [E]
- xG per shot (quality) vs. shots per minute (volume): split them [E vs V]
- Share of big chances (xG > 0.3) [E]
- ⚠ Shot counts and corners: inflated by chasing a game

### 3.3 Territory and control
- **Field tilt:** share of final-third touches [V]
- Average height of possession / centre of gravity of touches [V]
- Opponent's deep completions allowed [E]
- xT or VAEP per possession (value added from ball movement) [E]
- ⚠ Possession %: driven by score effects (a leading team gives the ball up on purpose)

### 3.4 Pressing and intensity (no physical data without tracking)
- Pressures or defensive actions per opponent possession (PPDA-style) [V]
- **Recovery height:** average x-position of ball recoveries [E-ish]
- Counterpress success: regains within 5 s of losing the ball [E]
- Action tempo: events per minute of ball-in-play time, a rough stand-in for intensity [V]
- ⚠ PPDA when leading: low pressing may be a deliberate choice, not a failing
- ⚠ Tackle counts: more tackles often means less possession. Use success rates.
- ⚠ Distance covered: needs tracking data (not available), and it says little about effectiveness

### 3.5 Progression and possession quality
- Progressive passes and carries per possession [V]
- Possessions reaching the final third, as a share of all possessions [E]
- Turnover rate in own half [E, inverse]
- Pass completion under pressure [E]

### 3.6 Defensive organisation
- Opponent's progression rate (share of possessions they get into the final third) [E]
- xG conceded per opponent final-third entry [E]
- Shot distance and angle conceded [E]
- Errors leading to shots [O]

### 3.7 Substitution effectiveness
- Substitute's VAEP/xT per 90 vs. the replaced player's 1H rate **and** vs. that substitute's own season baseline [E]
- Timing: half-time substitutions vs. early 2H (46–60') vs. late
- **Dose-response:** do bigger interventions (number of half-time subs, shape change) predict bigger effects, given the situation?
- Confounder: bench quality (squad depth, e.g. bench market value)

### 3.8 Original / less conventional metrics
- **Targeted Correction Score:** find the team's *biggest 1H weakness* (e.g. opponent progression down one flank, conceding from turnovers, failing to get past the press) and measure whether **that specific weakness** shrinks in the 2H, compared with unrelated metrics. This gets closest to "recognised the problem and fixed it."
- **Tactical Shift Magnitude:** distance between 1H and 2H team shape (Wasserstein distance between touch heatmaps, pass-network centroid and width, defensive line height from defensive actions). Report it *separately* from effectiveness: a manager can change a lot and achieve nothing.
- **Onset latency:** minutes after half-time before the team's xG or territory rate rises above its 1H level (changepoint detection). Fast vs. slow fixers.
- **Chasing efficiency frontier:** when trailing, xG gained per extra xG conceded. Every team gives up defence to chase a game; good managers get more attack for the same risk (a risk-return trade-off, as in finance).
- **Lead-protection style:** when leading at half-time, split into "control" (keeps the ball, low opponent xG) vs. "siege" (concedes a lot of low-quality shots). Compare both against expected goals conceded.
- **Momentum dampening:** after conceding in the 2H, how fast does the team's net threat recover?
- **Consistency / downside:** the spread of match-level residuals and how often a 2H collapses, not just the average.
- **Opponent-adjustment duel:** the manager's effect *net of the opposing manager's effect* (both managers are adjusting).

### 3.9 Metrics to drop or downweight (and why)
Possession %, raw shots, corners, raw goals per half, distance covered, PPDA without game-state context, tackle counts, "comebacks" (too rare and too noisy).

---

## 4. Measurement framework options

| Approach | Pros | Cons | Verdict |
|---|---|---|---|
| A. Single outcome residual (WPA₂ₕ or net xG residual) | Easy to interpret, meaningful, few degrees of freedom | Doesn't explain *how* | **Headline score** |
| B. Theory-driven sub-indices (z-scored residuals, equal weights within each) | Transparent, easy to explain | Weights are arbitrary | **Category scores** |
| C. PCA / factor analysis on the metric residuals | Uses the data's own structure, removes redundant metrics | Variance isn't the same as importance; components are hard to interpret | Use to *check* B, not to replace it |
| D. Weights based on predictive validity (weight each sub-index by how well it predicts future 2H outcome residuals, out of sample) | Statistically defensible weighting | Needs a large sample; may just reproduce A | Possible upgrade for the composite |
| E. Multivariate hierarchical Bayesian model (all sub-indices jointly, manager random effects with correlated dimensions) | Shrinkage, uncertainty, correlation between dimensions all in one model | Complex to fit and explain | **Final modelling engine** |

**Recommendation:** headline = A, estimated with the E-style shrinkage. Category profiles = B, checked with C. Report "style" (Tactical Shift Magnitude, intervention rate) *separately* from "effectiveness."

**Standardisation:** z-score residuals within league-season (scoring rates differ between leagues and eras). Express scores in interpretable units ("+0.08 net xG per 2H" or "+1.9 pp win probability per match") as well as percentiles.

---

## 5. Isolating managerial influence (core of the project)

### 5.1 The counterfactual model (stage 1: match level)
For each team-match, predict 2H performance **Y₂** from:
- 1H performance **Y₁** (this handles regression to the mean: the model learns how much a bad first half bounces back on average)
- Half-time score state (−2, −1, 0, +1, +2) × home/away
- Pre-match strength: betting odds (the best single control), or Elo
- Red cards (timing, which team), and injuries forced before half-time where the data shows them
- League-season fixed effects, plus rest days / fixture congestion if available
- Opponent strength and opponent 1H performance

**Residual = Y₂ − Ŷ₂** is the match-level "outperformance."

### 5.2 Separating manager from team (stage 2)
- **Crossed random effects:** residual ~ manager + team-season + opponent manager + opponent team-season. Shrinkage (partial pooling) handles small samples.
- **Identification comes from managers who move clubs** (the AKM / Bertrand-Schoar "managing with style" logic). The *connected set* of managers and clubs determines which comparisons are possible at all.
- Fold squad depth (bench value) into the team-season term so the manager isn't credited for having a better bench.

### 5.3 Validity checks (what makes the paper credible)
- **Pseudo-half-time placebo:** run the same pipeline at a fake break (minute 30 or 70). If managers "improve" their teams just as much across an arbitrary break, the effect isn't about half-time.
- **Window split:** 45–60' (interval effect) vs. 60–90' (substitution / in-game effect).
- **Reliability:** split-half (odd vs. even matches) and season-to-season correlation of manager effects, plus the share of residual variance due to managers (ICC). **This is the go/no-go test.**
- **Across clubs:** does a manager's effect at club A predict their effect at club B?
- **Ranking uncertainty:** posterior distribution of ranks; show tiers, not a strict 1…N order.
- **Multiple comparisons:** many managers × many metrics. Use hierarchical shrinkage and report false discovery rates.

### 5.4 Where causal tools fit (and where they don't)
- No true experiment exists. Claims are limited to "**teams under manager X systematically outperform 2H expectation**."
- **Event study on manager changes:** the same squad, the 2H residual before vs. after a new manager arrives (compare with Muehlheusser et al.-style designs; regression-to-the-mean issues around sackings apply here too).
- **Half-time substitution as a "treatment":** propensity-score or doubly-robust estimates of the effect of making half-time substitutions, given 1H state. This estimates the *intervention*'s effect, not any one manager's.
- Avoid claiming anything about team talks, motivation or "dressing-room" effects.

---

## 6. Data landscape (verify current status and terms of each before use)

| Source | Granularity | Coverage | Cost | Notes / risks |
|---|---|---|---|---|
| football-data.co.uk | HT/FT score, odds, shots, cards (top leagues) | ~25+ seasons, 20+ leagues | Free | **Backbone for the broad layer.** Clean CSVs. |
| Understat | Shot-level xG with minute | Big-5 + RPL, 2014/15–present | Free (scraped) | **Sweet spot:** 2H vs 1H xG for 10+ seasons. Check ToS; cache responsibly. |
| StatsBomb Open Data | Full events (+360 freeze-frames for some) | Selected competitions; 2015/16 Big-5 full season; various others | Free (licence: attribution, non-commercial terms) | Best event detail; only one deep season per league. |
| Wyscout public dataset (Pappalardo et al., 2019) | Events | 2017/18 Big-5, WC 2018, Euro 2016 | Free (CC licence) | Second event-level season; a different event schema. |
| Transfermarkt | Managers, lineups, subs, market values | Decades | Free (scraping; ToS grey area) | Needed for manager spells and bench value. `worldfootballR` helps. |
| FBref | Aggregated match stats | Varies | Free | Opta-based advanced stats were reportedly withdrawn. Check what remains. |
| ClubElo | Team ratings | Decades | Free | Strength control if odds are missing. |
| SofaScore / FotMob / WhoScored | Momentum, events, ratings | Broad | Free to view | Scraping is against ToS → **not reproducible**. Avoid for core analysis. |
| SkillCorner / PFF / Metrica open samples | Tracking | A handful of matches | Free | Only enough for demos or method validation. |
| StatsBomb / Opta / Wyscout APIs | Full events | Full | Paid, quote-based (typically enterprise) | Out of scope unless academic access is granted. Worth asking. |

**Design implication: a two-tier study.**
- **Tier A (wide):** outcome + xG measures, many seasons. This is where **ranking** happens.
- **Tier B (deep):** event-level mechanism metrics over 1–2 seasons. This explains **how**, but isn't enough to rank managers reliably.

---

## 7. Recommended scope

- **Start:** Big-5 leagues, Understat era (2014/15 → latest), xG + score + odds. That's about 20k matches, 40k team-matches.
- **Extend outcome-only analysis** with football-data.co.uk back to ~2000 for long-career managers (scores and odds only).
- **Why multi-league from day one:** single-league samples have too few managers who move clubs, which breaks identification.
- **Minimum sample per manager:** rough power calculation. If the match-level SD of the 2H net-xG residual is about 0.7 and a meaningful effect is about 0.1, the standard error drops to 0.1 at about 50 matches, and a reliable estimate needs about 150–200. Proposal: **include ≥ 76 matches (2 seasons), rank only ≥ 114 (3 seasons)**, and let shrinkage handle the rest. *Recompute after the pilot using the real variance.*
- **Subgroup questions (when trailing / leading / level):** the sample shrinks by about 3×, so expect wider intervals there.

---

## 8. Literature to check (verify every citation)

**Managers and performance**
- Bell, Brooks & Markham (2013): football managers, skill vs. luck
- Muehlheusser, Schneemann & Sliwka (2016/2018): manager impact, German Bundesliga
- Bertrand & Schoar (2003), *Managing with Style*; Abowd, Kramarz & Margolis (1999): separating person from firm effects

**Half-time and in-game dynamics**
- Berger & Pope (2011), *Can Losing Lead to Winning?*: half-time deficit and motivation (basketball)
- Dixon & Robinson (1998): goal rates changing with time and score
- Ridder, Cramer & Hopstaken (1994): red card effects
- Lago (2009); Lago-Peñas et al.: match status / score effects on possession
- Gauriot & Page: momentum, quasi-experimental

**Substitutions**
- Myers (2012): substitution timing rule
- Hirotsu & Wright: Markov models of substitution decisions

**Physical decline**
- Mohr, Krustrup & Bangsbo (2003): fatigue and 2H performance

**Valuation / metrics**
- Decroos et al. (2019), VAEP
- Spearman (2018), off-ball scoring opportunity
- Fernández & Bornn (2018), pitch control
- xT (Karun Singh, public blog)

**Statistics**
- Efron & Morris: empirical Bayes shrinkage
- Sabermetrics clutch-hitting literature (e.g. *The Book*, Tango et al.): the stable-skill vs. noise argument

**Honest view of what's new:**
- Manager effects on *whole-match* results are well studied.
- Score effects and 2H fatigue are well studied.
- What seems rarer is a **manager-level 2H-adjustment effect** with regression-to-the-mean and score-state controls, a **reliability test**, and a **placebo-break design**.

Candidate contributions (to confirm with a proper literature search):
1. Whether the skill exists at all (ICC / reliability across clubs)
2. The pseudo-half-time placebo design
3. The Targeted Correction metric
4. The chasing efficiency frontier

---

## 9. Major methodological risks

1. **Regression to the mean** dressed up as skill. Mitigated by conditioning on Y₁ and the placebo break.
2. **Score effects** (trailing teams attack anyway). Mitigated by conditioning on state, and by net metrics.
3. **Manager/squad confounding** (good benches, rich clubs). Mitigated by team-season effects, bench value, and identification from managers who change clubs.
4. **Low signal-to-noise:** the effect may be tiny. Make reliability the go/no-go gate.
5. **Selection:** bad managers get sacked, so long careers mean survivorship bias. Model spell length; be careful how rankings are presented.
6. **Opponent adjustment:** the other manager is also adapting. Use crossed effects.
7. **Data heterogeneity:** different xG models and event schemas (StatsBomb vs. Wyscout). Never mix them within a metric.
8. **Forking paths:** many metrics × many specifications. **Pre-register the analysis plan** (e.g. OSF) before looking at the rankings.
9. **Licensing / reproducibility:** scraped sources may disappear. Snapshot raw data, document terms, publish only derived data where the licence allows.
10. **Interpretation creep:** "2H outperformance" ≠ "better team talk". Keep the language disciplined.

---

## 10. Phased roadmap

| Phase | Goal | Output | Gate |
|---|---|---|---|
| 0. Setup | Repo, environment, data catalogue, licence notes, pre-registration draft | `README`, `data/catalog.md` | — |
| 1. Outcome pilot | football-data + Understat → stage-1 counterfactual model → manager residuals | Variance decomposition, reliability (ICC, split-half) | **Go/no-go:** is there meaningful stable manager variance? |
| 2. Full Tier A model | Crossed random effects / Bayesian model, placebo break, window split | Headline SHAE scores with intervals | Placebo passes? |
| 3. Tier B mechanisms | StatsBomb 2015/16 + Wyscout 2017/18 event metrics; sub-indices; Targeted Correction; shift magnitude; substitution value | Category profiles, factor check | Do the sub-indices predict the Tier A residual? |
| 4. Situational analyses | Trailing / leading / level; chasing frontier; lead protection; onset latency | Category rankings (tiered) | — |
| 5. Robustness | Alternative xG, odds vs. Elo, exclude red cards, era splits, managers who moved clubs only | Robustness appendix | — |
| 6. Outputs | Paper draft, reproducible pipeline (Make/Snakemake or DVC), Streamlit dashboard (manager compare, match explorer, score drivers) | Repo + paper + app | — |

**Possible stack:** Python, pandas/polars, statsmodels, PyMC or Bambi (hierarchical models), scikit-learn, socceraction (VAEP/xT), mplsoccer, Streamlit, DuckDB/Parquet for storage.

---

## 11. Final scoring and rankings (how the end product looks)

- **Headline:** SHAE score (shrunken posterior mean), in interpretable units plus a percentile, with an 80/95% interval.
- **Categories:** Chasing, Lead Protection, Suppression (defence), Territory/Control, Pressing/Intensity, Substitution Impact, Responsiveness (latency + targeted correction).
- **Separate style axis (not ranked as good/bad):** how much a manager changes things (shift magnitude, intervention rate).
- Rankings shown as **tiers or probability of being in the top 10**, never a bare ordinal list.
- Each manager page: sample size, clubs, reliability flag, and the matches that drive the score most.

---

## Open decisions for you
1. Headline outcome: **WPA₂ₕ** (closest to results) or **net xG residual** (less noisy)?
2. Pre-register before Phase 1? (Recommended if you plan to publish.)
3. Ask StatsBomb/Opta for academic data access early? (Cheap to ask; could unlock Tier B across many seasons.)
