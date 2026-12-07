# Recent empirical benchmarks | 2025–2026

**Independent public-report reanalysis and product-growth case study.** Data vintage follows the observation period. Historical Hillstrom and GA4 examples serve as methodological benchmarks.

## 2026 Wikimedia product experiments

Source: [Wikimedia Account Creation Experiments](https://www.mediawiki.org/wiki/Contributors/Account_Creation_Experiments#Experiment_Report:_DE1.3.7_Post-Publish_Bottom_Sheet_for_Temp_Accounts) and [Revise Tone experiment](https://www.mediawiki.org/wiki/Growth/Revise_Tone#Experiment_Results), accessed 2026-12-05. Wikimedia wiki text is CC BY-SA; numerical observations are summarized with source links.

| Experiment | Observation period | Enrolled | Reported relative lift | Endpoint |
|---|---|---:|---:|---|
| Mobile account header | Mar 31–Jun 28, 2026 | 7,922,773 | approx. +25% | Permanent registration |
| Post-edit account prompt | Jul 20–29, 2026 | 5,671 | +87% | Permanent registration |
| Revise Tone | Mar 31–May 14, 2026 | 317,810 | +38.7% | Task completion among task starters |

The pilots span multiple language editions. The Revise Tone endpoint is conditional on starting a task (post-assignment selection), while the header summary provides enrollment and published rates. Exact arm event counts would be needed for Fisher tests and absolute-lift reconstruction.

### Independent post-edit prompt analysis

Control: n=2,830, published rate 1.94%; treatment: n=2,841, published rate 3.66%. The intervention simplified the post-edit registration prompt. Under conventional rounding to two decimal places and assuming these sample sizes are the rate denominators, the unique compatible integer counts are **55 and 104 (inferred from rounded rates)**.

Using these conditional assumptions:
- Absolute risk difference: +1.717 pp; relative lift +88.36% (publisher reports +87% using its own estimator).
- Newcombe marginal 95% CI: +0.862 to +2.595 pp.
- Two-sided Fisher p=.0001013; exact binomial SRM p=.89436.
- The independent frequentist estimates complement the publisher's Bayesian credible interval. Quality and retention remain useful follow-up outcomes.

Product recommendation: test reducing competing registration CTAs, especially after a meaningful action. Predefine registration and constructive activity/retention guardrails; measure intent-to-treat outcomes in the target product context.

## 2025 European e-commerce adoption

Sources: [Eurostat Digitalisation 2026](https://ec.europa.eu/eurostat/web/interactive-publications/digitalisation-2026), [2025 edition](https://ec.europa.eu/eurostat/web/interactive-publications/digitalisation-2025), [isoc_ec_ib20](https://ec.europa.eu/eurostat/databrowser/product/page/isoc_ec_ib20). Five selected markets, rounded shares of internet users aged 16–74 buying goods or services online in the preceding 12 months. These annual survey estimates highlight markets with high and low adoption.

| Market | 2024 | 2025 | Change (pp) |
|---|---:|---:|---:|
| Ireland | 96 | 95 | -1 |
| Netherlands | 94 | 94 | 0 |
| Denmark | 91 | 91 | 0 |
| Italy | 60 | 62 | +2 |
| Bulgaria | 57 | 57 | 0 |

2025 selected-market range is 38 pp. Italy is 32 pp below the Netherlands. These descriptive differences motivate research on digital trust, payment methods, delivery and accessibility. Small changes may reflect rounding, sampling or revisions across editions.

## Reproduce

Install the parent toolkit requirements, then run:

```bash
python real-data/recent-2026/analyze_recent.py
```

The two CSV files contain manually transcribed published summaries. Post-edit statistics were independently computed from compatible counts; the accompanying script implements the calculation for reproducibility. Future updates should use the current Eurostat table and Wikimedia release dates, retaining observation windows and denominator definitions.

[Back to public-data cases](../README.md)
