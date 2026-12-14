# Google Pixel Tablet — Consumer Insights × Human Factors

## What should the bundle explain before purchase?

**Mechanism.** A visible speaker can imply independent playback. The sound and charging benefits of a dock can coexist with an incorrect mental model of what survives detachment.

### Evidence and method

[Source-coded needs](../../results/needs.csv) · [Rating uncertainty](../../results/ratings_delta.csv) · [Design simulator](scenario.py) · [Rebuild](../../RESEARCH.md)

All five editorial sources mention both dock benefits and limitations. Three discuss price. Source counts measure recurring topics across reviews. Compare the 394 bundle and 304 standalone ratings using a 2 × 5 chi-square test and 10,000 independent within-listing multinomial resamples. Selection by price, purchase period, variant and reviewer motivation can shift the distributions. Pointwise intervals condition on the observed mix.

### Results and prioritization

1. **Expectation accuracy first.** Bundle minus standalone mean stars is −.149 (95% interval −.285 to −.013). Distribution association is small (Cramér’s V .129). Show a docked versus detached capability table before checkout and measure comprehension.
2. **Control access next.** Five-star share differs by −9.4 percentage points, while four-or-more differs by −4.8. Investigate friction in otherwise positive household use. Compare a larger primary control and progressive disclosure with the current menu. Track errors, completion, workload and accessibility.
3. **Price architecture after comprehension.** Test standalone, optional dock and bundle choices with randomized prices and an opt-out. Estimate preference conditional on correct feature knowledge. Avoid interpreting historical launch prices as willingness to pay.

**中文摘要**　两个列表的评分分布有差异，购买者自选限制了因果解释。先验证用户能否理解脱离底座后保留的功能，再测试操作成本与价格权衡。理论指数与真实评分独立展示。


**A completed public-source exploratory analysis, extended into a reproducible behavioural-science UX research programme.**  
**Context:** Independent follow-up to a Utrecht University Research in a Corporate Setting project option (2026), using public product and consumer evidence.

## Why this project?

The Pixel Tablet was launched as both a handheld tablet and a docked home display. The central product question is: **for whom does the home-dock concept solve a problem, which expectations does it create, and does that value justify the bundle price?**

Google launched a US $499 tablet+dock bundle in 2023 and announced an optional $399 standalone tablet in May 2024, offering two configurations with different price–feature trade-offs.

## What I actually analyzed

1. **Consumer evidence:** coded five editorial reviews, three community discussion excerpts and one retail review-page excerpt (thematic convenience sample).
2. **Retail ratings:** curated Best Buy rating counts for two different listings. Dock-bundle: **394 ratings, 4.492/5**; standalone: **304 ratings, 4.641/5**. The latter has a descriptively higher 4–5-star share by approximately 4.77 percentage points.
3. **Competitive context:** public specifications, pricing narratives and tablet market snapshots, including a retrospective comparison with selected 2025–26 models.
4. **Theory-to-measurement:** new [research protocol](study_protocol.md) and [Python human-factors toolkit](human_factors.py), explicitly distinguishing mathematical illustrations from observed research.

### Qualitative signals

All five sampled editorial reviews mention **display, productivity and dock limitations**, and all five also recognize **some dock value**. Concerns about price and app optimization appear in three each. Counts refer to the selected review documents.

### Research decisions at a glance

| User question | Theory | Proposed test | Product implication if supported |
|---|---|---|---|
| Is the home-control interface easy to navigate? | Hick–Hyman; recognition over recall | matched tasks, navigation structures, errors and latency | reorganize frequent controls |
| Can users hit shortcuts comfortably at dock distance? | Fitts; anthropometrics | vary A/W and posture; first-tap accuracy | improve targets and reachable layouts |
| Would a better screen/speaker be worth the cost? | JND/Weber + perceived value | calibrated 2AFC discrimination **and** preference testing | prioritize perceptible, valued upgrades |
| Does docking fit actual households? | mental models, situated behaviour | contextual interviews/home-use diary | clarify hub proposition and transitions |
| Is the bundle worth buying? | TAM/perceived value, choice architecture | price × dock × accessories DCE, no-purchase option | segment offers and optional dock |

Hick's law applies to controlled choice-reaction tasks. Display discriminability calls for a dedicated psychophysical JND study, while product recommendations can be evaluated through user testing.

## Explore the work

- [Research protocol and theory-backed UX study designs](study_protocol.md)
- [Human-factors Python toolkit](human_factors.py)
- [Existing public-source analysis](analyze.py), [coded evidence](evidence.csv), [market snapshot](market.csv), [retail ratings](ratings.csv), [specifications](specs.csv), [computed findings](results.md)
- [Requirements](requirements.txt)

```bash
pip install -r requirements.txt
python analyze.py
python human_factors.py --mode illustrate
# Observed-data analysis requires a separately collected consented CSV:
# python human_factors.py --mode hick --input PRIVATE_TRIALS.csv
```

The `illustrate` mode generates theoretical model inputs and difficulty indices for planning UX measurements.

## Key sources
- [Google's 2023 launch description](https://blog.google/products-and-platforms/devices/pixel/google-pixel-tablet/)
- [Google standalone configuration (May 2024)](https://support.google.com/googlepixeltablet/thread/273322873/pixel-tablet-is-now-available-as-a-standalone-and-expands-to-spain-and-italy?hl=en)
- [Liu et al. (2020): How Relevant Is Hick's Law for HCI?](https://perso.telecom-paristech.fr/rioul/publis/202001liugoririoulbeaudouinlafonguiard.pdf)
- [Seow (2005): Hick–Hyman and Fitts in HCI](https://doi.org/10.1207/s15327051hci2003_3)
- Individual public-document sources are linked in [evidence.csv](evidence.csv); further limitations in [results.md](results.md).

The portfolio includes public-source analysis, a proposed usability study and reusable measurement tools.

[Back to portfolio](../../README.md)
