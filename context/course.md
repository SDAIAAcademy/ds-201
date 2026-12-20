---
course: "Statistical Inference by Simulation"
code: "DS-201"
version: "2027.6.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-201/"
---

# Statistical Inference by Simulation

Answer a manager's question with an estimate, an interval, a test and an effect size, each computed by simulation and checked against a known truth

Participants learn inference by computing it. On synthetic data from a fictional water utility whose true population is known, they draw repeated samples, build bootstrap intervals, run permutation tests beside classical ones, and report effect sizes with intervals instead of bare p-values. They see how testing 30 districts at once produces false findings and correct for it. On the last day they analyse paired measurements, state changes in absolute and relative terms with their expected value, read a confounder in a regression, and correct a survey for non-response by weighting.

- **Audience:** Practitioners. Graduates and early-career analysts who have completed the FN courses or passed the placement test, and analysts moving into data science.
- **Prerequisites:** FN-101 Python for Data and AI Work; FN-103 Mathematics for Machine Learning: Vectors, Gradients and Probability; Filters and groups a table with a dataframe library; Computes a mean, a standard deviation and a simple probability; Pre-work: about two hours on sampling and plotting, labs/P0_prework_sampling_plotting.ipynb, before the supervised entry quiz; Setup: a laptop with uv, or Google Colab. Nothing calls or downloads a model. Run 00_setup_check before Day 1; see labs/README.md.
- **Case study:** A regional water utility: The case organisation is a fictional regional water utility whose whole population is on file: 80,000 metered households, 12,000 leak repairs by two contractors, 9,000 survey responses and 30 districts of unequal size, all synthetic and generated with a fixed seed. Because the truth is known, every interval and test in the labs is checked against it: repair times are skewed and hold twelve tickets left open for weeks, the survey has a district effect, five districts truly differ in repair time, and larger households live in hotter districts. Participants work as a junior analyst answering questions from the head of customer operations; household keys are pseudonyms and results are reported by district only.

## Outcomes

- LO1 (Awareness): Explain what a sampling distribution, a standard error, a confidence interval and a p-value describe, and identify common misreadings, given eight statements from utility reports
- LO2 (Applied): Compute bootstrap intervals for a mean, a median and a group difference, resampling the correct unit, given skewed repair times with the population known
- LO3 (Applied): Implement a permutation test, compare it with the matching classical test and report an effect size with an interval, given satisfaction scores for two contractors
- LO4 (Applied): Apply family-wise and false discovery rate corrections to many tests and measure the false findings without them, given 30 districts of unequal size, five with a planted difference
- LO5 (Applied): Analyse comparisons that are easy to get wrong: paired readings with a paired test, changes in groups of unequal size in absolute and relative terms with their expected value, a regression slope moved by a confounder, and a survey estimate weighted for non-response, given the utility's meter, repair, household and survey data
- LO6 (Performance): Deliver an inference brief that answers a manager's question with an estimate, an interval, a test, an effect size and stated limits, given a question and a dataset not seen in class

## Day 1: Variation

Before any interval or test: a sample is one draw of many, and its statistics move from draw to draw

#### [day1#title] Variation

*SDAIA Academy · Statistical Inference by Simulation*

Day 1: Before any interval or test: a sample is one draw of many, and its statistics move from draw to draw

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-201

#### [day1#agenda] Variation

*Today*

- **Session 1 · A sample is one draw of many**: Population and sample, parameter and statistic, and the distribution of a statistic over many samples
- **Session 2 · Standard error by simulation and by formula**: The standard error is the spread of a sampling distribution; one sample is enough to estimate it
- **Session 3 · Skew, outliers and the median**: Repair times are skewed: the mean follows the tail and the median stays with the typical repair
- **Session 4 · Describing a sample honestly**: A description a reader can trust: five numbers, a histogram with its choices stated, the count and what was left out

#### [day1#course-map] The course at a glance

*Statistical Inference by Simulation*

#### [day1#course-assumes] Three ideas this course takes as known

*A refresher*

- The standard deviation (SD) is the typical distance of values from their mean (the sum divided by the count).
- A histogram shows how values spread: each bar counts the values in one equal-width bin.
- A seed fixes where a random generator starts, so a simulation draws the same values on every run.

Practised in the pre-work notebook, tasks 2 to 4.

#### [day1#the-utility] A regional water utility with every record on file

*The case study*

- **80,000** metered households
- **12,000** leak repairs, two contractors
- **9,000** survey responses, scored 1 to 10
- **30** districts, from 700 to 10,079 households

You work as a **junior analyst**. The **head of customer operations** asks the questions. The maintenance contracts lead owns the repair contracts; the district performance analyst writes the district report. All fictional, generated with a fixed seed.

#### [day1#method] Compute from one draw, then check against the truth

*The method*

1. **1 · Draw** rows at random from the file, with a seed
2. **2 · Infer** an estimate, an interval or a test, from the draw alone
3. **3 · Check** against the whole file, over hundreds of repeats

| Part of the course | Assistant |
| --- | --- |
| Quizzes and each day's first core computation | Off |
| The other lab steps and the stretch items | A tutor that hints one step at a time and never writes the simulation |
| The capstone | Free; the result is defended live |

#### [day1#setup-and-keys] One check proves the setup; two rules govern the data

*Before the first lab*

- **Setup check.** Open `00_setup_check.ipynb` in Colab or locally and run all cells.
  ```text
  uv sync
  uv run jupyter lab
  ```
- **Treated as personal data.** The survey is synthetic but handled as personal data under the Personal Data Protection Law:
  - households appear only as coded keys
  - results are reported by district or contractor, never by household
  - every conclusion names the group it applies to

### Session 1: A sample is one draw of many

#### [day1#s1] A sample is one draw of many

*Session 1*

- Distinguish a parameter of the population from a statistic of one sample
- Draw repeated samples with a seed and collect a statistic from each
- Describe a sampling distribution by its centre and its spread

Course map: Day 1 of 4, session 1 of 4

#### [day1#four-words] Four words separate what is true from what you saw

*The vocabulary*

|  | All of it | What you measured |
| --- | --- | --- |
| **The units** | Population: 80,000 households | Sample: the 50 whose meters you read |
| **The number** | Parameter: their mean, 470.4 litres a day | Statistic: the sample's mean, 458.8 |
| **How many values it has** | One, fixed, usually unknown | One per sample: it varies |

> Inference is a statement about the left column made from the right column, with a measure of how wrong it may be.

#### [day1#one-sample-misses] One sample of 50 lands near the truth, never on it

*One draw*

- **470.4** the parameter: mean litres a day, all households
- **458.8** the statistic: mean of one sample of 50
- **-11.5** the miss, which a real analyst cannot see

- The miss is not an error of method. Read 50 other meters and the number changes.
- The useful question is not "is 458.8 right?" but "how far do samples of 50 typically land?"

#### [day1#sampling-distribution] Do it 1,000 times and the misses form a distribution

*Many draws*

Figure: 1,000 samples of 50 households each. One bar counts samples, not households.

- These 1,000 means form the sampling distribution of the mean for n = 50.
- Centre 471.1: on the truth.
- Spread 29.6 litres, from 387.5 to 571.1.
- 49% of samples within 20 litres of the truth; 94% within 57.

#### [day1#three-distributions] Three distributions carry three different spreads

*Do not mix them up*

- **The population.** 80,000 households, from 30 to 1,536 litres a day. Standard deviation 206 litres. A long tail of heavy users.
- **One sample.** 50 households, a rough copy of the population. Standard deviation near 206 too.
- **The sampling distribution.** Means of many samples. Standard deviation 29.6 litres. Never seen in real work.

> **What goes wrong.** A report quotes the narrow third spread as if it described households, or the wide first one as if it described the estimate.

#### [day1#seeded-draws] A seeded generator makes every simulation repeatable

*The tool*

```python
gen = np.random.default_rng(201)

def sample_mean(x, n, gen):
    s = gen.choice(x, size=n, replace=False)
    return s.mean()

means = np.array([sample_mean(x, 50, gen)
                  for _ in range(1000)])
```

- **One generator, passed along**: the 1,000 samples differ, and the whole run repeats exactly.
- `replace=False`: no meter is read twice within a sample.
- The capstone asks for a seeded run log. The habit starts here.

