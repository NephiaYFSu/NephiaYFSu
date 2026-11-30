# Denk Vooruit — From Awareness to Action

**Behavioral conversion, motivation and EU27 benchmarking | 30 November 2026**

Independent AI-assisted public-source portfolio analysis, following an academic research proposal. This is not a commissioned evaluation, a primary survey or evidence of campaign causality.

## Executive findings

| Behavior | Netherlands 2024 | Netherlands 2026 | Change |
|---|---:|---:|---:|
| Complete emergency kit | 30% | 44% | +14 pp |
| Complete emergency plan | 5% | 12% | +7 pp |
| Discussion with co-residents | 29% | 41% | +12 pp |
| Drinking water bottles | 28% | 49% | +21 pp |
| Emergency radio | 33% | 52% | +19 pp |

Ipsos January 2026 (N=2,111): 91% received the booklet; 57% of all respondents read or skimmed it. Among readers 58% reported additional action. Multiplication implies approximately 33.1% overall; the report also states 43% overall, an unresolved inconsistency. Do not treat either figure as a reconstructed person-level outcome.

## Diagnose the behavioral barriers

The survey distinguishes nonreaders with no intention to read (unweighted n=200) from readers who took no additional action (n=501). The leading coded reasons include doubts about the usefulness of government information, low perceived need, prior action and costs. These are multiple-response items with different denominators. Prior action is not equivalent to being fully prepared or unprepared.

## Cross-country benchmarks

| Behavior | NL | FI | SE | AT | DK | EU27 |
|---|---:|---:|---:|---:|---:|---:|
| Food/drink stock | 25 | 51 | 43 | 58 | 14 | 29 |
| Water stock | 15 | 35 | 31 | 38 | 8 | 20 |
| Family contact agreement | 12 | 18 | 15 | 29 | 10 | 18 |
| Alerts | 41 | 13 | 18 | 11 | 15 | 11 |
| Training | 14 | 24 | 20 | 12 | 8 | 8 |
| Five or more measures | 20 | 42 | 36 | 37 | 10 | 15 |

Same questionnaire, February–March 2024. The Netherlands ranks first for alerts, joint fourth for training, joint 21st for water, 23rd for family contact planning and ninth for five or more measures. Ranks use competition ranking; ties share ranks. Finland's training network and household guidance, Sweden's sustained civil-preparedness strategy and Austria's concrete household guidance offer testable design ideas, not proof of causal policy effectiveness. Denmark is a useful counterexample; its three-day guidance was issued after this survey.

## Computed exploratory results

Equal-country-weight Pearson correlations, n=27 countries:

| Variables | r |
|---|---:|
| Training and food stocks | .595 |
| Alerts and food stocks | .221 |
| Family contact planning and food stocks | .641 |
| Local-plan awareness and water stocks | .319 |

These are ecological associations, not causal estimates. No individual-level relationship can be inferred. No significance tests or individual regression are calculated from aggregate data. The EU aggregate is excluded from correlations.

## Existing research and a refined research gap

The Dutch qualitative study in April 2026 identifies perceived pressure, war framing and unclear public/private responsibility. The February 2026 Rasch follow-up (analytic N=972) also examines determinants and finds uneven improvement across groups. The 2026 meta-analysis spanning 167 samples and 110,683 individuals highlights efficacy beliefs and social norms as important correlates of preparedness.

The next study should distinguish households that are fully unprepared from those who have taken some, but not all, recommended actions. Interview participants about perceived necessity, response efficacy, financial/storage constraints, reactance and missing action opportunities. Test an autonomy-supportive message, scenario-specific efficacy explanation or action-planning prompt against an informational control in a randomized experiment. Measure verified next-action completion at four weeks, cost and equity outcomes. No experiment has yet been conducted.

## Reproduce

Run `pip install -r requirements.txt` and `python analyze.py`.

- [EU27 data](eu_preparedness.csv)
- [Dutch campaign indicators](dutch_campaign.csv)
- [Barrier data](dutch_barriers.csv)
- [Action and feasibility](dutch_steps.csv)
- [Python analysis](analyze.py)

Data are manually transcribed published rounded percentages; not respondent-level data. Multiple-choice responses overlap. Country estimates precede the Dutch campaign and several later policy changes. PDF screenshot retrieval failed for some pages; corresponding values were transcribed from parsed tables. Source documents and co-authored internal files are not reproduced.

## Sources

- [CommunicatieRijk, 4 June 2026](https://www.communicatierijk.nl/actueel/nieuws/2026/06/04/mensen-bereiden-zich-voor-op-noodsituaties)
- [Ipsos I&O flash survey, January 2026, figures 1–3, 10–12](https://www.nctv.nl/documenten/2026/04/07/rapport-flitspeiling-denk-vooruit-informatieboekje)
- [Special Eurobarometer 547, QC6 p.52 and Q6T p.53](https://europa.eu/eurobarometer/surveys/detail/3228) · [Full report mirror](https://ambientenonsolo.com/wp-content/uploads/2024/10/Disaster-risk-awareness-preparedness-EU-population_SP547_report_en.pdf)
- [NCTV qualitative research](https://english.nctv.nl/documents/2026/09/02/in-depth-study-of-resistance-to-emergency-preparedness) · [Government summary](https://zoek.officielebekendmakingen.nl/kst-29653-93.html)
- [Behavior Change Group, Rasch follow-up](https://www.rijksoverheid.nl/site/binaries/site-content/collections/documents/2026/04/13/denk-vooruit---herhaalrapportage---rasch-2026/Denk%2Bvooruit%2BRapportage%2B-%2BHerhaalanalyse%2BRasch%2BWeerbaarheid.pdf)
- [Finland training](https://72tuntia.fi/en/training/) · [2025 household survey](https://www.spek.fi/en/one-in-two-finnish-households-have-taken-self-preparedness-measures-to-cope-for-72-hours/)
- [Sweden household preparedness](https://www.mcf.se/en/advice-for-individuals/home-preparedness--prepping-for-at-least-a-week/basics-of-home-emergency-preparedness/)
- [Austria](https://zivilschutz.at/thema/krisenfester-haushalt/) · [Denmark](https://www.brs.dk/da/nyheder/2024/forberedt-paa-kriser/)
- [2026 meta-analysis](https://doi.org/10.1038/s43247-025-03151-x)
- [JRC behavioral insights](https://policy-lab.ec.europa.eu/stories/beyond-warnings-crucial-role-behavioural-insights-disaster-preparedness-2025-07-10_en)

[Back to profile](../../README.md)

## Follow-up intervention research

[AI-generated microdrama: literature, experimental design and Monte Carlo power simulation](short-drama/README.md)
