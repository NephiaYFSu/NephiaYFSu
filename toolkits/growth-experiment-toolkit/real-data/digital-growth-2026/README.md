# China Live-stream Feedback & Global Digital Inclusion

Independent analysis of public datasets, executed locally on December 5, 2026. Each source is analyzed separately according to its unit of observation.

## KuaiLive-M3 (2026)

Source: [dataset](https://huggingface.co/datasets/imgkkk2004/KuaiLive-M3), [official methods](https://github.com/imgkkk574/KuaiLive-M3). 25,403 questionnaire records, 21,729 responding users out of 21,938 sampled user IDs, 18,562 rated authors, 23,898 streams, 2,184,047 author profiles. All questionnaire user/author IDs matched their respective tables. User-author-stream triples are unique. Results are shared in aggregate form.

| Response | Count | Share |
|---|---:|---:|
| Push when live (开播就推) | 15,453 | 60.83% |
| Recommend moderately (适当推荐) | 3,627 | 14.28% |
| Tip option (打赏) | 3,491 | 13.74% |
| Do not show (不想再看) | 2,832 | 11.15% |

75.11% positive across all questionnaire rows; equal-respondent-weight mean 75.43%. By fan bucket, positive shares range from 72.36% (10k–100k) to 82.61% (10m+). The outcome measures observational feedback conditional on questionnaire selection, with tipping represented as a stated option.

### Predictive baseline

Follow the official benchmark's positive and negative feedback coding; exclude tip-only answers. Binary target: positive vs negative. Four categorical author attributes (fan bucket, short-video-author indicator, gender, age bucket); one-hot logistic regression; grouped random holdout by user, seed 42. Train 16,416 rows, test 5,496 rows from 4,734 users, with disjoint user groups. Test ROC-AUC 0.564716; AP 0.903886 (positive prevalence 0.881732); Brier 0.103956 vs training-prevalence-only baseline 0.104495. The static-profile baseline shows weak discrimination and marginal predictive gain. Authors may overlap train/test; profile timing relative to responses requires verification. Future work: chronological and author-isolated validation, event-level exposure/click/watch/tip logs and an interaction-history baseline.

## Global Findex 2025 edition (2024 observations)

Source: [World Bank download and glossary](https://www.worldbank.org/en/publication/globalfindex/download-data). 8,577 rows x 438 fields, published aggregate country/year/subgroup estimates. Filter year=2024 and group=group2=all for 12 selected economies. Rates in original CSV are fractions, multiplied by 100. account_t_d = account ownership among ages 15+; con1 = mobile phone ownership; internet = internet use; fin26b = used mobile phone or internet to buy something online; merchant_pay = digital merchant payments. See source glossary for reference periods and exact definitions. Missing fields retain their original missingness, including detailed financial-use items unavailable for some high-income economies in 2024. Estimates are already survey-weighted; analysis uses the published subgroup marginals.

China: 89.38% account ownership, 96.65% mobile phone ownership, 86.23% internet use, 74.42% online shopping, 79.60% digital merchant payments. Online shopping: urban 79.45% vs rural 64.02% (+15.43 pp); richest 60% 82.68% vs poorest 40% 62.00% (+20.68 pp); secondary education or more 87.70% vs primary or less 61.58% (+26.12 pp). These are descriptive differences across overlapping subgroups; independent predictors require respondent-level data. Online shopping measures reported participation.

## CNNIC context

57th Statistical Report on China's Internet Development, February 2026, observed December 2025 (supplied PDF). Printed p. 1: 1.125bn internet users, 80.1% population penetration, online shopping 83.2% of internet users, short video 95.4% of internet users, generative AI 42.8% of population. Printed p. 14: urban penetration 85.1%, rural 69.5%. CNNIC and Findex use different denominators, observation periods and survey definitions.

## Reproduce

Install pandas, numpy, scikit-learn. Place the original four CSVs in a private directory with exact names used in analyze.py (including the download suffixes). Run python analyze.py private_data outputs. The executed analysis produces aggregate results and a static-profile classification baseline.
