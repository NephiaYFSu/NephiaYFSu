# Global User Analytics & Behavioral Experimentation Toolkit

**Reusable Python toolkit | Growth analytics · Experimentation · Behavioral science · UX research**

An independent, AI-assisted portfolio toolkit for translating user behavior into measurable product decisions across international markets. Designed to be reused with real, authorized user-level data, not tied to any one platform. All demonstration market parameters, users and psychophysical trials are synthetic; no national or company performance is inferred.

## Recent empirical benchmarks (2025–2026)

[**Contemporary product growth and market adoption**](real-data/recent-2026/README.md): 2026 Wikimedia registration experiments and 2025 Eurostat online-shopping adoption. Includes attributed aggregate CSVs and reproducible independent analysis of a 5,671-subject registration experiment, with inferred event counts explicitly marked. Historical benchmarks remain separate.

## Real public-data case studies

[**Public-data validation and international cart analysis**](real-data/README.md)

- Hillstrom randomized field experiment: 64,000 customers, three treatment arms; independently recalculated purchase lift, Newcombe confidence intervals, Holm-adjusted Fisher tests and SRM from attributed published counts.
- Google Merchandise Store GA4: 2,745 cart sessions across three countries, using published January 2021 aggregate rates; descriptive checkout gaps only.
- Original-customer CSV importer, source documentation, reusable BigQuery SQL for country/device conversion metrics, and aggregate analysis tests.
- Raw customer CSV and BigQuery events have **not** been downloaded or queried in the current environment. No simulated row is presented as observed data.

## What it does

| Module | Methods | Decision question |
|---|---|---|
| Cross-market funnel | User-level denominators; cumulative and conditional conversion; Wilson intervals | Where do users drop off? |
| A/B evaluation | Fixed-horizon intention-to-treat; absolute lift in percentage points; relative lift; Fisher exact test; Newcombe confidence interval | Did the randomized change improve purchase conversion? |
| Experiment integrity | Exact binomial sample-ratio mismatch (SRM), pooled and by country; quality hold; input validation | Can we trust the allocation and the event data? |
| Market comparison | Common country weights; Holm-adjusted exploratory country tests | Is the overall lift sensitive to country composition? |
| Experiment planning | Approximate equal-arm sample size; configurable baseline, MDE, power and alpha | How many users are needed? |
| Signal detection | Hit/miss/false-alarm/correct-rejection counts; d-prime; criterion; AUC; loglinear correction; participant bootstrap | Is a design improving discrimination or merely shifting response bias? |

## Quick start

```bash
python -m venv .venv
# Activate your environment, then:
pip install -r requirements.txt
python -m unittest -v
python toolkit.py --n 2000 --seed 42 --out outputs_demo
```

With a fresh output directory and your own authorized data:

```bash
python toolkit.py --users private_data/users.csv --trials private_data/trials.csv --out outputs_project
```

If either input is omitted, that component is simulated. The run summary identifies the provenance of each component. Use a new output directory for each run to avoid mixing old and new artifacts. No real participant-level SDT export is written by default. Keep raw data private.

## Data contracts

### User-level CSV

One row per assigned user in a single fixed-horizon experiment; keep all assigned users in the analysis, including those who never engage. Required columns:

| Column | Meaning |
|---|---|
| user_id | Unique pseudonymous randomized-unit identifier |
| country | Comparable market code; ALL is reserved |
| variant | A (control) or B (treatment) |
| clicked | 0/1 |
| cart | 0/1, must imply click |
| converted | 0/1, must imply cart |

Example: a user assigned to B who clicks but never adds to cart has clicked=1, cart=0, converted=0. Define a consistent eligibility and follow-up window before export. Missing telemetry is not a zero outcome unless the data collection process justifies that interpretation. This template assumes a strictly nested click-cart-purchase journey; adapt the stages to products with alternative paths. For event-level source data, first aggregate to the randomized unit without dropping non-converters.

### SDT trial CSV

One row per trial. Required: participant_id, variant (A/B), signal (0/1 ground truth), response (0/1 yes/no decision). Optional: score (continuous confidence/evidence where higher means signal). Each participant must have both signal and noise trials and belong to one arm only. Do not equate conversion with detection; SDT requires independently defined ground truth. Suitable examples: identifying an authentic certification label, recognizing a target icon or distinguishing correct and incorrect warnings. The design is independent arms, not a paired or repeated-condition analysis.

## Reuse as a Python library

```python
from toolkit import simulate_users, funnel, ab_test, standardized_lift, required_n
from toolkit import simulate_sdt, sdt, sdt_contrast

# (P(click), P(cart|click), P(purchase|cart), B-A absolute click delta)
markets = {"NL": (.35, .50, .40, .04), "US": (.40, .55, .42, .05)}
users = simulate_users(n=5000, seed=7, markets=markets, allocation=.5)
print(funnel(users))
print(ab_test(users))
print(standardized_lift(users, weights={"NL": .4, "US": .6}))
print(required_n(baseline=.10, absolute_delta=.02, power=.8))
print(sdt_contrast(sdt(simulate_sdt())))
```

The example generates sequential Bernoulli outcomes with fixed country-specific transition probabilities; it does not fit or estimate these probabilities from national data. The B intervention changes click probability only. Default randomization is independent Bernoulli assignment within each country, not forced equal counts. A zero-delta market can be configured for A/A checks. The planning function uses Cohen's h / normal approximation and equal arms; it is not exact Fisher-test power.

## Reproduced synthetic demonstration (seed 42)

10,000 users: 2,000 per country (CN, DE, GB, NL, US). 5,040 assigned to A and 4,960 to B.

