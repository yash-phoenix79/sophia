---
id: diversification
title: Diversification and shared exposure
kind: mental-model
domains: [finance, risk]
aliases: [spreading risk, concentration risk, portfolio overlap, correlation, do not put all your eggs in one basket]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: investor-education guidance (SEC, FINRA) plus portfolio arithmetic; reduces some risks under stated conditions; no guarantee against loss
summary: Spreading money across holdings reduces risk only to the extent they do not share the same underlying drivers, so judge weights and dependence, not the number of names, and expect no protection from system-wide loss.
---

# Diversification and shared exposure

<!-- Standard: knowledge/models/NOTE_STANDARD.md. Validate: python3 -m tools.sophia validate -->

## Essence

Spreading exposure can reduce concentration in a single asset, sector, issuer or shared driver. What matters is the weights and how much the holdings depend on the same causes, not how many holdings there are. Diversification may reduce some risks but does not eliminate loss or system-wide risk.

## Origins and first principles

- **Primitive 1 (arithmetic):** a portfolio's exposure to any factor is the weighted sum of each holding's exposure to it. Owning more names does not change that sum if they all carry the same exposure.
- **Primitive 2 (dependence):** if outcomes are not perfectly tied together, some losses can be offset by gains or smaller losses elsewhere. FINRA states that diversification works best with assets that respond to events independently ("uncorrelated").
- **Primitive 3 (no free guarantee):** SEC describes diversification as spreading money among investments to reduce risk, and says it *may* help limit losses; all investments carry risk, including losing some or all of the money.
- **Attribution (unverified in this revision):** the mathematical treatment of portfolio risk is commonly attributed to Harry Markowitz's 1952 "Portfolio Selection" paper in the *Journal of Finance*. The publisher and prize pages could not be opened on 2026-12-26, so this attribution is listed for the owner to verify and no claim here depends on it.

The model is part mathematical (weighted sums), part empirical (how correlated real assets are, which changes over time).

## How it works