#### [day1#bigger-sample] What does four times the sample buy?

*Sample size*

| Item | Value |
| --- | --- |
| samples of 50 | 29.6 litres |
| samples of 200 | 14.8 litres |

- The population did not change. Only the precision of the estimate did.
- The ratio is 2.00: half the spread. Session 2 gives the rule behind it.

#### [day1#check-sampling-distribution] Which sentence describes a sampling distribution?

*Checkpoint*

**Question:** The district performance analyst reads 50 meters each month and reports the mean. The true mean held at 470 all year; the twelve means ran from 430 to 515 litres. Which statement explains the range best?

- A. Households use between 430 and 515 litres a day
- B. Consumption rose and fell during the year
- C. Means of samples of 50 scatter by about 30 litres around the truth
- D. Some of the monthly samples were drawn incorrectly

#### [day1#lab-1-1] One sample, then a thousand

Lab 1.1 · 25 min

Draw one sample of 50 households, then 1,000 of them, and plot the 1,000 mean consumptions around the population mean you can compute.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D1_1_sampling_means.ipynb)

- [ ] Load the population and compute the parameter (4 min)
- [ ] One sample of 50: the statistic and its miss (5 min)
- [ ] 1,000 samples: collect the means (7 min)
- [ ] Plot the means and mark the truth (5 min)
- [ ] Share of samples within 20 litres of the truth (4 min)
- [ ] ✱ Stretch: Repeat with samples of 200 and compare the two spreads

### Session 2: Standard error by simulation and by formula

#### [day1#s2] Standard error by simulation and by formula

*Session 2*

- Measure a standard error by simulation at several sample sizes
- Compute the standard error of a mean from one sample
- Separate the standard deviation of households from the standard error of a mean

Course map: Day 1 of 4, session 2 of 4

#### [day1#se-is-a-spread] The standard error (SE) is the standard deviation of a statistic

*A name for the spread*

- It is the spread of the sampling distribution: 29.6 litres for the mean of 50 households.
- Every statistic has one: a mean, a share, a gap between two groups.

#### [day1#se-by-simulation] By simulation: draw 2,000 samples at each size and measure

*Measuring it*

```python
def simulated_se(x, n, reps, gen):
    means = np.array([
        gen.choice(x, size=n, replace=False).mean()
        for _ in range(reps)])
    return means.std(ddof=1)
```

| households n | simulated standard error |
| --- | --- |
| 25 | 41.45 |
| 100 | 20.76 |
| 400 | 10.14 |

#### [day1#se-by-formula] By formula: the spread of households divided by √n

*Computing it*

| n | simulated | σ / √n, population known | s / √n, from one sample |
| --- | --- | --- | --- |
| 25 | 41.45 | 41.29 | 46.72 |
| 100 | 20.76 | 20.64 | 20.03 |
| 400 | 10.14 | 10.32 | 10.31 |

- σ is the population's standard deviation, 206.4 litres. Nobody has it in real work.
- **s** is the sample's own standard deviation. One sample estimates its own standard error.
- At n = 25 the one-sample value is 13% off: small samples know little about their own spread.

#### [day1#sd-versus-se] The standard deviation describes households; the standard error describes your estimate

*The most common mix-up*

- **Standard deviation: 200 litres.** "Households differ a lot: a typical household is about 200 litres away from the sample mean of 490." **Does not shrink** when you read more meters.
- **Standard error: 20 litres.** "Our estimate of the average, 490 litres, is typically within about 20 litres of the true average." **Shrinks** with √n.

> **What goes wrong.** "490 ± 20" without saying which of the two the 20 is.

#### [day1#sqrt-law-samples] Half the error costs four times the sample

*Planning a sample*

| n | standard error | × √n |
| --- | --- | --- |
| 25 | 41.45 | 207.3 |
| 100 | 20.76 | 207.6 |
| 400 | 10.14 | 202.8 |

- The last column is nearly constant: it is σ, 206.4.
- From 25 to 400 households, 16 times the work, the error fell 4.1 times.
- Precision has a price list, readable before the survey is commissioned.

#### [day1#estimate-plus-minus] Estimate ± 2 standard errors is the first interval

*Where this leads*

- 94% of the 1,000 sample means of session 1 lay within 57 litres of the truth: about 2 standard errors.
- Turn it around: the truth lies within 2 standard errors of most sample means.
- For the sample of 100: 490 ± 2 × 20, from 450 to 530 litres; the truth, 470.4, is inside.

#### [day1#check-sd-or-se] Which number answers the manager?

*Checkpoint*

**Question:** From 400 households: mean 468 litres, standard deviation 204, standard error 10. The head of customer operations asks: "How sure are we about the 468?" Which reply is right?

- A. The true average is very likely within about 20 litres of 468
- B. The true average could be anywhere within 204 litres of 468
- C. Nearly all households use between 448 and 488 litres
- D. With 400 households the 468 is exact

#### [day1#lab-1-2] Standard error twice

Lab 1.2 · 25 min

Measure the standard error of mean consumption by simulation at 25, 100 and 400 households, then get nearly the same numbers from the formula and from a single sample.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D1_2_standard_error.ipynb)

- [ ] Simulated standard error at n = 25, 100 and 400 (8 min)
- [ ] The formula with the population standard deviation (4 min)
- [ ] The formula from one sample only (6 min)
- [ ] One table and the square-root law (4 min)
- [ ] SD or SE: two sentences for the manager (3 min)
- [ ] ✱ Stretch: Do the same for the sample median, which has no simple formula

### Session 3: Skew, outliers and the median

#### [day1#s3] Skew, outliers and the median

*Session 3*

- Recognise skew from a histogram and from mean against median
- Measure the effect of one extreme value on the mean, the median and a trimmed mean
- Choose the summary that answers the question asked, and say why

Course map: Day 1 of 4, session 3 of 4

#### [day1#repairs-are-skewed] Repair times are skewed: most are short, a few are very long

*A different kind of data*

Figure: All 12,000 leak repairs of the year.

- The median, the middle repair once sorted: 6.5 hours. The mean: 9.9 hours.
- 70% of repairs are shorter than the mean.
- Durations, costs, waiting times and consumption in litres are usually skewed like this.

#### [day1#mean-follows-tail] The mean is a balance point; the median is the middle ticket

*Two meanings of "the middle"*

- **Mean.** Every hour of every ticket counts, so one long ticket moves it. Mean × count = total hours.
- **Median.** The middle ticket. Only the order counts: a ticket of 50 hours and one of 2,000 pull equally.

Sample of 200 regular repairs: mean 8.11 hours, median 6.40 hours, 63% of repairs shorter than the mean.

#### [day1#one-open-ticket] A ticket left open for two months is an outlier, far from all other values

*One extreme value*

|  | mean, hours | median, hours |
| --- | --- | --- |
| 200 regular repairs | 8.11 | 6.40 |
| plus one ticket of 1,450 hours | 15.28 | 6.50 |
| the move | +7.17 | +0.10 |

- The crew finished in an afternoon. Nobody closed the ticket.
- Twelve such tickets sit among the utility's 12,000 repairs, from 598 to 2,090 hours.
- In the whole population they lift the mean from 8.86 to 9.86 hours and leave the median at 6.5.

#### [day1#sweep-extreme] The mean follows the extreme value without limit; the median stops caring

*Mean against median*

| the extra ticket, hours | 10 | 50 | 100 | 500 | 1,000 | 2,000 |
| --- | --- | --- | --- | --- | --- | --- |
| mean of the 201 repairs | 8.12 | 8.32 | 8.56 | 10.55 | 13.04 | 18.02 |
| median of the 201 repairs | 6.50 | 6.50 | 6.50 | 6.50 | 6.50 | 6.50 |

- Each extra hour on the one ticket adds 1/201 of an hour to the mean.
- It takes 27 such tickets, 12% of the sample, to move the median by one hour.

#### [day1#which-summary] The question decides the summary

*Choosing a summary*

| The question | The summary | Why |
| --- | --- | --- |
| How long does a typical repair take? | **Median** | Half the repairs are shorter, half longer |
| How many crew hours do we pay for? | **Mean** | A total is the mean times the count |
| A stable mean when a few records are suspect? | Trimmed mean | Drops the top and bottom 5%: 7.29 hours, and 7.37 with the open ticket |

