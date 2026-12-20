---
course: "Statistical Inference by Simulation"
code: "DS-201"
version: "2027.6.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-201/slides/day4.html"
---

# Statistical Inference by Simulation

## Day 4: Fair comparisons

Pair what can be paired, state a change in both units, name what travels with the variable you study, and ask who answered

#### [day4#title] Fair comparisons

*SDAIA Academy · Statistical Inference by Simulation*

Day 4: Pair what can be paired, state a change in both units, name what travels with the variable you study, and ask who answered

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-201

#### [day4#agenda] Fair comparisons

*Today*

- **Session 1 · Paired designs and the paired t-test**: Two readings of one unit form a pair: analyse the differences, and shuffle by flipping signs
- **Session 2 · Relative change and small groups**: A percentage needs its base before it can be priced, and small groups reach both ends of a ranking by chance
- **Session 3 · Residuals and confounding**: A slope in units with a robust interval, its residuals, and a second variable that moves it
- **Session 4 · Non-response and self-selection**: Weight a stratified survey for who answered, see what weights cannot fix, and write the brief's paragraph

#### [day4#review-day3] How many of these flags can you trust?

*Review of Day 3*

**Question:** A monthly report tests 20 service counters against the average at the 0.05 level and flags one. No correction is applied. What is the fair reading of the single flag?

- A. It may well be a false alarm: 20 tests of counters that do not differ give one flag on average
- B. It has a 5% chance of being a false alarm
- C. The counter certainly differs from the others
- D. It must be ignored, since uncorrected tests mean nothing

### Session 1: Paired designs and the paired t-test

#### [day4#s1] Paired designs and the paired t-test

*Session 1*

- Recognise a paired design and the comparison it supports
- Compute a paired t-test and an interval from the within-pair differences
- Explain why analysing pairs as two groups hides a real difference

Course map: Day 4 of 4, session 1 of 4

#### [day4#meter-question] "Does the new meter read higher than the old one?"

*The maintenance contracts lead's question*

- A new meter model is to replace the old one; pilot customers say their bills went up.
- A few litres a day on 80,000 bills is worth settling before the contract.

- **The trial.** 60 random households, both meters in series on one pipe for a month.

#### [day4#unpaired-hides] Compare the 60 new readings with the 60 old ones

*A first analysis*

| Welch two-sample test | value |
| --- | --- |
| difference, new minus old | +5.0 litres a day |
| standard error | 31.6 |
| p-value | 0.87 |

- Households differ by 173 litres a day; the two meters of one household by 9.1.
- The two-group standard error is built from the 173, and the 5 litres disappear in it.
- Treated as two groups, the trial finds nothing.

#### [day4#analyse-differences] Analyse the 60 differences: the paired t-test is a one-sample test on them

*One difference per household*

```python
d = new - old    # one per household
se = d.std(ddof=1) / 60 ** 0.5
t = d.mean() / se    # df = 59
stats.ttest_rel(new, old)  # same t
```

| paired | value |
| --- | --- |
| mean difference | +5.03 |
| standard error | 1.17 |
| 95% interval | 2.7 to 7.4 |
| t, p | 4.30, 0.00007 |

#### [day4#sign-flip] The paired shuffle flips signs; it never swaps households

*Shuffling within pairs*

- Null: the meters agree, so each difference was as likely +d as −d.
- Flip each sign at random and recompute the mean, 10,000 times.
- No flip reached +5.03: p ≤ 0.0001.

- Shuffle only where chance could have put the labels: here, inside each household.

#### [day4#pairing-bought] What did pairing buy?

*The gain*

- Standard error: 31.6 unpaired, 1.17 paired, from the same 120 readings.
- An unpaired trial needs 2 × 172.6² / 1.172² ≈ 43,400 households per meter type.
- Truth, all 80,000 households: +3.73 litres a day, inside the paired interval.
- Coverage of the paired interval over 500 trials: 95.2%.

#### [day4#when-to-pair] In a paired design every reading has a partner, from the same unit or a matched one

*In practice*

| Design | Paired? | What the difference removes |
| --- | --- | --- |
| Two meters on one pipe | yes | everything about the household |
| One district before and after a change | yes | the district, not what else changed over time |
| Two groups of different households | no | nothing: compare the groups |

