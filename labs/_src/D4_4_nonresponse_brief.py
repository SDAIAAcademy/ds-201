# %% [markdown]
# # Lab 4.4 · Who answered the survey?
#
# Day 4 · Session 4 (Non-response and self-selection) · 25 min.
#
# After each repair, the case organisation, a regional water utility, asks the household for a satisfaction score from 1 to 10. This quarter the analyst ran an audit survey: 300 repairs drawn from the repairs that **missed** the 24-hour standard and 300 from those that **met** it. Not everyone answered, and 40 non-respondents in each group were phoned again. The head of customer operations asks: "How satisfied are households with our repairs?" You correct the estimate step by step, check each step against the truth on file, write the paragraph of the brief, and choose your capstone question.
#
# **AI policy.** AI-tutor for the computation. Write the paragraph yourself: the capstone is defended live, and this is the rehearsal.
#
# **Reference state.** `data/repairs.csv`; the survey is built by `U.followup_survey()` with a fixed seed. `capstone/questions.json` holds the three capstone questions. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Who answered: response by stratum and the plain mean (4')
# - [ ] 2 · Weight the respondents back to the repairs on file (6')
# - [ ] 3 · What the call-back adds, against the truth (5')
# - [ ] 4 · Write and check the paragraph of the brief (6')
# - [ ] 5 · Choose the capstone question and write its estimand (4')
# - [ ] ✱ Stretch · The opt-in rating link: what self-selection does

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
f, N = U.followup_survey()
STRATA = list(N)
print(f"{len(f)} repairs drawn, {U.FOLLOWUP_INVITED} in each stratum; repairs on file: " + ", ".join(f"{k} {v:,}" for k, v in N.items()))
print(f.head(6).to_string(index=False))

# %% [markdown]
# ## 1 · Who answered: response by stratum and the plain mean (4')
#
# ✏️ **Exercise** · Return a DataFrame indexed by stratum with `invited`, `answered` (a count), `rate` (answered / invited) and `mean` (mean satisfaction of those who answered, not counting the call-backs).

# %%
def response_table(f):
    # BEGIN SOLUTION
    g = f.groupby("stratum")
    out = pd.DataFrame({"invited": g.size(), "answered": g["answered"].sum()})
    out["rate"] = out["answered"] / out["invited"]
    out["mean"] = f[f["answered"]].groupby("stratum")["satisfaction"].mean()
    return out.loc[STRATA]
    # END SOLUTION


# %%
try:
    rt = response_table(f)
except NotImplementedError:
    rt = pd.DataFrame(U.reference("d4_4", "response_table")).loc[STRATA]
U.keep("d4_4", "response_table", {c: rt[c].to_dict() for c in rt.columns})
NAIVE = float(f.loc[f["answered"], "satisfaction"].mean())
ANSWERED = int(f["answered"].sum())
print(rt.round(3).to_string())
print(f"{ANSWERED} of {len(f)} answered ({ANSWERED / len(f):.0%}); plain mean of the answers: {NAIVE:.2f}")
U.check(rt["rate"].iloc[0] > rt["rate"].iloc[1] + 0.2, "households of late repairs answered far more often")

# %% [markdown]
# **Look at.** Two things push the plain mean down. The design drew half the sample from late repairs, which are about 5% of the repairs on file. And late repairs, whose households are least satisfied, answered more often.

# %% [markdown]
# ## 2 · Weight the respondents back to the repairs on file (6')
#
# On Day 2 a sample that oversampled a rare group was put right by weighting each unit by `N / n`, the number of population units it stands for. With non-response the same idea uses the **respondents**: in stratum `h`, each respondent stands for `N_h / r_h` repairs, where `r_h` is the number who answered.
#
# ✏️ **Exercise** · Write `weighted_mean(f, N)`: give each respondent the weight `N_h / r_h` of its stratum and return the weighted mean satisfaction, together with the weights as a dictionary.

# %%
def weighted_mean(f, N):
    # BEGIN SOLUTION
    a = f[f["answered"]]
    w = {h: N[h] / int((a["stratum"] == h).sum()) for h in N}
    ww = a["stratum"].map(w)
    return float((ww * a["satisfaction"]).sum() / ww.sum()), w
    # END SOLUTION


# %%
try:
    WEIGHTED, W = weighted_mean(f, N)
except NotImplementedError:
    WEIGHTED, W = U.reference("d4_4", "weighted")
U.keep("d4_4", "weighted", [WEIGHTED, W])
for h in STRATA:
    print(f"{h:22s} N = {N[h]:6,}  answered = {int(rt.loc[h, 'answered']):3d}  weight = {W[h]:6.1f}")
print(f"weighted mean: {WEIGHTED:.2f} (plain mean {NAIVE:.2f})")
U.check(WEIGHTED > NAIVE + 0.8, "weighting by stratum moves the estimate up by about a point")

