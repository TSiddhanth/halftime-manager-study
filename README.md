# Is there a "half-time manager"?

**Do some football managers make their teams reliably better after half-time, and does that ability travel
with them?** A reproducible study of 19,818 matches from Europe's top five leagues (2014/15–2024/25).

**Read the write-up → [WRITEUP.md](WRITEUP.md)** · Draft paper → [halftime_skill/paper/draft.md](halftime_skill/paper/draft.md)

![Portability of the half-time effect](figures/fig1_portability.png)

## Findings
- **The effect is small at best.** One standard deviation of true manager effect is 0.02–0.06 xG per
  second half (≤ ~2.3 xG per season), depending on how team strength is controlled. A reliable estimate for
  one manager needs at least ~370 matches.
- **What little exists follows the manager, not the club.** Same manager at different clubs: r = 0.20–0.27.
  Same club under different managers: r = −0.13 to 0.07. Full portability is not rejected in any
  specification.
- **Odds leak.** Betting-odds strength controls absorb luck from the results being evaluated. Within a
  manager's season, they cut the consistency of second-half performance from 0.28 (previous-season
  control) to 0.02. The study brackets the truth between the two controls.
- **No usable leaderboard.** Under the main spec no manager's 90% interval excludes zero.

> **Correction (Dec 2026).** Versions before this one had a data bug: for 2022-23 to 2024-25, Understat
> stores home/away in a different column, and the loader credited every shot to the away team. That
> affected 27% of matches. Fixing it reversed the earlier headline ("only 20–40% portable; as much club as
> manager"). See [WRITEUP.md](WRITEUP.md).

## What this project demonstrates
| Skill | Where |
|---|---|
| Building a pipeline from three sources with no shared IDs (fuzzy linking, 99.97% match) | [shared/02_build_matches.py](shared/02_build_matches.py) |
| Fixing a measurement error in source data (Understat stoppage-time coding: 5.4% → 0% goal misassignment) | same |
| Catching a silent schema change in source data (home/away column renamed from 2022) and rerunning everything | same |
| Counterfactual modelling, regression to the mean, score effects | [halftime_skill/pipeline/03_model.py](halftime_skill/pipeline/03_model.py) |
| Reliability analysis, variance decomposition, empirical-Bayes shrinkage, simulation power check | [halftime_skill/pipeline/04_reliability.py](halftime_skill/pipeline/04_reliability.py) |
| Diagnosing a subtle bias (odds leakage) with a designed test | [game_management/pipeline/02_leakage_check.py](game_management/pipeline/02_leakage_check.py) |
| Reporting a null/weak result honestly instead of a flashy ranking | [WRITEUP.md](WRITEUP.md) |

## Repository
| Folder | Contents |
|---|---|
| [shared/](shared/) | Data download and linking (published bulk files only, no scraping) |
| [halftime_skill/](halftime_skill/) | Main study: models, reports, paper draft |
| [game_management/](game_management/) | Follow-up: style when leading/level/trailing (inconclusive; needs event data) |
| [portfolio/](portfolio/) | Figure generation |
| [research_blueprint_outline.md](research_blueprint_outline.md) | Original research design |

## Reproduce
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python shared/01_download.py
.venv/bin/python shared/02_build_matches.py
cd halftime_skill && ../.venv/bin/python pipeline/03_model.py && ../.venv/bin/python pipeline/04_reliability.py
../.venv/bin/python pipeline/03_model.py --prev-strength && ../.venv/bin/python pipeline/04_reliability.py --prev-strength
cd ../game_management && ../.venv/bin/python pipeline/01_style.py && ../.venv/bin/python pipeline/02_leakage_check.py
cd .. && .venv/bin/python portfolio/make_figures.py
```

## Data sources and terms
| Source | Used for | Terms |
|---|---|---|
| Understat shot xG via [worldfootballR_data](https://github.com/JaseZiv/worldfootballR_data) | xG by half | © Understat; research use; raw data not redistributed here |
| [transfermarkt-datasets](https://github.com/dcaribou/transfermarkt-datasets) | Managers, cards, substitutions | Check dataset licence before redistributing |
| [football-data.co.uk](https://www.football-data.co.uk) | Half-time scores, betting odds | Free CSVs |

Raw and processed data are git-ignored; the pipeline rebuilds them in a few minutes. Code is MIT-licensed.
