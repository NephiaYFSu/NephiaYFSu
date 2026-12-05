# Recent empirical benchmarks | 2025–2026

**Independent AI-assisted public-report reanalysis and product-growth case study.** Data vintage is the actual observation period, not the publication or repository-upload year. Historical Hillstrom and GA4 examples remain methodological benchmarks, not contemporary market estimates.

## 2026 Wikimedia product experiments

Source: [Wikimedia Account Creation Experiments](https://www.mediawiki.org/wiki/Contributors/Account_Creation_Experiments#Experiment_Report:_DE1.3.7_Post-Publish_Bottom_Sheet_for_Temp_Accounts) and [Revise Tone experiment](https://www.mediawiki.org/wiki/Growth/Revise_Tone#Experiment_Results), accessed 2026-12-05. Wikimedia wiki text is CC BY-SA; this repository extracts numerical observations and links to the source rather than copying the report.

| Experiment | Observation period | Enrolled | Reported relative lift | Endpoint |
|---|---|---:|---:|---|
| Mobile account header | Mar 31–Jun 28, 2026 | 7,922,773 | approx. +25% | Permanent registration |
| Post-edit account prompt | Jul 20–29, 2026 | 5,671 | +87% | Permanent registration |
| Revise Tone | Mar 31–May 14, 2026 | 317,810 | +38.7% | Task completion among task starters |

The pilots span multiple language editions, not measured countries. Do not equate language editions with nationality. The Revise Tone endpoint is conditional on starting a task (post-assignment selection), not an ITT conversion rate. Enrollment is not its task-start denominator. The header report does not disclose exact arm event counts in the cited summary; no Fisher p-value or absolute lift is fabricated.

### Independent post-edit prompt analysis

Control: n=2,830, published rate 1.94%; treatment: n=2,841, published rate 3.66%. The intervention simplified the post-edit registration prompt. Under conventional rounding to two decimal places and assuming these sample sizes are the rate denominators, exactly one integer count per arm is consistent with the displayed rates: 55 and 104. These are **inferred counts**, not verified raw counts.

Using these conditional assumptions:
- Absolute risk difference: +1.717 pp; relative lift +88.36% (publisher reports +87% using its own estimator).
- Newcombe marginal 95% CI: +0.862 to +2.595 pp.
- Two-sided Fisher p=.0001013; exact binomial SRM p=.89436.
- The independent frequentist estimates do not reproduce the publisher's Bayesian credible interval. No independent quality/retention effect is inferred.

Product recommendation: test reducing competing registration CTAs, especially after a meaningful action. Predefine registration and constructive activity/retention guardrails; measure intent-to-treat outcomes. No causal mechanism or cross-company transportability is established.

## 2025 European e-commerce adoption

Sources: [Eurostat Digitalisation 2026](https://ec.europa.eu/eurostat/web/interactive-publications/digitalisation-2026), [2025 edition](https://ec.europa.eu/eurostat/web/interactive-publications/digitalisation-2025), [isoc_ec_ib20](https://ec.europa.eu/eurostat/databrowser/product/page/isoc_ec_ib20). Five selected markets, rounded shares of internet users aged 16–74 buying goods or services online in the preceding 12 months. These are annual survey estimates, not site conversion rates. The selection highlights high and low adoption; it is not representative of the EU.

| Market | 2024 | 2025 | Change (pp) |
|---|---:|---:|---:|
| Ireland | 96 | 95 | -1 |
| Netherlands | 94 | 94 | 0 |
| Denmark | 91 | 91 | 0 |
| Italy | 60 | 62 | +2 |
| Bulgaria | 57 | 57 | 0 |

2025 selected-market range is 38 pp. Italy is 32 pp below the Netherlands. These descriptive differences motivate research on digital trust, payment methods, delivery and accessibility, but cannot identify causes. No sample-level tests are run on survey percentages. Small changes may reflect rounding, sampling or revisions across editions.

## Reproduce

Install the parent toolkit requirements, then run:

```bash
python real-data/recent-2026/analyze_recent.py
```

The two CSV files are manually transcribed published summaries, not customer-level data. The post-edit statistics were independently computed from compatible counts; the committed script implements the same calculation. No external API or private participant records are required. The script itself has not been executed end-to-end in this session. Future updates should use the current Eurostat table and Wikimedia release dates, retaining observation windows and denominator definitions.

[Back to public-data cases](../README.md)
