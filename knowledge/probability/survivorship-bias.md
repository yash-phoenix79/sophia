---
id: survivorship-bias
title: Survivorship bias
kind: bias
domains: [probability, statistics, finance, engineering, health, product]
aliases: [survivor bias, survivorship effect, missing failures, Wald's bullet holes, selection on survival]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: well-established selection effect; documented in Wald's wartime missing-data analysis and in mutual-fund performance research; the popular bullet-hole story is a simplified retelling
summary: When the cases you can see are only those that passed some filter (survived, stayed, succeeded), conclusions drawn from them describe the filter as much as the population, so ask what happened to the ones that did not make it before generalizing.
---

# Survivorship bias

## Essence

You can only study what is still around to be studied. If failures drop out of the data before you look, through crashes, closures, deaths or churn, the remaining sample will look better, safer or more uniform than reality. The missing cases are often where the answer is.

## Origins and first principles

Survivorship bias is a special case of selection bias: the sample was filtered by the outcome you care about. The logic is conceptual and statistical, not psychological. Yet people commit it readily because the missing cases leave no visible trace.

Primitives:

- **Population** of all cases that started (funds launched, planes sent, startups founded, patients diagnosed).
- **Filter** that decides which cases stay observable (survival, staying in business, continuing to report).
- **Correlation** between the filter and the outcome. If dropping out is unrelated to the outcome, the survivors are still a fair sample.

The most cited example is statistician Abraham Wald's work for the Statistical Research Group (SRG) during the Second World War. Mangel and Samaniego (1984) write that Wald "worked on the problem of estimating the vulnerability of aircraft, using data obtained from survivors." The work appeared as a series of SRG memoranda (eight, over 100 pages) and was used in the Second World War and in the wars in Korea and Vietnam. The core difficulty, as they put it, is that "data on downed aircraft are unobservable" ([Mangel & Samaniego 1984](https://doi.org/10.1080/01621459.1984.10478038), read via a [scanned copy](https://people.ucsc.edu/~msmangel/Wald.pdf)).

## How it works

Mechanism (selection effect):

```mermaid
flowchart LR
  P["All cases that started"] --> F{"Filter correlated with outcome"}
  F -->|"passed"| S["Survivors: the only visible data"]
  F -->|"dropped out"| M["Missing cases: no record"]
  S --> C["Conclusion about 'what works' or 'how risky'"]
  M -.->|"omitted"| C
```

The fix is to reconstruct or model the missing part:

1. **Name the filter.** What had to be true for a case to appear in your data?
2. **Ask whether the filter relates to the outcome.** Do failures drop out *because* of the thing you are measuring?
3. **Find the denominator.** How many started? Look for registries, launch lists, intake logs or cohort designs that follow everyone from the start.
4. **Model what is missing** if you cannot observe it. Wald did this with explicit assumptions.

## Case study (documented)

**Case type:** documented

**Situation.** Aircraft returned from missions with hits on the wings, fuselage, engines and other parts. Commanders had to decide where to add armour, and armour adds weight that impairs the mission. They had no data on the aircraft that did not return ([Mangel & Samaniego 1984](https://people.ucsc.edu/~msmangel/Wald.pdf)).

**How the model applied.** Wald treated it as a missing-data estimation problem. His basic equation related the observable fraction of aircraft returning with j hits to the unknown probability of surviving each further hit. His assumptions included that an unhit aircraft always returns. For hit location, he compared where hits landed on returning planes with where hits would be expected to land if they were harmless. The latter could be measured by firing dummy bullets at real aircraft, and he assumed hits to different areas act independently. Mangel and Samaniego explain the idea: "the location of the hits on returning aircraft provides useful information on the vulnerability of various parts of the aircraft." If an area takes fewer hits among survivors than its share of exposure predicts, hits there more often bring the plane down.

The paper's illustrative (hypothetical) data show the logic. The engines are 26.9% of the area but receive only 18.6% of the hits on returning aircraft. The fuselage is 34.6% of the area and receives 38.2% of hits. The engine shortfall among survivors points to engine hits being more lethal.

**Outcome.** Mangel and Samaniego conclude that Wald's treatment "was definitive" for these problems, and they report the methods were used in later wars. They do not report specific armour changes, so none are claimed here.

**Counterfactual.** Reading the returning planes naively ("armour where the holes are") would reinforce the areas that can absorb hits. The method points toward areas where hits are missing from the survivors.

**On the popular version.** Retellings often compress this to a single remark by Wald and illustrate it with a bomber silhouette covered in red dots. Neither appears in the sources read here. The real work is a set of technical memoranda with explicit assumptions, bounds and sampling-error analysis. Treat the one-line story and the diagram as later simplifications whose origin was not verified.

## Real-world examples

- **Finance (documented):** Mutual-fund databases that include only funds still operating overstate average performance, because "funds that disappear tend to do so due to poor performance." Elton, Gruber and Blake tracked all funds existing at the end of 1976, accounting for mergers, to estimate the size of the bias ([Elton et al. 1996](https://doi.org/10.1093/rfs/9.4.1097); abstract only read, so no figure is quoted). The same applies to backtests on today's index members. Not investment advice.
- **Engineering (illustrative):** Crash telemetry arrives only from devices that recover enough to upload. Hard crashes, bricked devices and users who uninstalled are missing, so the dashboard understates the worst failures. Similarly, a postmortem library holds only incidents that someone declared. The analogy breaks when the drop-out is independent of severity (for example, random sampling of logs); then the visible data are fair.
- **Health (illustrative):** Studying the habits of people who reached 100 tells you what centenarians did. It does not tell you whether those habits caused longevity, because people with the same habits who died earlier are not in the sample. Cohort studies that follow everyone from a starting point avoid this filter. Not medical advice.
- **Product (illustrative):** Surveying current customers about what they value misses those who churned or never adopted. Interview them too.
- **Careers and business advice (illustrative):** "Dropouts who became billionaires" says nothing about the base rate of success for dropouts.

## When to use it

- "All the successful companies I studied did X; should we do X?"
- "Our survey of current users says they love feature Y." "Our oldest servers never fail, so the hardware is reliable."
- "Historical returns of this asset class (or this index) look great." "These patients who completed the programme all improved."
- "Why are vintage things built so much better than new ones?" (The badly built old things are gone.)
- Necessary conditions: some process removed cases before observation, and that process plausibly relates to the outcome.
- **Not when:** you have a complete census or a cohort followed from the start. Not when the drop-out is random relative to the outcome. And not as a reflex to dismiss every success study: some survivors' traits are causal, and the bias only says the sample cannot show it alone.

## Common mistakes

- Telling the bullet-hole story as proof of a specific historical decision. The documented work is an estimation method.
- Looking for the missing cases' traits by guessing rather than finding a denominator (registries, launch lists, intake logs).
- Confusing survivorship bias with regression to the mean. One removes the failures; the other keeps the extremes and sees them revert.
- Overcorrecting: assuming every survivor is merely lucky. Use the full population to estimate how much skill or causation exists.
- Forgetting that your own memory is a survivor sample. Remembered successes and retold stories are filtered.

## Try it now

Under 15 minutes.

1. Pick a claim you or your team has made recently from a sample, such as "users who adopted feature X retain better" or "our best hires came from referral."
2. Write the filter in one sentence: "A case is in this data only if ___."
3. Ask: could the outcome you care about have caused cases to fail that filter?
4. Name one source for the denominator (all signups, all applicants, all incidents opened) and estimate the outcome rate in the full set, even roughly.

**Check:** if the conclusion changes or weakens once you include the denominator, the original claim was partly survivorship. If you cannot name a denominator, report the claim as conditional on survival.

**Changed case:** redo it for a filter you believe is random, such as a 1% uniform log sample. Explain why the bias does not apply, or find the hidden reason it does (for example, devices that crash before sampling runs).

## Limits and counterexamples

- **Random attrition** does not bias the estimate of the outcome among those observed, though it reduces precision.
- **Some questions are about survivors.** "What do long-term customers value?" is legitimately answered by long-term customers. The bias is in generalizing to everyone.
- **Missing-data models rest on assumptions.** Wald's estimates relied on assumptions such as independence of hits, which Mangel and Samaniego examined. Corrected estimates are only as good as those assumptions.
- **Expert methods beat the heuristic** for high-stakes analysis. Cohort designs, intention-to-treat analysis, survival analysis and missing-data methods exist because spotting the bias is easier than fixing it.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Wald estimated aircraft vulnerability from survivors' damage with explicit assumptions; methods used in later wars | Historical-technical exposition in a peer-reviewed statistics journal (Mangel & Samaniego 1984), pages 259–261 and 263 read | Based on declassified memoranda; specific operational changes are not documented in the pages read. |
| The one-line "armour where holes aren't" story and the red-dot diagram are simplifications | Absence in the sources read; origin not traced | Unverified as to who first told or drew them. |
| Funds that disappear tend to have performed poorly, biasing survivor-only databases | Peer-reviewed finance study (Elton et al. 1996), **abstract only read** | The size of the bias depends on period, horizon and model; no number is quoted here. |
| Health and engineering examples | Illustrative applications of the selection logic | Not tied to a specific study in this note. |

## Connections

- **limits** [Base rates and conditional probability](../decision/base-rates.md) — a base rate computed only from surviving or reported cases uses the wrong reference class, so the prior itself is biased before any updating starts.
- **limits** [Compounding and real purchasing power](../finance/compounding-real-value.md) — historical average returns drawn from funds or markets that survived overstate the rate you can expect to compound.
- **limits** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — evidence that passed through a filter must have that filter modelled before it can move a belief; otherwise the update follows the filter, not the world.
- **complements** [Inversion](../reasoning/inversion.md) — asking what happened to the cases that failed is an inversion move, and it is the step that exposes a survivor-only sample.
- **applies-in** [Working Backwards — First-Principles Product Discovery and PRFAQ](../product/working-backwards.md) — customer evidence gathered only from current users omits churned and never-adopting customers, who often hold the strongest objections.

## Sources

- Mangel, M., & Samaniego, F. J. (1984). Abraham Wald's Work on Aircraft Survivability. *Journal of the American Statistical Association*, 79(386), 259–267. [doi:10.1080/01621459.1984.10478038](https://doi.org/10.1080/01621459.1984.10478038). Read from a [scanned copy hosted by the first author](https://people.ucsc.edu/~msmangel/Wald.pdf) (pages 259–261 and 263 read). Supports the SRG context, the use in later wars, the missing-data framing, Wald's assumptions, the dummy-bullet comparison and the hypothetical area and hit-share data.
- Elton, E. J., Gruber, M. J., & Blake, C. R. (1996). Survivor Bias and Mutual Fund Performance. *Review of Financial Studies*, 9(4). [doi:10.1093/rfs/9.4.1097](https://doi.org/10.1093/rfs/9.4.1097). **Abstract only read** (via the publisher page and OpenAlex). Supports the claim that disappearing funds tend to be poor performers and the method of tracking all funds from 1976.