1. **Map holdings to drivers (procedure):** for each holding, record what it actually owns: issuers, sectors, regions, asset class, currency and other shared drivers.
2. **Aggregate by weight (arithmetic):** exposure to driver X = Σ (weight of holding × holding's share in X). Two hypothetical funds that each hold 60 percent in one sector, owned equally, give 60 percent sector exposure, not 30.
3. **Check dependence (empirical, uncertain):** holdings that tend to move independently offset each other more. FINRA notes that stocks and bonds often move in different directions. Dependence estimated from calm periods may not hold in a crisis, when different exposures can become correlated (this note's caution, consistent with but not quantified by the sources).
4. **Diversify at two levels (SEC):** across asset categories (stocks, bonds, cash equivalents and possibly others) and within them (many companies and sectors; SEC suggests that a handful of individual stocks is not enough).
5. **Maintain weights (rebalancing, SEC):** market moves shift weights away from targets; SEC describes rebalancing by schedule (for example every six or twelve months) or by drift threshold, and advises checking fees and tax consequences first.
6. **Count the costs (constraint):** each extra fund can add fees that reduce returns (SEC), and diversification gives up the upside of a concentrated bet that happens to win.

```mermaid
flowchart LR
  H[Holdings and weights] --> D[Map to shared drivers]
  D --> A[Aggregate exposure per driver]
  A --> C{Concentrated?}
  C -->|yes| R[Reduce or offset, mind fees and taxes]
  C -->|no| M[Monitor and rebalance]
```

## Case study

**Case type:** synthetic

**Situation.** A saver owns three funds with different names, in equal amounts: a "large-company growth" fund, a "technology innovators" fund and a broad "domestic equity" fund. They believe three funds means three-way diversification. All figures below are invented for teaching.

**How the idea applied.** Reading each fund's holdings shows technology weights of 45, 80 and 30 percent, and the same five large companies appear near the top of all three. Aggregate technology exposure is (45 + 80 + 30) ÷ 3 ≈ 52 percent, and those five companies make up a large share of the total. The saver also works for a technology firm, so their income and portfolio partly share one driver (an inference about personal exposure, not a sourced claim).

**Outcome.** The three funds behave largely as one concentrated bet with three fee schedules. FINRA's warning fits: owning two funds in the same subclass of stocks does not add diversification.

**Counterfactual.** Replacing one fund with holdings driven by different factors (for example, a different asset class) would lower the shared exposure, at the cost of possibly lower return in years when technology does well. Neither choice guarantees a better outcome; which is suitable depends on goals, horizon and risk tolerance, ideally discussed with a qualified professional.

## Real-world examples

- **Fund overlap (documented guidance, FINRA):** two funds in the same stock subclass add little diversification even though they are separate products.
- **Index fund breadth (documented guidance, SEC):** a total stock market index fund can hold thousands of companies, while a narrowly focused fund may diversify little. *Where it breaks:* a broad stock fund is still exposed to stock-market-wide falls.
- **Stocks and bonds (documented guidance, FINRA):** they often move in different directions, so combining them can help manage risk. *Where it breaks:* "often" is not "always"; the relation can change.
- **Rebalancing drift (documented example, SEC):** a 60 percent stock target can drift to 80 percent after a rally, raising risk without any decision having been made.
- **Supplier risk (illustrative):** a manufacturer with three suppliers in one flood-prone region has three contracts but one shared hazard. *Where it breaks:* operational risk is not traded, so there is no price-based correlation estimate.
- **Engineering redundancy (illustrative analogy):** replicas in the same data centre share a power failure; independence of failure domains matters more than replica count. *Where it breaks:* systems can be designed for independence; markets cannot.

## When to use it

- "I own five funds. Am I diversified?"
- "Most of my savings is in my employer's stock. Is that a problem?"
- "Do these two ETFs overlap?"
- "Why did everything I own fall at the same time?"
- "Should I add another fund to reduce risk?"
- "My portfolio drifted after a big rally. What changed?"
- Outside finance: "All our critical vendors are in one region" or "every backup is in the same building".
- Symptoms: the same top holdings appear in several funds; one sector, issuer, country or employer dominates; holdings that "always" moved apart all fell together.
- Necessary conditions: you can see what each holding contains and its weight.
- **Not when:** the question is which specific product to buy or what allocation suits a person (that depends on goals, horizon, risk tolerance, taxes and local regulation; a qualified professional is preferable); the goal is protection against a system-wide shock that every holding shares; or you lack holdings data and would be guessing.

## Common mistakes

- Counting names instead of exposures and weights.
- Assuming differently branded funds hold different things.
- Treating diversification as a guarantee against loss; SEC and FINRA both describe risk reduction, not guarantees.
- Estimating correlation from a calm period and assuming it holds under stress.
- Over-diversifying into many overlapping funds whose combined fees reduce returns without reducing shared exposure.
- Ignoring non-portfolio exposure, such as a job, home or business tied to the same driver.
- Forgetting to rebalance, so weights drift away from the intended risk; or rebalancing without checking fees and taxes.
- Confusing diversification with asset allocation: allocation is how much goes into each asset class; diversification is spreading within and across them (FINRA defines both).

## Try it now

**Prompt (about 10 minutes, invented numbers).** A portfolio is 40 percent Fund A and 60 percent Fund B. Fund A holds 50 percent in sector X; Fund B holds 20 percent in sector X.

1. Compute aggregate sector X exposure (0.4 × 50 + 0.6 × 20).
2. List two shared drivers, other than sector, that these funds might both carry.
3. State what the calculation establishes and what it does not (for example: it does not tell you the probability of loss, how the sector will perform, or whether the mix suits anyone).

**How to check.** The answer is 32 percent. It must lie between the two funds' exposures (20 and 50); if not, the weights were applied wrongly.

**Changed case.** Swap the weights (60 percent A, 40 percent B) and recompute (expect 38 percent). Then suppose sector X falls sharply and Fund B's other holdings fall with it: explain why the 32 percent figure understates the shared loss.

## Limits and counterexamples

- **System-wide risk:** broad market or economic shocks can hit nearly every holding; diversification within one market cannot remove that.
- **Correlation instability:** dependence measured in normal times can rise in a crisis, shrinking the benefit when it is needed most (this note's caution; magnitude not quantified by the sources opened).
- **Diminishing returns and cost:** beyond a point, more holdings add fees and complexity with little reduction in shared exposure.
- **Concentration can be rational:** an owner-operator of a business or a founder holding equity may accept concentration for control or upside; diversification is a trade-off, not a rule.
- **Illiquid or hidden exposures:** pensions, property, private holdings and employment may dominate a household's risk yet sit outside a portfolio view.
- **When direct help beats the model:** personal allocation, tax-efficient rebalancing and product choice depend on individual circumstances and local rules; consult a qualified, regulated professional. This note is general education, not investment advice.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Portfolio exposure is the weighted sum of holdings' exposures | Arithmetic identity | Requires accurate, current holdings data |
| Diversification can reduce risk but does not guarantee against loss | Regulator and SRO investor education (SEC 2009; FINRA, undated) | Educational, US-focused; not a measured effect size |
| Diversification works best with uncorrelated assets; stocks and bonds often move differently | Investor education (FINRA) | "Often", not always; correlations change over time |
| Overlapping funds add little diversification; extra funds add fees | Investor education (FINRA; SEC) | Depends on actual holdings and fee levels |
| Correlations can rise in a crisis | This note's reasoning; no source opened in this revision quantifies it | Widely discussed in finance, but treat as unverified here |
| Origin in Markowitz (1952) | Unverified attribution in this revision | Owner to verify against the primary paper |

## Connections

- **limits** [Compounding and real purchasing power](compounding-real-value.md) — uncertain and shared exposures mean a single assumed compounding rate hides the range of outcomes a portfolio can actually produce.
- **complements** [Base rates and conditional probability](../decision/base-rates.md) — distinguish assumed probabilities and correlations from observed frequencies; probability alone does not settle how much exposure to accept.
- **complements** [Opportunity cost](../decision/opportunity-cost.md) — diversifying gives up the upside of a concentrated bet and may add fees, so the risk reduction should be weighed against what is forgone.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — dependence between holdings is an estimate that should be re-checked when holdings, fund contents or market behaviour change.

## Sources

- US Securities and Exchange Commission (2009, reviewed 2009-08-28). [Beginners' Guide to Asset Allocation, Diversification, and Rebalancing](https://www.sec.gov/about/reports-publications/investorpubsassetallocationhtm). Definition; diversification across and within asset categories; a handful of stocks is not enough; index fund breadth vs narrow funds; extra funds add fees; may limit losses, all investments carry risk; time horizon and risk tolerance; rebalancing example (60 to 80 percent), schedule or threshold, check fees and taxes. Older US educational source.
- FINRA (undated page, accessed 2026-12-26). [Asset Allocation and Diversification](https://www.finra.org/investors/investing/investing-basics/asset-allocation-diversification). Definitions of allocation, diversification and rebalancing; works best with uncorrelated assets; stocks and bonds often move in different directions; two funds in the same subclass do not add diversification; concentration risk; risk reduction, not guarantees.
- US SEC, Investor.gov. [Asset Allocation and Diversification](https://www.investor.gov/introduction-investing/getting-started/asset-allocation?view=full). Retained from the earlier source screening (diversification across and within categories, overlap, horizon and risk tolerance). Not re-opened in this revision: it returned HTTP 403 to automated fetch on 2026-12-26; the claims above are supported by the SEC guide and FINRA page instead. Local products and regulation, and personal suitability, require separate verification.
- All portfolio numbers in the case study and exercise are fabricated for teaching.
