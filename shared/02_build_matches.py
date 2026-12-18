"""Step 2: build one row per team per match with half-split xG, game state, strength and manager.

Joins three independent sources that share no IDs:
  Understat (shots, xG)  <->  football-data (HT score, cards, odds)  <->  Transfermarkt (managers, events)
Linking uses league + date (+/-1 day) + final score + team-name similarity, then a
majority-vote team-name map learned from the confident links (handles 'Wolves' vs 'Wolverhampton').

Half assignment of shots (the core measurement):
  Understat codes first-half stoppage time as minutes 45-48, overlapping the start of the 2nd half.
  Shot ids are chronological, so we
    1. use the official HT score: the k-th goal (k = HT goals) must be in the 1st half, the (k+1)-th in the 2nd;
    2. inside the remaining ambiguous window, detect the HT boundary as a drop in minute (e.g. 47 -> 46);
    3. otherwise fall back to minute <= 45 -> 1st half.
  Agreement of goal halves with the official HT score is printed as a validation check.
"""
from difflib import SequenceMatcher
from pathlib import Path
import re
import unicodedata
import warnings

import duckdb
import numpy as np
import pandas as pd
import rdata

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[1]
RAW, OUT = ROOT / "data" / "raw", ROOT / "data" / "processed"

LEAGUES = {  # understat file -> (label, football-data code, transfermarkt competition id)
    "epl": ("EPL", "E0", "GB1"), "la_liga": ("LaLiga", "SP1", "ES1"), "bundesliga": ("Bundesliga", "D1", "L1"),
    "serie_a": ("SerieA", "I1", "IT1"), "ligue_1": ("Ligue1", "F1", "FR1"),
}
SEASONS = range(2014, 2025)  # 2014/15 .. 2024/25 (complete Understat seasons)