> **What goes wrong.** Deleting the long tickets in silence. An extreme value is reported and explained, then kept or set aside in the open.

#### [day1#skew-and-inference] Skew makes the mean a harder target for inference too

*Why this matters tomorrow*

- A sample of 40 repairs usually contains none of the rare long tickets, so its mean runs low and its standard error looks small.
- Intervals for the mean then miss the truth more often than they promise. Day 2 counts how often.
- The median has no σ/√n formula. Day 2 gets its interval from the sample itself.

#### [day1#check-which-summary] Which summary goes in the monthly report?

*Checkpoint*

**Question:** The contract promises customers that "a typical leak is repaired within 8 hours". This month: mean 15.3 hours, median 6.5 hours, one ticket of 1,450 hours. What should the maintenance contracts lead report against the promise?

- A. The mean, 15.3 hours: the promise was broken
- B. The mean after deleting the long ticket, with no note
- C. The midpoint of mean and median, 10.9 hours
- D. The median, 6.5 hours, and the long ticket named separately

#### [day1#lab-1-3] One ticket left open

Lab 1.3 · 25 min

Add one repair ticket left open for weeks to a sample of 200 repairs and measure how far the mean, the median and a trimmed mean move.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D1_3_extreme_repair.ipynb)

- [ ] Look at the skew: mean against median (5 min)
- [ ] Add one ticket left open and recompute (6 min)
- [ ] Sweep the extreme value from 10 to 2,000 hours (6 min)
- [ ] A trimmed mean as a middle road (4 min)
- [ ] Decide what to report, and why (4 min)
- [ ] ✱ Stretch: Count how many open tickets it takes to move the median by one hour

### Session 4: Describing a sample honestly

#### [day1#s4] Describing a sample honestly

*Session 4*

- Summarise a skewed sample in five numbers and an interquartile range
- Draw a histogram and state the bin width and the axis
- Write a description that gives the count, the exclusions and the population

Course map: Day 1 of 4, session 4 of 4

#### [day1#five-numbers] Five numbers describe a skewed sample without pretending it is a bell

*Describing skewed data*

| 300 repairs | hours |
| --- | --- |
| minimum | 1.0 |
| first quartile | 3.7 |
| median | 6.2 |
| third quartile | 10.4 |
| maximum | 663.5 |

- A quarter of the repairs lie below the first quartile, a quarter above the third.
- The interquartile range, 6.7 hours, is the width of the middle half.
- The same sample as "mean ± SD": 10.4 ± 38.4 hours, a range that starts below zero.
- The maximum is one late-entry ticket. The five numbers show it without being bent by it.

#### [day1#histogram-choices] A histogram is a set of choices: state them

*Drawing a histogram*

- **Bin width.** 2 hours here. Too wide hides the peak; too narrow draws noise.
- **Where the axis ends.** The plot stops at 40 hours. The title says "4 longer than 40 hours not shown".
- **Plain or log axis.** On a log axis all 300 fit, and the late ticket stands apart.

> **Rule.** The caption lets a reader redraw the picture: count, bin width, axis, what is left out.

#### [day1#groups-with-counts] A group summary always carries its count

*Comparing groups*

| contractor | n | median | quartiles |
| --- | --- | --- | --- |
| A | 150 | 5.2 | 3.4 to 8.9 |
| B | 150 | 7.5 | 4.7 to 11.6 |

- B's median is 2.3 hours higher in this sample.
- A description shows the gap, not whether it beats the luck of 300 tickets.
- That judgement needs an interval (Day 2) and a test (Day 3).

#### [day1#small-counts] By district only, and not when the count is small

*Small groups*

- The utility reports by district or contractor, never by household.
- A district's number is withheld when it rests on fewer than 20 repairs.
- In the sample of 300, that withholds 24 of the 29 districts that appear.

- **Two reasons, one rule.** **Statistics:** a median of 8 tickets jumps with every new ticket. **Protection:** in a small district a number can point at single households.

#### [day1#honest-description] An honest description can be checked line by line

*The description*

- "We looked at **300** leak repairs drawn at random from the utility's **12,000** repairs of the year. The median repair took **6.2** hours; the middle half took between **3.7** and **10.4** hours. **One** ticket in the sample was closed in the system weeks late and is reported separately; the longest regular repair took 42.8 hours. These numbers describe the 300 sampled repairs, by contractor and never by household."

- **Count.** 300 of 12,000
- **Middle and spread.** median, quartiles
- **Exclusions.** named, not hidden
- **Population.** what the sample stands for

#### [day1#description-is-not-inference] A description is about the sample; an inference is about the population

*Two kinds of statement*

- **Description, today.** "In these 300 repairs the median was 6.2 hours." True by arithmetic. No uncertainty needed.
- **Inference, from tomorrow.** "The median of all 12,000 repairs is between two stated values." A claim that can be wrong, and whose error rate can be measured.

The true median is 6.5 hours; the sample said 6.2. Tomorrow you count how often an interval admits the truth.

#### [day1#check-honest-description] Which description would you sign?

*Checkpoint*

**Question:** Four drafts describe the same 300 repairs, one of which is a late-entry ticket of 663.5 hours. Which one can a reader check and rely on?

- A. Repairs took 10.4 ± 38.4 hours on average
- B. Of 300 sampled repairs the median was 6.2 hours (quartiles 3.7 and 10.4); one late-entry ticket is listed apart
- C. Repairs typically take about six hours
- D. All of the utility's repairs have a median of exactly 6.2 hours

#### [day1#lab-1-4] Five numbers and a histogram

Lab 1.4 · 25 min

Summarise 300 repair times in five numbers, draw the histogram on a plain and a log axis, split by contractor with counts, and write the description a reader can check.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D1_4_five_numbers.ipynb)

- [ ] Five numbers and the interquartile range (6 min)
- [ ] A histogram with a stated bin width (5 min)
- [ ] The same data on a log axis (4 min)
- [ ] The summary by contractor, with counts (5 min)
- [ ] Write the honest description (5 min)
- [ ] ✱ Stretch: Build the district table and withhold every district with fewer than 20 repairs

#### [day1#wrap-up] What to keep

*Day 1 in three lines*

- **A statistic varies.** One sample is one draw of many. The sampling distribution shows all the draws you did not get.
- **The standard error measures it.** The spread of a statistic, s / √n for a mean, from one sample. Not the standard deviation of households.
- **Describe before you infer.** Median and quartiles for skewed data, the count, the exclusions, the population.

#### [day1#next] Day 2: Intervals

*Next*

From "samples land near the truth" to an interval built from one sample, and a count of how often it holds.

- Keep your environment as it is: tomorrow's labs use the same four files.
- Think about it tonight: with one sample and no population, how could you see a sampling distribution?

## Day 2: Intervals

An interval is a method with a promise, and on a known population the promise can be counted

#### [day2#title] Intervals

*SDAIA Academy · Statistical Inference by Simulation*

Day 2: An interval is a method with a promise, and on a known population the promise can be counted

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-201

#### [day2#agenda] Intervals

*Today*

- **Session 1 · The bootstrap idea**: The sample stands in for the population: resample it with replacement and watch the statistic move
- **Session 2 · Coverage is a testable claim**: A 95% interval is a claim about the method over many studies, and the claim can fail
- **Session 3 · Resample the right unit**: Rows that share a district are not independent: the unit you resample must be the unit that was sampled
- **Session 4 · Intervals for differences and ratios**: Managers ask about gaps and ratios: resample each group, recompute the comparison, read the interval against 0 or 1

#### [day2#review-day1] Which number shrinks when you read more meters?

*Review of Day 1*

**Question:** From 100 households: mean 490 litres, standard deviation 200, standard error 20. The case organisation, a regional water utility, reads 400 households next time. What do you expect?

- A. Standard deviation about 100, standard error about 20
- B. Standard deviation about 200, standard error about 10
- C. Standard deviation about 200, standard error about 5
- D. Standard deviation about 100, standard error about 10

### Session 1: The bootstrap idea

#### [day2#s1] The bootstrap idea

*Session 1*

