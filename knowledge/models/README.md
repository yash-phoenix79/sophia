# SOPHIA — Model, principle and method catalog

**Snapshot: 2026-12-26 (updated after batch 1).** 113 distinct catalog IDs: 34 with notes (all note standard v2, status draft) and 79 discovery candidates. Counts are catalog rows, not mastery, evidence quality or operational AI coverage. Rows marked *Draft v2* link to their note; the validator checks that catalog and notes agree.

Read [source and tool decisions](../../docs/research/mental-model-sources-and-tooling.md), [typed relationship graph](GRAPH.md), and [starter knowledge map](../README.md). Open the repository root as an Obsidian vault and optionally open [the published-note Bases view](Published%20models.base) from within Obsidian; the actual client import/render test remains pending. Ordinary Markdown readers need no plugin. Candidate entries deliberately have no placeholder note file or broken link: they are discovery/index records, not sources for factual guidance. A source marker is a pointer for screening, never proof of coverage, license or validation.

**Use:** match the actual situation to the recognition cues; read one or two published notes and follow only useful relationships. If a candidate is selected, verify the relevant primary evidence rather than claiming SOPHIA already contains it. Keep generic source and personal records separate. Prefer ordinary direct help if no concept is relevant. Alias resolution before promoting candidates; do not force every category into every question.

Source keys: **U** user-specified Untools topics; **FS** Farnam Street discovery; **TK** ThinkingKit discovery; **P** Principles.com normative discovery; **HB** HBCP/BCIO research or specific identifiers; **SC discovery** Society Explained as an avenue for source research (individual entry correspondence not asserted); **R** general prior foundational concept inventory, no attribution to a specific external catalog; **Research** the [evidence register](../../docs/research/evidence-and-open-source-landscape.md); **Simon/Meadows/Michie** primary/conceptual source in corresponding note; **original** independently framed candidate. These titles and short routing cues are original organization of general concepts, not reproduced descriptions, collections or graph edges from any provider.

## Published knowledge and discovery catalog

### Behavior & motivation

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `action-planning-bct` | Action planning BCT | method | plan a behavior in context | Candidate | HB: BCIO_007010 |
| `behavior-goal-setting-bct` | Behavior goal setting BCT | method | set a behavior goal | Candidate | HB: BCIO_007003 |
| `com-b` | [COM-B](../learning/com-b.md) | model | capability; opportunity; motivation | Expanded v1 | HB; Michie |
| `implementation-intentions` | [Implementation intentions](../learning/implementation-intentions.md) | method | action cue; intention gap | Starter note | Starter pack |
| `progress-monitoring` | Progress monitoring | method | observe outcomes; adjust | Candidate | Research |
| `self-determination` | Self-determination theory | theory | autonomy; competence; relatedness | Candidate | Research |

### Biology & capacity

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `energy-management` | Capacity and energy management | principle | capacity constraints; sustainable effort | Candidate | R |
| `neuroplasticity` | Neuroplasticity | scientific-concept | adaptation; learning | Candidate | R |
| `sleep` | [Sleep and recovery](../health/sleep.md) | principle | recovery; capacity | Starter note | Starter pack |
| `absolute-vs-relative-risk` | [Absolute versus relative risk](../health/absolute-vs-relative-risk.md) | scientific-concept | a drug halves risk; reading health headlines | Draft v2 | R |
| `dose-response` | [Dose-response](../health/dose-response.md) | scientific-concept | how much is too much; toxicity; exercise or drug amount | Draft v2 | R |

### Communication & relationships

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `active-listening` | Active listening | method | understand before replying | Candidate | original candidate |
| `conflict-resolution-diagram` | Conflict resolution diagram | method | underlying needs; alternatives | Candidate | U |
| `minto-pyramid` | Minto Pyramid | method | structured communication | Candidate | U |
| `situation-behavior-impact` | Situation–Behavior–Impact | method | specific, nonjudgmental feedback | Candidate | U |
| `storytelling-persuasion` | Storytelling and persuasion | method | explain; influence ethically | Candidate | R |

