# Can AI-generated microdramas improve emergency preparedness?

**AI-assisted independent research proposal and statistical power simulation | November 2026**

## Question
Does a clearly fictional, accessible, scenario-based short drama increase completion of a recommended household preparedness action compared with an informational video containing the same facts? Does the effect vary by educational attainment, functional literacy or resource constraints?

Educational attainment is not equivalent to literacy, poverty, digital access or cognitive ability. Recruit across education groups, measure these constructs separately, avoid stereotyping and use inclusive plain language for everyone.

## Evidence
- [Entertainment-education meta-analysis (2025)](https://doi.org/10.1038/s41598-025-11012-y): video subgroup SMD 0.24 on a persuasion index, not a preparedness conversion rate.
- [Narrative education and health literacy (2016)](https://pubmed.ncbi.nlm.nih.gov/27872657/): pilot evidence for narrative video in health communication.
- [Short video systematic review (2023)](https://www.jmir.org/2023/1/e48508): narrative engagement and audience differences warrant further study.
- [Fear appeal meta-analysis (2015)](https://pubmed.ncbi.nlm.nih.gov/26501228/): efficacy information is an important design consideration.
- [Response efficacy meta-analysis (2022)](https://doi.org/10.1093/joc/jqab048): positive response-efficacy information strengthens behavioral effects of fear appeals.
- [Updated animation review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12808424/): limited evidence on differential effects by education or income.

These findings are indirect and do not establish effectiveness of AI dramas for Dutch preparedness.

## Intervention
A four-episode, fictional story about a temporary power outage: an ordinary household encounters a disruption, recognizes a practical gap, learns how modest existing supplies help and completes one affordable preparedness action. Use B1 Dutch, captions, clear audio, explicit AI/fiction disclosure and links to official guidance. Avoid misleading news imagery, exaggerated threats, coercive messaging and panic buying. Encourage gradual preparation, not stockpiling.

## Experimental design
Randomize consenting adults who have not completed all recommended measures:
A. Matched plain-language informational video.
B. Everyday disruption microdrama with practical action modeling.
C. More suspenseful fictional disruption microdrama with the same practical action modeling.

Hold factual content, exposure time, production quality, AI disclosure and call to action as constant as possible. Pretest comprehension, perceived threat and efficacy. All arms receive the same official safety information. Primary contrast B vs A; C vs B is secondary and requires multiplicity adjustment. Stratify randomization by education and baseline preparedness. Measure education, literacy, household budget/storage and digital access separately. A separately randomized AI-versus-human production study would be needed to isolate an AI-specific effect.

Primary outcome: completion of a prespecified previously incomplete preparedness action at four weeks, with optional privacy-preserving verification. Secondary outcomes: comprehension, perceived efficacy, intention, completion of video, distress, reactance and excessive purchasing. Estimate intention-to-treat risk differences and confidence intervals, handle missing data with sensitivity analysis, and test education-by-treatment interactions explicitly. Subgroup interaction power requires additional planning.

## Simulation results
20,000 simulated trials per scenario, two independent binomial arms, two-sided pooled z-test alpha=.05. No real participant data. Baseline 20% and absolute uplifts of 3, 5, 8, 10 percentage points are planning assumptions, not estimated effects.

| Retained N per arm | +3 pp | +5 pp | +8 pp | +10 pp |
|---:|---:|---:|---:|---:|
| 100 | .081 | .131 | .262 | .370 |
| 250 | .130 | .266 | .556 | .736 |
| 500 | .206 | .474 | .844 | .956 |
| 1000 | .373 | .766 | .987 | .999 |
| 2000 | .640 | .966 | 1.000 | 1.000 |

Approximate retained sample per arm for 80% power: 2943 (+3 pp), 1094 (+5 pp), 447 (+8 pp), 294 (+10 pp). With 20% attrition, recruit 3679, 1368, 559, or 368 per arm respectively. These numbers concern the primary pairwise comparison only; three-arm comparisons and moderation need separate power calculations.

## Reproduce
Install numpy, pandas and scipy; run `python simulate.py`. The output is a scenario grid, not a prediction or observed intervention effect.

[Back to Denk Vooruit](../README.md)