# %% [markdown]
# ## 3 · What the call-back adds, against the truth (5')
#
# Weighting assumes that, **inside each stratum**, those who answered are like those who did not. The call-back tests that: 40 non-respondents per stratum, drawn at random, were phoned until they answered.
#
# ✏️ **Exercise** · Write `callback_estimate(f, N)`. In each stratum, estimate the mean as `rate × (mean of respondents) + (1 - rate) × (mean of the called-back)`, then combine the strata with the shares `N_h / sum(N)`. Return the combined estimate.

# %%
def callback_estimate(f, N):
    # BEGIN SOLUTION
    total, est = sum(N.values()), 0.0
    for h, g in f.groupby("stratum"):
        a, c = g[g["answered"]], g[g["called_back"]]
        rate = len(a) / len(g)
        est += N[h] / total * (rate * a["satisfaction"].mean() + (1 - rate) * c["satisfaction"].mean())
    return float(est)
    # END SOLUTION


# %%
try:
    CALLBACK = callback_estimate(f, N)
except NotImplementedError:
    CALLBACK = U.reference("d4_4", "callback")
U.keep("d4_4", "callback", CALLBACK)
TRUE = float(U.repair_satisfaction().mean())
for h, g in f.groupby("stratum"):
    print(f"{h:22s} respondents {g.loc[g['answered'], 'satisfaction'].mean():.2f}, called back {g.loc[g['called_back'], 'satisfaction'].mean():.2f}")
print(f"plain {NAIVE:.2f} · weighted {WEIGHTED:.2f} · with the call-back {CALLBACK:.2f} · truth, all 12,000 repairs {TRUE:.2f}")

# %%
def three_estimates(f, N):
    a = f[f["answered"]]
    w = a["stratum"].map({h: N[h] / int((a["stratum"] == h).sum()) for h in N})
    total, cb = sum(N.values()), 0.0
    for h, g in f.groupby("stratum"):
        rate = g["answered"].mean()
        cb += N[h] / total * (rate * g.loc[g["answered"], "satisfaction"].mean() + (1 - rate) * g.loc[g["called_back"], "satisfaction"].mean())
    return a["satisfaction"].mean(), (w * a["satisfaction"]).sum() / w.sum(), cb


gen = U.rng(175)
runs = np.array([three_estimates(*U.followup_survey(gen)) for _ in range(U.pick(300, 60))])
bias, spread = runs.mean(axis=0) - TRUE, runs.std(axis=0)
U.keep("d4_4", "over_surveys", [bias, spread])
for name, b, s in zip(["plain", "weighted", "with call-back"], bias, spread):
    print(f"over {len(runs)} surveys, {name:15s} misses by {b:+.2f} on average (spread {s:.2f})")
U.check(bias[0] < -1 and bias[1] < -0.2 and abs(bias[2]) < 0.1, "weighting removes most of the bias; only the call-back removes the rest")

# %% [markdown]
# **Look at.** Weighting fixed what the strata explain: the design and the different response rates of the two strata. It could not fix that, inside each stratum, unhappy households answered more often. Only information about the non-respondents themselves, here the call-back, removes that part.

# %% [markdown]
# ## 4 · Write and check the paragraph of the brief (6')
#
# The interval comes from a bootstrap that keeps the design: inside each stratum, resample the respondents and the called-back separately, then recompute the call-back estimate.

# %%
def boot_interval(f, N, B, gen):
    parts = {(h, k): g for h, gh in f.groupby("stratum") for k, g in (("a", gh[gh["answered"]]), ("c", gh[gh["called_back"]]))}
    rates = f.groupby("stratum")["answered"].mean()
    total, vals = sum(N.values()), np.empty(B)
    for b in range(B):
        est = 0.0
        for h in N:
            a = parts[(h, "a")]["satisfaction"].to_numpy(); c = parts[(h, "c")]["satisfaction"].to_numpy()
            ma = a[gen.integers(0, len(a), len(a))].mean(); mc = c[gen.integers(0, len(c), len(c))].mean()
            est += N[h] / total * (rates[h] * ma + (1 - rates[h]) * mc)
        vals[b] = est
    return [float(x) for x in np.percentile(vals, [2.5, 97.5])]


LO, HI = boot_interval(f, N, U.pick(2000, 400), U.rng(176))
U.keep("d4_4", "interval", [LO, HI])
NUM = {"invited": str(len(f)), "answered": str(ANSWERED), "estimate": f"{CALLBACK:.1f}",
       "interval low": f"{LO:.1f}", "interval high": f"{HI:.1f}", "plain mean": f"{NAIVE:.1f}"}
for k, v in NUM.items():
    print(f"{k:>13}: {v}")

# %% [markdown]
# ✏️ **Exercise** · Write the paragraph: four or five sentences. It must quote the six numbers above exactly as printed, name the **population** the estimate applies to, say how many **answered**, and state at least one **limit**. Use the words "population", "answered" and "cannot", and "95%".

