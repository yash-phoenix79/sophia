---
id: compounding-real-value
title: Compounding and real purchasing power
kind: quantitative-method
domains: [finance, economics]
aliases: [compound interest, real return, inflation-adjusted value, purchasing power, nominal vs real]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: arithmetic identity plus official statistical definitions (BLS, ECB, CFPB); no claim about future returns or inflation
summary: Growth that is reinvested multiplies as (1+r)^n, but only growth beyond the rise in prices adds purchasing power, so projections must state rate, period, flows, costs and the inflation measure.
---

# Compounding and real purchasing power

<!-- Standard: knowledge/models/NOTE_STANDARD.md. Validate: python3 -m tools.sophia validate -->

## Essence

With reinvested returns at a constant effective rate r per period and no cash flows, an initial amount P becomes P × (1+r)^n after n periods. What that amount can buy depends on how much prices rose over the same time, so a nominal number is only meaningful after it is divided by the change in the price level.

## Origins and first principles

This is mathematics plus a measurement convention, not an empirical law about markets.

- **Primitive 1 (arithmetic):** if each period's gain is added to the base and itself earns the same rate, the balance is multiplied by (1+r) each period. CFPB describes compound interest as earning interest on both the money saved and the interest already earned.
- **Primitive 2 (measurement):** a price index such as the US CPI or the euro-area HICP tracks the cost of a weighted basket of goods and services over time. Purchasing power is nominal value divided by the index ratio (current index ÷ base index), as BLS sets out for real income.
- **Assumptions that are not facts:** a constant rate, no fees or taxes, no withdrawals, and an index that matches the person's own spending. Each is a modelling choice to be stated, not a property of the world.

## How it works

1. **Nominal growth (mechanism, exact under the assumptions):** FV = P × (1+r)^n. Match the rate to the period: an annual rate with monthly periods must be converted first. CFPB notes that more frequent compounding, a higher rate and added contributions each make savings grow faster.
2. **Price-level adjustment (definition):** real value = nominal value ÷ (index_now ÷ index_base).
3. **Real rate per period (exact identity):** real growth = (1 + nominal growth) ÷ (1 + inflation) − 1. The shortcut "nominal minus inflation" is an approximation that worsens as rates rise.
4. **Costs and flows (constraint):** fees and taxes reduce the rate that compounds; contributions and withdrawals change the base each period and must be modelled at the time they happen.
5. **Uncertainty (constraint):** for investments, r is not known in advance and varies between periods; a single-rate projection is one scenario, not a forecast.

```mermaid
flowchart LR
  P[Starting amount] -->|"× (1+r) each period"| N[Nominal future value]
  N -->|"÷ price index ratio"| R[Real purchasing power]
  F[Fees, taxes] -.->|lower r| N
  C[Contributions, withdrawals] -.->|change base| N
```

## Case study

**Case type:** documented

**Situation.** BLS's fact sheet [Income and the Consumer Price Index](https://www.bls.gov/cpi/factsheets/income.htm) works through a household whose nominal income stays at $50,000 from December 2024 to December 2025. Over that year the CPI-U rose from 315.605 to 324.054, about 2.7 percent.

**How the idea applied.** Dividing nominal income by the index ratio (324.054 ÷ 315.605 ≈ 1.0268) gives a real income of about $48,696.36 in December 2024 dollars. The pay slip is unchanged, but purchasing power fell by roughly $1,300 in one year. BLS adds a second illustration: a 3 percent raise during 4 percent inflation is still a fall in real income.

**Outcome.** The same nominal number represents less purchasing power. This is why employers and governments use CPI-based cost-of-living adjustments, as BLS notes.

