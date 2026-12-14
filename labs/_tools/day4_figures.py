"""Numbers and the funnel figure quoted on the Day 4 slides, computed from the utility's population.

    uv run python _tools/day4_figures.py        (from labs/)

1. `funnel-limits`: this year's repair rate of the 30 districts against their size, with limits at
   1.96 and 3 standard errors around the utility-wide rate. Prints the SVG between FIG markers.
2. `self-selection`: the "rate your repair" link (water.optin_ratings) against the truth.
3. `audit-survey` and `weights-for-respondents`: the follow-up survey of lab 4.4, stratum by stratum.

The labs compute the same numbers with the same seeds; this script only gathers them for the slides.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import water as U  # noqa: E402

X0, X1, Y0, Y1 = 64, 700, 18, 356
NMIN, NMAX, RMIN, RMAX = 600, 12000, 100, 200


def sx(n):
    return X0 + (np.log(n) - np.log(NMIN)) / (np.log(NMAX) - np.log(NMIN)) * (X1 - X0)


def sy(r):
    return Y1 - (r - RMIN) / (RMAX - RMIN) * (Y1 - Y0)


def funnel() -> None:
    t = U.repairs_by_district()
    n = t["households"].to_numpy(float)
    rate = t["repairs_this_year"].to_numpy() / n * 1000
    allr = t["repairs_this_year"].sum() / n.sum() * 1000
    se = lambda m: np.sqrt(allr / 1000 / m) * 1000  # noqa: E731
    out2 = (rate < allr - 1.96 * se(n)) | (rate > allr + 1.96 * se(n))
    out3 = (rate < allr - 3 * se(n)) | (rate > allr + 3 * se(n))
    print(f"== 1. funnel: utility-wide {allr:.1f} per 1,000; outside 95%: {list(t['district'][out2])}; outside 3 se: {int(out3.sum())}")
    grid = np.exp(np.linspace(np.log(NMIN), np.log(NMAX), 40))
    lines = ['<!--FIG:funnel-->',
             '<svg viewBox="0 0 720 400" role="img" aria-label="Repairs per 1,000 households this year in 30 districts against the number of households on a log axis, with limits at 2 and 3 standard errors around 150 that narrow as districts grow; three districts sit just outside the inner limits and none outside the outer ones">',
             f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="none" stroke="var(--line)"/>']
    for r in (120, 150, 180):
        lines.append(f'<line x1="{X0}" x2="{X1}" y1="{sy(r):.1f}" y2="{sy(r):.1f}" stroke="var(--line)" stroke-dasharray="3 4"/>')
        lines.append(f'<text x="{X0 - 8}" y="{sy(r) + 5:.1f}" text-anchor="end" font-size="14" fill="var(--muted)">{r}</text>')
    for v, lab in ((700, "700"), (1000, "1,000"), (2000, "2,000"), (5000, "5,000"), (10000, "10,000")):
        x = sx(v)
        lines.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{Y1}" y2="{Y1 + 5}" stroke="var(--muted)"/>')
        lines.append(f'<text x="{x:.1f}" y="{Y1 + 22}" text-anchor="middle" font-size="14" fill="var(--muted)">{lab}</text>')
    lines.append(f'<line x1="{X0}" x2="{X1}" y1="{sy(allr):.1f}" y2="{sy(allr):.1f}" stroke="var(--ink)" stroke-width="2"/>')
    for z, dash in ((1.96, "8 6"), (3.0, "2 5")):
        for sign in (-1, 1):
            pts = " ".join(f"{sx(g):.1f},{sy(min(max(allr + sign * z * se(g), RMIN), RMAX)):.1f}" for g in grid)
            lines.append(f'<polyline points="{pts}" fill="none" stroke="var(--muted)" stroke-width="2" stroke-dasharray="{dash}"/>')
    for ni, ri, o in zip(n, rate, out2):
        col = "var(--coral)" if o else "var(--teal)"
        lines.append(f'<circle cx="{sx(ni):.1f}" cy="{sy(ri):.1f}" r="7" fill="{col}" fill-opacity="0.9"/>')
    lines.append(f'<text x="382" y="396" text-anchor="middle" font-size="14" fill="var(--muted)">households in the district (log axis); dashed: 2 standard errors, dotted: 3</text>')
    lines += ['</svg>', '<!--/FIG:funnel-->']
    print("\n".join(lines))


def selection() -> None:
    o = U.optin_ratings()
    sat = U.repair_satisfaction()
    print(f"\n== 2. opt-in link: {len(o):,} pressed it ({len(o) / len(sat):.1%} of repairs); mean {o['satisfaction'].mean():.2f} against {sat.mean():.2f};"
          f" scores 1 to 4: {(o['satisfaction'] <= 4).mean():.1%} against {(sat <= 4).mean():.1%}; scores 9 or 10: {(o['satisfaction'] >= 9).mean():.1%} against {(sat >= 9).mean():.1%}")


def survey() -> None:
    f, N = U.followup_survey()
    sat = U.repair_satisfaction()
    missed = U.repairs()["repair_hours"].to_numpy() > U.SERVICE_STANDARD_HOURS
    print("\n== 3. follow-up survey")
    for h, g in f.groupby("stratum", sort=False):
        a = g[g["answered"]]
        truth = sat[missed].mean() if h.startswith("missed") else sat[~missed].mean()
        print(f"  {h}: N {N[h]:,}, invited {len(g)}, answered {len(a)} ({len(a) / len(g):.0%}), mean of answers {a['satisfaction'].mean():.2f},"
              f" called back {g.loc[g['called_back'], 'satisfaction'].mean():.2f}, weight {N[h] / len(a):.1f}, stratum truth {truth:.2f}")


if __name__ == "__main__":
    funnel()
    selection()
    survey()
