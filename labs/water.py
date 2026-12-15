"""Helpers for the DS-201 labs: the population of the case organisation (a regional water utility), checks and safety nets.

    import water as U

Plain NumPy, pandas and the standard library. Nothing calls a model.

Environment variables
    DS201_QUICK=1      fewer simulated studies and resamples, for a fast run
    DS201_STRICT=1     solution runs: a failed check stops the run
    DS201_WRITE_REF=1  the trainer's run that writes data/reference/ (the safety nets read it)
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

for _stream in (sys.stdout, sys.stderr):  # a Windows console or a redirected run may not default to UTF-8
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
REF = DATA / "reference"

QUICK = os.environ.get("DS201_QUICK", "0") == "1"
STRICT = os.environ.get("DS201_STRICT", "0") == "1"
WRITE_REF = os.environ.get("DS201_WRITE_REF", "0") == "1"
MODE = "quick" if QUICK else "full"
SEED = 201

THRESHOLD = 0.5  # points on the 10-point scale: the difference the utility's contract clause calls material
SERVICE_STANDARD_HOURS = 24.0


def pick(full, quick):
    """The full value, or the small one in quick mode."""
    return quick if QUICK else full


def rng(offset: int = 0) -> np.random.Generator:
    """A seeded generator. The same offset gives the same draws on every run."""
    return np.random.default_rng(SEED + offset)


# ---------------------------------------------------------------- checks and safety nets

def check(ok, what: str) -> bool:
    """Print a tick or a cross. In a solution run (DS201_STRICT=1) a cross stops the run."""
    ok = bool(ok)
    print(("✅ " if ok else "❌ ") + what)
    if STRICT and not ok:
        raise AssertionError(what)
    return ok


def _jsonable(v):
    if isinstance(v, np.ndarray):
        return {"__array__": v.tolist()}
    if isinstance(v, (np.floating, np.integer, np.bool_)):
        return v.item()
    if isinstance(v, dict):
        return {str(k): _jsonable(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_jsonable(x) for x in v]
    return v


def _unjson(v):
    if isinstance(v, dict):
        if "__array__" in v:
            return np.array(v["__array__"])
        return {k: _unjson(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_unjson(x) for x in v]
    return v


def keep(lab: str, name: str, value):
    """Return value. In the trainer's run, also store it as the reference of this exercise."""
    if WRITE_REF:
        REF.mkdir(parents=True, exist_ok=True)
        path = REF / f"{lab}.{MODE}.json"
        store = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        store[name] = _jsonable(value)
        path.write_text(json.dumps(store, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    return value


def reference(lab: str, name: str):
    """The reference result of an exercise, so the cells after it run when it is not done yet."""
    if STRICT:
        raise AssertionError(f"the solution run reached the safety net of {lab}/{name}")
    print(f"↪ exercise not done yet: using the reference result for {name}")
    store = json.loads((REF / f"{lab}.{MODE}.json").read_text(encoding="utf-8"))
    return _unjson(store[name])


# ---------------------------------------------------------------- the population and the study files

def districts() -> pd.DataFrame:
    """30 districts: district, households, summer_temp_c."""
    return pd.read_csv(DATA / "districts.csv")


def households() -> pd.DataFrame:
    """The population: 80,000 metered households. household_key is a pseudonym, never a name or an address."""
    return pd.read_csv(DATA / "households.csv")


def repairs() -> pd.DataFrame:
    """The population: 12,000 leak repairs. repair_hours is skewed; contractor is A or B."""
    return pd.read_csv(DATA / "repairs.csv")


def survey() -> pd.DataFrame:
    """The population: 9,000 survey responses, satisfaction 1 to 10."""
    return pd.read_csv(DATA / "survey.csv")


def study_satisfaction() -> pd.DataFrame:
    """One study: 400 responses for each contractor, drawn at random from the survey."""
    return pd.read_csv(DATA / "study_satisfaction.csv")


def metered() -> pd.DataFrame:
    """One study: 2,000 households drawn at random from the 80,000."""
    return pd.read_csv(DATA / "metered_2000.csv")


def js(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def two_stage_sample(gen: np.random.Generator, n_districts: int = 12, per_district: int = 40) -> pd.DataFrame:
    """A two-stage survey sample: districts first, then responses inside each chosen district.

    Districts are chosen with probability proportional to their number of responses, so the plain
    mean of the sample is a fair estimate of the mean of all 9,000 responses.
    """
    s = _survey_cache()
    counts = s["district"].value_counts().sort_index()
    chosen = gen.choice(counts.index.to_numpy(), size=n_districts, replace=False, p=(counts / counts.sum()).to_numpy())
    parts = []
    for d in chosen:
        rows = _SURVEY_ROWS[d]
        parts.append(s.iloc[gen.choice(rows, size=per_district, replace=False)])
    return pd.concat(parts, ignore_index=True)


_SURVEY = None
_SURVEY_ROWS: dict = {}


def _survey_cache() -> pd.DataFrame:
    global _SURVEY
    if _SURVEY is None:
        _SURVEY = survey()
        for d, idx in _SURVEY.groupby("district").indices.items():
            _SURVEY_ROWS[d] = idx
    return _SURVEY


# ---------------------------------------------------------------- Day 4: two meters, repairs by district, the follow-up survey
#
# Each table is computed from the population files with its own fixed seed, so it is the same on
# every run and needs no extra data file. The rules that generate them are written here in full:
# they are the truth the labs check against.

METER_GAIN_MEAN, METER_GAIN_SD, METER_NOISE_SD = 0.008, 0.02, 3.0
REPAIR_RATE = 0.15            # repairs per household a year, the same in every district (nothing planted)
FOLLOWUP_INVITED = 300        # repairs drawn in each stratum of the follow-up survey
FOLLOWUP_CALLBACK = 40        # non-respondents phoned again in each stratum


def meter_population() -> pd.DataFrame:
    """Both meters on every one of the 80,000 households, in litres a day.

    The old mechanical meter's reading is the consumption on file. The new ultrasonic meter misses
    less of the slow flows, so it reads on average 0.8% more, with a gain that varies from home to
    home (sd 2%) and a little reading noise. Seed offset 40.
    """
    h = households()
    gen = rng(40)
    old = h["consumption_l_day"].to_numpy(dtype=float)
    gain = gen.normal(METER_GAIN_MEAN, METER_GAIN_SD, len(h))
    new = np.round(old * (1 + gain) + gen.normal(0, METER_NOISE_SD, len(h))).astype(int)
    return pd.DataFrame({"household_key": h["household_key"], "district": h["district"],
                         "old_meter_l_day": old.astype(int), "new_meter_l_day": new})


def meter_trial(gen: np.random.Generator, n: int = 60) -> pd.DataFrame:
    """One trial: n households drawn at random, each with both meters fitted in series for a month."""
    pop = _meter_cache()
    return pop.iloc[gen.choice(len(pop), size=n, replace=False)].reset_index(drop=True)


_METERS = None


def _meter_cache() -> pd.DataFrame:
    global _METERS
    if _METERS is None:
        _METERS = meter_population()
    return _METERS


def repairs_by_district() -> pd.DataFrame:
    """Leak repairs by district, last year and this year, with the households of each district.

    This year's counts come from data/repairs.csv. Last year's are drawn with seed offset 50 from the
    same rule: every district has the same true rate, 0.15 repairs per household a year. Nothing
    changed between the years and no district differs: every difference in the table is chance.
    """
    d = districts().set_index("district")
    this_year = repairs().groupby("district").size().reindex(d.index, fill_value=0)
    last_year = rng(50).poisson(REPAIR_RATE * d["households"].to_numpy())
    out = pd.DataFrame({"households": d["households"], "repairs_last_year": last_year,
                        "repairs_this_year": this_year.to_numpy()}, index=d.index)
    return out.reset_index()


def repair_satisfaction() -> np.ndarray:
    """Satisfaction from 1 to 10 of the household behind each of the 12,000 repairs: the truth.

    Longer repairs leave households less satisfied. A ticket closed late in the system was a repair
    of ordinary length, so its household is scored as if the repair took 6.5 hours. Seed offset 60.
    """
    r = repairs()
    hours = np.where(r["status"] == "closed_late_entry", 6.5, r["repair_hours"].to_numpy())
    latent = 7.3 - 1.1 * np.log(hours / 6.5) + rng(60).normal(0, 1.5, len(r))
    return np.clip(np.round(latent), 1, 10).astype(int)


def followup_survey(gen: np.random.Generator | None = None) -> tuple[pd.DataFrame, dict]:
    """The follow-up survey after a repair: an audit sample stratified by the 24-hour standard.

    300 repairs are drawn from those that missed the standard (more than 24 recorded hours) and 300
    from those that met it, and their households are asked for a satisfaction score. Households of
    late repairs answer more often, and in both strata dissatisfied households answer more often than
    satisfied ones. Forty non-respondents in each stratum, drawn at random, are phoned again and all
    answer. Returns the table (satisfaction is missing where nobody answered) and N, the repairs on
    file in each stratum. Without a generator it is the survey of the labs (seed offset 68); with one,
    another run of the same survey.
    """
    r, sat_all = _followup_cache()
    missed = r["repair_hours"].to_numpy() > SERVICE_STANDARD_HOURS
    strata = {"missed the standard": missed, "met the standard": ~missed}
    base = {"missed the standard": 0.85, "met the standard": -0.40}
    gen = rng(68) if gen is None else gen
    parts = []
    for name, mask in strata.items():
        pick = gen.choice(np.flatnonzero(mask), size=FOLLOWUP_INVITED, replace=False)
        sat = sat_all[pick]
        p = 1 / (1 + np.exp(-(base[name] - 0.25 * (sat - 7.0))))
        answered = gen.random(FOLLOWUP_INVITED) < p
        callback = np.zeros(FOLLOWUP_INVITED, dtype=bool)
        callback[gen.choice(np.flatnonzero(~answered), size=FOLLOWUP_CALLBACK, replace=False)] = True
        parts.append(pd.DataFrame({"repair_key": r["repair_key"].to_numpy()[pick], "stratum": name,
                                   "answered": answered, "called_back": callback,
                                   "satisfaction": np.where(answered | callback, sat, np.nan)}))
    f = pd.concat(parts, ignore_index=True)
    N = {name: int(mask.sum()) for name, mask in strata.items()}
    return f, N


def optin_ratings() -> pd.DataFrame:
    """The "rate your repair" link: households that chose to rate a repair, and their score.

    Every household behind the 12,000 repairs could press the link. Households far from a typical
    score (very unhappy, or delighted) press it more often. Nobody chose who was asked. Seed offset 70.
    """
    r, sat = _followup_cache()
    p = 0.03 + 0.05 * np.abs(sat - 7.0)
    chose = rng(70).random(len(sat)) < p
    return pd.DataFrame({"repair_key": r["repair_key"].to_numpy()[chose], "satisfaction": sat[chose]})


_FOLLOWUP = None


def _followup_cache():
    global _FOLLOWUP
    if _FOLLOWUP is None:
        _FOLLOWUP = (repairs(), repair_satisfaction())
    return _FOLLOWUP


# ---------------------------------------------------------------- the marked sheet of lab 3.2 and the brief paragraphs

def mark_sheet(sheet: dict) -> int:
    """Score a sheet {sentence id: (verdict, reason)} against the key. A verdict without a reason does not count."""
    key = {x["id"]: x for x in js("report_sentences_key.json")}
    score = 0
    for i in sorted(key):
        verdict, reason = sheet.get(i, ("", ""))
        has_reason = len(str(reason).split()) >= 6
        ok = verdict == key[i]["verdict"] and has_reason
        score += ok
        mark = "✅" if ok else "❌"
        why = "" if has_reason else "  (a reason of at least six words is part of the answer)"
        print(f"{mark} sentence {i}: you said {verdict or 'nothing'}; the key says {key[i]['verdict']}{why}")
        print(f"   key: {key[i]['reason']}")
    print(f"score: {score} of {len(key)} (the outcome asks for at least 6 with reasons)")
    return score


def brief_check(paragraph: str, numbers: dict, words: list[str]) -> bool:
    """Does the paragraph quote every number (as formatted) and use every required word?"""
    ok = True
    for name, shown in numbers.items():
        found = str(shown) in paragraph
        ok &= found
        print(f"{'✅' if found else '❌'} quotes the {name}: {shown}")
    low = paragraph.lower()
    for w in words:
        found = w.lower() in low
        ok &= found
        print(f"{'✅' if found else '❌'} says: {w}")
    print(f"length: {len(paragraph.split())} words")
    if STRICT and not ok:
        raise AssertionError("the brief paragraph misses a number or a required statement")
    return ok


# ---------------------------------------------------------------- plotting and tables

def plt():
    """matplotlib.pyplot with the course defaults; draws to nothing when run as a script."""
    import matplotlib
    if "ipykernel" not in sys.modules:
        import warnings
        matplotlib.use("Agg")
        warnings.filterwarnings("ignore", message=".*non-interactive.*")
    import matplotlib.pyplot as p
    p.rcParams.update({"figure.figsize": (7, 4), "axes.spines.top": False, "axes.spines.right": False,
                       "axes.grid": True, "grid.alpha": 0.25, "font.size": 11})
    return p


def table(header: list[str], rows: list[list], fmt: str = "{:.4g}") -> None:
    """Print a small aligned table."""
    cells = [[fmt.format(v) if isinstance(v, (float, np.floating)) else str(v) for v in r] for r in rows]
    widths = [max(len(h), *(len(r[i]) for r in cells)) for i, h in enumerate(header)]
    print("  ".join(h.ljust(w) for h, w in zip(header, widths)))
    for r in cells:
        print("  ".join(c.rjust(w) for c, w in zip(r, widths)))


def note(*lines: str) -> None:
    """The verification note that closes every lab: what was checked against the truth, and what was not."""
    print("VERIFICATION NOTE")
    for line in lines:
        print(" ·", line)
