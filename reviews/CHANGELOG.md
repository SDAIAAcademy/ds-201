# Changes

## 2027.7.0 (2026-12-20)

The course text promises only what the course has. No lab computation, data file, practice question or answer key changed.

- Removed: the supervised entry quiz and exit check, which the course does not contain, from the README, the prerequisites, the pre-work notebook, lab 3.2, the tutor instruction and the notes of days 3 and 4 and the capstone day.
- Changed, marks: the 20% of the removed check is shared between the other two parts. The capstone repository counts 75% (was 60%) and the live defence 25% (was 20%). The points inside the rubric are unchanged.
- Changed, passing: 70% overall and at least 60% on the capstone rubric.
- Changed, assistant policy: off for each day's first core computation and the marking in lab 3.2, and in the live defence.
- Shortened: five lines on two slides of day 4, with the same content.
- Kept: the pre-work notebook with its five self-check questions, and the follow-up task.

## 2027.6.0 (2026-12-20)

Corrections after a check of every figure and statement against the labs. No measured number, lab computation, data file or answer key changed.

- Corrected, day 4: the report of `report-says` and lab 4.2 says "one of the largest rises", since D13 rose a little more than D18 in relative terms; the notes of `square-root` say that the two highest rates belong to two of the five districts of 700 households; the limit in `brief-paragraph`, lab 4.4 and its stored paragraph says that the call-back reached 80 of the 259 non-respondents (nobody who was called back refused), so their part of the estimate rests on few households. The check line of lab 4.4, step 2, says "about a point" (6.88 against 5.85).
- Corrected, day 3: the last column of `count-discoveries` and of the table of lab 3.4 is the average false share per audit, and the sentence about Benjamini-Hochberg says so. In lab 3.4, step 5, the planted district that cannot be told apart is D16, not the smallest one.
- Corrected, labs of days 1 and 2: the 1,450-hour ticket of lab 1.3 is one more ticket, not one of the twelve on file; the sample of lab 1.4 holds one late-entry ticket; checkpoint 3 of lab 2.2 says "almost never right", since the interval for the maximum was right in 1.3% of studies.
- Corrected, documents: the answer key names `survey.csv` for the district effect of lab 2.3; the README's LO5 is the one of `course.json`.
- Changed, checkpoints: `check-sampling-distribution` says that the true mean held all year, and `check-correction` that a missed station is retested next month, so that only the key fits. Keys and positions unchanged.

## 2027.5.0 (2026-12-20)

Speaker notes only: five questions now come before their answers are on screen, or with the number they need. No slide text, lab, data or answer key changed.

- Changed, day 2: `one-sample-only` names the idea that the section slide has already given and asks when 150 tickets would be a poor stand-in; the notes of `lab-2-2` ask why 200 tickets cover worse than 40, since `coverage-results` has shown the counts of step 4.
- Changed, day 4: `unpaired-hides` asks what could hide 5 litres; `expected-value` gives the rate before asking for the value; `held-fixed` asks which slope answers the utility-wide question, since the scheme's answer is on screen from the start.

## 2027.4.0 (2026-12-16)

Teaching standard of 15 Dec 2026: the course stands alone, every term is introduced before it is used, and slides reveal in speaking order.

- Added: the course map (`course-map`) and an opening refresher (`course-assumes`: standard deviation, histogram, seed) after the agenda of day 1; a recap callout of the least-squares line on `day4#planning-question`.
- Changed: each of the 60 terms of the course is introduced once with `<dfn>`, where the room first meets it, and `course.json` lists them in `"terms"`. Uses before the definition were reworded, for example "Skewed to the right" on `three-distributions`, "resampling" on day 1, "p-value" on `day2#next`, "effect size" on `five-misreadings`, "power" on `p-is-not-prob-null`, "estimand" on `forking-paths`, and pairing, confounder and non-response on `day3#next`.
- Changed: predict slides have a neutral heading and the result as a reveal (`bigger-sample`, `coverage-results`, `unit-coverage`, `p-is-not-prob-null`, `false-alarms-expected`, `unpaired-hides`, `slope-moved`, `what-weighting-cannot`, `precision-reweighted`). Breadcrumbs that named a term early or gave an answer away were renamed (`null-distribution`, `forking-paths`, `unpaired-hides`, `expected-value`, `what-weighting-cannot`, `precision-reweighted`).
- Changed: content slides reveal step by step and their speaker notes follow the presses; kickers name the idea instead of the lab step, and lab references moved to the notes.
- Changed: pointers to other courses left the slides: the FN-103 card of `se-is-a-spread` and the DS-302 callout of `which-correction` are in the notes, and lab 4.3 no longer names FN-103 (one markdown line in `labs/_src/D4_3_residuals_confounding.py` and both notebooks).
- Changed, term order outside the slides: lab 1.2 glosses the median in its stretch, labs 1.3 and 2.1 no longer name the bootstrap and coverage before they are taught (one markdown line each, source and both notebooks); eight wordings in seven practice questions (`q-sampling-03`, `q-permutation-01`, `q-permutation-03`, `q-pvalue-01`, `q-pvalue-02`, `q-describe-04`, `q-coverage-04`) avoid terms of a later session, keys unchanged; one explanation of `check-correction` no longer names forking paths.
- Review: six standard terms that checkpoints, practice questions or labs use now have a home on a slide: outlier (`one-open-ticket`), bias, the average estimate minus the truth (`design-weights`), null distribution (`null-distribution`), multiple comparisons (`false-alarms-expected`), paired design (`when-to-pair`) and regression (`planning-question`). Headings that stated what the presses reveal are neutral (`one-open-ticket`, `width-not-centre`, `b-is-not-n`, `design-weights`, `ratio-coverage`, `test-says-little`, `pairing-bought`, `held-fixed`). On `which-summary`, `find-the-unit`, `which-correction` and `when-to-pair` the questions show first and only the answers reveal; on `residuals-are-evidence` the patterns show first. The standard deviation line of `course-assumes` reads unambiguously; correlation on `confounding` says what it measures; three checkpoint distractors say "a bell-shaped curve", "in one direction only" and "the interval is narrow" instead of terms the course does not teach (keys unchanged). Speaker notes no longer give away the coverage counts before `coverage-results`, and the notes of `managers-ask-gaps` follow its presses.
- Kept: slide ids, `data-lo`, checkpoint keys, measured numbers and the keys of every practice question; every teaching day stays at most 2,600 words on screen.