> **Before and after** also holds the season and the news: keep a control group too.

#### [day4#check-paired] What should the analyst do next?

*Checkpoint*

**Question:** Two laboratories each test the same 40 water samples for chlorine, which varies widely between samples. A two-sample t-test gives p = 0.62. What next?

- A. Report that the two laboratories agree
- B. Collect more samples and repeat the two-sample test
- C. Test the 40 within-sample differences with a paired test
- D. Repeat the two-sample test in one direction only

#### [day4#lab-4-1] Two meters on one pipe

Lab 4.1 · 25 min

Analyse 60 households that had an old and a new meter fitted in series, first wrongly as two groups, then as pairs with a paired t-test and a sign-flip test, and check the interval against the population.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D4_1_paired_meters.ipynb)

- [ ] Look at the pairs: spread between households and within them (4 min)
- [ ] The wrong analysis: two independent groups (4 min)
- [ ] The differences: estimate, standard error, interval and paired t-test (6 min)
- [ ] The paired shuffle: flip the sign of each difference (6 min)
- [ ] Against the truth, and what the pairing bought (5 min)
- [ ] ✱ Stretch: Count the coverage of the paired interval over 500 trials

### Session 2: Relative change and small groups

#### [day4#s2] Relative change and small groups

*Session 2*

- State a change in absolute and relative terms and say which one a decision needs
- Compute the expected value of a decision from an absolute change and its costs
- Explain why the smallest groups reach both ends of a ranking, using limits that narrow with the square root of the size

Course map: Day 4 of 4, session 2 of 4

#### [day4#report-says] "Leak repairs rose 18% in D18, one of the largest rises in the utility"

*The monthly report*

| district | households | repairs, last year → this year | change | per 1,000 households |
| --- | --- | --- | --- | --- |
| D18 | 700 | 107 → 126 | +19, +18% | +27.1 |
| D17 | 10,079 | 1,451 → 1,530 | +79, +5% | +7.8 |

- Which changed more depends on the unit; neither unit says whether anything changed.

#### [day4#absolute-and-relative] Absolute change is in the rate's units; relative change in percent of the base

*Every change has two sizes*

- **Same relative, different absolute.** A 20% cut of 150 repairs per 1,000 households removes 30. Of 60, it removes 12.
- **Percent or percentage points.** A share from 5% to 6% rises 1 percentage point, and 20%.

- Costs and benefits follow the absolute change. Report both, with the base and the group's size.

#### [day4#expected-value] Price a programme per household a year

*A decision in money*

- Pressure management cuts repairs by 20% for SAR 30 per household a year; a repair costs SAR 1,100.
- value = 0.20 × rate × 1,100 − 30.
- At 148.9 repairs per 1,000 households: **SAR +2.75** per household a year.

- **136.4** break-even rate per 1,000
- **−16.80** SAR at 60 per 1,000

#### [day4#ev-is-a-mean] The expected value is the probability-weighted average of what could happen

*When the effect itself is uncertain*

| cut achieved | probability | value, SAR per household |
| --- | --- | --- |
| 10% | 0.25 | −13.63 |
| 20% | 0.50 | +2.75 |
| 30% | 0.25 | +19.12 |
| expected value |  | +2.75 |

- Positive on average, with one chance in four of losing SAR 13.63 per household.
- Report the expected value and the spread of outcomes behind it.

#### [day4#funnel-limits] Chance alone spreads the small districts widest

*Rate against size*

Figure: This year's repairs per 1,000 households in the 30 districts.

- A funnel plot: each rate against its group's size, limits rate ± z × √(rate / N).
- 3 of 30 districts outside the 2-standard-error limits; chance gives about 1.5.
- None outside 3 standard errors.

#### [day4#square-root] The standard error shrinks with the square root of the size

*Size and noise*

| households | standard error, per 1,000 |
| --- | --- |
| 700 | 14.6 |
| 10,079 | 3.9 |

- 14 times the households, √14.4 = 3.8 times less noise.
- To halve D18's noise: four times the households, or four years of data.
- The five largest relative changes sit in districts of median size 1,217; the utility's median is 1,916.

#### [day4#small-groups-rule] Before ranking groups of unequal size, plot each rate against its size

*In practice*