- Explain why resampling the sample imitates sampling the population
- Compute a percentile bootstrap interval for a median
- Compare a bootstrap distribution with the real sampling distribution

Course map: Day 2 of 4, session 1 of 4

#### [day2#one-sample-only] A real analyst has one sample and no population to draw from again

*The problem*

- In real work you can afford one sample. The other 999 do not exist.
- For a mean, a formula fills the gap: s / √n. For a median, a ratio or a slope there is often none.

- **The contracts lead's question.** "What is the typical repair time, with an honest range around it?" You hold 150 tickets. Median 6.15 hours. How far could that be from the truth?

#### [day2#bootstrap-idea] Treat the sample as the population and sample from it

*The sample as a stand-in*

1. **1 · One sample** 150 repair times, the best picture of the population you have
2. **2 · Resample** draw 150 from the 150 with replacement: each drawn ticket goes back
3. **3 · Recompute** the median of the resample
4. **4 · Repeat** 2,000 times: an imitation of the sampling distribution

> This is the bootstrap; the 2,000 medians form the bootstrap distribution. Without replacement, every resample is the sample itself.

#### [day2#one-resample] One resample repeats some tickets and leaves others out

*By hand*

```python
def resample(v, gen):
    return gen.choice(v, size=len(v),
                      replace=True)

one = resample(sample, gen)
len(np.unique(one))
np.median(one)
```

- 150 values drawn, 77 distinct values. Many tickets appear twice or more; many do not appear.
- Its median is 6.40 hours; the sample's was 6.15.
- That difference imitates the difference between two real samples.

#### [day2#bootstrap-distribution] The middle 95% of the resampled medians is the interval

*The interval*

Figure: 2,000 bootstrap medians from one sample of 150 repairs.

- Percentile interval: cut 2.5% of the 2,000 medians off each end: 5.00 to 7.50 hours.
- The true median, 6.50 hours, is inside.
- The histogram is lumpy: a median of 150 tickets can only take values in the sample, or halfway between two of them.

#### [day2#width-not-centre] The bootstrap's spread and centre, against the truth

*Bootstrap and truth*

- **0.553** standard error of the median by bootstrap, from one sample
- **0.513** the real one, from 2,000 samples of the population
- **6.15** where the bootstrap is centred: the sample median, not the truth, 6.50

- The bootstrap cannot repair a sample that landed low. It can tell you how far samples land.
- That is exactly what an interval needs.

#### [day2#b-is-not-n] The sample size n and the number of resamples B

*Two numbers people confuse*

|  | n, the sample size | B, the number of resamples |
| --- | --- | --- |
| What it is | 150 tickets you collected | 2,000 loops your laptop ran |
| What it costs | Field work | Seconds |
| What more of it buys | A narrower interval | A steadier estimate of the same interval |

> **What goes wrong.** "We ran a million resamples, so the result is very precise." The interval for 150 tickets is 2.5 hours wide at any B.

#### [day2#check-resample] Which procedure is a bootstrap resample?

*Checkpoint*

**Question:** You have 80 survey scores and want an interval for their median. Which step, repeated 2,000 times, gives the bootstrap distribution?

- A. Shuffle the 80 scores and take their median
- B. Draw 40 of the 80 scores at random and take their median
- C. Draw 80 new scores from all customers and take their median
- D. Draw 80 scores from the 80 with replacement and take their median

#### [day2#lab-2-1] Bootstrap a median

Lab 2.1 · 25 min

Bootstrap the median repair time from one sample of 150 repairs, read the percentile interval, and compare both the interval and the bootstrap spread with the truth.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D2_1_bootstrap_median.ipynb)

- [ ] One sample of 150 repairs and its median (4 min)
- [ ] One resample, by hand (4 min)
- [ ] 2,000 resamples: the bootstrap distribution (7 min)
- [ ] The percentile interval beside the truth (5 min)
- [ ] Bootstrap spread against the real sampling spread (5 min)
- [ ] ✱ Stretch: Count the coverage of the median's interval over 1,000 studies

### Session 2: Coverage is a testable claim

#### [day2#s2] Coverage is a testable claim

*Session 2*

- State what 95% coverage promises
- Measure the coverage of two interval methods over simulated studies
- Name two situations in which the bootstrap fails

Course map: Day 2 of 4, session 2 of 4

#### [day2#what-95-promises] 95% is a promise about the method, not about one interval

*What the number means*

- **The promise.** "Use this method on many studies and about 95 in 100 of the intervals it produces will contain the true value." That share is the coverage; an interval with this promise is a 95% confidence interval.
- **Not the promise.** "There is a 95% chance that the truth is between 5.0 and 7.5." The truth is a fixed number. This one interval contains it or it does not.

> **At the utility the promise can be checked:** 500 studies, 500 intervals, a count.

#### [day2#two-methods] Two ways to an interval for a mean

*Interval methods*

- **The t interval.** mean ± t × s / √n, with t about 2.02 for 40 tickets. Symmetric by construction. One study of 40: **5.83 to 10.76** hours.
- **The bootstrap interval.** Percentiles of 1,000 resampled means. Follows the skew of the sample. The same study: **6.16 to 10.91** hours.

Mean of the 40 tickets: 8.29 hours; true mean of tickets closed on time: 8.86. Both intervals contain it.

#### [day2#coverage-loop] Coverage is measured by a loop and a count

*Counting coverage*

```python
hits = 0
for _ in range(500):
    study = gen.choice(pool, size=40,
                       replace=False)
    low, high = t_interval(study)
    hits += low <= truth <= high
coverage = hits / 500
```

- Each pass is one imaginary study, analysed the way you would analyse a real one.
- The count has its own error: with 500 studies, a true 95% shows as 95% give or take 1.9 points.
- The capstone asks for this loop on your own method.

#### [day2#coverage-results] Two methods, four populations, 500 studies each

*Coverage counted*

| The population sampled | tickets per study | t interval | bootstrap |
| --- | --- | --- | --- |
| tickets closed on time | 40 | 93.4% | 93.2% |
| tickets closed on time | 200 | 94.2% | 93.6% |
| all tickets, with the 12 late entries | 40 | 81.4% | 81.8% |
| all tickets, with the 12 late entries | 200 | 62.4% | 63.0% |

Share of 500 studies whose 95% interval for the mean contained the true mean.

The promise holds for ordinary skew and collapses with rare extremes.

#### [day2#when-bootstrap-fails] The bootstrap fails where the sample cannot stand in for the population

*Know the limits*

- **Rare extreme values.** The sample usually misses them. Coverage for the mean fell to 62%.
- **Statistics at the edge.** A resample never exceeds the sample's maximum. Coverage for the maximum repair time: 1.3%.
- **Very small samples.** Ten tickets hold too few distinct values to imitate a population. Intervals come out too short.

> **Next session:** resampling rows that were not sampled independently.

#### [day2#what-to-do-about-it] When coverage fails, change the question or say so

*In a brief*

- **Change the target:** the median repair time, or the mean of tickets closed on time, with the late entries reported apart.
- **Say what the sample cannot know:** "this sample contains no late-entry ticket; the mean over all tickets may be an hour higher."
- **Check your own method:** a coverage count on data like yours, reported next to the interval.

#### [day2#check-reading-95] What may the analyst write about the interval?

*Checkpoint*

**Question:** From 150 repairs the district performance analyst computes a 95% interval for the median repair time: 5.0 to 7.5 hours. Which sentence is correct?

- A. The method that gave this interval catches the true median in about 95 of 100 studies
- B. About 95% of repairs take between 5.0 and 7.5 hours
- C. The true median has a 95% chance of lying between 5.0 and 7.5 hours
- D. In 95% of future samples the median will be between 5.0 and 7.5 hours

#### [day2#lab-2-2] Count the coverage

Lab 2.2 · 25 min

Run 500 studies of 40 repairs, count how often a t interval and a percentile bootstrap interval for the mean contain the true mean, then repeat with 200 repairs and with the late-entry tickets left in.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D2_2_coverage.ipynb)

- [ ] Two intervals for the mean from one study of 40 (6 min)
- [ ] 500 studies: count the coverage of each method (8 min)
- [ ] The same count with 200 repairs (4 min)
- [ ] Leave the late-entry tickets in and count again (4 min)
- [ ] State what 95% promised and what it delivered (3 min)
- [ ] ✱ Stretch: Bootstrap the maximum repair time and count its coverage

