# %% [markdown]
# # Lab 4.1 · Two meters on one pipe
#
# Day 4 · Session 1 (Paired designs and the paired t-test) · 25 min.
#
# A regional water utility (the case organisation) is deciding whether to replace its mechanical meters with ultrasonic ones. The new meter is said to miss less of the slow flows, so it should record a little more water. To check, the metering team fits a new meter in series with the old one in 60 households chosen at random, and reads both after a month. Each household gives **two readings of the same water**. The head of customer operations asks: "Does the new meter record more, and by how much?"
#
# **AI policy.** AI-off for steps 1 to 3: the day's first core computation. AI-tutor for steps 4 and 5: hints one step at a time, never the code.
#
# **Reference state.** `data/households.csv`; the trial of 60 households is drawn here with a seed by `U.meter_trial`. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Look at the pairs: spread between households and within them (4')
# - [ ] 2 · The wrong analysis: two independent groups (4')
# - [ ] 3 · The differences: estimate, standard error, interval and paired t-test (6')
# - [ ] 4 · The paired shuffle: flip the sign of each difference (6')
# - [ ] 5 · Against the truth, and what the pairing bought (5')
# - [ ] ✱ Stretch · Count the coverage of the paired interval over 500 trials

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
from scipy import stats
import water as U
np.set_printoptions(precision=3, suppress=True)
print("mode:", U.MODE)

# %%
trial = U.meter_trial(U.rng(171), n=60)
old = trial["old_meter_l_day"].to_numpy(float)
new = trial["new_meter_l_day"].to_numpy(float)
print(f"{len(trial)} households, both meters read after a month (litres a day)")
print(trial.head(6).to_string(index=False))

# %% [markdown]
# ## 1 · Look at the pairs: spread between households and within them (4')
#
# ✏️ **Exercise** · Return a dictionary with the standard deviation (`ddof=1`) of the old readings, of the new readings, and of the differences `new - old`, and the correlation between the two readings.

# %%
def spreads(old, new):
    # BEGIN SOLUTION
    d = new - old
    return {"sd_old": float(old.std(ddof=1)), "sd_new": float(new.std(ddof=1)),
            "sd_diff": float(d.std(ddof=1)), "corr": float(np.corrcoef(old, new)[0, 1])}
    # END SOLUTION


# %%
try:
    sp = spreads(old, new)
except NotImplementedError:
    sp = U.reference("d4_1", "spreads")
U.keep("d4_1", "spreads", sp)
print(f"households differ by {sp['sd_old']:.0f} litres a day (sd of the old readings); the two meters of one household differ by {sp['sd_diff']:.1f}")
print(f"correlation of the two readings: {sp['corr']:.4f}")
U.check(sp["sd_diff"] < sp["sd_old"] / 10 and sp["corr"] > 0.99, "the gap between households is far larger than the gap between the two meters of one household")

# %% [markdown]
# **Look at.** A household that uses a lot of water shows it on both meters. Most of the variation is between households, and it is the same on both columns. The question is about the small gap inside each row.

# %% [markdown]
# ## 2 · The wrong analysis: two independent groups (4')
#
# Suppose you forgot that the readings come in pairs and compared the two columns as if they were two separate groups of 60 households. Welch's t-test from Day 3 does exactly that.
#
# ✏️ **Exercise** · Return `(difference in means, standard error, p)` for the unpaired comparison: the standard error is `sqrt(s_old²/n + s_new²/n)`; the p-value from `stats.ttest_ind(new, old, equal_var=False)`.

# %%
def unpaired(old, new):
    # BEGIN SOLUTION
    n = len(old)
    se = np.sqrt(old.var(ddof=1) / n + new.var(ddof=1) / n)
    p = stats.ttest_ind(new, old, equal_var=False).pvalue
    return float(new.mean() - old.mean()), float(se), float(p)
    # END SOLUTION


# %%
try:
    un = unpaired(old, new)
except NotImplementedError:
    un = U.reference("d4_1", "unpaired")
U.keep("d4_1", "unpaired", list(un))
print(f"unpaired: difference {un[0]:+.1f} litres a day, standard error {un[1]:.1f}, p = {un[2]:.2f}")
U.check(un[2] > 0.5, "treated as two groups, the trial shows nothing")

# %% [markdown]
# ## 3 · The differences: estimate, standard error, interval and paired t-test (6')
#
# The pairing turns two columns into **one** column: the difference in each household. Everything from Days 1 to 3 then applies to one mean.
#
# ✏️ **Exercise** · Return a dictionary with the mean difference, its standard error `sd(d) / sqrt(n)`, the 95% interval `mean ± t × se` with `t = stats.t.ppf(0.975, n - 1)`, and the paired t-test p-value from `stats.ttest_rel(new, old)`.

# %%
def paired(old, new):
    # BEGIN SOLUTION
    d = new - old
    n = len(d)
    se = d.std(ddof=1) / np.sqrt(n)
    t = stats.t.ppf(0.975, n - 1)
    return {"mean": float(d.mean()), "se": float(se), "low": float(d.mean() - t * se),
            "high": float(d.mean() + t * se), "p": float(stats.ttest_rel(new, old).pvalue)}
    # END SOLUTION


# %%
try:
    pr = paired(old, new)
except NotImplementedError:
    pr = U.reference("d4_1", "paired")
U.keep("d4_1", "paired", pr)
print(f"paired: mean difference {pr['mean']:+.2f} litres a day, standard error {pr['se']:.2f}, 95% interval {pr['low']:.1f} to {pr['high']:.1f}, p = {pr['p']:.5f}")
print(f"the standard error fell from {un[1]:.1f} to {pr['se']:.2f}: {un[1] / pr['se']:.0f} times smaller, from the same 120 readings")
U.check(pr["p"] < 0.01 and pr["low"] > 0, "analysed as pairs, the new meter clearly records more")