# ---------------------------------------------------------------- loading
def _fix_text(x):
    if not isinstance(x, str):
        return x
    try:
        return x.encode("latin1").decode("utf8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return x


def load_understat() -> pd.DataFrame:
    frames = []
    for f, (lab, _, _) in LEAGUES.items():
        # strings in these files mix UTF-8 and Latin-1; read as Latin-1 (never fails), then repair UTF-8
        d = pd.DataFrame(rdata.read_rds(RAW / "understat" / f"{f}.rds", default_encoding="latin1",
                                        force_default_encoding=True))
        for c in ("home_team", "away_team", "player"):
            d[c] = d[c].astype(object).map(_fix_text)
        d["league"] = lab
        frames.append(d)
    s = pd.concat(frames, ignore_index=True)
    s = s[s.season.isin(SEASONS)].copy()
    for c in ["id", "minute", "xG", "match_id", "home_goals", "away_goals", "season"]:
        s[c] = pd.to_numeric(s[c])
    s["date"] = pd.to_datetime(s["date"]).dt.normalize()
    # 2014-2021 files store the side in `h_a`; 2022+ files leave it empty and use `home_away`
    side = s["h_a"].astype(object).where(s["h_a"].notna(), s.get("home_away"))
    s["is_home"] = side.astype(str).eq("h")
    assert s.groupby("season").is_home.mean().between(0.45, 0.6).all(), "home/away flag looks broken"
    s["is_goal"] = s["result"].isin(["Goal", "OwnGoal"])
    s["is_pen"] = s["situation"].eq("Penalty")
    return s.sort_values(["match_id", "id"]).reset_index(drop=True)


def load_footballdata() -> pd.DataFrame:
    frames = []
    for _, (lab, code, _) in LEAGUES.items():
        for p in sorted((RAW / "footballdata").glob(f"{code}_*.csv")):
            d = pd.read_csv(p, encoding="latin-1", on_bad_lines="skip")
            d = d.dropna(subset=["HomeTeam"])
            d["league"] = lab
            frames.append(d)
    fd = pd.concat(frames, ignore_index=True)
    fd["date"] = pd.to_datetime(fd["Date"], dayfirst=True)

    def first(cols):  # first available bookmaker column, row-wise
        out = pd.Series(np.nan, index=fd.index)
        for c in cols:
            if c in fd:
                out = out.fillna(pd.to_numeric(fd[c], errors="coerce"))
        return out

    oh, od, oa = (first([f"PSC{x}", f"PS{x}", f"Avg{x}", f"BbAv{x}", f"B365{x}"]) for x in "HDA")
    inv = 1 / oh + 1 / od + 1 / oa  # remove bookmaker margin by normalising
    fd["p_home"], fd["p_draw"], fd["p_away"] = 1 / oh / inv, 1 / od / inv, 1 / oa / inv
    over, under = first(["PC>2.5", "P>2.5", "Avg>2.5", "BbAv>2.5", "B365>2.5"]), first(["PC<2.5", "P<2.5", "Avg<2.5", "BbAv<2.5", "B365<2.5"])
    fd["p_over25"] = (1 / over) / (1 / over + 1 / under)
    keep = ["league", "date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "HTHG", "HTAG", "p_home", "p_draw", "p_away", "p_over25"]
    return fd[keep].rename(columns={"HomeTeam": "home", "AwayTeam": "away", "FTHG": "hg", "FTAG": "ag"})


def load_transfermarkt() -> tuple[pd.DataFrame, pd.DataFrame]:
    con = duckdb.connect(str(RAW / "transfermarkt" / "transfermarkt-datasets.duckdb"), read_only=True)
    comp = {v[2]: v[0] for v in LEAGUES.values()}
    ids = "','".join(comp)
    g = con.sql(f"""select game_id, competition_id, cast(season as int) season, date, home_club_id, away_club_id,
        home_club_goals hg, away_club_goals ag, home_club_name home, away_club_name away,
        home_club_manager_name home_manager, away_club_manager_name away_manager,
        home_club_formation home_formation, away_club_formation away_formation
        from games where competition_id in ('{ids}') and cast(season as int) between 2014 and 2024""").df()
    g["league"] = g.competition_id.map(comp)
    g["date"] = pd.to_datetime(g["date"])
    ev = con.sql(f"""select e.game_id, e.minute, e.type, e.club_id, e.description from game_events e
        join games g using(game_id) where g.competition_id in ('{ids}') and cast(g.season as int) between 2014 and 2024
        and e.type in ('Cards','Substitutions')""").df()
    return g, ev


# ---------------------------------------------------------------- linking
STOP = {"fc", "cf", "afc", "ac", "as", "ssc", "sc", "sv", "vfb", "vfl", "tsg", "fsv", "club", "football", "calcio",
        "de", "us", "rc", "ogc", "sd", "ud", "cd", "rcd", "ca", "1", "1899", "1846", "1904", "1909", "04", "05", "e", "v"}


def norm(name: str) -> str:
    s = unicodedata.normalize("NFKD", str(name)).encode("ascii", "ignore").decode().lower()
    toks = [t for t in re.split(r"[^a-z0-9]+", s) if t and t not in STOP]
    return " ".join(toks)


def sim(a: str, b: str) -> float:
    a, b = norm(a), norm(b)
    if not a or not b:
        return 0.0
    r = SequenceMatcher(None, a, b).ratio()
    if a in b or b in a:
        r = max(r, 0.9)
    if set(a.split()) & set(b.split()):
        r = max(r, 0.75)
    return r


def link(left: pd.DataFrame, right: pd.DataFrame, lid: str, rid: str) -> pd.DataFrame:
    """Return lid<->rid pairs. Pass 1: same league, date +/-1, same score, best name similarity.
    Pass 2: learn a majority team-name map from pass 1 and relink on names + date only."""
    cols = ["league", "date", "home", "away", "hg", "ag"]
    m = left[cols + [lid]].merge(right[cols + [rid]], on=["league", "hg", "ag"], suffixes=("_l", "_r"))
    m = m[(m.date_l - m.date_r).abs() <= pd.Timedelta(days=1)].copy()
    m["s"] = [sim(a, b) + sim(c, d) for a, b, c, d in zip(m.home_l, m.home_r, m.away_l, m.away_r)]
    m = m.sort_values("s", ascending=False)
    p1 = m[m.s >= 1.0].drop_duplicates(lid).drop_duplicates(rid)
    names = pd.concat([p1[["league", "home_l", "home_r"]].set_axis(["league", "l", "r"], axis=1),
                       p1[["league", "away_l", "away_r"]].set_axis(["league", "l", "r"], axis=1)])
    nmap = names.groupby(["league", "l"]).r.agg(lambda x: x.value_counts().index[0])
    L = left[["league", "date", "home", "away", lid]].copy()
    L["home"] = [nmap.get((lg, h), None) for lg, h in zip(L.league, L.home)]
    L["away"] = [nmap.get((lg, a), None) for lg, a in zip(L.league, L.away)]
    m2 = L.merge(right[["league", "date", "home", "away", rid]], on=["league", "home", "away"], suffixes=("_l", "_r"))
    m2 = m2[(m2.date_l - m2.date_r).abs() <= pd.Timedelta(days=1)]
    out = m2[[lid, rid]].drop_duplicates(lid).drop_duplicates(rid)
    print(f"  linked {len(out)}/{len(left)} {lid}->{rid} ({len(out) / len(left):.1%})")
    return out


# ---------------------------------------------------------------- half assignment
def assign_halves(s: pd.DataFrame, ht_goals: pd.Series) -> pd.Series:
    """Return half (1/2) for each shot. ht_goals: match_id -> official total HT goals (may be NaN)."""
    s = s[["match_id", "id", "minute", "is_goal"]].copy()
    s["goal_no"] = s.groupby("match_id").is_goal.cumsum()  # goals up to and including this shot
    s["k"] = s.match_id.map(ht_goals)
    total = s.groupby("match_id").is_goal.transform("sum")
    # goal constraints: shot is surely 1H if some goal at/after it is within the first k goals
    goal_rank_after = s[::-1].groupby("match_id").is_goal.cumsum()[::-1]  # goals at or after this shot
    ok = s.k.notna() & (s.k <= total)
    sure1 = ok & ((s.goal_no - s.is_goal.astype(int) + 1) <= s.k) & (goal_rank_after > 0) & \
        (s.goal_no.where(s.is_goal, s.goal_no + 1) <= s.k)
    sure2 = ok & (s.goal_no > s.k)
    # minute-drop rule for the stoppage-time window
    prev = s.groupby("match_id").minute.shift()
    drop = (s.minute < prev) & (prev >= 45) & s.minute.between(45, 50)
    first_drop = s.id.where(drop).groupby(s.match_id).transform("min")
    half = np.where(first_drop.notna(), np.where(s.id >= first_drop, 2, 1), np.where(s.minute <= 45, 1, 2))
    half = np.where(sure1, 1, np.where(sure2, 2, half))
    return pd.Series(half, index=s.index)


# ---------------------------------------------------------------- main
def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    print("loading");
    us, fd, (tm, ev) = load_understat(), load_footballdata(), load_transfermarkt()
    um = us.groupby("match_id").agg(league=("league", "first"), season=("season", "first"), date=("date", "first"),
                                     home=("home_team", "first"), away=("away_team", "first"),
                                     hg=("home_goals", "first"), ag=("away_goals", "first")).reset_index()
    fd = fd.reset_index().rename(columns={"index": "fd_id"})
    print("linking");
    l_fd = link(um, fd, "match_id", "fd_id")
    l_tm = link(um, tm, "match_id", "game_id")
    um = um.merge(l_fd, on="match_id", how="left").merge(
        fd.drop(columns=["league", "date", "home", "away", "hg", "ag"]), on="fd_id", how="left")
    um = um.merge(l_tm, on="match_id", how="left").merge(
        tm.drop(columns=["league", "date", "home", "away", "hg", "ag", "season"]), on="game_id", how="left")

    # halves
    us["half"] = assign_halves(us, um.set_index("match_id").eval("HTHG + HTAG"))
    g = us[us.is_goal].merge(um[["match_id", "HTHG", "HTAG", "hg", "ag"]], on="match_id")
    chk = g.groupby("match_id").agg(us_ht=("half", lambda h: (h == 1).sum()), n=("is_goal", "size"),
                                    fd_ht=("HTHG", "first"), fd_ht2=("HTAG", "first"), hg=("hg", "first"), ag=("ag", "first"))
    chk = chk[chk.n == chk.hg + chk.ag]
    naive = us[us.is_goal].assign(h=lambda d: np.where(d.minute <= 45, 1, 2)).groupby("match_id").h.apply(lambda h: (h == 1).sum())
    print(f"  HT goal agreement with official score: final rule {np.mean(chk.us_ht == chk.fd_ht + chk.fd_ht2):.2%}, "
          f"naive minute<=45 rule {np.mean(naive.reindex(chk.index) == chk.fd_ht + chk.fd_ht2):.2%}")

    # xG by match, side and half
    us["npxg"] = us.xG.where(~us.is_pen, 0.0)
    us["side"] = np.where(us.is_home, "h", "a")
    agg = us.pivot_table(index="match_id", columns=["side", "half"], values=["xG", "npxg", "id"],
                         aggfunc={"xG": "sum", "npxg": "sum", "id": "count"}, fill_value=0)
    agg.columns = [f"{v.replace('id', 'shots').lower()}_{s}{h}" for v, s, h in agg.columns]
    um = um.merge(agg.reset_index(), on="match_id", how="left").fillna({c: 0 for c in agg.columns})

    # Transfermarkt events: red cards and substitutions by half
    ev["half"] = np.where(ev.minute <= 45, 1, 2)
    red = ev[(ev.type == "Cards") & ev.description.str.contains("Red card|Second yellow", case=False, na=False)]
    reds = red.groupby(["game_id", "club_id", "half"]).size().unstack(fill_value=0).add_prefix("red").reset_index()
    subs = ev[ev.type == "Substitutions"]
    subs = subs.assign(ht=subs.minute.between(46, 46), early=subs.minute <= 45).groupby(["game_id", "club_id"])[["ht", "early"]].sum() \
        .rename(columns={"ht": "ht_subs", "early": "fh_subs"}).reset_index()

    # reshape to team perspective (two rows per match)
    rows = []
    for side, opp in (("h", "a"), ("a", "h")):
        home = side == "h"
        t = pd.DataFrame({
            "match_id": um.match_id, "game_id": um.game_id, "league": um.league, "season": um.season.astype(int), "date": um.date,
            "home": int(home),
            "team": um.home if home else um.away, "opp": um.away if home else um.home,
            "team_id": um.home_club_id if home else um.away_club_id, "opp_id": um.away_club_id if home else um.home_club_id,
            "manager": um.home_manager if home else um.away_manager, "opp_manager": um.away_manager if home else um.home_manager,
            "formation": um.home_formation if home else um.away_formation,
            "gf": um.hg if home else um.ag, "ga": um.ag if home else um.hg,
            "ht_gf": um.HTHG if home else um.HTAG, "ht_ga": um.HTAG if home else um.HTHG,
            "p_win": um.p_home if home else um.p_away, "p_draw": um.p_draw, "p_loss": um.p_away if home else um.p_home,
            "p_over25": um.p_over25,
        })
        for v in ("xg", "npxg", "shots"):
            for h in (1, 2):
                t[f"{v}{h}"] = um[f"{v}_{side}{h}"]
                t[f"o{v}{h}"] = um[f"{v}_{opp}{h}"]
        rows.append(t)
    tmx = pd.concat(rows, ignore_index=True)
    for who, key in (("", "team_id"), ("o", "opp_id")):
        r = reds.rename(columns={"club_id": key, "red1": f"{who}red1", "red2": f"{who}red2"})
        tmx = tmx.merge(r, on=["game_id", key], how="left")
        sb = subs.rename(columns={"club_id": key, "ht_subs": f"{who}ht_subs", "fh_subs": f"{who}fh_subs"})
        tmx = tmx.merge(sb, on=["game_id", key], how="left")
    for c in ["red1", "red2", "ored1", "ored2", "ht_subs", "oht_subs", "fh_subs", "ofh_subs"]:
        tmx[c] = tmx[c].fillna(0).astype(int)
    tmx.to_parquet(OUT / "team_matches.parquet", index=False)
    print(f"  wrote {len(tmx)} team-match rows; with manager {tmx.manager.notna().mean():.1%}, "
          f"with HT score {tmx.ht_gf.notna().mean():.1%}, with odds {tmx.p_win.notna().mean():.1%}")


if __name__ == "__main__":
    main()
