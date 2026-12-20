# %% [markdown]
# # Lab 4.2 · Up 18%, in a district of 700
#
# Day 4 · Session 2 (Relative change and small groups) · 25 min.
#
# The monthly report says: "Leak repairs rose 18% in D18, one of the largest rises in the utility." The head of customer operations wants to know whether D18 needs attention, and whether a pressure-management programme is worth buying for the whole network. You have the repairs of last year and this year for all 30 districts. You state the changes in absolute and relative terms, check them against what chance does to districts of different sizes, and price the programme by its expected value.
#
# **AI policy.** AI-tutor: hints one step at a time, never the code.
#
# **Reference state.** `data/districts.csv` and `data/repairs.csv`; last year's counts are computed by `U.repairs_by_district()` with a fixed seed. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Rates per 1,000 households, and the change in two units (4')
# - [ ] 2 · The largest relative changes and their district sizes (4')
# - [ ] 3 · Limits that narrow with the square root of the size (6')
# - [ ] 4 · The expected value of the programme (6')
# - [ ] 5 · Two sentences for the head of customer operations (5')
# - [ ] ✱ Stretch · Simulate 1,000 years for a district of 700 and one of 10,079

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-201.git"
    if not Path("/content/ds-201").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-201"], check=True)
    os.chdir("/content/ds-201/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("water.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
import water as U
np.set_printoptions(precision=3, suppress=True)
print("mode:", U.MODE)

# %%
t = U.repairs_by_district()
print(t.sort_values("households").head(8).to_string(index=False))
print(f"... 30 districts, {t['households'].sum():,} households; repairs {t['repairs_last_year'].sum():,} last year and {t['repairs_this_year'].sum():,} this year")

# %% [markdown]
# ## 1 · Rates per 1,000 households, and the change in two units (4')
#
# A count means little without the number of households behind it, so work with **rates per 1,000 households**. A change can then be stated two ways: **absolute**, in repairs per 1,000 households, and **relative**, in percent of last year.
#
# ✏️ **Exercise** · Add four columns to a copy of `t`: `rate_last` and `rate_this` (repairs per 1,000 households), `abs_change` (`rate_this - rate_last`) and `rel_change` (`repairs_this_year / repairs_last_year - 1`, as a fraction). Return the copy.

# %%
def add_rates(t):
    # BEGIN SOLUTION
    t = t.copy()
    t["rate_last"] = t["repairs_last_year"] / t["households"] * 1000
    t["rate_this"] = t["repairs_this_year"] / t["households"] * 1000
    t["abs_change"] = t["rate_this"] - t["rate_last"]
    t["rel_change"] = t["repairs_this_year"] / t["repairs_last_year"] - 1
    return t
    # END SOLUTION


# %%
try:
    r = add_rates(t)
except NotImplementedError:
    r = U.reference("d4_2", "rates")
    r = pd.DataFrame(r)
U.keep("d4_2", "rates", {c: r[c].tolist() for c in r.columns})
ALL = float(r["repairs_this_year"].sum() / r["households"].sum() * 1000)
print(f"utility-wide this year: {ALL:.1f} repairs per 1,000 households")
show = r.set_index("district").loc[["D18", "D17"], ["households", "repairs_last_year", "repairs_this_year", "abs_change", "rel_change"]]
print(show.round(3).to_string())
U.check(abs(ALL - 150) < 1 and r["rel_change"].abs().max() < 0.3, "rates and changes computed")

# %% [markdown]
# **Look at.** D18 rose by 19 repairs, 18%. D17, the largest district, rose by 79 repairs, 5%. Which is the bigger change depends on the unit you choose, and neither unit says whether anything changed at all.

# %% [markdown]
# ## 2 · The largest relative changes and their district sizes (4')
#
# ✏️ **Exercise** · Return the five districts with the largest **absolute value** of the relative change, as a DataFrame with `district`, `households` and `rel_change`, sorted from the largest.

# %%
def top_relative(r, k=5):
    # BEGIN SOLUTION
    o = r.assign(size=r["rel_change"].abs()).sort_values("size", ascending=False)
    return o.head(k)[["district", "households", "rel_change"]].reset_index(drop=True)
    # END SOLUTION


# %%
try:
    top = top_relative(r)
except NotImplementedError:
    top = pd.DataFrame(U.reference("d4_2", "top"))
U.keep("d4_2", "top", {c: top[c].tolist() for c in top.columns})
print(top.to_string(index=False))
print(f"median district size: {int(r['households'].median()):,} households; median size among these five: {int(top['households'].median()):,}")
U.check(top["households"].median() < r["households"].median(), "the largest relative changes sit in districts smaller than the typical one")

# %% [markdown]
# ## 3 · Limits that narrow with the square root of the size (6')
#
# Suppose every district has the utility-wide rate. A district of `N` households then has repairs that vary from year to year with a standard error of about `sqrt(rate × N)` repairs, so its **rate** varies with a standard error of `sqrt(rate / N)`: four times the households, half the noise.
#
# ✏️ **Exercise** · Write `limits(N, rate, z)` returning the lower and upper limits of a district's rate per 1,000 households: `rate ± z × sqrt(rate / N)`, with `rate` given per 1,000 (convert to per household inside, then back).

# %%
def limits(N, rate, z):
    # BEGIN SOLUTION
    p = rate / 1000
    se = np.sqrt(p / N) * 1000
    return rate - z * se, rate + z * se
    # END SOLUTION


# %%
N = r["households"].to_numpy(float)
try:
    lo2, hi2 = limits(N, ALL, 1.96)
    lo3, hi3 = limits(N, ALL, 3.0)
except NotImplementedError:
    lo2, hi2, lo3, hi3 = (np.array(x) for x in U.reference("d4_2", "limits"))
U.keep("d4_2", "limits", [lo2, hi2, lo3, hi3])
rate = r["rate_this"].to_numpy()
out2 = r.loc[(rate < lo2) | (rate > hi2), ["district", "households", "rate_this"]]
out3 = r.loc[(rate < lo3) | (rate > hi3), ["district", "households", "rate_this"]]
print(f"outside the 95% limits: {len(out2)} of 30 districts (chance alone gives about 1.5)")
print(out2.round(1).to_string(index=False))
print(f"outside the 3-standard-error limits: {len(out3)}")
small, large = int(N.min()), int(N.max())
print(f"standard error of the rate: {np.sqrt(ALL / 1000 / small) * 1000:.1f} per 1,000 for {small:,} households, {np.sqrt(ALL / 1000 / large) * 1000:.1f} for {large:,}: a ratio of {np.sqrt(large / small):.1f} = sqrt({large:,} / {small:,})")

plt = U.plt()
fig, ax = plt.subplots()
grid = np.linspace(N.min() * 0.9, N.max() * 1.05, 200)
band = np.sqrt(ALL / 1000 / grid) * 1000  # the standard error of a rate, drawn whatever step 3 returned
for z, style in ((1.96, "--"), (3.0, ":")):
    ax.plot(grid, ALL - z * band, style, color="#888888"); ax.plot(grid, ALL + z * band, style, color="#888888")
ax.axhline(ALL, color="black", linewidth=1)
ax.scatter(N, rate, color="#3a7ca5", zorder=3)
ax.set(xscale="log", xlabel="households in the district (log axis)", ylabel="repairs per 1,000 households, this year",
       title="A funnel: chance spreads small districts widest")
plt.show()
U.check(len(out3) == 0, "no district falls outside the 3-standard-error limits: nothing here needs more than chance to explain it")

# %% [markdown]
# **Look at.** The truth is on file: every district has the same rate, 0.15 repairs per household a year, and nothing changed between the years. The districts outside the 95% limits are there by chance, as Day 3 predicted for 30 tests. Sort the districts by rate and the top of the list is mostly small districts; sort them again next year and it will be different small districts.

# %% [markdown]
# ## 4 · The expected value of the programme (6')
#
# A supplier's trial reports that pressure management cuts leak repairs by **20%**, a relative change. It costs **SAR 30 per household a year**; one repair costs the case organisation, a regional water utility, **SAR 1,100** in crew time and lost water. The expected value per household a year is:
#
# `value = 0.20 × (repairs per household a year) × 1,100 − 30`
#
# ✏️ **Exercise** · Write `expected_value(rate_per_1000)` returning the value in SAR per household a year. Then return the break-even rate per 1,000 households, where the value is zero.

# %%
def expected_value(rate_per_1000, cut=0.20, repair_cost=1100.0, cost=30.0):
    # BEGIN SOLUTION
    return cut * rate_per_1000 / 1000 * repair_cost - cost
    # END SOLUTION


def break_even(cut=0.20, repair_cost=1100.0, cost=30.0):
    # BEGIN SOLUTION
    return cost / (cut * repair_cost) * 1000
    # END SOLUTION


# %%
TWO_YEARS = float((r["repairs_last_year"].sum() + r["repairs_this_year"].sum()) / (2 * r["households"].sum()) * 1000)
try:
    ev_all, be, ev_60 = expected_value(TWO_YEARS), break_even(), expected_value(60)
except NotImplementedError:
    ev_all, be, ev_60 = U.reference("d4_2", "ev")
U.keep("d4_2", "ev", [ev_all, be, ev_60])
print(f"utility-wide rate over two years: {TWO_YEARS:.1f} per 1,000; expected value SAR {ev_all:+.2f} per household a year, SAR {ev_all * r['households'].sum():+,.0f} for the network")
print(f"break-even: {be:.1f} repairs per 1,000 households a year")
below = r.loc[r["rate_this"] < be, ["district", "households", "rate_this"]]
print(f"districts whose rate this year alone is below break-even: {', '.join(below['district'])}")
print(f"the same 20% cut in a network with 60 repairs per 1,000: SAR {ev_60:+.2f} per household a year")
U.check(ev_all > 0 and 130 < be < 140, "the programme pays at the utility-wide rate, by a small margin")

# %% [markdown]
# **Look at.** The 20% is the same everywhere; what it is worth is not. A relative change needs the base rate before it can be priced. And a district dropped from the programme because one noisy year put it below break-even is dropped by chance: the funnel shows no district that differs from the rest, so the network-wide rate is the better estimate for each of them.

# %% [markdown]
# ## 5 · Two sentences for the head of customer operations (5')
#
# ✏️ **Exercise** · Write two sentences about D18. Give the change in repairs (absolute, as a whole number), the relative change in percent (whole number, followed by `%`), and the number of households in D18; say whether the change is within what chance gives a district this size. Use the word "chance".

# %%
d18 = r.set_index("district").loc["D18"]


def my_sentences():
    # BEGIN SOLUTION
    return (f"D18 had {int(d18['repairs_this_year'])} leak repairs this year against {int(d18['repairs_last_year'])} last year, "
            f"{int(d18['repairs_this_year'] - d18['repairs_last_year'])} more, a rise of {d18['rel_change'] * 100:.0f}% in a district of {int(d18['households'])} households. "
            f"A change of this size is within what chance gives a district this small, so it is no reason to act on D18 alone; "
            f"the pressure-management decision should rest on the network-wide rate.")
    # END SOLUTION


# %%
try:
    text = my_sentences()
except NotImplementedError:
    text = U.reference("d4_2", "text")
U.keep("d4_2", "text", text)
print(text)
U.brief_check(text, {"change in repairs": f"{int(d18['repairs_this_year'] - d18['repairs_last_year'])}",
                     "relative change": f"{d18['rel_change'] * 100:.0f}%", "households": f"{int(d18['households'])}"}, ["chance"])

# %% [markdown]
# ## ✱ Stretch · Simulate 1,000 years for a district of 700 and one of 10,079
#
# Same true rate for both. Draw 1,000 years of repairs for each (`gen.poisson`), turn them into rates per 1,000, and compare the spreads and the most extreme values.

# %%
def stretch():
    # BEGIN SOLUTION
    gen = U.rng(174)
    out = {}
    for n in (700, 10079):
        rates = gen.poisson(U.REPAIR_RATE * n, size=1000) / n * 1000
        out[n] = [float(rates.std()), float(rates.min()), float(rates.max())]
        print(f"{n:6,} households: sd {rates.std():5.1f} per 1,000, range {rates.min():.0f} to {rates.max():.0f}")
    print(f"ratio of the two spreads: {out[700][0] / out[10079][0]:.2f}; sqrt(10,079 / 700) = {np.sqrt(10079 / 700):.2f}")
    return out
    # END SOLUTION


try:
    U.keep("d4_2", "stretch", stretch())
except NotImplementedError:
    print("✱ stretch not done")

# %%
U.note("Checked against the truth: every district has the same rate (0.15 repairs per household a year) in both years; the districts outside the 95% limits are chance.",
       f"Checked: the programme's expected value at the two-year network rate is SAR {ev_all:+.2f} per household a year; break-even is {be:.1f} per 1,000.",
       "Not checked: the supplier's 20% comes from another network; its own interval, and whether it transfers to the utility's pipes, decide how sure the expected value is.")

# %% [markdown]
# ## Checkpoint
#
# 1. D18 rose 18% and D17 5%. Which change is better evidence that something happened?
#    <details><summary>Answer</summary>Neither is clear evidence: each is within about one and a half standard errors of no change. D17's 5% rests on 1,451 repairs, D18's 18% on 107.</details>
# 2. Why does a list of the "worst" districts by rate fill up with small districts?
#    <details><summary>Answer</summary>The standard error of a rate grows as the district shrinks (it falls with the square root of the size), so small districts reach both ends of any ranking by chance.</details>
# 3. A supplier promises a 20% cut. What do you need before you can say it is worth SAR 30 a household?
#    <details><summary>Answer</summary>The base rate where it will be used and the cost of each avoided repair: the expected value uses the absolute change, 20% of the base rate, not the 20%.</details>
#
# ## Carry forward
#
# A brief that reports a change gives both units and the size of the group. Capstone question q3 compares six complaint types of different sizes: expect the smallest type to show the most extreme change.
