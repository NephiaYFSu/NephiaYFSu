# Cat memes, emotion and charitable giving

**Independent undergraduate Signature Work | Duke University & Duke Kunshan University | 2025**  
**Research area:** affective framing, prosocial decision-making, online survey experiments

## Research question

Can a positive cat meme prompt a higher charitable allocation than a negative appeal or the same image without a caption?

My research explored how emotional valence and presentation format may shape prosocial decisions in an animal-welfare context in urban China.

## Study design

- **Stimulus-validation pilot:** `N = 516`, rating cat memes and matched source images on valence and arousal. Pilot results are **not independently reanalysed in this repository**.
- **Main study:** five between-participant conditions, positive memes, positive images, negative memes, negative images, and a neutral-text control.
- **Analytic dataset:** `N = 592` in the archived filtered SPSS file. No additional exclusions are applied in the reproduction script.
- **Outcome:** incentive-framed donation allocation from ¥0 to ¥5. It is not a verified transfer of charitable funds.

## Main-study findings

| Experimental condition | N | Mean allocation (¥) | SD |
|---|---:|---:|---:|
| Neutral control | 99 | 3.232 | 1.817 |
| Positive memes | 111 | **4.198** | 1.166 |
| Positive images | 155 | 3.400 | 1.850 |
| Negative memes | 127 | 3.307 | 1.888 |
| Negative images | 100 | 3.510 | 1.839 |

Five-group ANOVA: **F(4, 587) = 5.530, p = .000225, η² = .0363.** The positive-meme group had the largest mean allocation. Against the neutral control, its average was approximately **29.9% higher in this simulated allocation task** (not a real-world donation conversion rate).

Bonferroni-adjusted comparisons across all ten pairs (positive memes versus):

| Comparison | Mean difference (¥) | Adjusted p |
|---|---:|---:|
| Neutral control | +0.966 | .000693 |
| Positive images | +0.798 | .002530 |
| Negative memes | +0.891 | .000938 |
| Negative images | +0.688 | .043488 |

The original report's ANOVA residual degrees of freedom were incorrect; the analysis using all 592 filtered cases gives 587. A Welch ANOVA was also used as an unequal-variance sensitivity check. An exploratory analysis of the four visual-stimulus conditions considered the **valence × format** interaction. This is separate from the primary five-group comparison.

**Interpretive limits:** This research does not establish a confirmed empathy mediation mechanism, psychological numbing, uniquely Chinese cultural causation, or verified monetary donations. Mechanism claims need dedicated tests. The saved donation variable is encoded 1–6, transformed as `DONATION - 1` to the intended 0–5 yuan allocation scale; this mapping should be checked against the original survey response labels before publication.

## Reproduce the analysis locally

1. Install Python 3.10+ and the libraries in [requirements.txt](requirements.txt).
2. Place the **private** file `ys360_Su_2025_Nisa_MainStudyDataFiltered.sav` in a local `private_data/` folder. This file must **not** be committed.
3. Run:

```bash
pip install -r requirements.txt
python analyze.py --input private_data/ys360_Su_2025_Nisa_MainStudyDataFiltered.sav --output results
```

The script generates CSV tables and reports the ANOVA, variance tests, pairwise comparisons and exploratory interaction. `FILTER_$` is intentionally **not applied**: the input dataset is already the 592-row filtered file and the five groups must all be included.

## Public-release policy

This repository publishes **analysis code and group-level aggregates only**. It does not publish participant records, IP addresses, individual responses, unredacted Qualtrics exports, raw SPSS output, or internal files. The raw data remain available only to authorised researchers.

## Why this matters for product research

The format in which information is presented can change how people respond to otherwise related visual material. This study demonstrates my approach to designing comparisons, operationalising behaviour, checking model assumptions and distinguishing statistical evidence from explanations that remain hypotheses.
