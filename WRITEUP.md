# Is there such a thing as a "half-time manager"?

*Every week a pundit credits a manager with "changing the game at half-time". I tested whether that is a
measurable, repeatable skill, using 19,818 matches from Europe's top five leagues (2014/15–2024/25).*

## The short answer

Managers barely differ in how their teams play after half-time:

- A one-standard-deviation manager is worth **0.02–0.06 expected goals (xG) per second half**, at most
  about 2.3 xG over a 38-game season. The range depends on how team strength is controlled (see "Betting
  odds leak" below).
- You need **at least ~370 matches** to estimate any one manager reliably, which is longer than most
  managers stay at a club. No manager's 90% interval excludes zero under the main model.
- The faint signal that does exist **follows the manager, not the club**. A manager's effect at one club
  correlates with his effect at the next (r ≈ 0.2). The same club under a different manager shows
  nothing (r ≈ 0).

![Portability of the half-time effect](figures/fig1_portability.png)

## How I measured it

Raw "second half minus first half" numbers are useless. They are dominated by three things that have
nothing to do with the manager:

1. **Score effects.** Teams that are behind attack; teams that are ahead sit back.
2. **Team quality.** Good teams dominate both halves.
3. **Regression to the mean.** A freakishly bad first half tends to be followed by a better second half for
   anyone.

So for every match I predicted what an average team would do in the second half, *given everything known at
half-time*: first-half xG for both teams, the half-time score, pre-match betting odds, red cards, and the
team's own typical first-half level that season. A manager's score is how far his teams beat that
prediction on average.

The data is all free and published: Understat shot-level xG, Transfermarkt managers and match events, and
football-data.co.uk half-time scores and odds. None of the three sources share IDs, so I linked them by date,
score and fuzzy team-name matching (99.97% matched).

## Four things that went wrong, and why they matter

**1. Naive rankings reward managing good teams.** My first model assumed a strong first half was partly luck
and would fade, for every team. For Guardiola's City it isn't luck. Their second halves then looked like
"outperformance", and the leaderboard filled up with elite-club managers. Comparing each team with *its own*
first-half level halved the link between a manager's score and his team's first-half dominance
(0.17 → 0.08).

![Regression to your own mean](figures/fig3_own_mean.png)

**2. Betting odds leak.** Odds are the best available measure of team strength, so analysts use them as a
control. But odds are set from past results, luck included. A manager's lucky run makes his team look
stronger in later matches, so they appear to underperform. This showed up as something impossible:
*negative* consistency, where a manager's good matches predicted his bad ones. A designed test showed how
big it is. Within a manager's season, his second-half performance in one random half of matches predicts the
other half at r = 0.28 with last season's strength as the control. With odds it drops to 0.02. Re-estimating
with last season's strength brackets the answer.

**3. My own bug.** The first cross-club test paired one manager's club-A score with another manager's club-B
score. pandas' `groupby().first()` sorts by key, while `.nth()` keeps row order. Plotting the raw pairs
exposed it, because the chart disagreed with the table. Lesson: always plot the numbers you report.

**4. The data changed format under me.** From 2022-23, Understat's files leave the usual home/away column
empty and use a new one. My loader read the old column. For three seasons, 27% of all matches, every shot
was credited to the away team. Nothing crashed, because the overall averages looked fine. I caught it
later, when a different project's goal counts didn't add up by team. The fix reversed this study's
earlier headline, which had been "only 20–40% portable, as much club as manager". Lesson: assert the
invariants you rely on. The loader now refuses to run if home teams don't take roughly half the shots.

![Managers who changed clubs](figures/fig2_movers.png)

## What it means

- Half-time narratives deserve heavy scepticism. Most of what looks like half-time genius is team quality,
  score effects and noise.
- If there is a real effect, it belongs to the manager rather than the club. It is too small to rank
  managers on.
- How you control for team strength matters more than anything else in this kind of analysis. Odds-based
  controls quietly absorb the very luck you are trying to measure.

## Limitations
- xG captures chance quality, not everything a manager might change.
- Halves aren't normalised for stoppage time.
- Only 48–93 managers changed clubs with enough matches to test, so the cross-club correlations are imprecise.
- Under the odds control the cross-club correlation (0.22) is larger than the tiny estimated manager
  variance implies (0.06). That is consistent with odds leakage shrinking the variance estimate, but it
  means the specifications don't fully agree with each other.

*Code, data pipeline and a draft academic paper: see the [README](README.md).*