### Session 3: Resample the right unit

#### [day2#s3] Resample the right unit

*Session 3*

- Identify the sampling unit of a two-stage sample
- Bootstrap by household and by district and compare the intervals
- Show by coverage which unit keeps the promise

Course map: Day 2 of 4, session 3 of 4

#### [day2#two-stage-sample] A two-stage sample draws districts first, then households in them

*How the data were collected*

1. **Stage 1** 6 of the 30 districts, chosen at random
2. **Stage 2** 60 households phoned in each chosen district
3. **The file** 360 rows of satisfaction scores

| district | responses | mean score |
| --- | --- | --- |
| D05 | 60 | 7.58 |
| D09 | 60 | 6.53 |
| D10 | 60 | 6.67 |
| D11 | 60 | 5.92 |
| D17 | 60 | 6.70 |
| D28 | 60 | 6.22 |

#### [day2#rows-not-independent] 360 rows are not 360 independent pieces of information

*The hidden assumption*

- Households of one district share the same pipes, crews and service office.
- Another survey would have visited six **other districts**: the largest source of variation, which the rows alone do not show.

- **The estimate.** 6.60 from this sample. Truth, all 9,000 responses: 6.67. The question is the width of the interval.

#### [day2#two-bootstraps] Same data, two ways to resample, two different intervals

*Choosing the unit*

Figure: 95% bootstrap intervals for mean satisfaction from the same 360 responses.

- **By household:** resample the 360 rows. Width 0.38 points.
- **By district:** resample the 6 districts, each with all its rows. Width 0.79 points.
- What each draw picks is the resampling unit. Both intervals contain the truth this time. Which width is honest?

#### [day2#unit-coverage] Over 300 surveys, how often does each interval hold the truth?

*Coverage by unit*

| Item | Value |
| --- | --- |
| promised | 95% |
| resampling households | 72.3% |
| resampling districts | 93.7% |

- The household interval misses the truth in more than one survey in four.
- Only the district bootstrap keeps the promise, a little short because six districts are few.

#### [day2#find-the-unit] Resample the unit that was drawn at random

*The question to ask of every dataset*

| The data | Rows | Unit to resample |
| --- | --- | --- |
| 360 households phoned at random across the region | households | household |
| 60 households in each of 6 districts chosen at random | households | **district** |
| Five pressure readings on each of 40 pumps | readings | **pump** |
| Twelve monthly bills for each of 500 customers | bills | **customer** |

> **Design beats arithmetic.** The same 360 calls spread over 12 districts of 30 give a narrower honest interval: 0.64 against 0.79 points.

#### [day2#unit-in-the-file] In code the change is one line: what you index

*One line of code*

```python
# by household: index the rows
idx = gen.integers(0, 360, size=(B, 360))
boot = scores[idx].mean(axis=1)
```

```python
# by district: index the districts
dm = df.groupby("district")["satisfaction"].mean()
idx = gen.integers(0, 6, size=(B, 6))
boot = dm.to_numpy()[idx].mean(axis=1)
```

With 60 responses in every district, the mean of a resample of districts is the mean of their district means. With unequal counts, carry each drawn district's rows along.

#### [day2#oversample-rare-group] Oversample a rare group, and every row stands for a different number of households

*Another design: a rare group drawn more often*

| group, n drawn | N | N / n | mean |
| --- | --- | --- | --- |
| 9+ people, 150 | 1,809 | 12.1 | 970.5 |
| 1 to 8, 250 | 78,191 | 312.8 | 460.7 |

N: households on file. n: households drawn. Mean: sample mean consumption, litres a day.

- The largest households are 2.3% of the region: a plain random 400 would hold about 9.
- A stratified sample draws each group on its own: here 150 large households on purpose. Good for the group, a trap for the regional mean.

#### [day2#design-weights] Weight each row by N / n, then compare with the truth

*Restoring the population*

| Item | Value |
| --- | --- |
| plain mean of the 400 | 651.9 |
| weighted mean | 472.2 |
| truth, all 80,000 | 470.4 |

- **The weighted mean.** Each row's design weight, N / n, is the households on file it stands for: 12.1 or 312.8. Over 1,000 samples the plain mean averages 653.6: a bias, the average estimate minus the truth, of 183. The weighted averages 470.1.

> **Not more data, a different question.** The plain mean averages the rows drawn; the weighted mean answers the regional question. Weights go with every row into every resample.

#### [day2#check-unit] Which unit should the bootstrap resample?

*Checkpoint*

**Question:** To estimate mean water pressure, the utility picks 25 streets at random and measures the pressure at 8 houses on each: 200 readings. Which bootstrap gives an honest interval for the mean?

- A. Resample the 200 readings
- B. Resample 8 readings within each street
- C. Resample the 25 streets, each with its 8 readings
- D. Resample 100 of the 200 readings

#### [day2#lab-2-3] Household or district

Lab 2.3 · 25 min

Bootstrap mean satisfaction from a two-stage survey sample by household and by district, then count the coverage of both over 300 studies and explain the difference.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D2_3_resampling_unit.ipynb)

- [ ] Draw the two-stage sample and estimate (4 min)
- [ ] Bootstrap by household (5 min)
- [ ] Bootstrap by district (6 min)
- [ ] Coverage of both over 300 studies (6 min)
- [ ] Explain the difference in two sentences (4 min)
- [ ] ✱ Stretch: Redraw with 12 districts of 30 responses and compare the widths

### Session 4: Intervals for differences and ratios

#### [day2#s4] Intervals for differences and ratios

*Session 4*

- Compute a bootstrap interval for a difference between two groups
- Compute a bootstrap interval for a ratio
- Read an interval for a comparison against no difference

Course map: Day 2 of 4, session 4 of 4

#### [day2#managers-ask-gaps] Managers rarely ask for a level; they ask for a gap

*The question behind most questions*

- "Is contractor B slower than A, and by how much?"
- A gap can be said two ways: a **difference** (hours) or a **ratio** (percent).
- Either way it is a statistic, computed from two samples, with its own sampling distribution.

| 200 repairs each | median, hours |
| --- | --- |
| contractor A | 6.00 |
| contractor B | 6.90 |
| difference B - A | 0.90 |
| ratio B / A | 1.15 |

#### [day2#resample-each-group] Resample each group on its own, then recompute the comparison

*Two groups*

```python
ia = gen.integers(0, len(a), size=(B, len(a)))
ib = gen.integers(0, len(b), size=(B, len(b)))
ma = np.median(a[ia], axis=1)
mb = np.median(b[ib], axis=1)

diff_boot  = mb - ma      # difference
ratio_boot = mb / ma      # ratio
```

- The study fixed 200 repairs per contractor. Each resample keeps that.
- One set of resamples serves both comparisons.
- The interval is the percentile interval of the 2,000 differences, or ratios.

#### [day2#difference-and-ratio] Two intervals, one story, in two units

*Difference and ratio*

|  | estimate | 95% interval | "no gap" is | truth |
| --- | --- | --- | --- | --- |
| difference of medians, B - A | 0.90 h | -0.25 to 2.50 h | 0 | 1.40 h |
| ratio of medians, B / A | 1.15 | 0.96 to 1.44 | 1 | 1.24 |

- Both intervals contain the truth, and both include "no gap".
- In words: B's typical repair takes between 0.96 and 1.44 times as long as A's.
- Hours suit the crew planner; a percentage suits the contract.

#### [day2#reading-zero-and-one] An interval that includes "no gap" shows what is still possible, not that nothing is there

*Reading a comparison*

- **Wrong.** "The interval includes 1, so the contractors are equally fast."
- **Right.** "The study cannot tell B from A. It is consistent with B being 4% faster and with B being 44% slower."

> **And do not compare two separate intervals by eye.** Whether the interval for A and the interval for B overlap is not a test. Build the interval for the difference itself.

#### [day2#ratio-coverage] Both gap intervals, counted against the truth

*Coverage of a gap*

- **95.0%** coverage of the ratio of medians, over 300 studies of 200 repairs per contractor
- **94.3%** coverage of the difference of means on tickets closed on time, over 1,000 studies

