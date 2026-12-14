# China content growth & US retail digitalisation | 2026 empirical analysis

## Who should receive a win-back offer?

**Mechanism.** Frequent replenishment can look like marketing responsiveness. Separate expected organic demand from the incremental response to contact.

### Data and method

[Audit](../../../../results/retail_audit.csv) · [SQL](../../../../lab/retail.sql) · [Monthly cohorts](../../../../results/monthly.csv) · [Intervals](../../../../results/baskets.csv) · [Affinity](../../../../results/affinity.csv)

The original workbook scan and all seven audit totals replicate. Keep 805,549 positive identifiable lines before restricting to five-digit merchandise codes with optional letters and dropping exact duplicate lines. Repeated identical lines could be legitimate. Credits, cancellations and nonpositive prices are excluded. Gross purchases omit returns. Cohorts start with first observed invoice, omit the last partial month and report active share of the original cohort for observed months. SQLite and pandas retention agree. Basket lift screens the 100 most common items with at least 100 joint invoices. Validate bundle relevance prospectively.

### Results and decisions

[Temporal benchmark](../../../../results/repurchase.csv) · [RFM](../../../../results/rfm.csv) · [Budget scenarios](../../../../results/allocation.csv) · [Run](../../../../RESEARCH.md)

Use 180 days before each cutoff and 90 days from cutoff inclusive, end exclusive. Train on 2010-12-01, validate on 2011-04-01 and test on 2011-09-01. Returning customers may reappear. Features are log-transformed recency, invoice frequency, spend and units. No ID or future gross enters the model.

* On 2,768 test customers logistic ROC-AUC .727 beats recency .657 and forest .708. Excluding customers with at least 1,000 observed units reduces logistic AUC to .674. This threshold screens bulk demand, without establishing wholesale identity.
* Validation prevalence .439 shifts to .607. Recheck calibration before budgeting. Recency uses exp(−days/60) as a ranking score. A logistic cutoff of .4 reaches 1,053 validation customers at .718 precision, .522 recall and 1.64× lift. Even rescuing 5% of otherwise inactive recipients at £12 contribution and £.20 per contact gives −£32.40 in this scenario.
* The four-quarter CLV scenario applies a 30% margin to prior basket value times predicted repeat probability, one order per active quarter, 80% quarterly persistence and 2% discount per quarter. These assumptions need margin and churn data.

### Experiment

Reserve bulk accounts for sales review. Among eligible dormant customers beyond 90 days, randomize equally to holdout, replenishment reminder or capped incentive within spend bands. Limit contacts to one, respect opt-outs and exclude open disputes. Evaluate 90-day contribution per assigned customer after credits and contact costs. Expand only if a positive lower bound clears campaign overhead without increasing complaints. Compare to single-purchase customers as a prespecified segment.

**中文摘要**　复购倾向和召回增量须分开。测试期逻辑回归优于森林，但高复购分数并不保证触达盈利。建议先在沉默客群设置随机保留组。


Independent reanalysis of supplied source datasets, with reproducible scripts and aggregate results. Each dataset is analyzed according to its own unit of observation and outcome.

## China: RedNote content growth

