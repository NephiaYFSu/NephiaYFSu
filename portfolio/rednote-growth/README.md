# RedNote Content Growth Analytics

Independent AI-assisted analysis of a user-supplied public research dataset, RedNote 10,427 Posts (FreshCrawl/rednote-xiaohongshu-notes), November 2026.

## Scope
10,427 unique notes, eight search-sampled verticals, dates 2020–2026-09-03; four incomplete records excluded, leaving 10,423. No dedicated pet vertical. An exploratory pet-product keyword screen returned only nine mentions, including incidental references. This is a cross-category benchmark for future pet commerce research, not a representative pet-market sample.

## Project 1: Content engagement
Median likes and saves per note are highest in food (1,227 and 833). Median per-note saves/likes: food .743, parenting .723, travel .632, career .621, home .619, beauty .457, fashion .370, fitness .308. These ratios are not conversion probabilities; impressions, unique viewers and purchases are absent. Videos have higher mean total interactions than nonvideos within all eight sampled verticals, but counts are skewed and exposure, age and selection confound comparisons. No causal format effect claimed.

## Project 2: Observed creator repeat publication
8,921 hashed authors; 876 appear more than once (9.82%). This is repeat appearance in a keyword-sampled dataset, NOT creator or viewer retention. The first observed note is not account acquisition. Annual cohorts differ in follow-up and sampling coverage; no churn or D7/D30 retention can be inferred.

## Pet product application
Test useful product comparison guides vs entertainment content, holding product, audience and exposure constant in a future randomized content experiment. Measure unique impressions, saves, qualified clicks and verified transactions separately. This dataset contains no orders or impression denominators.

## Reproduce
Obtain the original CSV from https://huggingface.co/datasets/FreshCrawl/rednote-xiaohongshu-notes subject to its terms. Run pip install pandas matplotlib, then python analyze.py PATH_TO_CSV. Only aggregate outputs are shared; no raw posts, URLs or author identifiers are redistributed.

[Back to profile](../../README.md)


## Executed empirical analysis: 2026 China content growth & US retail

[Actual-data analysis and reproducible code](../../toolkits/growth-experiment-toolkit/real-data/empirical-2026/README.md): 8,107 RedNote notes published in 2026 (author-clustered regression), US Census sector-quarter series through 2026Q3, and a separate historical Online Retail II benchmark (1,067,371 transaction lines scanned). Aggregate outputs only; no real user identifiers or fabricated conversions.
