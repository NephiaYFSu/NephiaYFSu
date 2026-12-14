# Pixel Tablet — behavioural-science research protocol

**Status:** prospective research plan. None of the following interviews, usability trials, home-use tests, sensory studies or discrete-choice experiments has yet been conducted.

## Decision
How can a future home-centric tablet deliver recognizable everyday value to different households without creating purchase and interaction friction?

## Phase 1 — Qualitative discovery (proposed)
Recruit 6–8 people each from: dock-using tablet owners, conventional-tablet users, and non-buyers who considered a hybrid tablet. Use purposive cohorts. Contextual interviews and 7-day diaries will examine where devices live, charging/handoffs, recipes, entertainment, smart-home control, and reasons for switching devices. Elicit specific incidents using open-ended questions. Synthesize task × context × barrier × opportunity, preserving counterexamples.

## Phase 2 — UX experiments (proposed)
**Hick–Hyman, navigation and choice.** Participants complete equivalent smart-home tasks in prototypes with (a) shallow menus and (b) categorized menus. Counterbalance order and labels. Measure task success, correct-action latency, number of wrong paths, workload and confidence. Fit log2(n+1) for comparable simple choice trials, considering visual search, semantics and extra layers in broader navigation.

**Fitts, docked touch targets.** In a docked tablet simulation vary effective target width (e.g. 28 / 44 / 60 px) and start-to-target amplitude (e.g. 160 / 280 px); calibrate these illustrative geometries to the device and pixel density. Record pointing/movement time, first-touch accuracy, correction taps, and arm reach under sitting and standing conditions. Model observed movement time against log2(1+A/W), with participant effects and speed–accuracy trade-offs.

**JND, display and sound.** Using calibrated equipment, run randomized 2-alternative forced-choice discrimination trials at controlled brightness, content, volume, and ambient conditions. Fit a psychometric curve, defining a 75%-correct difference threshold. Estimate Weber ratio ΔI/I from observed discrimination thresholds. Assess preference and discriminability separately.

## Phase 3 — Consumer concept validation (proposed)
Randomized discrete-choice task contrasting optional dock, accessory availability, price, entertainment, smart-home integration, productivity support, with a no-purchase option. Include comprehension checks and test heterogeneity by actual use context and existing ecosystem. Estimate stated choice preferences within the experimental sample.

## Behavioural framework
| Theory | Measured construct | Hypothesized relevance | Boundary |
|---|---|---|---|
| Hick–Hyman | simple choice reaction time / information bits | navigation uncertainty | semantic search and hierarchical paths go beyond Hick |
| Fitts | movement time, target size/distance | docked reach and touch accuracy | calibrated geometry |
| JND / Weber | 2AFC threshold and perceived difference | whether hardware improvements are noticeable | discrimination threshold |
| Cognitive load | errors and subjective workload | learning hub controls | combine behavioral and workload measures |
| Recognition over recall | navigation missteps, recall and findability | labeled shortcuts vs remembered gestures | familiarity confounds |
| Mental models / expectation confirmation | expected versus experienced dock capabilities | standalone dock assumption; post-use disconfirmation | test mechanisms experimentally |
| Prospect theory / loss aversion | willingness to trade off price and dock utility | bundling penalties and perceived unwanted costs | reference point must be measured |
| TAM / perceived value | perceived usefulness, ease, intention | purchase and continued usage | stated intention and behavioral follow-up |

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
Evidence comes from selected public reviews and retrospective product comparisons. The proposed interviews, reaction-time tasks and JND measurements form the next phase of the UX research protocol.

## Moderator guide and decision rule

Obtain consent for task observation separately from recording. Use a test account and synthetic home devices. No personal notifications or private household data. Ask participants to walk through their last device handoff. What prompted the switch? Where did they expect audio to continue? What would they check before buying a dock? Which alternative would they choose at the same price?

Show one randomized purchase page before any demonstration. Have participants predict availability of playback, charging and controls after detachment. Score against a verified capability checklist, then observe an unassisted kitchen-timer task and room change. Record success, first incorrect action, time and a brief workload rating. Ask what surprised them after the task. Avoid teaching the second condition through the first for comprehension. Counterbalance motor trials separately.

Pilot wording before powering a between-person test of correct capability predictions. Set the minimum useful improvement with support and design teams. Adopt the page only if the lower confidence limit clears that hurdle without increasing accessibility failures. For perception use randomized left/right forced choices with calibrated stimuli and participant-level uncertainty. Save consented trials privately, apart from aggregate ratings and calculated indices.