Source: [FreshCrawl/rednote-xiaohongshu-notes](https://huggingface.co/datasets/FreshCrawl/rednote-xiaohongshu-notes), CSV snapshot through 2026-09-03. 10,427 unique notes, 21 fields, four excluded for incomplete note type/date/author information. Restricting to 2026 publication dates leaves 8,107 notes from 7,096 observed authors; 1,162 video notes, 817 missing IP-location labels. The sample uses keyword selection, and outputs are aggregated.

| Vertical | Notes | Median likes | Median saves |
|---|---:|---:|---:|
| Beauty | 1419 | 497 | 217 |
| Career | 482 | 629 | 373.5 |
| Fashion | 1099 | 634 | 241 |
| Fitness | 971 | 849 | 214 |
| Food | 1396 | 991 | 663 |
| Home | 870 | 457.5 | 278.5 |
| Parenting | 756 | 317 | 215.5 |
| Travel | 1114 | 553 | 361 |

### Adjusted format associations

OLS of log(1 + count) on video indicator, log(1 + days since publication), log(1 + text length), tag count and vertical fixed effects. Cluster-robust standard errors by observed author; Holm adjustment across four outcomes. Actual model execution completed on the supplied data.

| Outcome | Video coefficient | 95% CI | exp(beta) | R² |
|---|---:|---:|---:|---:|
| Likes | 1.620 | [1.463, 1.776] | 5.05 | .259 |
| Saves | 1.744 | [1.579, 1.909] | 5.72 | .243 |
| Comments | .656 | [.529, .783] | 1.93 | .160 |
| Shares | 1.230 | [1.079, 1.380] | 3.42 | .285 |

All four Holm-adjusted p-values < .001. Exponentiated coefficients compare adjusted geometric counts-plus-one. Exposure, creator follower count, search selection, distribution algorithms, content quality and other omitted variables can confound these associations. Cluster-robust intervals address within-author dependence; selection bias remains a research-design consideration. IP location refers to the displayed location field. Location summaries suppress groups with fewer than 100 notes.

Food videos (n=272) have median 2,851 saves versus 447.5 for nonvideo (n=1,124), whereas career videos have median 228 versus 399 for nonvideo, based on 19 career videos. A future randomized format-by-category experiment could measure impressions and verified outcomes.

## US: retail e-commerce trends

Source: [US Census Bureau Quarterly Retail E-Commerce Sales, 2026 Q3](https://www.census.gov/retail/ecommerce.html), release 2026-11-19, original workbooks and explanatory PDF. The unadjusted supplemental series covers 2018Q1–2026Q3 (35 quarters × six rows including the overall total). Latest total and e-commerce sales cross-checked against Table 1. Figures are nominal USD millions and cover employer retail firms; historical nonemployers were removed in the April 2025 benchmark revision. Q3 2026 is preliminary. Suppressed values retain their missingness; parent groups and totals are analyzed separately.

| 2026Q3 group | E-commerce USD million | Online share of sales | YoY growth |
|---|---:|---:|---:|
| Total | 335706 | 17.21% | 10.37% |
| Motor vehicle & parts | 22414 | 5.23% | 14.92% |
| Furniture/building/electronics | 47340 | 21.30% | 10.81% |
| Clothing/general merchandise | 64381 | 17.10% | 14.96% |
| All other | 22725 | 3.37% | 10.29% |
| Nonstore retailers | 178846 | 71.78% | 8.18% |

Seasonally adjusted national headline: $347.322bn, +10.4% YoY, 17.9% of total sales. Sector comparisons use the unadjusted series. Sales share measures revenue composition, and sector classification follows the retailer's primary business. See Census methodology for sampling error, suppression and reallocation. National 90% confidence margins refer to the published aggregate estimates.

## Reproduce

Obtain the original RedNote CSV and Census spreadsheets, retain them in a private local input directory, then run:
```bash
pip install pandas numpy statsmodels openpyxl
python analyze_uploads.py --input private_data --rednote rednote_notes.csv --out outputs
```
Required Census inputs: supptsnotadjustedsales.xlsx and 26q3table1.xlsx. The script was run locally with the RedNote file rednote_notes(3).csv; SHA256 digests are recorded in the aggregate audit. The Census parser uses the Q3 2026 workbook layout and should be checked when a new release changes it. Outputs include category and format summaries, coarse IP-location summaries, model estimates, the sector-quarter panel and audit metadata.

## Historical validation: Online Retail II (2009–2011)

Source: [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), supplied workbook, both sheets. Full scan completed: 1,067,371 transaction lines; 805,549 positive-priced, positive-quantity purchase lines with customer identifiers included. 22,951 cancellation/nonpositive-quantity lines, 2,750 nonpositive-price lines after the quantity filter and 236,121 remaining lines missing required fields excluded. 243,007 rows lack customer ID before sequential filters; this audit count overlaps the exclusion counts. 41 country labels in the included data; output restricted to groups with at least 10 identified customers.

| Country | Customers | Repeat customers | Observed repeat share |
|---|---:|---:|---:|
| UK | 5350 | 3876 | 72.45% |
| Germany | 107 | 84 | 78.50% |
| France | 95 | 67 | 70.53% |
| Netherlands | 22 | 16 | 72.73% |
| Australia | 15 | 10 | 66.67% |

A repeat customer has more than one distinct positive invoice in the same recorded country over the entire observation window. A customer appearing in multiple countries can be counted in multiple groups; small international samples, different acquisition dates, missing IDs and wholesale orders limit comparisons. Gross positive invoice-line value excludes returns. The dataset covers a historical UK-based retailer (2009–2011).

To reproduce, extract the original ZIP and run `python retail.py private_data/online_retail_II.xlsx outputs_retail`. The two-sheet streaming analysis was actually executed on the supplied workbook.

## Next empirical data requirements

Future conversion analysis would require event-level impression/click/purchase logs with a stable unit of analysis and experimental assignment where applicable. A common China/Europe/North America/Australia comparison could use the same Global Findex 2025 questionnaire and weights. Online Retail II (2009–2011) provides a historical methodological benchmark.
