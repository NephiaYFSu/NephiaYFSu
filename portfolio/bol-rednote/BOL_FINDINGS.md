# bol marketplace evidence | 17 December 2026

## Which product questions survive a visual search?

The public Zoloo display shows 40 Dutch garden queries with monthly search counts, country shares, Netherlands CPC and month-over-month changes. Zoloo attributes the figures to bol. The display is a vendor-selected example with an unspecified calendar month. Capture date is 17 December 2026. NL and BE searches are included. The denominator throughout is the displayed set of terms. [Source and field descriptions](https://zoloo.co/adverteren-op-bol/zoekwoorden)

The three largest terms account for 44.5% of 835,623 search occurrences. A leaf blower alone accounts for 227,253 searches. Only seven terms rose month over month. This concentration makes an unweighted average across the 40 terms a poor description of what a typical search in this display looks like. Seasonality and selection limit extrapolation.

Among three exact garden-hose terms, 14,018 of 50,816 searches (27.6%) explicitly requested 25 or 50 metres. A product image can convey appearance while leaving length ambiguous. A focused bol usability task would ask a shopper to find a suitable hose starting with a photo and a stated length requirement. Compare time to the correct specification, wrong-variant selections and abandonment, holding the offered catalogue constant. These text queries reveal the attribute people typed. The frequency of mistakes in a photo search still needs measurement.

The existing RedNote Home cohort comprises 870 notes with 278.5 median saves. It offers a discovery-side reason to test a saved-image workflow. Its broad category and engagement counts do not identify garden-hose shoppers or bol transactions. A linked conversion estimate would require consented referral events and subsequent orders. [RedNote evidence](./README.md)

## bol financial context

As originally published by Ahold Delhaize in its bol-specific full-year slides:

| FY | Net sales (€bn) | Underlying EBITDA (€m) | Approx. EBITDA / net sales |
|---|---:|---:|---:|
| 2023 | 2.9 | 151 | 5.21% |
| 2024 | 3.1 | 185 | 5.97% |
| 2025 | 3.4 | 207 | 6.09% |

Underlying EBITDA increased €56m over two years. Annual net sales are rounded to €0.1bn. The small 2024–25 change in the derived ratio is sensitive to rounding. These figures describe bol's overall economics and cannot attribute sales to the app, visual search, or an external content channel. [FY2023 slide 22](https://media.aholddelhaize.com/media/bmdj5phf/analyst-presentation-q4-2023.pdf#page=22) · [FY2024 slide 25](https://media.aholddelhaize.com/media/d4vlzamb/analyst-presentation-q4-2024.pdf#page=25) · [FY2025 slide 24](https://media.aholddelhaize.com/media/jmyjpc5y/analyst-presentation-q4-2025.pdf#page=24)

bol's supplier reporting describes keyword-level clicks, orders and conversion for a supplier's own products. The public documentation gives definitions. This analysis had no account-level export. [Official supplier report](https://leveranciers.bol.com/nl/data-en-insights/inzichten/zoekwoorden-analyse/)

## Reproduction

Run `python bol_analysis.py` alongside `bol_search_snapshot.csv`. The table's monetary figures are transcribed in the script. Output from the executed run:

```text
Queries 40, search occurrences 835,623
Top three share 44.5%, rising terms 7/40
bladblazer 227253
vogelvoer 86019
bloembollen 58714
Length-specified hose searches 14,018 of 50,816
FY2023 underlying EBITDA / rounded net sales: 5.21%
FY2024 underlying EBITDA / rounded net sales: 5.97%
FY2025 underlying EBITDA / rounded net sales: 6.09%
```