- A ratio of medians has no textbook formula. The bootstrap needs none.
- The second figure is the course's evidence standard: an interval with its coverage over 1,000 simulated samples.

#### [day2#day2-method] An interval for almost anything, in four questions

*Day 2 as one recipe*

1. **What is the statistic?** A median, a difference, a ratio: whatever answers the manager.
2. **What unit was drawn at random?** Resample that unit, within each group.
3. **Where do the middle 95% of the resampled statistics lie?** That is the interval.
4. **Does the method keep its promise on data like mine?** Count the coverage.

#### [day2#check-ratio] How do you read this ratio interval?

*Checkpoint*

**Question:** A study compares the median time to answer a call at two desks. Ratio North / South: 1.30, 95% interval 1.08 to 1.57. What may the analyst report?

- A. No gap is shown, because the interval does not include 0
- B. North is slower: between 8% and 57% longer than South
- C. North is slower by exactly 30%
- D. North takes between 1.08 and 1.57 hours longer than South

#### [day2#lab-2-4] Difference and ratio of medians

Lab 2.4 · 25 min

Build bootstrap intervals for the difference and the ratio of the two contractors' median repair times, compare them with the truth and count the coverage of the ratio interval.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D2_4_difference_ratio.ipynb)

- [ ] Sample 200 repairs for each contractor (4 min)
- [ ] Bootstrap the difference of medians (7 min)
- [ ] Bootstrap the ratio of medians (5 min)
- [ ] Compare with the truth; read 0 and 1 (4 min)
- [ ] Coverage of the ratio interval over 300 studies (5 min)
- [ ] ✱ Stretch: Do the difference of means on closed tickets with coverage over 1,000 studies

#### [day2#wrap-up] What to keep

*Day 2 in three lines*

- **Resample the sample.** With replacement, same size, many times. The middle 95% of the recomputed statistic is the interval.
- **Count the coverage.** 95% is a promise about the method. On a known population you can count whether it is kept: 93%, or 62%.
- **Resample the right unit.** The unit that was drawn at random. Rows that share a district are not independent: 72% against 94%.

#### [day2#next] Day 3: Tests

*Next*

"Could this gap be luck?" A test answers by building the world in which it is luck.

- Tomorrow starts with a shuffle, not a formula.
- Bring one sentence from a report that claims a gap is real. Tomorrow marks eight such sentences.

## Day 3: Tests

A test asks one narrow question; the answer needs an effect size beside it and a count of how many questions were asked

#### [day3#title] Tests

*SDAIA Academy · Statistical Inference by Simulation*

Day 3: A test asks one narrow question; the answer needs an effect size beside it and a count of how many questions were asked

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-201

#### [day3#agenda] Tests

*Today*

- **Session 1 · A test is a shuffling rule**: The null hypothesis is a rule for shuffling labels; the p-value counts how often the rule beats your result
- **Session 2 · p-values and their misreadings**: What a p-value says, the misreadings found in reports, and how a simulation with the truth known settles them
- **Session 3 · Effect size and practical significance**: How big, and does it matter: an effect with its interval set against the threshold the business named
- **Session 4 · Thirty districts, many false alarms**: Test 30 districts and some will cross 0.05 by chance: family-wise error, false discovery rate and the cost that decides between them

#### [day3#review-day2] Which interval would you report?

*Review of Day 2*

**Question:** A survey phoned 50 households in each of 8 districts chosen at random. Bootstrapping the 400 rows gives a 95% interval of 6.5 to 6.8; bootstrapping the 8 districts gives 6.3 to 7.0. Which do you report, and why?

- A. 6.5 to 6.8, because it is more precise
- B. 6.5 to 6.8, because it uses 400 observations and not 8
- C. 6.3 to 7.0, because districts were the unit drawn at random
- D. Something in between, to be safe

### Session 1: A test is a shuffling rule

#### [day3#s1] A test is a shuffling rule

*Session 1*

- State a null hypothesis as a shuffling rule
- Implement a permutation test for a difference in means
- Compare the permutation p-value with the matching classical test

Course map: Day 3 of 4, session 1 of 4

#### [day3#could-it-be-luck] Contractor A scores higher. Could that be luck?

*The contracts lead's question*

| contractor | responses | mean score, 1 to 10 |
| --- | --- | --- |
| A | 400 | 6.748 |
| B | 400 | 6.452 |
| difference A - B |  | +0.295 |

- Two samples of 400 never give equal means, even from identical contractors.
- A test asks one narrow question: **how surprising is 0.295 if there is no gap at all?**

#### [day3#null-as-shuffle] If the contractor makes no difference, the labels are arbitrary

*Assume no difference*

1. **1 · Assume** the contractor has nothing to do with the score
2. **2 · Shuffle** the 800 labels: any 400 could have been "A"
3. **3 · Recompute** the difference in means under the shuffled labels
4. **4 · Repeat** 5,000 times and see where 0.295 falls

> The assumption of step 1 is the null hypothesis, run as a rule for generating data. The four steps are a permutation test.

#### [day3#null-distribution] 5,000 shuffles of the labels, and the gap you observed

*Where 0.295 falls*

Figure: 5,000 shuffles of the contractor labels.

- This is the null distribution: centred on zero, spread 0.135.
- Gaps of 0.295 or more, in either direction: about 31 in every 1,000 shuffles.
- That share is the p-value: 0.031.

#### [day3#classical-approximation] The t-test is a formula for the histogram you just drew

*The classical shortcut*

|  | by shuffling | by formula (Welch) |
| --- | --- | --- |
| spread of the difference under the null | 0.1346 | 0.1353 |
| p-value | 0.0314 | 0.0295 |

- t = difference / standard error = 0.295 / 0.1353 = 2.18.
- The t distribution is the bell curve that the shuffles trace out.
- With 400 per group the approximation is excellent.

#### [day3#when-they-differ] Shuffle when the formula is doubtful or does not exist

*Which one to use*

| Situation | Classical test | Permutation test |
| --- | --- | --- |
| Two means, hundreds per group | Fine: agrees to two decimals | Fine |
| Two means, 15 per group, skewed scores | Approximation is rough | Still exact for the shuffling rule |
| Two medians, a ratio, a custom metric | Often none at hand | Same four steps |

> **What goes wrong.** Shuffling the wrong thing. If districts were assigned to a programme, shuffle district labels, not household labels.

#### [day3#test-says-little] The test's verdict, against the truth

*Checked against the truth*

- **0.295** the gap in the study of 800 responses
- **0.462** the gap in all 9,000 responses
- **0.031** the p-value: "a gap exists", nothing about its size

- Rejecting "no difference" was the right call: the true gap is not zero.
- The estimate is well below the truth, and the p-value gave no hint.

#### [day3#check-shuffle] What does one shuffle assume?

*Checkpoint*

**Question:** A pilot gave 60 customers a new bill layout and 60 the old one, by lot. To test the difference in mean hold time, the analyst shuffles the 120 layout labels. What does each shuffle take for granted?

- A. That the layout has no effect, so any 60 customers could carry the new label
- B. That the new layout shortens hold time for every customer
- C. That hold times follow a bell-shaped curve
- D. That the 120 customers are replaced by new ones each time

#### [day3#lab-3-1] Shuffle the contractor labels

Lab 3.1 · 25 min

Test the difference in mean satisfaction between the two contractors by shuffling their labels 5,000 times, then run Welch's t-test on the same study and compare the two p-values.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D3_1_permutation_test.ipynb)

- [ ] The observed difference in mean satisfaction (4 min)
- [ ] One shuffle of the contractor labels (4 min)
- [ ] 5,000 shuffles: the null distribution (7 min)
- [ ] The two-sided permutation p-value (4 min)
- [ ] Welch's t-test beside it (6 min)
- [ ] ✱ Stretch: Test the difference in medians, for which no classical test is at hand

### Session 2: p-values and their misreadings

#### [day3#s2] p-values and their misreadings

*Session 2*

- Explain what a p-value describes and what it does not
- Identify five common misreadings of p-values and intervals
- Check a claim about p-values by simulating studies with the truth known

Course map: Day 3 of 4, session 2 of 4

#### [day3#p-value-definition] A p-value is the share of null worlds at least as extreme as yours