- **What goes wrong.** A "worst five" list names small districts, different ones each year. Districts below break-even are dropped by chance.
- **What to do.** Show the funnel and act beyond its limits. If no group stands out, use the network rate.

A small district's rate comes close to pointing at households: report districts, never households.

#### [day4#check-relative] Which rise is the stronger evidence?

*Checkpoint*

**Question:** Late parcels at branch P rose from 8 to 12 a month, up 50%. At branch Q, from 600 to 720, up 20%. Which reading is right?

- A. P's rise is more serious, since 50% is more than 20%
- B. Both are equally reliable, as percentages of their own base
- C. Neither can be read without a formal test of each branch
- D. Q's rise is the stronger evidence: 120 more on a base of 600, against 4 on 8

#### [day4#lab-4-2] Up 18%, in a district of 700

Lab 4.2 · 25 min

Turn two years of repairs in 30 districts into rates and changes, draw limits that narrow with the square root of the size, and price a programme by its expected value.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D4_2_rates_and_extremes.ipynb)

- [ ] Rates per 1,000 households, and the change in two units (4 min)
- [ ] The largest relative changes and their district sizes (4 min)
- [ ] Limits that narrow with the square root of the size (6 min)
- [ ] The expected value of the programme (6 min)
- [ ] Two sentences for the head of customer operations (5 min)
- [ ] ✱ Stretch: Simulate 1,000 years for a district of 700 and one of 10,079

### Session 3: Residuals and confounding

#### [day4#s3] Residuals and confounding

*Session 3*

- State a slope in the reader's units with an interval that does not assume equal spread
- Read a residual plot for a trend and for unequal spread
- Add a second variable, explain why the first slope moved, and state what a regression on observed data cannot settle

Course map: Day 4 of 4, session 3 of 4

#### [day4#planning-question] "How much more water for each additional person?"

*The head of customer operations' question*

- A housing scheme for large families is planned in a mild coastal district.
- Fitting this line to the 2,000 is a linear regression: consumption = 63.7 + 98.48 × people.

- **The data.** 2,000 households drawn at random: size, summer temperature, litres a day.

> **Recap.** The least-squares line makes the sum of squared vertical gaps to the points smallest; its slope is the change per unit.

#### [day4#slope-in-units] A slope in the reader's units, with an interval that allows unequal spread

*The slope in units*

| standard error | value | 95% interval |
| --- | --- | --- |
| default formula | 1.13 | 96.3 to 100.7 |
| robust (HC3) | 1.40 | 95.7 to 101.2 |

- 98 litres a day per person: 3.0 m³ a month.
- Households of 8 scatter twice as widely as households of 1; a robust standard error allows for that, the default formula does not.
- A comparison between households, not the effect of one more person.

#### [day4#residuals-are-evidence] A residual is what the model missed, and patterns in residuals are evidence

*What the line left behind*

- **No pattern.** A level band around zero.
- **A trend or a curve.** Something systematic is missing.
- **A funnel.** Unequal spread: use robust standard errors.

residual = observed - fitted. Plot them against the fitted values, each variable in the model, and variables left out.

#### [day4#residuals-vs-temperature] The residuals of the one-variable line rise with temperature

*A pattern*

**17.0** litres of residual for each degree of summer temperature

- In hot areas the line is too low; in mild areas too high.
- Hot districts use more water per household: cooling, gardens, evaporation.
- Temperature was in the file all along. The model never asked.

#### [day4#slope-moved] Add temperature to the line, then read the slope on household size again

*A second variable*

| model | litres per person | litres per degree | R², share explained |
| --- | --- | --- | --- |
| household size alone | 98.48 |  | 0.792 |
| household size and temperature | 86.19 | 19.84 | 0.865 |

- The move, 12.3 litres, is about nine times the slope's robust standard error, 1.32.
- No interval around 98 warned of it: an interval measures sampling error, and this is not sampling error.
- The slope dropped because a different question got a different answer.

#### [day4#confounding] Household size and temperature travel together, and both push consumption: that is confounding

*Two influences at once*

1. **Summer temperature** hot areas have larger households (5.19 people against 3.37 in mild areas)
2. **Household size** the variable you looked at
3. **Consumption** pushed up by both

