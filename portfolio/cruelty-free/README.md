# Cruelty-Free Labels and Ethical Consumer Choice

**Team empirical research, Duke Kunshan University, March 2025 | AI-assisted aggregate-statistics reanalysis, November 2026**

Original study: Information and Ethical Consumption — The Impact of Information about Cruelty-free Logo on Enhancing Consumers' Purchasing Intention for Cruelty-Free Personal Care Products. Nephia Su, Huiqiao Yuan and Annie Zhu.

## Study 1: Awareness and recognition

US sample: 1,039 recruited, 1,031 valid according to the methods/results (the abstract instead states 1,093). Recognition counts derived by subtracting reported nonrecognition counts from the valid sample.

| Logo | Recognized | Rate | Approximate Wilson 95% CI |
|---|---:|---:|---:|
| Leaping Bunny | 228 | 22.1% | 19.7–24.7% |
| PETA | 438 | 42.5% | 39.5–45.5% |
| Not Tested on Animals | 457 | 44.3% | 41.3–47.4% |

These are self-reported recognition rates, not market shares. All logos were evaluated by the same participants; a paired comparison requires joint response counts that are unavailable.

## Study 2: Information exposure and product choice

692 paired observations across the US, Canada, Ireland, Australia and New Zealand. Participants selected between matched products before and after reading information about animal testing and cruelty-free certification. Three adult and three baby product pairs per time point. The outcome is a hypothetical choice count, not actual purchasing or sales.

| Category | Mean change in count | Change in mean choice share | Paired Cohen's dz | Two-sided p |
|---|---:|---:|---:|---:|
| Overall (6 pairs) | +0.507 | +8.45 pp | 0.352 | 2.68e-19 |
| Adult (3 pairs) | +0.555 | +18.50 pp | 0.621 | 4.96e-51 |
| Baby (3 pairs) | -0.048 | -1.60 pp | -0.052 | 0.171 |

Baby mean change approximated by subtracting adult change from overall change. Confidence intervals and effect sizes reconstructed from rounded reported summary statistics; no synthetic participants are generated. Adult and baby effects require a direct paired interaction contrast to establish a category difference statistically; contrasting significance alone is insufficient.

## Consumer segmentation and predictors

Reported SPSS regression coefficients (not refitted): for adult products, firm ethics B=.126, p=.010 and animal sentience B=.210, p<.001. Overall choice change: firm ethics B=.217, p=.006; animal sentience B=.236, p=.017 according to Table 2 (prose prints .17). Baby choice change: animal testing attitude B=-.036, p=.028; verify item scoring before interpreting direction. These associations are not causal and do not establish treatment moderation without an appropriate control group.

## Business implications

Test concise certification explanations at the point of choice. For baby products, independently substantiate safety and quality claims rather than implying cruelty-free certification guarantees safety. A randomized information/no-information comparison with category-specific messaging and measured purchases would distinguish information effects from repeated-choice or demand effects. Safety prioritization and cultural differences are hypotheses, not established mediators.

## Reproducibility and source audit

Source: team report dated 5 March 2025, pp. 5–6 and 25–31. The abstract's Study 1 sample count conflicts with methods; Table 2 animal sentience p-value conflicts with prose; US subgroup prose reports impossible t=.05 alongside p<.001, so subgroup inference is excluded from this reanalysis. No participant-level file was available. No original coauthored report, raw data or individual information is published. This public summary is an AI-assisted reanalysis of reported aggregates, not a replication of the original regression.

Run `pip install pandas numpy scipy`, then `python analyze.py`.

[Recognition results](recognition_results.csv) · [Paired results](paired_results.csv) · [Python script](analyze.py) · [Back to profile](../../README.md)

## Confidential-data workflow

[View the privacy-preserving data engineering workflow](data_workflow.md). This methods-only exhibit is separate from the historical aggregate reanalysis above. Confidential survey files, participant-level tables, private codebooks, and new empirical results are not published in this repository. The public workflow describes the process without disclosing the underlying records.