### Decision & judgment

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `bounded-rationality` | Bounded rationality | theory | limited time and information | Candidate | Simon; TK |
| `circle-of-competence` | [Circle of competence](../decision/circle-of-competence.md) | heuristic | scope of expertise | Draft v2 | FS; TK |
| `cynefin` | Cynefin framework | framework | context-dependent response | Candidate | U |
| `decision-matrix` | Decision matrix | method | criteria; alternatives | Candidate | U |
| `eisenhower-matrix` | Eisenhower matrix | framework | urgency versus importance | Candidate | U |
| `hard-choice-model` | Hard choice model | framework | incommensurable criteria | Candidate | U |
| `impact-effort-matrix` | Impact–effort matrix | framework | priority; constrained effort | Candidate | U |
| `ooda-loop` | OODA loop | framework | observe; orient; time-sensitive action | Candidate | U |
| `pareto-principle` | Pareto principle | heuristic | unequal contribution; priorities | Candidate | TK |
| `satisficing` | [Satisficing](../decision/satisficing.md) | mental-model | acceptable threshold; search cost | Expanded v1 | TK; Simon |
| `second-order-thinking` | [Second-order thinking](../decision/second-order-thinking.md) | method | downstream consequences; delayed impact | Draft v2 | U; FS |
| `six-thinking-hats` | Six Thinking Hats | method | multiple perspectives; group process | Candidate | U |

### Economics & strategy

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `adverse-selection` | Adverse selection | model | pre-transaction hidden information | Candidate | R |
| `comparative-advantage` | Comparative advantage | formal-model | relative opportunity costs | Candidate | R |
| `compounding-real-value` | [Compounding and real value](../finance/compounding-real-value.md) | quantitative-method | accumulation; inflation; growth | Starter note | Starter pack |
| `diminishing-returns` | Diminishing marginal returns | formal-model | marginal contribution | Candidate | R |
| `game-theory` | Game theory | formal-model | strategic interaction | Candidate | R |
| `incentives` | [Incentives](../economics/incentives.md) | mental-model | payoffs; behavior | Draft v2 | R |
| `leverage` | Leverage | mental-model | effect per unit input; counter-risk | Candidate | R |
| `moral-hazard` | Moral hazard | model | post-transaction hidden action | Candidate | R |
| `network-effects` | Network effects | model | value changes with participation | Candidate | R |
| `opportunity-cost` | [Opportunity cost](../decision/opportunity-cost.md) | mental-model | scarce resources; trade-offs | Starter note | Starter pack |
| `principal-agent` | Principal–agent problem | model | delegation; incentive misalignment | Candidate | R |
| `skin-in-the-game` | Skin in the game | heuristic | exposure; incentive alignment | Candidate | R |

