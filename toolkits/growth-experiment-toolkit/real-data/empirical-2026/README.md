# China content growth & US retail digitalisation | 2026 empirical analysis

Independent AI-assisted reanalysis of **actual supplied source files**, not synthetic observations. Reproducible script and aggregate results only. The two datasets measure different units and outcomes; they are not pooled or treated as comparable country-level conversion rates.

## China: RedNote content growth

Source: [FreshCrawl/rednote-xiaohongshu-notes](https://huggingface.co/datasets/FreshCrawl/rednote-xiaohongshu-notes), user-supplied CSV snapshot through 2026-09-03. 10,427 unique notes, 21 fields, four excluded for incomplete note type/date/author information. Restricting to 2026 publication dates leaves 8,107 notes from 7,096 observed authors; 1,162 video notes, 817 missing IP-location labels. The sample is keyword-selected and not representative of the platform. No raw text, note URL or author identifiers are redistributed.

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

All four Holm-adjusted p-values < .001. Exponentiated coefficients compare adjusted geometric counts-plus-one, not arithmetic means or conversion rates. Exposure, creator follower count, search selection, distribution algorithms, content quality and other omitted variables can confound these associations. Cluster-robust uncertainty does not correct selection bias. IP location is not nationality or audience geography. Location summaries suppress groups with fewer than 100 notes.

Food videos (n=272) have median 2,851 saves versus 447.5 for nonvideo (n=1,124), whereas career videos have median 228 versus 399 for nonvideo, but only 19 career videos. Test format by category in a future randomized experiment, measuring impressions and verified outcomes; do not conclude that video causes conversion.

## US: retail e-commerce trends

Source: [US Census Bureau Quarterly Retail E-Commerce Sales, 2026 Q3](https://www.census.gov/retail/ecommerce.html), release 2026-11-19, supplied original workbooks and explanatory PDF. The unadjusted supplemental series covers 2018Q1–2026Q3 (35 quarters × six rows including the overall total). Latest total and e-commerce sales cross-checked against Table 1. Figures are nominal USD millions and cover employer retail firms; historical nonemployers were removed in the April 2025 benchmark revision. Q3 2026 is preliminary. No suppressed values are reconstructed; parent groups and totals must not be added together.

| 2026Q3 group | E-commerce USD million | Online share of sales | YoY growth |
|---|---:|---:|---:|
| Total | 335706 | 17.21% | 10.37% |
| Motor vehicle & parts | 22414 | 5.23% | 14.92% |
| Furniture/building/electronics | 47340 | 21.30% | 10.81% |
| Clothing/general merchandise | 64381 | 17.10% | 14.96% |
| All other | 22725 | 3.37% | 10.29% |
| Nonstore retailers | 178846 | 71.78% | 8.18% |

Seasonally adjusted national headline: $347.322bn, +10.4% YoY, 17.9% of total sales. Unadjusted figures above are used for sector comparison; do not mix the adjustment bases. Sales share is not visitor conversion. Sector classification reflects retailer primary business, not product-level sales. See Census methodology for sampling error, suppression and reallocation. National 90% confidence margins in the published headline are not individual-level uncertainty.

## Reproduce

Obtain the original RedNote CSV and Census spreadsheets, retain them in a private local input directory, then run:
```bash
pip install pandas numpy statsmodels openpyxl
python analyze_uploads.py --input private_data --rednote rednote_notes.csv --out outputs
```
Required Census inputs: supptsnotadjustedsales.xlsx and 26q3table1.xlsx. The script was run locally with the supplied RedNote filename rednote_notes(3).csv; SHA256 digests are recorded in the aggregate audit. The Census parser uses the Q3 2026 workbook layout, and should be checked when a new release changes it. Outputs include category and format summaries, coarse IP-location summaries, model estimates, the sector-quarter panel and audit metadata. No individual records are published.

## Historical validation: Online Retail II (2009–2011)

Source: [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), supplied workbook, both sheets. Full scan completed: 1,067,371 transaction lines; 805,549 positive-priced, positive-quantity purchase lines with customer identifiers included. 22,951 cancellation/nonpositive-quantity lines, 2,750 nonpositive-price lines after the quantity filter and 236,121 remaining lines missing required fields excluded. 243,007 rows lack customer ID before sequential filters; this audit count overlaps the exclusion counts. 41 country labels in the included data; output restricted to groups with at least 10 identified customers.

| Country | Customers | Repeat customers | Observed repeat share |
|---|---:|---:|---:|
| UK | 5350 | 3876 | 72.45% |
| Germany | 107 | 84 | 78.50% |
| France | 95 | 67 | 70.53% |
| Netherlands | 22 | 16 | 72.73% |
| Australia | 15 | 10 | 66.67% |

A repeat customer has more than one distinct positive invoice in the same recorded country over the entire observation window. This is not a fixed-window retention rate, national market statistic, or purchase conversion rate. A customer appearing in multiple countries can be counted in multiple groups; small international samples, different acquisition dates, missing IDs and wholesale orders limit comparisons. Gross positive invoice-line value excludes returns, and is not net revenue. The dataset is a historical UK-based retailer, not contemporary global retail. No raw identifiers are committed.

To reproduce, extract the original ZIP and run `python retail.py private_data/online_retail_II.xlsx outputs_retail`. The two-sheet streaming analysis was actually executed on the supplied workbook.

## Next empirical data requirements

Current RedNote data contain no exposure denominator or verified purchase outcomes, and no experimental assignment. For actual conversion, obtain event-level impression/click/purchase logs with a stable unit of analysis. For a common China/Europe/North America/Australia comparison, acquire the same Global Findex 2025 microdata questionnaire and weights; neither US retail aggregates nor RedNote posts alone support a cross-country consumer comparison. Historical Online Retail II (2009–2011) is only a method benchmark.