| Market | A purchase rate | B purchase rate | B-A (pp) |
|---|---:|---:|---:|
| Overall | 7.90% | 8.61% | +0.71 |
| CN | 9.69% | 9.50% | -0.19 |
| DE | 5.46% | 7.65% | +2.19 |
| GB | 7.58% | 8.52% | +0.93 |
| NL | 7.76% | 7.94% | +0.17 |
| US | 8.95% | 9.47% | +0.52 |

Overall 95% Newcombe CI: -0.37 to +1.79 pp; Fisher p=.203. Standardized lift using a common equal-country mix: +0.725 pp. Pooled SRM p=.430; no SRM flags at .001, including country checks. No country comparison is significant after Holm adjustment. Germany's unadjusted Newcombe interval and Fisher test can disagree because they are different inferential procedures; the intervals are not Holm-adjusted. This run does **not** justify a launch claim. A nonsignificant outcome does not establish equivalence. Country comparisons are exploratory, not a formal interaction test or evidence of cultural differences.

For 10% baseline purchase conversion, 2 pp MDE, 80% power, two-sided alpha .05: approximately 3,835 users per arm (equal allocation).

### SDT demonstration

80 independent synthetic participants (40 per arm), 80 trials each, 6,400 trials. Signal/noise evidence follows equal-variance Gaussian distributions with participant variability. Simulated nominal d-prime: 1.0 versus 1.5; criterion: .2 versus 0.

| Metric | A mean | B mean | Difference | Bootstrap 95% CI |
|---|---:|---:|---:|---:|
| d-prime | .981 | 1.448 | +.467 | [.329, .600] |
| Criterion | .208 | .051 | -.157 | [-.239, -.074] |
| AUC | .758 | .844 | +.087 | [.062, .114] |

Sensitivity and response bias both changed in this simulation. The estimates recover the imposed qualitative pattern, not a measured UX intervention effect. Rates use the loglinear correction: (count + .5)/(class count + 1), including non-extreme rates. d-prime = z(hit rate) - z(false-alarm rate); criterion c = -(z(hit rate) + z(false-alarm rate))/2. AUC is computed from optional continuous scores, not from a single binary operating point. The contrast resamples participants, not individual trials. The pooled ROC CSV is descriptive and may reflect participant score calibration differences. The default 95% bootstrap intervals are marginal, not multiplicity adjusted.

## Outputs

- funnel.csv: country × variant × stage; denominators, event counts, cumulative and conditional rates, Wilson intervals for cumulative rates.
- ab_results.csv: pooled/country results, lift, CI, Fisher p, country Holm p, SRM flags and global quality-hold flag.
- sdt_contrast.csv: participant-weighted mean contrasts with bootstrap intervals.
- sdt_participants.csv: synthetic participant metrics only.
- roc_descriptive.csv: pooled variant ROC points when scores are present.
- run_summary.txt: provenance, standardized lift, SRM flag and planning example.

## Guardrails and future extensions

- Predefine the primary endpoint, allocation, time window and decision threshold. A flagged SRM requires diagnosis before interpretation; a passed check is not proof of data integrity.
- Fixed-horizon inference only; not sequential monitoring, clustered assignment, CUPED, observational causal inference, or formal treatment × country interaction. Country comparisons can be underpowered. Standardized lift is descriptive, not an adjusted causal estimate with a confidence interval.
- Real international comparisons require comparable event definitions, consent, attribution, device/channel mix, follow-up, and sampling frames. Report denominators and absolute as well as relative changes. No country-specific stereotype or real-world market ranking is implied.
- AUC, d-prime and criterion serve different purposes. Unequal-variance or paired SDT designs require separate models. Treat the three SDT intervals as exploratory unless the primary metric and multiplicity plan were specified.
- Do not feed RedNote saves/likes into this as purchase conversion: no verified exposure/transaction denominator exists in that dataset. The existing cruelty-free study measures hypothetical paired choices; do not treat it as an independent-arm experiment.

## Validation and method references

11 local unit tests passed (Python environment: NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, statsmodels 0.14.6, scikit-learn 1.8.0). Run the tests again in your own environment. The requirements specify compatible ranges, not a fully locked environment.

Original implementation using public statistical-library APIs; no third-party repository code copied verbatim.

- [statsmodels proportion methods](https://www.statsmodels.org/stable/stats.html)
- [Newcombe two-proportion confidence intervals API](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.confint_proportions_2indep.html)
- [Microsoft Research: Diagnosing Sample Ratio Mismatch in Online Controlled Experiments](https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/)
- Hautus (1995), Corrections for extreme proportions and their biasing effects on estimated values of d-prime, Behavior Research Methods, Instruments, & Computers, 27, 46–51. [doi:10.3758/BF03203619](https://doi.org/10.3758/BF03203619).
- [scikit-learn ROC AUC documentation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html)

[Back to portfolio](../../README.md)


## Executed empirical analysis: 2026 China content growth & US retail

[Actual-data analysis and reproducible code](real-data/empirical-2026/README.md): 8,107 RedNote notes published in 2026 (author-clustered regression), US Census sector-quarter series through 2026Q3, and a separate historical Online Retail II benchmark (1,067,371 transaction lines scanned). Aggregate outputs only; no real user identifiers or fabricated conversions.


## China live-stream feedback & global digital inclusion

[Executed 2026 empirical analysis](real-data/digital-growth-2026/README.md): 25,403 KuaiLive-M3 questionnaire records matched to author profiles, user-disjoint logistic-regression evaluation (ROC-AUC 0.565), 12-market Global Findex 2024 comparison, China demographic adoption gaps, and CNNIC 2025 market context. Reproducible Python and aggregate CSVs; no raw identifiers or unobserved conversion claims.
