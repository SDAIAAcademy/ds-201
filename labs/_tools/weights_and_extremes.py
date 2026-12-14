"""Numbers quoted on two slide segments, computed from the utility's population with fixed seeds.

    uv run python _tools/weights_and_extremes.py      (from labs/)

1. Day 2, `oversample-rare-group` and `design-weights`: a sample that oversamples households of
   nine or more people, the unweighted mean against the weighted one and the truth.
2. Day 4, `balanced-test-precision` and `precision-reweighted`: a leak flag checked on a test set
   of 300 leaks and 300 sound households, its precision there and in the population.

Nothing here is a lab answer: the labs use other groups, other waves and other seeds.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import water as U  # noqa: E402

REPS = 1000


def weights() -> None:
    h = U.households()
    y = h["consumption_l_day"].to_numpy(dtype=float)
    large = h["household_size"].to_numpy() >= 9
    N = {"9 or more people": int(large.sum()), "1 to 8 people": int((~large).sum())}
    n = {"9 or more people": 150, "1 to 8 people": 250}
    truth = y.mean()

    def one(gen):
        a = gen.choice(np.flatnonzero(large), n["9 or more people"], replace=False)
        b = gen.choice(np.flatnonzero(~large), n["1 to 8 people"], replace=False)
        ya, yb = y[a], y[b]
        unweighted = np.concatenate([ya, yb]).mean()
        wa, wb = N["9 or more people"] / len(a), N["1 to 8 people"] / len(b)
        weighted = (wa * ya.sum() + wb * yb.sum()) / (wa * len(a) + wb * len(b))
        return ya.mean(), yb.mean(), unweighted, weighted

    ma, mb, unw, wtd = one(U.rng(211))
    print("== 1. Design weights (day 2)")
    print(f"population: {N}, share of large households {N['9 or more people'] / sum(N.values()):.1%}")
    print(f"true mean consumption, all 80,000: {truth:.1f} l/day; large stratum {y[large].mean():.1f}, others {y[~large].mean():.1f}")
    for k, m in (("9 or more people", ma), ("1 to 8 people", mb)):
        print(f"  {k}: N = {N[k]:,}, n = {n[k]}, weight = {N[k] / n[k]:.1f}, sample mean = {m:.1f}")
    print(f"one sample of 400: unweighted mean {unw:.1f}, weighted mean {wtd:.1f}, truth {truth:.1f}")
    gen = U.rng(212)
    runs = np.array([one(gen)[2:] for _ in range(REPS)])
    print(f"over {REPS} samples: average unweighted {runs[:, 0].mean():.1f}, average weighted {runs[:, 1].mean():.1f}, truth {truth:.1f}")
    print(f"  weighted estimate: sd over samples {runs[:, 1].std(ddof=1):.1f}; unweighted misses by {runs[:, 0].mean() - truth:+.1f} on average")


def precision() -> None:
    gen = U.rng(231)
    N = 80_000
    prevalence, sensitivity, false_alarm = 0.03, 0.80, 0.10
    leak = np.zeros(N, dtype=bool)
    leak[gen.choice(N, int(round(prevalence * N)), replace=False)] = True
    flag = np.where(leak, gen.random(N) < sensitivity, gen.random(N) < false_alarm)
    pop_precision = leak[flag].mean()
    print("\n== 2. Precision after sampling by class (day 4)")
    print(f"population: {N:,} households, {leak.sum():,} with a leak ({leak.mean():.1%}); flagged {flag.sum():,}; true precision {pop_precision:.1%}")
    t = gen.choice(np.flatnonzero(leak), 300, replace=False)
    f = gen.choice(np.flatnonzero(~leak), 300, replace=False)
    tp, fp = int(flag[t].sum()), int(flag[f].sum())
    print(f"test set: 300 leaks, {tp} flagged (sensitivity {tp / 300:.1%}); 300 sound, {fp} flagged (false alarms {fp / 300:.1%})")
    print(f"precision on the test set {tp / (tp + fp):.1%}; share of leaks in the test set 50%")
    w_leak, w_sound = leak.sum() / 300, (~leak).sum() / 300
    wtp, wfp = tp * w_leak, fp * w_sound
    print(f"weights: leak {w_leak:.1f}, sound {w_sound:.1f}; weighted flagged leaks {wtp:,.0f}, weighted flagged sound {wfp:,.0f}")
    print(f"reweighted precision {wtp / (wtp + wfp):.1%}; true precision {pop_precision:.1%}")
    print(f"formula: {tp / 300:.3f} x {leak.mean():.3f} / ({tp / 300:.3f} x {leak.mean():.3f} + {fp / 300:.3f} x {1 - leak.mean():.3f})")
    # The parallel case in the notes: the same flag in a district where 1% of households leak
    p1 = 0.01
    print(f"same test set, a district where 1% leak: precision {tp / 300 * p1 / (tp / 300 * p1 + fp / 300 * (1 - p1)):.1%}")


if __name__ == "__main__":
    weights()
    precision()