# %%
def my_paragraph():
    # BEGIN SOLUTION
    return (f"Of {NUM['invited']} repairs drawn for the audit survey, half from repairs that missed the 24-hour standard, the households of {NUM['answered']} answered. "
            f"Weighted back to the repairs on file and corrected with a call-back of 80 non-respondents, mean satisfaction is {NUM['estimate']} out of 10 (95% interval {NUM['interval low']} to {NUM['interval high']}). "
            f"The plain mean of the answers, {NUM['plain mean']}, is far too low: the sample over-represents late repairs, and unhappy households answered more often. "
            f"The population is the households behind this year's 12,000 repairs. "
            f"The call-back reached 80 of the 259 non-respondents, so their part of the estimate rests on few households, and the scores cannot say why a household was dissatisfied.")
    # END SOLUTION


# %%
try:
    paragraph = my_paragraph()
except NotImplementedError:
    paragraph = U.reference("d4_4", "paragraph")
U.keep("d4_4", "paragraph", paragraph)
print(paragraph)
ok = U.brief_check(paragraph, NUM, ["population", "answered", "cannot", "95%"])
print(f"and against the truth: {TRUE:.2f}; your interval {'contains' if LO <= TRUE <= HI else 'MISSES'} it")

# %% [markdown]
# **Look at.** The check is mechanical: it finds numbers and words. It cannot tell whether the paragraph is honest. Swap paragraphs with a neighbour and ask one question each: "which sentence would you challenge?"

# %% [markdown]
# ## 5 · Choose the capstone question and write its estimand (4')

# %%
questions = U.js("../capstone/questions.json")
for q in questions:
    print(f"{q['id']} · {q['title']} ({q['from']})\n   {q['question']}\n   data: {q['file']}: {q['columns']}\n   think about: {q['think_about']}\n")

# %% [markdown]
# ✏️ **Exercise** · Return your choice: the question id (`"q1"`, `"q2"`, `"q3"`, or `"own"` for a public dataset your trainer has approved), the estimand in one sentence of at least ten words, and the unit you will resample.

# %%
def my_choice():
    # BEGIN SOLUTION
    return {"question": "q2",
            "estimand": "The difference between message and control neighbourhoods in the mean change of daily consumption per household, in litres a day.",
            "unit": "neighbourhood"}
    # END SOLUTION


# %%
try:
    choice = my_choice()
except NotImplementedError:
    choice = U.reference("d4_4", "choice")
U.keep("d4_4", "choice", choice)
print(choice)
U.check(choice["question"] in {"q1", "q2", "q3", "own"} and len(choice["estimand"].split()) >= 10 and choice["unit"], "a question, an estimand of at least ten words, a resampling unit")

# %% [markdown]
# ## ✱ Stretch · The opt-in rating link: what self-selection does
#
# Any household can also press a "rate your repair" link. Nobody chose who was asked; the households chose themselves. Compare the share of dissatisfied scores (1 to 4) and the mean among those who pressed the link with the truth.

# %%
def stretch():
    # BEGIN SOLUTION
    o = U.optin_ratings()
    sat = U.repair_satisfaction()
    out = {"n": int(len(o)), "mean_optin": float(o["satisfaction"].mean()), "mean_true": float(sat.mean()),
           "low_optin": float((o["satisfaction"] <= 4).mean()), "low_true": float((sat <= 4).mean())}
    print(f"{out['n']:,} households pressed the link: mean {out['mean_optin']:.2f} (truth {out['mean_true']:.2f}); "
          f"scores of 1 to 4: {out['low_optin']:.1%} (truth {out['low_true']:.1%})")
    return out
    # END SOLUTION


try:
    U.keep("d4_4", "optin", stretch())
except NotImplementedError:
    print("✱ stretch not done")

# %%
U.note(f"Checked against the truth: mean satisfaction over all 12,000 repairs is {TRUE:.2f}; plain {NAIVE:.2f}, weighted {WEIGHTED:.2f}, with the call-back {CALLBACK:.2f}.",
       "Checked over many surveys: the plain mean and the weighted mean are biased; the call-back estimate is not, at the price of a wider interval.",
       "Not checked: in a real survey nobody hands you the truth, and a call-back rarely reaches everyone it phones.")

# %% [markdown]
# ## Checkpoint
#
# 1. The response rate was 31% in one stratum. Is the estimate therefore biased?
#    <details><summary>Answer</summary>Not because of the rate alone. It is biased if those who answered differ from those who did not in the thing measured. A low rate makes that possible; it does not prove it.</details>
# 2. What did weighting by stratum fix, and what could it not fix?
#    <details><summary>Answer</summary>It fixed the oversampling of late repairs and the different response rates of the two strata. It could not fix that, inside a stratum, unhappy households answered more often.</details>
# 3. The opt-in link gives a mean close to the truth. Can you report its share of dissatisfied households?
#    <details><summary>Answer</summary>No. Self-selected raters over-represent strong views; the mean happened to land close, the shares did not, and without a frame you cannot tell which numbers are wrong.</details>
#
# ## Carry forward
#
# Your choice goes into the first lines of your capstone README: the question, the estimand, the unit. Start from `capstone/README.md`. Every brief states who answered, or who is in the data, and who is not.
