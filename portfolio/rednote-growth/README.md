# RedNote Content Growth Analytics

Independent AI-assisted analysis of a user-supplied public research dataset, RedNote 10,427 Posts (FreshCrawl/rednote-xiaohongshu-notes), November 2026.

## Scope
10,427 unique notes, eight search-sampled verticals, dates 2020–2026-09-03; four incomplete records excluded, leaving 10,423. An exploratory pet-product keyword screen returned nine mentions, including incidental references. The dataset provides a cross-category benchmark for future pet commerce research.

## Project 1: Content engagement
Median likes and saves per note are highest in food (1,227 and 833). Median per-note saves/likes: food .743, parenting .723, travel .632, career .621, home .619, beauty .457, fashion .370, fitness .308. These engagement ratios use observed counts. Videos have higher mean total interactions than nonvideos within all eight sampled verticals; exposure, age and search selection are relevant confounders.

## Project 2: Observed creator repeat publication
8,921 hashed authors; 876 appear more than once (9.82%). The metric measures repeat appearance within the keyword-sampled dataset. Annual cohorts differ in follow-up and sampling coverage; fixed-window retention would require account-level longitudinal observation.

## Pet product application
Test useful product comparison guides vs entertainment content, holding product, audience and exposure constant in a future randomized content experiment. Measure unique impressions, saves, qualified clicks and verified transactions separately.

## Reproduce
Obtain the original CSV from https://huggingface.co/datasets/FreshCrawl/rednote-xiaohongshu-notes subject to its terms. Run pip install pandas matplotlib, then python analyze.py PATH_TO_CSV. The repository provides aggregate outputs.

[Back to profile](../../README.md)


## Executed empirical analysis: 2026 China content growth & US retail

[Actual-data analysis and reproducible code](../../toolkits/growth-experiment-toolkit/real-data/empirical-2026/README.md): 8,107 RedNote notes published in 2026 (author-clustered regression), US Census sector-quarter series through 2026Q3, and a historical Online Retail II benchmark (1,067,371 transaction lines scanned). Includes aggregate outputs.
