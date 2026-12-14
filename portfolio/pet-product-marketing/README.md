# Selling Care

**Consumer Insights · Growth Analytics · Multimodal Research**

An independent research case study examining how emotional persuasion, comparative marketing and AI-generated content relate to consumer engagement in the pet-care industry.

| Collected candidates | Preliminary eligible records | Structured fields | Platforms |
|---:|---:|---:|---:|
| 104 | 91 | 154 | 2 |

## Can a brand explain risk without pressuring caregivers?

**Mechanism.** A routine behavior becomes a symptom, a future loss becomes the owner's responsibility, then the product offers relief. This is a sequence to test. Record ordinary behavior, harm evidence, counterfactual regret, product onset and relief separately. A distressed expression alone establishes neither suffering nor synthetic origin.

### Data and method

Historical snapshots have 59 × 81, 98 × 130 and 104 × 154 records and fields. All 104 × 154 candidate cells survive in the 108 × 165 archive. Eleven fields add record type, provenance and text evidence. Four unmatched supplements stay outside the denominator. Candidate and candidate-review statuses admit 48 + 43 captures. Of the 13 remaining candidates, four are partial, three discovery, three commercial review and three pending sales review.

[Coverage](../../results/coverage.csv) · [Missingness and Tukey flags](../../results/quality.csv) · [Category screen](../../results/strata.csv) · [Matched listings](../../results/paired.csv)

The primary platform has 83 captures. Only three of eight Douyin ads have likes. Hongguo is a placement view of the same inventory. Brand, seller and creator are separate entities. Post identity uses capture ID with a duplicate check on observed note IDs. Sparse IDs prevent exhaustive deduplication. Never sum engagement across reused creatives. A shot is an interval within one creative. Use one median per provisional listing for displayed sales, omitting mixed exposure groups among complete pairs. Rounded displays are magnitudes. Only two repeated listings vary in strict framing, too few for paired inference.

[Narrative codes](../../results/mechanisms.csv) show problem framing in eight of 15 reviewed posts, with two also marked strict. Ordinary behavior needs independent context before calling it pathologized. The [subtitle screen](../../results/subtitle_screen.csv) finds urgency terms in two of eight eligible ad fragments. Zero exact brand hits among six known brands illustrate the limits of partial transcripts and spelling variants. The screen counts literal cues per capture. Only three eligible ads have additional timecodes.

### Results and product decisions

[Strategy matrix](../../results/care.csv) · [Adjusted estimates](../../results/adjusted.csv) · [Interactive review](../../lab/dashboard.py)

* Legacy rerun reproduced listing-level Spearman ρ = .311 across 60 groups and the adjusted anxiety ratio of 5.773 for likes plus one (HC3, n = 70). The archived AI run used 98 rows. Its eight-test Holm family differs from the expanded analysis.
* Strict framing accompanies higher displayed cumulative sales (12 vs 41 listings, medians 20,500 vs 633, rank effect .679, bootstrap 95% interval .427–.870). Existing bestsellers may fund more polished risk narratives. Prioritize substantiation review for high-reach listings. Exposure, verified orders and incremental conversion are unavailable.
* Likes show severe Poisson overdispersion (Pearson ratio 778). New models control for product stratum and comparison on 66 complete captures. Strict framing stays positive after removing the maximum. The comparison NB2 log coefficient spans zero. Prefer a factual side-by-side guide over disparagement. No archived Poisson or median fit was located for exact comparison.
* Six AI-positive posts have observed likes. Disclosure, researcher confirmation and rule-based confirmation have different evidentiary strength. The reference group lacks positive evidence. Avoid an AI performance claim.

Rank effect is the probability of winning minus losing. Use 9,999 two-sided shuffles and 2,000 within-arm percentile resamples. Intervals are pointwise. Holm covers 20 tests after collapsing duplicate codes (strict and fear escalation, broad and text risk here). Post-level dependence may narrow intervals. Raw median, log1p OLS and log-link count coefficients have different scales.

### Needs, trust and experiment

[Multi-label rubric and media interface](../../lab/coding.py) maps bodily safety to harm evidence, attachment to companionship, esteem to good-owner cues and self-actualization to mastery. Code each independently. Preserve observed, human, assisted and inferred tracks. Use 0 for reviewed absence and missing for unseen evidence. Review identical shot boundaries independently, adjudicate disagreements and inspect false positives by modality. Raw media and independent paired labels are pending. Full-scene chronology, generated distress, mixed footage and classifier accuracy remain unmeasured.

The research score gives most weight to unsupported health certainty (30) because it can misdirect care. Risk and emotional pressure contribute 20 each, opacity and attacks 15 each. Unknown components span their full weights. A health mention cannot establish exaggeration. Weights are judgment calls for review triage.

Randomize viewers within SKU and placement to a neutral demonstration or evidence-linked risk explanation. Keep price and disclosure fixed. Measure correct interpretation first, then trust, perceived pressure, qualified clicks and verified purchases per exposed viewer. Stop for increased unsafe advice or distress. Separately test a matched comparison table against a single-product guide. Predefine sample size and multiple-testing family before launch.

**中文摘要**　同一商品按展示销量去重后，焦虑叙事仍与较高的历史累计销量相关。优先核实健康主张并验证消费者能否正确理解风险。竞品对比与 AI 素材尚不足以支持投放承诺。

[Run and audit](../../RESEARCH.md)

## Archived case study
- [English — Research case study](analysis/report_en_ai_reaudit.md)
- [中文 — 脱敏研究案例](analysis/report_zh_ai_reaudit.md)

## Research highlights
- Built a structured multimodal coding framework from self-collected social commerce content and advertising observations.
- Examined engagement and displayed cumulative sales using rank-based statistics, multivariable regression, multiple-testing correction and sensitivity analyses.
- Identified anxiety framing as the most consistent exploratory association; comparative marketing and AI effects remain inconclusive after accounting for relevant limitations.

## Portfolio disclosure
The portfolio presents aggregate findings and research methods. The underlying data, item-level evidence and legacy analytical scripts are retained in private research storage.

The study focuses on observational associations between content features, engagement and displayed cumulative listing sales. See the language-specific case studies for details.