## 2027.3.0 (2026-12-15)

Catalog alignment: Day 4 teaches comparisons that the rest of the track does not, and regression is cut to one session.

- Changed: Day 4 is now "Fair comparisons". Session 1 "Paired designs and the paired t-test" (new lab 4.1, two meters on one pipe: Welch against paired t-test and a sign-flip test, checked against the population). Session 2 "Relative change and small groups" (new lab 4.2: absolute and relative change, the expected value of a pressure-management programme, a funnel whose limits narrow with the square root of the size). Session 4 "Non-response and self-selection" (new lab 4.4: a stratified satisfaction survey weighted for non-response, a call-back, an opt-in link, then the brief's paragraph and the capstone choice).
- Changed: session 3 "Residuals and confounding" is the one regression session. It starts from the least-squares line of FN-103 and adds the slope in units with a robust interval (lab 4.3 gains step 1).
- Removed: Day 4 sessions "A line through 2,000 households" and "An interval for the slope" with labs `D4_1_fit_line` and `D4_2_slope_interval`; lab `D4_4_brief_paragraph`. The pairs bootstrap, the intercept and the coverage count of a slope go with them.
- Removed: regression to the mean, `worst-five-recover`, `extremes-need-a-control` and stretch 2 of lab 3.4, now taught in DS-205; `small-districts-funnel` (day 3), whose idea moves to day 4, session 2. Part 2 of `labs/_tools/weights_and_extremes.py` is removed.
- Changed: LO5 now covers paired readings, absolute and relative change with expected value, a confounded slope and a survey weighted for non-response. The capstone criterion "Regression and limits" becomes "Comparison and limits" (same weight).
- Added: `water.py` builds the meter trial, last year's repairs, satisfaction scores, the follow-up survey and the opt-in ratings; `labs/_tools/day4_figures.py` computes the numbers and the funnel figure on the new slides.
- Added: 20 exam-style practice questions, one or more per session, with two "choose two" items. Removed `q-line-02`, `q-slope-se-01`, `q-slope-se-03`, `q-brief-02` and `q-extremes-01` with their slides; retargeted seven questions to the new slides.
- Tightened: every teaching day is now at most 2,600 words on screen; checkpoints, cards and bullets were shortened on days 1 to 3.
- Fixed: notebooks of labs 2.2 and 2.4 regenerated from their sources, which had changed since the notebooks were written.
- Changed: the case organisation is described rather than named (a regional water utility); the lab helper module is now `labs/water.py` and the tutor instruction has no name.
- Review: `q-weights-02` now asks how to bootstrap the stratified sample (resample within each group, keep the weights) instead of repeating `q-weights-01`; the pointers to designed comparisons name DS-205, Designing and Reading Experiments, the next course on the path; the notes of `precision-reweighted` separate the flag's true rates from the test-set estimates; days 1 and 2 trimmed to 2,600 words.

## 2027.2.0 (2026-11-24)

- Added: oversampling a rare group and restoring the population mean with design weights, `oversample-rare-group` and `design-weights` (day 2, session 3); stretch 2 of lab 2.3 oversamples the six smallest districts of the survey and weights them back.
- Added: regression to the mean when the most extreme districts are singled out, and the comparison by lot that removes it, `worst-five-recover` and `extremes-need-a-control` (day 3, session 4); stretch 2 of lab 3.4 audits the five slowest districts again with nothing changed.
- Added: precision and prevalence of a flag checked on a test set drawn by class, corrected for the population mix, `balanced-test-precision` and `precision-reweighted` (day 4, session 4).
- Added: three practice questions, `q-weights-01`, `q-extremes-01` and `q-precision-01`.
- Added: `labs/_tools/weights_and_extremes.py`, which computes every number on the new slides.
- Tightened: `rows-not-independent` (day 2), `forking-paths` (day 3) and `question-to-estimand` (day 4) lose one line each to keep the sessions at their length.