*One sentence to keep*

- "**If** the two contractors were really the same, a difference at least as large as the one we observed would turn up in about 3 studies in 100."

- **It starts with "if".** The null is assumed, not assessed.
- **It is about data.** How unusual this result is, not how likely a hypothesis is.
- **It knows nothing of size.** Small gap, huge sample: tiny p-value.

A result with a p-value below a threshold set in advance, usually 0.05, is called statistically significant.

#### [day3#five-misreadings] Five misreadings turn up again and again

*What reports get wrong*

| The misreading | Why it is wrong |
| --- | --- |
| "p = 0.03: a 3% chance of no effect" | The 3% is computed assuming no effect |
| "p = 0.40: proves no effect" | A small study gives a large p-value too |
| "p = 0.001: a large effect" | A p-value mixes the size of the gap with sample size |
| "The 95% interval for the mean holds 95% of the repairs" | The interval is about the mean, not about single repairs |
| "30 tests, 2 significant: each has a 5% chance of being false" | With 30 tests, one or two false alarms are expected |

#### [day3#simulate-the-truth] Settle the argument by simulating studies whose truth you know

*Known truth*

1. **2,000 studies, null true** both groups of 100 drawn from contractor A
2. **2,000 studies, null false** one group from A, one from B: true gap 0.46
3. **4,000 p-values** each with a label: was the null true?

| p < 0.05 in | share of studies |
| --- | --- |
| studies whose null is true | 4.7% |
| studies whose null is false | 42.2% |

#### [day3#p-is-not-prob-null] Near p = 0.03, how often was the null true?

*Counted in the simulation*

- 248 of the 4,000 studies gave a p-value between 0.02 and 0.04.
- The share with a true null depends on what the p-value cannot know: how many tested nulls are true (here half), and how often real gaps are detected.

**13%** of those 248 studies had two identical groups: not 3%

#### [day3#uniform-under-null] When nothing is going on, every p-value is equally likely

*No effect at all*

- The 2,000 p-values under a true null fall evenly between 0 and 1: about 200 in each tenth.
- So 5% fall below 0.05 by construction: all that "significant at 0.05" guarantees.
- In batches of 30 such tests: 1.38 flagged on average; at least one flag in 80% of batches.

- **A report sentence, counted.** "30 districts tested, two significant, each with a 5% chance of being a false alarm." Where nothing differs, two or more flags appeared in 41% of batches, all false.

#### [day3#what-to-write] Write what the p-value says, then give the reader what it cannot

*In a report*

- **Before.** "The difference between the contractors gave p = 0.03, so there is a 3% chance that the two contractors are really the same."
- **After.** "Contractor A was rated 0.29 points higher (95% interval 0.03 to 0.55). If the contractors were the same, a gap this large would turn up in about 3 studies in 100."

> **Order:** the estimate, its interval, then the test.

#### [day3#check-misreading] Which reading of the result is sound?

*Checkpoint*

**Question:** A trial of a new valve schedule in one district compares 40 days with it and 40 days without. Mean daily bursts fell from 3.1 to 2.8; p = 0.38. Which sentence may go in the report?

- A. The schedule has no effect on bursts
- B. There is a 38% chance that the schedule does nothing
- C. The schedule cut bursts by 10%
- D. The trial does not show an effect; a fall of this size is common by chance at this sample size

#### [day3#lab-3-2] Mark eight report sentences

Lab 3.2 · 25 min

Mark eight sentences from the utility's district report right or wrong with a reason each, then check two of them by counting over 4,000 simulated studies whose truth is known.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D3_2_report_sentences.ipynb)

- [ ] Mark the eight sentences with reasons, assistant off (10 min)
- [ ] Simulate 4,000 studies with the truth known (5 min)
- [ ] Check sentence 1 by counting (4 min)
- [ ] Check sentence 7 by counting (3 min)
- [ ] Score the sheet and rewrite one sentence (3 min)
- [ ] ✱ Stretch: Plot the p-values of the studies whose null is true

### Session 3: Effect size and practical significance

#### [day3#s3] Effect size and practical significance

*Session 3*

- Report a raw and a standardised effect size with an interval
- Place an interval against zero and against a practical threshold
- Estimate Type I error and power by simulation

Course map: Day 3 of 4, session 3 of 4

#### [day3#how-big] The useful question is how big, and whether that matters

*After "is there a gap?"*

- The repair contract says a gap of **0.5 points or more** triggers a review.
- So the decision hangs on the size of the gap, with its uncertainty.
- An effect size is the gap in units someone can judge.

- **Statistical significance.** The gap is unlikely to be exactly zero.
  ##### Practical significance
  The gap is large enough to act on. The threshold comes from the business, never from the data.

#### [day3#raw-and-standardised] Report the raw effect for the decision, a scale-free one for comparison

*Two effect sizes*

- **Raw effect: 0.295 points.** In the units of the scale. This is what the contract's 0.5 is written in.
- **Standardised effect: d = 0.154.** The gap divided by the standard deviation of the scores, 1.91.

- d helps compare across scales and studies. It does not say whether the gap matters.

#### [day3#interval-vs-threshold] Place the interval against zero and against the threshold

*Reading the interval*

Figure: Bootstrap interval for the satisfaction gap, 400 responses per contractor.

- Excludes 0: the gap is real.
- Includes 0.5: material or not is **not settled**.

#### [day3#four-positions] An interval can sit in four positions, and each has its own sentence

*A reading rule*

| The interval | The sentence |
| --- | --- |
| includes 0, lies below the threshold | No gap shown; a material gap is ruled out |
| excludes 0, lies wholly below the threshold | A real gap, and not a material one |
| excludes 0, includes the threshold | A real gap; material or not is not settled |
| lies wholly above the threshold | A real and material gap |

A fifth case, an interval that includes both 0 and the threshold, settles nothing: the study was too small for the question.

#### [day3#two-errors] A test can err in two directions

*What can go wrong*

|  | The test says "gap" | The test says "no gap shown" |
| --- | --- | --- |
| **In truth, no gap** | Type I error: a false alarm. Rate set by the threshold, 5% | Correct |
| **In truth, a gap** | Correct. Its rate is the power | Type II error: a miss. Rate = 1 - power |

- The 5% is chosen. The power is not: it depends on the size of the true gap and on the sample size.
- Earlier today, groups of 100 detected the true gap of 0.46 in 42% of studies: they missed it more often than not.

#### [day3#power-for-a-question] A study is powered for a question, not in general

*Planning for a question*

| responses per contractor | detects that a gap exists | can show the gap is below 0.5 |
| --- | --- | --- |
| 100 | 41.3% | 4.0% |
| 400 | 93.7% | 5.2% |
| 1,600 | 100.0% | 7.6% |

- The true gap, 0.46, sits just under the threshold: easy to detect, very hard to place on one side of 0.5.
- For an interval narrower than 0.3 points: about 1,170 responses per contractor.

#### [day3#three-sentence-report] Three sentences: the estimate, the test, what is settled

*For the contracts lead*

- "In a study of 400 responses per contractor, households rated contractor A **0.29** points higher than contractor B on the 10-point scale (95% interval **0.03 to 0.55**). A gap of this size would be unusual if the contractors were the same, so we conclude that A is rated higher. Whether the gap reaches the contract's threshold of **0.5** points is **not settled**: the interval includes it. The study covers surveyed households of this year only."

#### [day3#check-significant-important] What do you tell the manager?

*Checkpoint*

**Question:** A bill redesign was compared on 60,000 customers before and 60,000 after. Mean time to pay fell by 0.2 days (95% interval 0.1 to 0.3; p < 0.001). Finance says only a fall of 2 days or more matters. What is the right summary?

- A. Highly significant: roll it out for the cash-flow benefit
- B. A real fall, far too small to matter: the whole interval is below 2 days
- C. No effect was found, since 0.2 days is negligible
- D. The study is inconclusive and needs a larger sample

#### [day3#lab-3-3] The effect against the threshold

Lab 3.3 · 25 min

Report the contractors' satisfaction gap as a raw and a standardised effect with a bootstrap interval, place it against the contract's threshold of 0.5 points, and measure the power of a study this size.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D3_3_effect_threshold.ipynb)