**Counterfactual.** Someone who looked only at nominal figures would conclude "no change". Repeat this over several years: a flat nominal amount compounds downward in real terms at roughly the inflation rate, the mirror image of compound growth. (The multi-year extension is this note's arithmetic, not a BLS statement.)

## Real-world examples

- **Savings account (documented, CFPB):** $1,000 at 5 percent, compounded once a year, becomes $1,050 after one year and $1,102.50 after two. If prices rose a hypothetical 3 percent each year, the two-year real value is 1,102.50 ÷ 1.03² ≈ 1,039.21 base-year units, a real gain of about 3.9 percent rather than 10.25 percent. *Where it breaks:* a savings rate can change; the 3 percent inflation is an assumption.
- **Salary negotiation (documented, BLS):** a raise smaller than inflation is a real pay cut even when the nominal number rises.
- **Cash under the mattress (illustrative):** at 0 percent growth and 3 percent annual inflation, 1,000 units buy about 942.60 base-year units' worth after two years. *Where it breaks:* inflation is not constant, and a person's own costs may differ.
- **Long-horizon projection (illustrative):** 1,000 units at an assumed 7 percent nominal for 30 years gives about 7,612; at an assumed 3 percent inflation that is about 3,136 in today's purchasing power. One percentage point of annual fees (6 percent nominal) gives about 5,743 nominal. *Where it breaks:* investment returns vary from year to year and can be negative; these rates are inputs, not predictions.
- **Euro area (documented, ECB):** the ECB measures inflation with the HICP, a basket of about 700 goods and services weighted by average household spending, and targets 2 percent over the medium term. A target is a policy aim, not a guarantee of actual inflation.
- **Debt (illustrative):** the same formula grows an unpaid balance; compounding works against the borrower.

## When to use it

- "If I save this amount for 20 years, what will it actually be worth?"
- "My salary went up 3%. Am I better off?"
- "This calculator says I'll have a million. Is that in today's money?"
- "Should I compare these two options by their nominal totals?"
- "Why does a 1% fee matter so much over a long time?"
- "Is a 5% savings rate good if inflation is 4%?"
- "Two projections use different time units or compounding frequencies. How do I compare them?"
- Symptoms: a projection with no stated inflation measure; mixing annual rates with monthly periods; comparing amounts from different years as if they were the same money.
- Necessary conditions: you can state a rate (or a range), a period, flows, costs and a price measure.
- **Not when:** you need a forecast of what markets will return (this method does not provide one); the decision is driven by liquidity, safety or debt-repayment needs that the arithmetic does not capture; or you need personal tax, retirement or investment advice. For individual decisions a qualified, regulated professional is preferable; this note is general education, not a recommendation.

## Common mistakes

- Treating nominal growth as real growth, or a calculator's output as today's money.
- Subtracting inflation from the rate (n − i) when rates are large, instead of using (1+n)/(1+i) − 1.
- Mismatched units: annual rate with monthly periods, or a percentage applied to the wrong base.
- Leaving out fees, taxes, contributions or withdrawals, or putting a contribution at the wrong time in the period.
- Assuming the assumed return is the expected or guaranteed return; ignoring that real returns vary from period to period.
- Assuming an official index equals one's own cost of living. BLS's CPI covers household consumption of a representative basket and excludes items such as income taxes and investments; an individual's basket can differ (this last point is this note's inference).
- Confusing a central bank's inflation target with realized inflation.

## Try it now

**Prompt (about 10 minutes, calculator or spreadsheet).**

1. Start with 1,000 units, an assumed 5 percent annual nominal growth, 2 years, no flows: compute the nominal value (expect 1,102.50).
2. Assume 3 percent annual inflation. Compute real value (expect about 1,039.21) and the real annual rate (1.05 ÷ 1.03 − 1 ≈ 1.94 percent).
3. Compute what the shortcut 5 − 3 = 2 percent would give, and note the gap.
4. Write one sentence on which input you are least sure about and why.

**How to check.** Real value must equal nominal ÷ 1.03²; the real rate compounded for 2 years must reproduce the real value. If your numbers disagree, look for a period or unit mismatch.

**Changed case.** Set growth to 0 percent (expect about 942.60 real). Then add a contribution of 100 units at the end of year 1: it compounds for one year only, not two. Finally, explain in one line why reporting nominal growth as real growth would mislead a saver.

## Limits and counterexamples