- The two move together: correlation 0.38, where 1 means in exact step.
- The one-variable slope credited people with litres that belong to the heat.
- The move is predictable: 19.84 litres per degree × 0.619 degrees per person = 12.3.

#### [day4#held-fixed] Which slope is right?

*Two slopes*

| The question | The slope | Why |
| --- | --- | --- |
| How much more water for a family of 6 than of 4 **in the coastal scheme**? | 86 per person: about 172 litres a day | One area, so temperature is held fixed |
| How much more do the utility's large households use than its small ones, **wherever they live**? | 98 per person | That comparison includes where large households live |

> **Both are right, for different questions.** Holding temperature fixed, 86 litres compares households of different sizes in areas equally hot.

#### [day4#what-regression-cannot] The new residuals are flat; the list of confounders is never known to be complete

*Limits of the fit*

- New residual trend in temperature: 0.0 litres per degree.

- "Among households in areas of the same summer temperature, one more person goes with about **86** litres more a day (95% interval **84 to 89**). This compares different households, not the effect of adding a person, and differences between areas we did not measure may still be mixed in."

#### [day4#check-why-slope-moves] Why did the slope move?

*Checkpoint*

**Question:** Across 900 branches, sales are regressed on the number of staff: 12,000 riyals per staff member. When the size of the branch's town is added, the slope on staff falls to 7,000. Which explanation fits?

- A. The first slope was imprecise because the sample was too small
- B. Adding a variable always shrinks the other slopes
- C. Branches in larger towns have more staff and sell more for other reasons too
- D. The second model is wrong, since staff clearly drive sales

#### [day4#lab-4-3] Add temperature

Lab 4.3 · 25 min

State the slope of consumption on household size in units with a robust interval, plot its residuals against temperature, add temperature to the model and explain why the slope on household size moved.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D4_3_residuals_confounding.ipynb)

- [ ] The one-variable line: the slope in units, with a robust interval (4 min)
- [ ] Residuals of the one-variable fit against temperature (4 min)
- [ ] Add temperature and refit (5 min)
- [ ] The residual plot of the new model (4 min)
- [ ] Why the slope moved: size and temperature travel together (4 min)
- [ ] The two-sentence interpretation (4 min)
- [ ] ✱ Stretch: Predict the size of the move from the two fits and check it

### Session 4: Non-response and self-selection

#### [day4#s4] Non-response and self-selection

*Session 4*

- Reweight a stratified sample with non-response to the population on file
- Explain what weighting fixes and what only data on the non-respondents can fix
- Write an estimate, an interval, the response and the limits in one paragraph for a named population

Course map: Day 4 of 4, session 4 of 4

#### [day4#audit-survey] "How satisfied are households with our repairs?"

*The audit survey*

| repairs that | on file | surveyed | answered | mean score |
| --- | --- | --- | --- | --- |
| missed the 24-hour standard | 575 | 300 | 217 (72%) | 5.22 |
| met the standard | 11,425 | 300 | 124 (41%) | 6.97 |

- Plain mean of the 341 answers: **5.85** out of 10.
- Late repairs are 5% of the file and half of the sample, and their households answered more often. Not answering, non-response, differs by group.

#### [day4#weights-for-respondents] Weight each respondent by the repairs it stands for

*Weighting back*

| stratum | N on file | answered | weight N / answered |
| --- | --- | --- | --- |
| missed the standard | 575 | 217 | 2.6 |
| met the standard | 11,425 | 124 | 92.1 |

- Each stratum, a group sampled on its own, gets the design weight N / n, with n its respondents.
- Weighted mean: **6.88**, up a full point from 5.85.

#### [day4#what-weighting-cannot] Call back a random set of the households that did not answer

*A call-back*

| stratum | answered | called back |
| --- | --- | --- |
| missed | 5.22 | 6.12 |
| met | 6.97 | 7.60 |

- Inside each stratum, unhappy households answered more often.
- 40 random non-respondents per stratum: estimate **7.25** (95% interval 7.0 to 7.5).
- Truth, all 12,000 repairs: 7.25.
- Weights fix what the strata explain, not who answered inside them.

#### [day4#self-selection] Self-selected answers, given by choice, can land near the truth by luck and still mislead

*The "rate your repair" link*

