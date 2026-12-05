# Public-data validation: from synthetic experiments to real user behavior

Two empirical cases complement the synthetic toolkit. The committed data consist of attributed published aggregate observations, **not** regenerated customer rows. The raw download and BigQuery path are provided but were not executed here due to restricted network access and absent BigQuery credentials.

## Recent data: 2025–2026

[Recent empirical benchmarks](recent-2026/README.md) is the preferred entry point for contemporary market adoption and product-growth experiments. The historical examples below remain reproducibility benchmarks rather than estimates of current consumer behavior.

## 1. Hillstrom: randomized email campaign (2008)

[Original challenge and customer data](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html). A retailer randomized 64,000 past customers approximately equally to no email, men's merchandise email, or women's merchandise email; outcomes were tracked for two weeks. Geography is ZIP classification, not country. Public availability is not a blanket open-source license: no customer-level records are redistributed.

The exact arm counts are transcribed from the [publisher's 2026 retrospective](https://blog.minethatdata.com/2026/), an AI-assisted published summary, and independently corroborated by the [public benchmark analysis](https://github.com/ccf225/hillstrom-experiment). We independently recalculate Fisher tests, Newcombe risk-difference intervals and Holm adjustments from these counts. No person-level analysis is claimed.

| Arm | Customers | Buyers | Purchase rate | Lift vs control (pp) | 95% CI (pp) | Holm p |
|---|---:|---:|---:|---:|---:|---:|
| No email | 21,306 | 122 | 0.573% | — | — | — |
| Women's email | 21,387 | 189 | 0.884% | +0.311 | [0.150, 0.475] | 0.000165 |
| Men's email | 21,307 | 267 | 1.253% | +0.681 | [0.501, 0.864] | 2.33e-13 |

Equal-third allocation check: chi-square(2)=0.203, p=0.904. Relative lifts are 54.3% and 118.8%, respectively; absolute gains are around 31 and 68 additional buyers per 10,000 assigned customers, estimated from the risk differences. The intervals are marginal, while p-values are corrected across the two treatment-control contrasts. The men's email has a larger point estimate; a direct contrast is needed to formally compare emails. No margin, email cost, unsubscribe or long-run outcome is available in these aggregates. Do not equate conversion lift with profit or transport it to contemporary markets.

## 2. GA4: international cart behavior (January 2021)

[Google's public obfuscated e-commerce data](https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset) spans November 2020 through January 2021. The committed three-market summary is a third-party published query result for **January 2021 only**, from [RTB Strategic Analytics](https://www.rtbanalytics.fr/en/blog/ecommerce-funnel-checkout/drop-off-by-step-wandered). It is observational, not randomized. The original source reports rates rounded to one decimal; we preserve them instead of inventing exact numerators.

| Market | Cart sessions | Continued to checkout | Continued gap vs US |
|---|---:|---:|---:|
| Canada | 345 | 37.7% | +3.2 pp |
| United States | 2,042 | 34.5% | Reference |
| India | 358 | 28.8% | -5.7 pp |

The three selected markets total 2,745 cart sessions. They do not represent all markets. India has a higher observed leaving share (30.7% vs US 25.4%). This motivates checking shipping clarity, payment availability, and localization; none is established as the cause. No statistical significance or national preference is inferred from rounded aggregate percentages or nonrandomized sessions. Continued means a checkout event in the same cart session, not a confirmed purchase.

The new SQL query independently defines a full-period, country-by-device session table; it intentionally measures event co-occurrence, not ordered paths, and its results will not exactly match the January published summary. Use this query as a reproducible extraction for observed purchase conversion.

## Run

From the parent toolkit directory, install requirements first, then:

```bash
python real-data/analyze_public.py --out outputs_public
```

To import the original Hillstrom CSV yourself, download from the original challenge link (check the publisher's terms), keep it outside version control, and run:

```bash
python real-data/analyze_public.py --hillstrom private_data/hillstrom.csv --out outputs_customer
```

The importer verifies the documented 64,000 rows, allowed arms, binary outcomes, nonnegative spend, and records the input SHA-256; it cannot establish unique customer IDs because the public schema lacks them. The original-CSV mode also exports visits and spend per assigned customer. For GA4, use BigQuery in US location, check bytes billed before running, execute ga4_country_funnel.sql and export aggregate results. No credentials or raw event exports are committed. The SQL has been authored for the documented schema, not executed against BigQuery here.

## SDT expansion

The [Confidence Database](https://osf.io/s46pr/) contains public human behavioral datasets with stimulus, response and confidence fields. Select a yes/no task with explicit ground truth, verify its specific license and coding in its README, and map to the parent toolkit's participant_id, variant, signal, response, score schema. Do not assign arbitrary experimental variants or infer signal status from correctness alone. No empirical SDT results are claimed yet; the existing SDT simulation remains separate.

[Back to toolkit](../README.md)