- **Returns are not constant:** investments fluctuate and can lose value; a fixed-rate projection hides that range. With varying rates, the ending value depends on the product of (1+r) across periods, so a simple average of yearly returns overstates growth when returns swing (a general property of compounding, not sourced data).
- **Index mismatch:** a household whose spending is concentrated in categories that rose faster than the index (for example, rent or medical costs) can lose more purchasing power than CPI suggests; one that spends differently can lose less.
- **Local scope:** the BLS figures are US-specific and the ECB figures euro-area-specific; other countries use other indexes and regimes. High-inflation episodes make annual averages misleading.
- **Taxes:** taxes can apply to nominal gains even when real gains are small or negative; rules vary by jurisdiction. Get qualified advice for personal tax questions.
- **Exponential models eventually stop:** no real-world quantity compounds at a fixed rate forever; extreme extrapolations are illustrations, not plans.
- **When direct help beats the model:** retirement income, debt restructuring, tax planning and product choice depend on personal circumstances and regulation; a qualified professional is preferable.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| FV = P(1+r)^n under constant rate and no flows | Mathematical identity | Exact only under its assumptions |
| Real value = nominal ÷ index ratio | Official statistical definition (BLS) | Depends on which index and base period are chosen |
| CPI-U rose about 2.7% Dec 2024–Dec 2025 (315.605 → 324.054) | Official statistics (BLS fact sheet, modified 2026-09-23) | Historical; future inflation is unknown |
| CPI excludes income taxes and investments | Official documentation (BLS) | US CPI scope; other indexes differ |
| ECB targets 2% inflation over the medium term using HICP | Official central-bank statement (ECB) | A policy target, not an outcome |
| Fees or lower rates make a large difference over long horizons | Arithmetic illustration in this note | Size depends entirely on assumed rates and horizon |
| A single-rate projection understates the range of investment outcomes | Reasoning from the arithmetic; not quantified here | Magnitude depends on volatility; no source opened in this revision quantifies it |

## Connections

- **complements** [Opportunity cost](../decision/opportunity-cost.md) — compounding turns a forgone real rate into a forgone future amount, so alternatives should be compared in real terms over the same horizon.
- **complements** [Base rates and conditional probability](../decision/base-rates.md) — the assumed rate should come from a reference class of historical outcomes and a range, not a single hoped-for number.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — a projection is a hypothesis; when published inflation or realized returns differ from the assumed inputs, update the inputs rather than defend the old total.

## Sources

- Consumer Financial Protection Bureau (last reviewed 2026-11-20). [How does compound interest work?](https://www.consumerfinance.gov/ask-cfpb/what-is-compound-interest-en-1683/). Definition of compound interest; the $1,000 at 5 percent example ($1,050, $1,102.50); compounding frequency, higher rate and contributions increase growth.
- US Bureau of Labor Statistics (page modified 2026-09-23). [Income and the Consumer Price Index](https://www.bls.gov/cpi/factsheets/income.htm). Real income formula; CPI-U December 2024 (315.605) and December 2025 (324.054); $50,000 nominal → about $48,696.36 real; 3 percent raise with 4 percent inflation lowers real income; COLAs; CPI scope excludes income taxes and investments. US-specific; the concept is general.
- European Central Bank (no page date; accessed 2026-12-26). [What is inflation?](https://www.ecb.europa.eu/ecb-and-you/explainers/tell-me-more/html/what_is_inflation.en.html). Inflation as a broad rise in prices that reduces what money buys; HICP basket of about 700 items weighted by household spending; 2 percent medium-term target.
- US SEC, Investor.gov. [Compound Interest glossary](https://www.investor.gov/introduction-investing/investing-basics/glossary/compound-interest) and [Compound Interest Calculator](https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator). Retained from the earlier source screening (compounding inputs and assumed rates). Not re-opened in this revision: both returned HTTP 403 to automated fetch on 2026-12-26, so no claim above relies on them alone. CFPB also points readers to this calculator.
- All worked numbers other than the BLS and CFPB figures are hypothetical calculations by this note, not market data or recommendations.