|  | 1,168 who pressed the link | all 12,000 repairs |
| --- | --- | --- |
| mean score | 7.20 | 7.25 |
| scores 1 to 4 | 11.0% | 5.4% |
| scores 9 or 10 | 35.0% | 24.4% |

- Strong views press the link; no weight undoes a choice households made themselves.

#### [day4#precision-reweighted] A leak flag checked on 300 leaks and 300 sound households

*Known cases*

| known cases | flagged | N on file | flagged × N / 300 |
| --- | --- | --- | --- |
| confirmed leak | 243 | 2,400 | 1,944 |
| no leak | 28 | 77,600 | 7,243 |

- **On the half-and-half set.** Precision, the share of flags that are leaks: 243 / 271 = **89.7%**.
- **Weighted to the region's 3% leaks.** 1,944 / (1,944 + 7,243) = **21.2%**. Truth: 19.8%.

#### [day4#brief-paragraph] The brief's paragraph: estimate, interval, response, population, limits

*The brief*

- "Of **600** repairs drawn for the audit survey, the households of **341** answered. Weighted back to the repairs on file and corrected with a call-back of 80 non-respondents, mean satisfaction is **7.2** out of 10 (95% interval **7.0 to 7.5**). The plain mean of the answers, 5.9, is far too low: the sample over-represents late repairs, and unhappy households answered more often. The **population** is the households behind this year's 12,000 repairs. The call-back reached 80 of the 259 non-respondents, so their part of the estimate rests on few households, and the scores **cannot** say why a household was dissatisfied."

#### [day4#limits-worth-stating] Limits worth stating fall into four kinds

*The part most briefs leave out*

- **Population.** Who the conclusion applies to: this year, these districts.
- **Sampling.** How units were drawn, who answered, what a sample this size cannot detect.
- **Measurement.** A ticket closed late is not always a repair done late.
- **Comparison.** Assigned by lot or rota, or groups that differ in other ways?

> **What goes wrong.** A ritual "interpret with caution". A limit names what could be wrong, and in which direction.

#### [day4#capstone-questions] Three new questions, each with a trap you have met

*Your capstone*

- **q1 · Meter replacement.** Did smart meters reduce estimated bills? 8 of 20 districts.
- **q2 · Conservation message.** Did a monthly message cut consumption by at least 10 litres a day? 40 neighbourhoods, 20 by lot.
- **q3 · Call-back change.** Faster resolution after the new rule, for which of six types?

First write the estimand, the number you want in a named population, and the unit you will resample.

#### [day4#check-nonresponse] What does the 8.1 describe?

*Checkpoint*

**Question:** A library emails a survey to all 6,000 members; 900 reply, rating the service 8.1 out of 10 on average. Members who visited in the last month replied far more often. What is the fair reading?

- A. 8.1 is unbiased for all members, since every member was invited
- B. 8.1 describes those who replied, among whom recent visitors are over-represented
- C. With 900 replies the interval is narrow, so 8.1 is accurate
- D. Weighting the replies by recent visits removes every bias

#### [day4#lab-4-4] Who answered the survey?

Lab 4.4 · 25 min

Correct a stratified satisfaction survey for its design and non-response, check the correction against the truth, write the brief's paragraph and choose a capstone question.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D4_4_nonresponse_brief.ipynb)

- [ ] Who answered: response by stratum and the plain mean (4 min)
- [ ] Weight the respondents back to the repairs on file (6 min)
- [ ] What the call-back adds, against the truth (5 min)
- [ ] Write and check the paragraph of the brief (6 min)
- [ ] Choose the capstone question and write its estimand (4 min)
- [ ] ✱ Stretch: The opt-in rating link: what self-selection does to a mean and to a share

#### [day4#wrap-up] What to keep

*Day 4 in four lines*

- **Pair.** Two readings of one unit: analyse the differences.
- **Two sizes.** Absolute and relative, with the base and the group's size.
- **Held fixed.** Say what a slope compares and what travels with it.
- **Who answered.** Weights fix the design; only data on non-respondents fixes the rest.

#### [day4#next] Capstone day

*Next*

A two-page brief on your question, a notebook that reruns from the raw file, and an eight-minute defence of one result.

- Start from `labs/capstone/README.md`: what the repository must hold, the coverage check, the rubric.
- Commit as you work: the history and the seeded run log are part of the evidence.
