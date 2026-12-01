# Google Pixel Tablet — Consumer Insights × Human Factors

**A completed public-source exploratory analysis, extended into a reproducible behavioural-science UX research programme.**  
**Context:** Independent follow-up to a Utrecht University Research in a Corporate Setting project option (2026). The course group's implemented work focused on Denk Vooruit, **not** a commissioned Google user test.

## Why this project?

The Pixel Tablet was launched as both a handheld tablet and a docked home display. The commercially relevant problem is not simply whether hardware specs were good: **for whom does the home-dock concept solve a problem, which expectations does it create, and does that value justify the bundle price?**

Google launched a US $499 tablet+dock bundle in 2023 and announced an optional $399 standalone tablet in May 2024. The difference is between configurations, not evidence that a $100 discount caused higher adoption.

## What I actually analyzed

1. **Consumer evidence:** coded five editorial reviews, three community discussion excerpts and one retail review-page excerpt (thematic convenience sample; no interviews conducted).
2. **Retail ratings:** curated Best Buy rating counts for two different listings. Dock-bundle: **394 ratings, 4.492/5**; standalone: **304 ratings, 4.641/5**. The approximately 4.77 percentage-point higher 4–5-star share for the latter is descriptive, not a causal bundle effect.
3. **Competitive context:** public specifications, pricing narratives and tablet market snapshots. The selected 2025–26 tablets are retrospective landscape comparisons, **not** matched 2023 launch competitors.
4. **Theory-to-measurement:** new [research protocol](study_protocol.md) and [Python human-factors toolkit](human_factors.py), explicitly distinguishing mathematical illustrations from observed research.

### Qualitative signals, not population estimates

All five sampled editorial reviews mention **display, productivity and dock limitations**, and all five also recognize **some dock value**. Concerns about price and app optimization appear in three each. These counts reflect the small selected documents, not a prevalence rate among users.

### Research decisions at a glance

| User question | Theory | Proposed test | Product implication if supported |
|---|---|---|---|
| Is the home-control interface easy to navigate? | Hick–Hyman; recognition over recall | matched tasks, navigation structures, errors and latency | reorganize frequent controls |
| Can users hit shortcuts comfortably at dock distance? | Fitts; anthropometrics | vary A/W and posture; first-tap accuracy | improve targets and reachable layouts |
| Would a better screen/speaker be worth the cost? | JND/Weber + perceived value | calibrated 2AFC discrimination **and** preference testing | prioritize perceptible, valued upgrades |
| Does docking fit actual households? | mental models, situated behaviour | contextual interviews/home-use diary | clarify hub proposition and transitions |
| Is the bundle worth buying? | TAM/perceived value, choice architecture | price × dock × accessories DCE, no-purchase option | segment offers and optional dock |

Hick's law is a limited choice-reaction model, not a universal rule that 'fewer choices equals better UX'. A display's refresh-rate difference is **not** a measured just-noticeable difference. Product recommendations are hypotheses until tested with users.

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

The example values generated in `illustrate` mode are **model inputs and indices**, not findings about Pixel users.

## Key sources
- [Google's 2023 launch description](https://blog.google/products-and-platforms/devices/pixel/google-pixel-tablet/)
- [Google standalone configuration (May 2024)](https://support.google.com/googlepixeltablet/thread/273322873/pixel-tablet-is-now-available-as-a-standalone-and-expands-to-spain-and-italy?hl=en)
- [Liu et al. (2020): How Relevant Is Hick's Law for HCI?](https://perso.telecom-paristech.fr/rioul/publis/202001liugoririoulbeaudouinlafonguiard.pdf)
- [Seow (2005): Hick–Hyman and Fitts in HCI](https://doi.org/10.1207/s15327051hci2003_3)
- Individual public-document sources are linked in [evidence.csv](evidence.csv); further limitations in [results.md](results.md).

No participant raw records or sensitive client documents are shared. This is an independent case study, **not** an internal Google report or completed usability study.

[Back to portfolio](../../README.md)
