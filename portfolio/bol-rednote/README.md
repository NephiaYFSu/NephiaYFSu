# bol.com × Xiaohongshu | From product inspiration to mobile purchase

Independent portfolio study. December 2026.

**Research question.** Can a visual entry point help shoppers who have seen a product elsewhere find a relevant item and purchase it on bol? We use Xiaohongshu (RedNote) behavior to choose a hypothesis, and public bol disclosures to locate the product surface and define a test.

## Evidence

| Source | Observation | Application |
|---|---|---|
| bol, FY2025 | €6.3bn net consumer online sales, up 8.4% year over year. This includes third-party sales through partners and excludes VAT. | Establishes marketplace scale. App conversion and funnel counts are unavailable in this disclosure. |
| bol, January 2026 | Spot & Shop accepts a photo in the app and returns catalogue matches. bol reported early usage in Daily Care, Perfume and Health. | Use the existing visual-search route as the experiment surface. Select Daily Care as a first category based on reported bol usage. |
| User-supplied RedNote sample, 2026 publication cohort | 8,107 notes from 7,096 observed authors across eight keyword-sampled verticals. Home had 870 notes and a median of 278.5 saves. Food video posts had 6.37× the median saves of nonvideo posts (272 vs 1,124 notes). For career the ratio was 0.57× (19 vs 463 notes). | The format signal varies by context. Treat it as motivation to test discovery by category, with Home as an exploratory follow-up. |

RedNote saves indicate observed engagement. Note exposure, creator reach, category selection and distribution can affect these counts. The study has no matched accounts or transaction linkage between platforms, and the sample does not estimate purchase intent among bol users. The ratios compare group medians and describe the supplied sample.

## Proposed experiment

**Hypothesis.** Among eligible mobile shoppers, a visibly labeled photo search entry on the search screen increases seven-day completed orders by helping users with a visual reference reach relevant listings faster.

- **Population and assignment:** Signed-in mobile users in the Netherlands or Belgium who open the search screen on a supported app version. Assign a persistent 1:1 variant at first eligibility before exposure. Randomize at account level, stratifying by market and OS. Preserve the existing visual-search route for both arms.
- **Control and treatment:** Current search screen vs. the same screen with a prominent photo entry labeled “Search with a photo.” Hold retrieval, ranking, products and prices constant across arms.
- **Primary outcome:** Percentage of assigned eligible users with a completed order within seven days after assignment. Include assigned users who skip photo search in the denominator. Wait for every assigned user’s seven-day window to mature.
- **Diagnostics and guardrails:** Track photo-entry click, upload success, result view, product click and cart add. Monitor p95 search response time, zero-result rate, cancellation or return rate, and the text-search route. Record assignment and event timestamps and experiment variant. Evaluate guardrails against prespecified thresholds and check for assignment imbalance.
- **Interpretation:** Report the absolute percentage-point difference and its 95% confidence interval. Treat market and category cuts as exploratory. Isolate Daily Care in a follow-up category experiment with eligibility defined before assignment if the first experiment supports rollout. A neutral aggregate result with improved discovery would motivate checking downstream availability, price and delivery friction.

## Sample size and reproduction

Run `python analyze.py` from this folder. The script uses the checked-in RedNote aggregates and Python's standard library. The executed output sums the eight groups to 8,107 notes and reproduces the observed food and career format contrasts.

A two-sided 5% test with 80% power for a hypothetical 0.5 percentage-point purchase lift requires approximately 13,809, 31,234 or 57,763 users per arm at baseline rates of 2%, 5% or 10%, respectively. These inputs are planning scenarios. Replace the baseline with an eligible-population estimate before launch. The calculation uses the normal approximation for two independent proportions and excludes inflation for operational loss.

## Sources

- [Ahold Delhaize FY2025 analyst presentation, bol results, p. 24](https://media.aholddelhaize.com/media/jmyjpc5y/analyst-presentation-q4-2025.pdf#page=24)
- [bol announcement on Spot & Shop and early category use](https://over.bol.com/en/news/bol-maakt-visueel-zoeken-makkelijker-met-lancering-van-ai-functie-spot-and-shop/)
- [Previously executed analysis of the user-supplied RedNote snapshot and its reproduction instructions](../../toolkits/growth-experiment-toolkit/real-data/empirical-2026/README.md)
- [FreshCrawl source dataset](https://huggingface.co/datasets/FreshCrawl/rednote-xiaohongshu-notes)
