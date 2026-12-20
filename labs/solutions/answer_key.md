# Answer key for the trainer

Everything here comes from `prepare_data.py` (seed 201) and from the full-size runs of the solution
notebooks. The numbers a participant sees in class match these when the notebook runs at full
size; with `DS201_QUICK=1` they differ a little, and the stored quick references are used instead.
The population truths are also in `truth.json`.

## What is planted, and which lab finds it

| Planted in the data | Where | Found in |
|---|---|---|
| Consumption is skewed to the right: mean 470.4 litres a day, standard deviation 206.4 | `households.csv` | Lab 1.1 |
| 12 repair tickets were closed weeks late; the mean repair time is 9.86 hours with them and 8.86 without, the median 6.5 either way | `repairs.csv`, column `status` | Labs 1.3 and 1.4 |
| Survey responses of one district resemble each other, so a two-stage sample holds less information than its row count suggests | `survey.csv`, column `district` | Lab 2.3 |
| Contractor B is slower: median 7.3 hours against 5.9 for A (ratio 1.237 on closed tickets) | `repairs.csv` | Lab 2.4 |
| Contractor A is rated higher: true difference in mean satisfaction 0.462 points; the threshold that matters is 0.5 | `survey.csv` | Labs 3.1 and 3.3 |
| Five districts with a real difference in repair time: D05 (0.87), D29 (0.85) faster; D16 (1.22), D19 (1.22), D21 (1.20) slower. The other 25 do not differ | `planted_districts.json` | Lab 3.4 |
| The new meter reads +3.73 litres a day more than the old on average (0.8%); the two readings of one household correlate at 0.9986 | `water.meter_population()` | Lab 4.1 |
| Every district has the same leak-repair rate, 0.15 per household a year, in both years; last year's counts are drawn from it (11,817 in all) | `water.repairs_by_district()` | Lab 4.2 |
| Spread around the regression line grows with household size | `metered_2000.csv` | Lab 4.3 |
| Hot districts have larger households, and heat raises consumption: the generator uses 85 litres per person and 20 per degree | `households.csv`, `metered_2000.csv` | Lab 4.3 |
| Eight report sentences, some correct and some misread | `report_sentences.json`, key in `report_sentences_key.json` | Lab 3.2 |
| Satisfaction with repairs falls with repair time (mean 7.25 over all 12,000; 5.47 for repairs that missed the 24-hour standard, 7.34 for the rest), and unhappy households answer a survey more often | `water.repair_satisfaction()`, `water.followup_survey()` | Lab 4.4 |

## Expected results, full-size solution runs

**Day 1**
- 1.1: population mean 470.4; the first sample of 50 gives 458.8; the means of samples of 200 have a standard deviation of 14.8; of samples of 50, 49% land within 20 litres of the truth and 94% within 57 litres.
- 1.2: standard error of the mean at n = 25, 100, 400: simulated 41.5, 20.8, 10.1; by formula 41.3, 20.6, 10.3. Four times the sample halves the error. The median's standard error is larger at each size (51.4, 25.5, 13.0).
- 1.3: one ticket left open moves the mean of a sample of 200 repairs from 8.11 to 15.28 hours and the median from 6.40 to 6.50; 27 open tickets are needed to move the median by one hour.
- 1.4: the participant's five-number summary lists the late tickets apart; cells under the small-count threshold are withheld, not deleted.

**Day 2**
- 2.1: bootstrap 95% interval for the median repair time of the sample: 5.0 to 7.5 hours (truth 6.5); bootstrap standard error 0.553 against the real 0.513. Stretch: the percentile interval for the median covers the truth in 958 of 1,000 fresh samples of 150 (95.8%).
- 2.2: on closed tickets, coverage of the bootstrap interval is a little under 95% (93% to 94% at n = 40 and n = 200). With all tickets the interval for the mean covers far less often: most samples hold no late ticket.
- 2.3: 6 districts of 60 households. Resampling rows covers the truth in 72.3% of studies, resampling districts in 93.7%. Stretch 2: the six smallest districts (D03, D18, D19, D23, D25, D26) hold 440 of 9,000 responses with mean 6.24 against 6.69 elsewhere; with 40 calls in each and 120 elsewhere, one survey gives a plain mean of 6.45 and a weighted mean of 6.74 (truth 6.67); over 500 surveys the plain mean averages 6.38 and the weighted 6.68.
- 2.4: ratio of medians B to A, interval 0.96 to 1.44 for the lab's sample; coverage of the ratio interval 95.0% over 300 studies. Stretch: coverage of the interval for the difference of means on closed tickets 94.3% over 1,000 studies.