- [ ] Raw effect and standardised effect (5 min)
- [ ] Bootstrap interval for the difference (6 min)
- [ ] Place the interval against 0 and against 0.5 (4 min)
- [ ] Power of a study this size, by simulation (6 min)
- [ ] Write the three-sentence report (4 min)
- [ ] ✱ Stretch: Find the sample size at which the interval is narrower than 0.3 points

### Session 4: Thirty districts, many false alarms

#### [day3#s4] Thirty districts, many false alarms

*Session 4*

- Measure the false findings of 30 uncorrected tests
- Apply the Holm and Benjamini-Hochberg corrections
- Choose a correction from the cost of a false flag

Course map: Day 3 of 4, session 4 of 4

#### [day3#thirty-tests] The analyst tests all 30 districts every quarter

*The quarterly audit*

- An audit sample of 4,000 repairs: is each district's repair time different from the others?
- Repair times are skewed, so the test compares log hours: the estimate is a **ratio** of typical repair times.
- Districts flagged at p < 0.05 get an inspection visit.

- **The truth, on file.** Five districts truly differ: three slower by about 20%, two faster by about 14%. You open the list after testing.

#### [day3#false-alarms-expected] One audit flags seven districts: how many are false alarms?

*One audit*

- 25 districts that do not differ × 5% = 1.25 false flags expected per audit.
- 4 true discoveries, 3 false, and one planted district (D16) missed.
- Each test works as designed; running thirty at once is the problem of multiple comparisons.

| district | repairs | ratio | p | truth |
| --- | --- | --- | --- | --- |
| D21 | 245 | 1.25 | < 0.0001 | differs |
| D05 | 426 | 0.85 | 0.0001 | differs |
| D29 | 91 | 0.74 | 0.0009 | differs |
| D19 | 37 | 1.43 | 0.0030 | differs |
| D23 | 44 | 0.76 | 0.0091 | **no difference** |
| D04 | 52 | 1.32 | 0.0169 | **no difference** |
| D28 | 153 | 0.87 | 0.0355 | **no difference** |

#### [day3#forking-paths] Every choice made after seeing the data is another test

*The same problem without a list of tests*

- Mean or median? All tickets or closed ones? This quarter or the last two? Districts or zones?
- An analyst who tries a few and reports the one that "works" has run many tests and shown one.

- **The remedy: a plan before the data.** Write the question, the quantity to estimate, the unit, the test and the list of comparisons first. Report them all; mark later additions as exploration.

#### [day3#two-promises] Two corrections make two different promises

*Correcting for thirty tests*

- **Holm: family-wise error.** "The chance of **even one** false flag among the 30 stays below 5%." Sort the p-values. Compare the smallest with 0.05/30, the next with 0.05/29, and so on. Stop at the first that fails.
- **Benjamini-Hochberg: false discovery rate.** "Among the districts flagged, the expected **share** of false ones stays below 5%." Compare the k-th smallest p-value with 0.05 × k/30. Flag everything up to the last one that passes.

```python
from statsmodels.stats.multitest import multipletests
reject = multipletests(p, alpha=0.05, method="holm")[0]      # or method="fdr_bh"
```

#### [day3#count-discoveries] Counted over 200 audits against the planted truth

*Promises counted*

| method | true discoveries per audit, of 5 | false discoveries per audit | audits with a false flag | average false share per audit |
| --- | --- | --- | --- | --- |
| no correction | 3.81 | 1.08 | 67% | 20% |
| Holm | 2.31 | 0.04 | 4% | 2% |
| Benjamini-Hochberg | 2.80 | 0.13 | 12% | 3% |

- Holm kept its promise: a false flag in 4% of audits. It pays with missed districts.
- Benjamini-Hochberg kept its own: on average 3% of an audit's flags were false. It finds more.

#### [day3#which-correction] The cost of a false flag decides the correction

*Choosing*

| The situation | Use | Because |
| --- | --- | --- |
| Each flag triggers a costly or embarrassing action: an inspection, a penalty | **Holm** | Even one false flag is expensive |
| Flags are a first screen; each gets a cheap second look | **Benjamini-Hochberg** | A few false leads are acceptable; misses are not |
| One question, one test, planned before the data | No correction | There is one test |

#### [day3#check-correction] Which correction fits the audit?

*Checkpoint*

**Question:** The utility tests 40 pumping stations for abnormal energy use each month. A flagged station is shut for two days, leaving its district on reduced pressure; a missed one is retested next month. Which rule fits?

- A. Flag every station with p below 0.05
- B. Benjamini-Hochberg at 5%
- C. Holm at 5%
- D. Test only the stations that look abnormal on the chart

#### [day3#lab-3-4] Thirty districts at once

Lab 3.4 · 25 min

Test each of 30 districts against the others on an audit sample of repairs, count true and false discoveries with no correction, Holm and Benjamini-Hochberg over 200 audits, and plot the estimates against district size.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-201/blob/main/labs/D3_4_thirty_districts.ipynb)

- [ ] One audit sample: test each district against the others (6 min)
- [ ] Count discoveries at 0.05, then open the planted five (4 min)
- [ ] Holm and Benjamini-Hochberg on the same p-values (5 min)
- [ ] 200 audits: true and false discoveries by method (6 min)
- [ ] Plot each estimate against its district's size (4 min)
- [ ] ✱ Stretch: Shuffle the district labels and count how often at least one district is flagged

#### [day3#wrap-up] What to keep

*Day 3 in three lines*

- **A test is a shuffling rule.** The p-value is the share of null worlds at least as extreme as yours.
- **Size against a threshold.** Place the effect's interval against zero and against what matters.
- **Count your tests.** Plan the comparisons, then correct for their number.

#### [day3#next] Day 4: Fair comparisons

*Next*

Meters read twice, changes in groups of unequal size, a slope moved by a hidden factor, a survey with missing answers, and the paragraph a manager can act on.

- Tomorrow's last lab ends with your choice of capstone question. Read the three questions in `labs/capstone/README.md` tonight.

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

## Capstone: Capstone: the inference brief and its defence

Each participant defends one result of a brief on an unseen question in eight minutes, then answers questions for four

#### [capstone#title] Capstone: the inference brief and its defence

*SDAIA Academy · Statistical Inference by Simulation*

Capstone: Each participant defends one result of a brief on an unseen question in eight minutes, then answers questions for four

Data Science Track · 4 teaching days + capstone day · 8 min talk and demo · 4 min Q&A · DS-201

#### [capstone#agenda] How the defences run

*Capstone*

- **Expectations and final prep**: the rubric, a last rerun from the raw file, then the first defences
- **Defences**: eight minutes on one result, then four minutes of questions
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#rubric] The rubric

*How the capstone is scored*

| Item | Value |
| --- | --- |
| Question and estimand | 15% |
| Intervals and coverage | 25% |
| Tests and effect sizes | 25% |
| Comparison and limits | 20% |
| Reproducibility | 15% |

> **Every number comes with its interval and its unit.** An estimate without an interval is a guess, and an interval without a stated resampling unit cannot be checked.

#### [capstone#format] 8 minutes for the defence, then 4 minutes of questions

*Format*

- **1 · The question.** The manager's words, then the estimand in one sentence. One slide or one cell.
- **2 · One result.** The estimate, its interval, the test and the effect size against the threshold. Rerun it live with the seed.
- **3 · Limits.** The population, the resampling unit and why, the coverage check, what the data cannot tell.

> **In the questions,** the assessor names a different resampling unit. You predict what happens to your interval, then run it and show it.

#### [capstone#running-order] Who presents when

*Running order*

| # | Presenter | Question |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Rerun the notebook from the raw file, check that the numbers match the brief, and choose the one result you will defend.

#### [capstone#now-presenting] Defence

*Now presenting*

##### Questions

#### [capstone#review] What the defences showed

*Trainer review*

- **Strongest patterns.** What several briefs got right.
- **Common gaps.** What most briefs would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **Your brief stays yours:** keep the repository reproducible, and add the limit a colleague named today.
- **Follow-up task, within two weeks:** an inference brief on a table of the national Open Data Platform (`labs/followup`).
- **Next Academy course:** DS-205, Designing and Reading Experiments, for comparisons that are designed, not found.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Statistical Inference by Simulation
