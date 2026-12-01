# Pixel Tablet — behavioural-science research protocol

**Status:** prospective research plan. None of the following interviews, usability trials, home-use tests, sensory studies or discrete-choice experiments has yet been conducted.

## Decision
How can a future home-centric tablet deliver recognizable everyday value to different households without creating purchase and interaction friction?

## Phase 1 — Qualitative discovery (proposed)
Recruit 6–8 people each from: dock-using tablet owners, conventional-tablet users, and non-buyers who considered a hybrid tablet. Separate cohorts intentionally; do not claim population representativeness. Contextual interviews and 7-day diaries will examine where devices live, charging/handoffs, recipes, entertainment, smart-home control, and reasons for switching devices. Use real incidents, not leading preference questions. Synthesize task × context × barrier × opportunity, preserving counterexamples.

## Phase 2 — UX experiments (proposed)
**Hick–Hyman, navigation and choice.** Participants complete equivalent smart-home tasks in prototypes with (a) shallow menus and (b) categorized menus. Counterbalance order and labels. Measure task success, correct-action latency, number of wrong paths, workload and confidence. Fit log2(n+1) only for comparable simple choice trials; real navigation includes visual search, semantics and extra layers. More choices do not automatically mean a worse interface.

**Fitts, docked touch targets.** In a docked tablet simulation vary effective target width (e.g. 28 / 44 / 60 px) and start-to-target amplitude (e.g. 160 / 280 px); **illustrative** geometries must be calibrated for the rendered device and its pixel density. Record pointing/movement time, first-touch accuracy, correction taps, and arm reach under sitting and standing conditions. Model MT against log2(1+A/W), with participant effects and speed–accuracy trade-offs. Do not present predicted difficulty in bits as an observed movement-time result.

**JND, display and sound.** Using calibrated equipment, run randomized 2-alternative forced-choice discrimination trials at controlled brightness, content, volume, and ambient conditions. Fit a psychometric curve, defining a 75%-correct difference threshold. Weber ratio is then measured ΔI/I, **not inferred from a 60-versus-90-Hz marketing comparison**. Also assess preference separately from discriminability; noticeable ≠ desirable.

## Phase 3 — Consumer concept validation (proposed)
Randomized discrete-choice task contrasting optional dock, accessory availability, price, entertainment, smart-home integration, productivity support, with a no-purchase option. Include comprehension checks and test heterogeneity by actual use context and existing ecosystem. Avoid claiming conversion-rate causality from small samples or retailer ratings.

## Behavioural framework
| Theory | Measured construct | Hypothesized relevance | Boundary |
|---|---|---|---|
| Hick–Hyman | simple choice reaction time / information bits | navigation uncertainty | semantic search and hierarchical paths go beyond Hick |
| Fitts | movement time, target size/distance | docked reach and touch accuracy | geometry must be measured, not guessed |
| JND / Weber | 2AFC threshold and perceived difference | whether hardware improvements are noticeable | not a choice/preference theory |
| Cognitive load | errors and subjective workload | learning hub controls | cannot infer load from clicks alone |
| Recognition over recall | navigation missteps, recall and findability | labeled shortcuts vs remembered gestures | familiarity confounds |
| Mental models / expectation confirmation | expected versus experienced dock capabilities | standalone dock assumption; post-use disconfirmation | qualitative evidence does not prove causal mechanism |
| Prospect theory / loss aversion | willingness to trade off price and dock utility | bundling penalties and perceived unwanted costs | reference point must be measured |
| TAM / perceived value | perceived usefulness, ease, intention | purchase and continued usage | self-report intentions are not actual sales |

## Analysis plan
- Compare task-time distributions and errors with mixed models; include device and prior experience.
- Predefine exclusions (e.g. lost touch-tracking trials) and report denominators per measure.
- Report confidence intervals, effect sizes, model diagnostics and counterevidence.
- Register primary task success and time outcomes before recruitment.
- Analyse price-bundle trade-offs using choice data with a no-buy alternative.
- Document unobserved, theoretical, documentary, and direct-user findings separately.

## Proposed decisions
1. Test whether simplifying high-frequency smart-home actions improves real task completion.
2. Increase docked touch target size only if measured accuracy/speed improves materially.
3. Validate perceptual display or audio gains **before** proposing costly hardware upgrades.
4. Clarify dock's limitations and optionally price it as an accessory.
5. Segment by actual household habits; avoid a generic 'everyone tablet'.

## Research integrity
Public reviews are document-level examples, not randomly sampled users; current comparison models often postdate the 2023 launch. No official Google sales numbers, commissioned Google research, Pixel user-interview datasets, or measured reaction-time/JND results are available in this repository.