**Day 3**
- 3.1: observed difference in mean satisfaction 0.295; permutation p = 0.031, Welch t = 2.18 with p = 0.029; for the difference of medians the permutation p is 0.038.
- 3.2: the marked sheet is checked against `report_sentences_key.json`; six of eight is the pass mark.
- 3.3: effect 0.295 points (95% interval 0.03 to 0.55), standardised 0.154; the interval excludes zero and includes the threshold of 0.5: "real, not settled". A sample of about 1,170 per group would be needed for the planned interval width.
- 3.4: with no correction the audit flags 4 of the 5 planted districts and 3 that do not differ; Holm flags 3 and 0; Benjamini-Hochberg 4 and 0. When no district differs, 75% of audits flag at least one district without correction and 3% with Holm.

**Day 4**
- 4.1: 60 households; standard deviation 173 litres a day between households, 9.1 for the difference of the two meters, correlation 0.9986. Unpaired: +5.0, standard error 31.6, p = 0.87. Paired: +5.03, standard error 1.17, 95% interval 2.7 to 7.4, p = 0.00007; sign-flip p at most 0.0001 (no flip of 10,000 reached the observed mean). Truth +3.73; an unpaired trial would need about 43,400 households per meter type. Stretch: coverage of the paired interval 95.2% over 500 trials.
- 4.2: utility-wide 150.0 repairs per 1,000 households this year; D18 (700 households) 107 to 126 (+19, +18%), D17 (10,079) 1,451 to 1,530 (+79, +5%). Largest relative changes D13, D18, D24, D07, D04 (median size 1,217 against 1,916). Outside the 95% limits: D08, D18, D25; outside 3 standard errors: none. Standard error of a rate 14.6 per 1,000 at 700 households, 3.9 at 10,079. Expected value of the programme at 148.9 per 1,000: SAR +2.75 per household a year (SAR +219,870 for the network); break-even 136.4; at 60 per 1,000, SAR -16.80.
- 4.3: slope 98.48 litres a day per person (3.0 cubic metres a month), standard error 1.13 by the default formula and 1.40 robust, robust interval 95.7 to 101.2; residual trend 17.0 litres per degree; with temperature in the model 86.19 litres per person and 19.84 per degree, new trend 0.0; correlation of size and temperature 0.38; predicted move 0.619 × 19.84 = 12.3.
- 4.4: 600 repairs surveyed, 341 answered (217 of 300 that missed the standard, 124 of 300 that met it). Plain mean 5.85, weighted by stratum (weights 2.6 and 92.1) 6.88, with the call-back 7.25 (95% interval 7.0 to 7.5); truth 7.25. Over 300 surveys the three estimates miss by -1.38, -0.38 and +0.03 on average. Stretch: 1,168 households pressed the opt-in link, mean 7.20 against 7.25, scores of 1 to 4 11.0% against 5.4%.

## The capstone questions

The data are in `../capstone/data`. Each has one main trap, taught in class on other data.

| | Planted truth | The trap | A sound brief |
|---|---|---|---|
| q1 Meter replacement | Estimated bills per household occur at a rate ratio of 0.638, smart to old meters (observed means 1.199 and 1.806) | The rollout was by district, 8 smart and 12 old: the district is the unit, and households are not independent | Resamples districts; says that districts were not chosen by lot, so other differences between them may be mixed in |
| q2 Conservation message | The message lowers consumption by 18 litres a day; every neighbourhood drifts by its own amount (observed change -24.7 with the message, -5.0 without) | 40 neighbourhoods randomised 20 and 20: the neighbourhood is the unit; the question carries a threshold of 10 litres | Works on neighbourhood means of the change; reports the difference with its interval set against 10 litres |
| q3 Call-back change | Resolution time falls to 0.72 of its earlier median for billing and meter complaints; the four other types do not change | Six types tested at once; the overall ratio (medians 24.15 before, 21.4 after) mixes two real changes with four none; before-and-after is not a designed comparison | Corrects for six comparisons, reports by type, and states that anything else that changed between the periods is mixed in |

## In the defence

Name a resampling unit different from the one the participant used and ask for a prediction before
the run. Rows in place of districts or neighbourhoods: the interval narrows and is too narrow
(lab 2.3). Groups in place of rows, where rows were sampled one by one: the interval widens without
reason and becomes unstable when the groups are few.