### Engineering & technology

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `idempotency` | [Idempotency](../engineering/idempotency.md) | concept | retry; duplicate side effects | Starter note | Starter pack |
| `invariants` | [Invariants](../engineering/invariants.md) | concept | correctness; state transition | Starter note | Starter pack |
| `ishikawa-diagram` | Ishikawa diagram | method | possible causes; investigation | Candidate | U |
| `morphological-analysis` | Morphological analysis (Zwicky box) | method | combine design parameters | Candidate | U |
| `technology-feature-judgment` | [Technology and feature judgment](../engineering/technology-selection.md) | playbook | selection; reuse; trade-offs | Starter note | Starter pack |
| `littles-law` | [Little's Law](../engineering/littles-law.md) | formal-model | queue length; wait time; work in progress | Draft v2 | R |

### Epistemology & reasoning

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `abstraction-laddering` | Abstraction laddering | method | change level of problem framing | Candidate | U |
| `first-principles-thinking` | [First-principles thinking](../decision/first-principles-thinking.md) | framework | test assumptions; reconstruct | Expanded v1 | U; FS |
| `inversion` | [Inversion](../reasoning/inversion.md) | method | failure prevention; opposite question | Draft v2 | U; FS |
| `issue-trees` | Issue trees | method | decompose questions | Candidate | U |
| `ladder-of-inference` | Ladder of inference | framework | observations to conclusions | Candidate | U |
| `map-vs-territory` | [Map versus territory](../reasoning/map-vs-territory.md) | mental-model | representation versus reality | Draft v2 | FS |
| `occams-razor` | [Occam's razor](../reasoning/occams-razor.md) | heuristic | competing explanations; simplicity | Draft v2 | TK |
| `productive-thinking-model` | Productive Thinking Model | framework | creative problem framing | Candidate | U |
| `revise-beliefs-with-evidence` | [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) | principle | contradictory observations; correction | Expanded v1 | P; original |
| `hanlons-razor` | [Hanlon's razor](../reasoning/hanlons-razor.md) | heuristic | attributing malice; blame after a failure | Draft v2 | FS |

### Learning & cognition

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `analogical-transfer` | Analogical transfer | method | structural similarity; limits | Candidate | Research |
| `anchoring` | Anchoring | empirical-effect | initial reference affects estimate | Candidate | R |
| `availability-heuristic` | Availability heuristic | heuristic | salient examples; perceived frequency | Candidate | R |
| `cognitive-dissonance` | Cognitive dissonance | theory | inconsistent beliefs; behavior | Candidate | R |
| `cognitive-load` | Cognitive load | theory | working-memory constraints | Candidate | Research |
| `concept-map` | Concept map | method | concept relations; study | Candidate | U |
| `confirmation-bias` | Confirmation bias | bias | selective evidence | Candidate | R |
| `deliberate-practice` | Deliberate practice | method | targeted practice; specific feedback | Candidate | R |
| `spaced-practice` | Distributed practice | method | delayed retention | Candidate | Research |
| `mastery-and-motivation` | Mastery and motivation | principle | craft; sustainable engagement | Candidate | R |
| `pattern-recognition` | Pattern recognition | concept | inductive recognition; false patterns | Candidate | R |
| `retrieval-practice` | [Retrieval practice](../learning/retrieval-practice.md) | method | recall; independent application | Starter note | Starter pack |
| `sunk-cost-fallacy` | [Sunk-cost fallacy](../learning/sunk-cost-fallacy.md) | empirical-effect | past effort; continuing decisions | Draft v2 | R |

### Physics & mathematics

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `entropy` | Entropy | scientific-concept | disorder metaphor must be scoped | Candidate | R |
| `local-global-optima` | Local vs global optima | formal-model | optimization landscape; search | Candidate | R |
| `power-laws` | Power laws | formal-model | heavy-tailed distribution; scaling | Candidate | R |

### Probability & evidence

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `base-rates` | [Base-rate thinking](../decision/base-rates.md) | mental-model | prior probability; uncertain forecast | Starter note | Starter pack |
| `bayesian-updating` | Bayesian updating | formal-model | evidence updates prior | Candidate | R |
| `calibration` | Calibration | method | probability reliability | Candidate | R |
| `expected-utility` | Expected utility | formal-model | preference; uncertain outcome | Candidate | R |
| `expected-value` | [Expected value](../probability/expected-value.md) | formal-model | weighted outcomes | Draft v2 | R |
| `monte-carlo` | Monte Carlo simulation | method | uncertain inputs; simulation | Candidate | R |
| `probabilistic-thinking` | Probabilistic thinking | framework | uncertainty; distributions | Candidate | R |
| `reference-class-forecasting` | Reference-class forecasting | method | outside-view estimation | Candidate | R |
| `regression-to-mean` | [Regression to the mean](../probability/regression-to-mean.md) | formal-model | extremes; repeated observations | Draft v2 | R |
| `signal-noise` | Signal versus noise | mental-model | measurements; uncertainty | Candidate | R |
| `survivorship-bias` | [Survivorship bias](../probability/survivorship-bias.md) | bias | missing unsuccessful observations | Draft v2 | R |

### Product & strategy

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `confidence-speed-quality` | Confidence and speed–quality trade-off | heuristic | uncertainty; quality; decision reversibility | Candidate | U |
| `nonlinear-careers` | Nonlinear career development | mental-model | path dependence; opportunity | Candidate | R |
| `working-backwards-prfaq` | [Working Backwards](../product/working-backwards.md) | playbook | problem framing; discovery | Starter note | Starter pack |

### Risk & resilience

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `antifragility` | Antifragility | heuristic | benefit from certain variability; limits | Candidate | R |
| `asymmetric-outcomes` | Asymmetric outcomes | mental-model | uneven downside and upside | Candidate | R |
| `diversification` | [Diversification](../finance/diversification.md) | mental-model | concentration; correlated exposures | Starter note | Starter pack |
| `lindy-effect` | Lindy effect | heuristic | survival conditioning; scope | Candidate | R |
| `margin-of-safety` | [Margin of safety](../risk/margin-of-safety.md) | heuristic | uncertainty buffer | Draft v2 | R |
| `optionality` | Optionality | mental-model | preserve future choices | Candidate | R |
| `premortem` | Pre-mortem | method | imagine failure; diagnose reasons | Candidate | R |
| `redundancy` | Redundancy | concept | failure tolerance; correlated risks | Candidate | R |
| `reversibility` | Reversibility | heuristic | undo cost; commitment | Candidate | R |

### Society & cooperation

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `collective-action` | Collective action | model | coordination; shared benefit | Candidate | SC discovery |
| `institutions` | Institutions and rules | concept | governance; incentives | Candidate | SC discovery |
| `signaling` | Signaling | model | observable signals; hidden information | Candidate | R |
| `social-norms` | Social norms | concept | group expectations; influence | Candidate | SC discovery |
| `tragedy-of-commons` | Tragedy of the commons | model | shared resource; governance | Candidate | R; TK |

### Systems & complexity

| Stable ID | Model / principle | Kind | Recognize when | Status | Discovery |
|---|---|---|---|---|---|
| `balancing-feedback-loop` | Balancing feedback loop | model | counteracting disturbance | Candidate | U; Meadows |
| `bottlenecks` | [Bottlenecks and constraints](../systems/bottlenecks.md) | model | limiting throughput | Draft v2 | R |
| `bounded-flow` | [Bounded flow](../engineering/bounded-flow.md) | model | queues; overload | Starter note | Starter pack |
| `connection-circles` | Connection circles | method | causal hypotheses; loops | Candidate | U |
| `delays` | Delays | concept | lag between cause and effect | Candidate | R |
| `emergence` | Emergence | concept | collective behavior | Candidate | R |
| `feedback-loops` | [Feedback loops](../systems/feedback-loops.md) | model | causal cycle; stability; change | Expanded v1 | U; Meadows |
| `goodhart-law` | [Goodhart's law](../systems/goodhart-law.md) | heuristic | proxy becomes target | Draft v2 | R |
| `iceberg-model` | Iceberg model | framework | events; patterns; structures | Candidate | U |
| `nonlinearity` | Nonlinearity | concept | non-proportional response | Candidate | R |
| `reinforcing-feedback-loop` | Reinforcing feedback loop | model | amplification | Candidate | U; Meadows |
| `stocks-and-flows` | Stocks and flows | model | accumulation; rates | Candidate | R |
| `systems-thinking` | Systems thinking | framework | whole; boundaries; interactions | Candidate | R |

## Untools coverage audit

All 25 founder-supplied topic names have a mapping, whether published or candidate. The feedback-loop family has distinct parent and two subtype IDs; the 25 source topics are not counted as 25 new completed notes. The Zwicky box is indexed under morphological analysis with its alias. The catalog retains distinctions between procedures and models; source labels aren't evidence of effectiveness. No external templates, descriptions, diagrams, exercises or proprietary compilation copied.

## Principle and knowledge lifecycle

Candidate → screened → original draft → source/rights/privacy reviewed → published starter/expanded → corrected, superseded or withdrawn when justified. Application, mastery and verified outcomes are separate private states, never inferred from publication. No mandatory review schedule, new tracker, full-site scrape, or automatic public write. Content development priority is task relevance, prerequisite order, quality of evidence and actual use, not catalog size.
