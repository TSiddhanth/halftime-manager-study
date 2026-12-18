# Is there such a thing as a "half-time manager"?

*Every week a pundit credits a manager with "changing the game at half-time". I tested whether that is a
measurable, repeatable skill, using 19,818 matches from Europe's top five leagues (2014/15–2024/25).*

## The short answer

Managers do differ a little in how their teams play after half-time, but much less than the narrative
suggests:

- A one-standard-deviation manager is worth about **0.07 expected goals (xG) per second half**, roughly
  2.5 xG over a 38-game season.
- You need about **300 matches** to estimate any one manager reliably, which is longer than most managers
  stay at a club.
- Only about **20–40% of the effect travels with the manager** when he changes clubs. The rest belongs to
  the club: the squad, the bench, the fitness regime.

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

## Three things that went wrong, and why they matter

**1. Naive rankings reward managing good teams.** My first model assumed a strong first half was partly luck
and would fade, for every team. For Guardiola's City it isn't luck. Their second halves then looked like
"outperformance", and the leaderboard filled up with elite-club managers. Comparing each team with *its own*
first-half level removed about half of the apparent manager effect.

![Regression to your own mean](figures/fig3_own_mean.png)

**2. Betting odds leak.** Odds are the best available measure of team strength, so analysts use them as a
control. But odds are set from past results, luck included. A manager's lucky run makes his team look
stronger in later matches, so they appear to underperform. This showed up as something impossible:
*negative* consistency, where a manager's good matches predicted his bad ones. Re-estimating with last
season's strength instead brackets the answer.

**3. My own bug.** The first cross-club test paired one manager's club-A score with another manager's club-B
score. pandas' `groupby().first()` sorts by key, while `.nth()` keeps row order. Plotting the raw pairs
exposed it, because the chart disagreed with the table. Lesson: always plot the numbers you report.

![Managers who changed clubs](figures/fig2_movers.png)

## What it means

- Half-time narratives deserve heavy scepticism. Most of what looks like half-time genius is team quality,
  score effects and noise.
- The small real effect is as much a property of the club as of the manager.
- Some outliers are interesting but unproven. Arteta's Arsenal attack noticeably less after taking a
  half-time lead, yet lose no points for it. That could be a deliberate "sit on it" strategy, or chance:
  with ~100 managers tested, one result that size is about what luck produces.

## Limitations
- xG captures chance quality, not everything a manager might change.
- Halves aren't normalised for stoppage time.
- Only 48–93 managers changed clubs with enough matches to test, so the portable share is imprecise.

*Code, data pipeline and a draft academic paper: see the [README](README.md).*
