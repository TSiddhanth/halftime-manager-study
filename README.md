# Is there a "half-time manager"?

**Do some football managers make their teams reliably better after half-time, and does that ability travel
with them?** A reproducible study of 19,818 matches from Europe's top five leagues (2014/15–2024/25).

**Read the write-up → [WRITEUP.md](WRITEUP.md)** · Draft paper → [halftime_skill/paper/draft.md](halftime_skill/paper/draft.md)

![Portability of the half-time effect](figures/fig1_portability.png)

## Findings
- **The effect is small.** One standard deviation of true manager effect ≈ 0.07 xG per second half
  (~2.5 xG per season). A reliable estimate needs ~300 matches.
- **It only partly travels.** Roughly 20–40% of it follows a manager to a new club. Full portability is
  rejected in every specification (p = 0.004–0.026).
- **Naive rankings mislead.** Half the apparent "half-time skill" is regression to the mean that flatters
  managers of dominant teams.
- **Odds leak.** Betting-odds strength controls absorb luck from the results being evaluated, biasing
  manager reliability downward. The study brackets it with a leakage-free control.

## What this project demonstrates
| Skill | Where |
|---|---|
| Building a pipeline from three sources with no shared IDs (fuzzy linking, 99.97% match) | [shared/02_build_matches.py](shared/02_build_matches.py) |
| Fixing a measurement error in source data (Understat stoppage-time coding: 5.4% → 0% goal misassignment) | same |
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