# %% [markdown]
# ## 4 · The paired shuffle: flip the sign of each difference (6')
#
# On Day 3 the null hypothesis was a shuffling rule: if the contractor makes no difference, the labels are arbitrary. Here the rule is: if the two meters agree, then **within each household** it is arbitrary which reading is called "new". Swapping the two readings of one household flips the sign of its difference. So the paired shuffle flips each sign at random.
#
# ✏️ **Exercise** · Write `sign_flip_p(d, B, gen)`: draw `B` sets of random signs (`gen.choice([-1, 1], size=(B, n))`), compute the mean of the flipped differences for each, and return the two-sided p-value `(count of |null| >= |observed| + 1) / (B + 1)`.

# %%
def sign_flip_p(d, B, gen):
    # BEGIN SOLUTION
    signs = gen.choice([-1, 1], size=(B, len(d)))
    null = (signs * d).mean(axis=1)
    return float((np.sum(np.abs(null) >= abs(d.mean()) - 1e-12) + 1) / (B + 1))
    # END SOLUTION


# %%
B = U.pick(10000, 2000)
d = new - old
try:
    p_flip = sign_flip_p(d, B, U.rng(172))
except NotImplementedError:
    p_flip = U.reference("d4_1", "p_flip")
U.keep("d4_1", "p_flip", p_flip)
print(f"sign-flip p-value over {B:,} flips: {p_flip:.5f}; paired t-test: {pr['p']:.5f}")
print(f"the smallest p-value {B:,} flips can show is {1 / (B + 1):.5f}")
U.check(p_flip < 0.01, "the shuffle agrees with the paired t-test: no set of random signs comes near the observed mean")

# %% [markdown]
# **Look at.** The shuffle that matches a paired design moves values **inside** a pair, never between pairs. Shuffling all 120 readings between the two columns would be the unpaired test of step 2 again.

# %% [markdown]
# ## 5 · Against the truth, and what the pairing bought (5')
#
# The whole population of paired readings is on file, so the true mean difference is known.

# %%
pop = U.meter_population()
TRUE = float((pop["new_meter_l_day"] - pop["old_meter_l_day"]).mean())
TRUE_SHARE = TRUE / float(pop["old_meter_l_day"].mean())
print(f"true mean difference, all 80,000 households: {TRUE:+.2f} litres a day ({TRUE_SHARE:.2%} of the average old reading)")
print(f"your paired interval {pr['low']:.1f} to {pr['high']:.1f} {'contains' if pr['low'] <= TRUE <= pr['high'] else 'MISSES'} it")

# %% [markdown]
# ✏️ **Exercise** · How many households would an **unpaired** design need, per meter type, to get the paired standard error you found? Use `se = sqrt(2 × s² / n)` with `s` the sd of the old readings, and solve for `n`. Return it rounded up to a whole household.

# %%
def unpaired_n_needed(sd_old, se_target):
    # BEGIN SOLUTION
    return int(np.ceil(2 * sd_old ** 2 / se_target ** 2))
    # END SOLUTION


# %%
try:
    n_needed = unpaired_n_needed(sp["sd_old"], pr["se"])
except NotImplementedError:
    n_needed = U.reference("d4_1", "n_needed")
U.keep("d4_1", "n_needed", n_needed)
print(f"an unpaired design would need about {n_needed:,} households per meter type for the precision 60 pairs gave")
U.check(n_needed > 10000, "pairing saved tens of thousands of households")

# %% [markdown]
# ## ✱ Stretch · Count the coverage of the paired interval over 500 trials

# %%
def stretch():
    # BEGIN SOLUTION
    gen, hits, trials = U.rng(173), 0, U.pick(500, 100)
    for _ in range(trials):
        t = U.meter_trial(gen, n=60)
        r = paired(t["old_meter_l_day"].to_numpy(float), t["new_meter_l_day"].to_numpy(float))
        hits += r["low"] <= TRUE <= r["high"]
    print(f"coverage of the paired t interval over {trials} trials: {hits / trials:.1%}")
    return hits / trials
    # END SOLUTION


try:
    U.keep("d4_1", "coverage", stretch())
except NotImplementedError:
    print("✱ stretch not done")

# %%
U.note(f"Checked against the truth: the new meter records {TRUE:+.2f} litres a day more on average in all 80,000 households; the paired interval {pr['low']:.1f} to {pr['high']:.1f} {'contains' if pr['low'] <= TRUE <= pr['high'] else 'misses'} it.",
       "Checked: the paired t-test and the sign-flip test agree; the unpaired test on the same readings finds nothing.",
       "Not checked: whether a month in series is long enough to represent a year, or whether households changed their use while the meters were fitted.")

# %% [markdown]
# ## Checkpoint
#
# 1. Why is the unpaired standard error so much larger than the paired one?
#    <details><summary>Answer</summary>It counts the differences between households, which are the same on both meters, as if they were noise. The paired analysis removes them by subtracting within each household.</details>
# 2. In a sign-flip test, what is moved, and what is never moved?
#    <details><summary>Answer</summary>The two readings of one household are swapped (the sign of its difference flips). A reading never moves to another household.</details>
# 3. A before-and-after comparison on the same households is also paired. What can it not rule out that this trial can?
#    <details><summary>Answer</summary>Anything else that changed between the two periods: season, prices, a campaign. Here both meters read the same water in the same month.</details>
#
# ## Carry forward
#
# Capstone question q2 measures the same households before and after a message: the change in each household is a pair. Look for pairs before you look for a test.
