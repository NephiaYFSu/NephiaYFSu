# Public-data validation: from synthetic experiments to real user behavior

Two empirical cases complement the synthetic toolkit. The analysis uses published aggregate observations, with an optional original-customer-CSV importer and a BigQuery extraction template for future source-data work.

## Recent data: 2025–2026

[Recent empirical benchmarks](recent-2026/README.md) covers contemporary market adoption and product-growth experiments. The historical examples below serve as reproducibility benchmarks.

## 1. Hillstrom: randomized email campaign (2008)

[Original challenge and customer data](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html). A retailer randomized 64,000 past customers approximately equally to a control group, men's merchandise email, or women's merchandise email; outcomes were tracked for two weeks. Geography uses ZIP classification. The analysis shares aggregate counts under the applicable source terms.

Arm counts are transcribed from the [publisher's 2026 retrospective](https://blog.minethatdata.com/2026/) and cross-checked against the [public benchmark analysis](https://github.com/ccf225/hillstrom-experiment). Fisher tests, Newcombe risk-difference intervals and Holm adjustments are recalculated from those published counts.

| Arm | Customers | Buyers | Purchase rate | Lift vs control (pp) | 95% CI (pp) | Holm p |
|---|---:|---:|---:|---:|---:|---:|
| No email | 21,306 | 122 | 0.573% | — | — | — |
| Women's email | 21,387 | 189 | 0.884% | +0.311 | [0.150, 0.475] | 0.000165 |
| Men's email | 21,307 | 267 | 1.253% | +0.681 | [0.501, 0.864] | 2.33e-13 |

Equal-third allocation check: chi-square(2)=0.203, p=0.904. Relative lifts are 54.3% and 118.8%, respectively; absolute gains are around 31 and 68 additional buyers per 10,000 assigned customers, estimated from risk differences. Intervals are marginal; p-values are corrected across two treatment-control contrasts. The men's email has a larger point estimate; a direct contrast is needed to compare emails formally. Profitability and long-term impact would require margin, email cost, unsubscribe and retention data.

## 2. GA4: international cart behavior (January 2021)

[Google's public obfuscated e-commerce data](https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset) spans November 2020 through January 2021. The three-market summary uses a published observational query result for **January 2021 only**, from [RTB Strategic Analytics](https://www.rtbanalytics.fr/en/blog/ecommerce-funnel-checkout/drop-off-by-step-wandered). Rates retain the source's one-decimal precision.

| Market | Cart sessions | Continued to checkout | Continued gap vs US |
|---|---:|---:|---:|
| Canada | 345 | 37.7% | +3.2 pp |
| United States | 2,042 | 34.5% | Reference |
| India | 358 | 28.8% | -5.7 pp |

The three selected markets total 2,745 cart sessions. India has a higher observed leaving share (30.7% vs US 25.4%), motivating follow-up on shipping clarity, payment availability and localization. These descriptive comparisons use rounded published percentages. Continued is defined as a checkout event in the same cart session.

The accompanying SQL template defines a full-period country-by-device session table and measures event co-occurrence. It supports future extraction of observed purchase conversion; the published summary above covers January only.

## Run

From the parent toolkit directory, install requirements first, then:

```bash
python real-data/analyze_public.py --out outputs_public
```

To import the original Hillstrom CSV yourself, download from the original challenge link (check the publisher's terms), keep it outside version control, and run:

```bash
python real-data/analyze_public.py --hillstrom private_data/hillstrom.csv --out outputs_customer
```

The importer verifies the documented 64,000 rows, allowed arms, binary outcomes, nonnegative spend, and records the input SHA-256. The public schema supports row-level validation; unique customer verification requires an identifier. The original-CSV mode also exports visits and spend per assigned customer. For GA4, use BigQuery in US location, check bytes billed, execute ga4_country_funnel.sql and export aggregate results. The query is a prepared extraction template.

## SDT expansion

The [Confidence Database](https://osf.io/s46pr/) contains public human behavioral datasets with stimulus, response and confidence fields. For a future empirical SDT analysis, select a yes/no task with explicit ground truth, verify its specific license and coding in its README, and map to the parent toolkit's participant_id, variant, signal, response, score schema. The existing SDT results use the separate simulation.

[Back to toolkit](../README.md)
