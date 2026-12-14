# RedNote Content Growth Analytics

Independent AI-assisted analysis of a user-supplied public research dataset, RedNote 10,427 Posts (FreshCrawl/rednote-xiaohongshu-notes), November 2026.

## Which formats deserve an experiment?

Instruction may benefit from visible motion. Reference material may benefit from a scannable checklist. [Task-level comparison](../../results/strategy.csv) uses the full snapshot, screening for at least 30 observations per format. In tutorial-like beauty posts video median likes reach 8,289.5 vs 717. In food the corresponding medians are 2,675 vs 2,643. Near parity makes a lower-cost recipe card a useful challenger.

### Data and method

The [pipeline](../../lab/red.py) removes links and mentions, segments Chinese with jieba, and fits TF-IDF and eight NMF topics inside training folds. Two initializations are matched by maximum cosine similarity. [Stability](../../results/stability.csv) measures seed sensitivity. The eight overlapping keyword flags describe content tasks and needs. Unmatched tasks stay unknown. A seeded blind review draw covers 12 posts per vertical. Human agreement and reader purchase intent remain unobserved.

### Results and decisions

[Scores](../../results/scores.csv) · [Vertical errors](../../results/errors.csv) · [Permutation importance](../../results/importance.csv) · [Interactions](../../results/interaction.csv) · [Creators](../../results/creators.csv)

* The published author-clustered regression replicates on 8,107 notes from 7,096 authors. In the expanded specification the video contrast is smaller for fashion than beauty (interaction −1.14 log points, Holm-adjusted p < .001). Text length and month interactions need replication.
* Author-only boosting R² reaches .375. With both isolation rules, 1,876 future notes from unseen authors remain. Forest MAE falls to 2.523 from a mean baseline of 2.612 on log1p likes, yet R² is −.705. The 90th percentile absolute error exceeds five log points. Withhold automated spend recommendations.
* A publication-date holdout starts August 15, 2026. Snapshot outcomes can mature after the split and newer notes have shorter exposure. This stress test cannot reconstruct training labels available on that date. Recollect fixed seven-day counts with frozen publication-time metadata and a seven-day embargo. No engagement, author IDs or age-at-capture enter prediction. Vertical assumes an editorial brief known in advance.

### Experiment

Randomize matched tutorial briefs to video or illustrated steps within vertical and creator blocks. Hold distribution budget fixed. Compare seven-day qualified saves per unique impression and completion, tracking production cost and negative feedback. Use the higher median as a hypothesis only. Test a format-by-vertical interaction before scaling.

**中文摘要**　同为教程，美妆和食品的形式差距不同。时间与作者双重隔离后，预测表现明显下降。下一步应固定曝光与观察窗口，按任务验证内容形式。

[Run and audit](../../RESEARCH.md)

## Original scope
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

### Robustness check

Each split has one test note whose nonempty cleaned title, body and tag combination occurs in training. In the joint split, excluding that match leaves forest MAE 2.522 and R² −.706. The full-fold MAE interval is 2.427–2.616 from 1,000 author bootstrap samples conditional on the trained model. This interval excludes refit and future distribution uncertainty.
