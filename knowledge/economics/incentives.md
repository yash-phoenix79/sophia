---
id: incentives
title: Incentives
kind: mental-model
domains: [economics, management, engineering, finance, health, product, decision-making]
aliases: [incentive design, reward systems, principal-agent problem, agency problem, perverse incentives, folly of rewarding A while hoping for B, show me the incentive]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: core economic and organizational theory supported by many documented cases and field studies; effect sizes and side effects depend strongly on design, monitoring and context
summary: People, teams and organizations tend to do what is actually rewarded and what avoids punishment, not what is hoped for or announced, so to predict or change behavior, trace the real payoffs, including the ones nobody designed.
---

# Incentives

## Essence

Behavior follows the payoffs people actually face: pay, promotion, praise, avoided punishment, saved effort. When an organization rewards one thing while hoping for another, it usually gets what it rewards. To understand surprising behavior, find out what is really being rewarded before you blame character.

## Origins and first principles

Two lines of work give this model its standard form.

- **Organizational behavior.** Steven Kerr's 1975 paper "On the folly of rewarding A, while hoping for B" collected cases from politics, the military, medicine, universities and business in which "behaviors which are rewarded are those which the rewarder is trying to discourage, while the behavior he desires is not being rewarded at all" ([Kerr, 1975](https://doi.org/10.5465/255378), full text read from a course copy). Kerr argued that people "seek to do (or at least pretend to do)" the things that are rewarded, "often to the virtual exclusion of activities not rewarded."
- **Economics (agency theory).** In a principal–agent relationship, one party (the principal) relies on another (the agent) to act for it, but the agent has its own goals and better information about its own effort. Jensen and Meckling (1976) are the standard reference for the costs of this gap in firms ([doi:10.1016/0304-405X(76)90026-X](https://doi.org/10.1016/0304-405X(76)90026-X)). I confirmed only the bibliographic details; the paper's text was not accessible, so no specific definition is attributed to it here.

First principles. The model rests on three primitives, each an empirical or conceptual assumption, not a law:

1. **Divergent goals.** Agents' goals overlap with, but differ from, the principal's. Kerr: members of organizations "possess divergent goals and motives."
2. **Information gap.** The principal cannot see all of the agent's effort or choices, so rewards attach to what can be observed.
3. **Response to payoffs.** On average, people shift effort toward what is rewarded and away from what is not. The strength of the shift depends on how large and how certain the reward is.

## How it works

Mechanism (causal steps, labelled as a model of tendencies, not a law):

```mermaid
flowchart LR
  G["Goal the principal hopes for (B)"] --> M["What can be observed and measured"]
  M --> R["Reward tied to the measure (A)"]
  R --> E["Agents shift effort toward A"]
  E --> O["Outcome: more A; B only where A and B overlap"]
  O -->|"Gap noticed late, if at all"| G
```

Kerr named four reasons why misaligned rewards are common:

- **Fascination with an "objective" criterion.** Simple, countable standards are attractive, and Kerr argued they cause goal displacement anywhere outside highly predictable work.
- **Overemphasis on highly visible behavior.** Publications are easier to show than good teaching, and hitting home runs is easier to see than advancing runners.
- **Hypocrisy.** Sometimes the rewarder really does want the rewarded behavior, despite what is said in public.
- **Emphasis on morality or equity over efficiency.** Other values can stop the rewarder from paying for the desired behavior.

His suggested remedies were selection, training and, most practically, changing the reward system. His advice for a manager: first "find out what behaviors currently are being rewarded."

Incentives are not only money. Kerr's insurance case shows a rule about attendance outweighing a small merit raise. Effort saved, blame avoided and status gained are also payoffs.

## Case study

**Case type:** documented

**Situation.** On 8 September 2016, the US Consumer Financial Protection Bureau (CFPB) announced a $100 million fine against Wells Fargo. The Office of the Comptroller of the Currency added $35 million and the City and County of Los Angeles $50 million ([CFPB, 2016](https://www.consumerfinance.gov/about-us/newsroom/consumer-financial-protection-bureau-fines-wells-fargo-100-million-widespread-illegal-practice-secretly-opening-unauthorized-accounts/)).

**How the model applies.** The CFPB said employees were "spurred by sales targets and compensation incentives" to open accounts covertly. Opening accounts earned credit toward sales goals and extra pay. According to the bank's own analysis, as reported by the CFPB, employees opened roughly 1.5 million deposit accounts and about 565,000 credit-card accounts that may not have been authorized. They also issued debit cards and created PINs without customers' knowledge, and used "phony email addresses" to enroll customers in online banking. The bank hoped for B (deeper, genuine customer relationships) and rewarded A (the count of accounts opened). The CFPB also said the bank did not monitor its incentive programs with adequate care, which is the information gap in the model.

**Outcome.** Besides the fines, the order required refunds of at least $2.5 million in fees and an independent consultant to review sales practices, including performance measures and sales goals. The order covers conduct back to 1 January 2011.

**Counterfactual (inference, not documented).** If pay had depended on accounts that customers actually used and on audited consent, opening an unwanted account would have earned nothing. Some misconduct might still occur, but the payoff that made it locally rational would have been removed. This counterfactual is my reasoning from the model, not a finding of the CFPB.

## Real-world examples

- **Insurance claims (documented, Kerr 1975):** a claims division tracked complaints and the "percentage of claims paid within two days of receipt." Because underpaid customers complained and overpaid ones stayed quiet, the informal norm became "When in doubt, pay it out!" Merit raises were 5% for "outstanding", 4% for almost everyone else and 3% for gross negligence, but any three absences or late arrivals in six months forfeited the whole raise. Kerr's summary: the firm hoped for performance while rewarding attendance, and "What it gets, of course, is attendance." Where it breaks: this is one firm in the 1970s, described by its researcher, not a controlled study.
- **Universities (documented as Kerr's argument):** society hopes professors teach well but rewards them almost entirely for research and publication, so it is rational to favor research. Where it breaks: many academics teach well anyway. Kerr notes that in such cases the rewarder "is not causing the behaviors desired but is only a fortunate bystander."
- **Engineering (illustrative):** if engineers are promoted for launching new systems and not for running them, expect many launches and neglected maintenance. Where it breaks: professional norms, peer review and pride in craft also shape behavior. Incentives tilt the field, they do not decide it.
- **Health care (illustrative):** fee-for-service payment pays per procedure, which pushes toward more procedures, while other payment schemes can push toward fewer. Where it breaks: clinical judgment and professional ethics matter a great deal. The direction of the push is predictable; the size is an empirical question for each setting.
- **Personal finance (illustrative):** an adviser paid by commission on products sold faces a different payoff from one paid a flat fee. Ask how your adviser is paid. Where it breaks: the payment model is a reason to ask questions, not proof of bad advice. For individual decisions, a qualified, regulated professional is preferable.

## When to use it

- "Why do smart people on my team keep doing something obviously counterproductive?"
- "We told everyone quality matters, so why does everyone ship fast and broken?"
- "Will this bonus scheme actually get us what we want?"
- "Why does this vendor, adviser or doctor recommend this option?"
- "We set a target and the number went up, but nothing seems better."
- Symptoms: the stated goal and the measured goal differ; behavior changed sharply right after a new target, bonus or rule; people explain their choices with "that's how we're evaluated"; good work that is hard to see goes unrewarded.
- Necessary conditions: the actors have some discretion over their effort or choices, and they know, at least roughly, how they are rewarded.
- **Not when:** behavior is mainly limited by capability or opportunity (people cannot do the right thing however they are paid); or strong intrinsic motivation and professional norms already align behavior, and adding external rewards may crowd them out (a claim this note has not verified; treat it as a hypothesis to check).

## Common mistakes

- **Reading only the formal pay plan.** Informal payoffs (avoided blame, saved effort, status) often matter more, as in Kerr's attendance rule.
- **Assuming money is the only lever.** Recognition, autonomy and simply removing obstacles are also incentives.
- **Designing for the average agent.** A small fraction who game the system can do outsized harm, as the Wells Fargo case shows.
- **Blaming character first.** When many people behave the same way, look at the system that rewards them before concluding they are bad people.
- **Fixing one measure and creating a new gap.** Every reward tied to a measure invites effort toward the measure. Check what the new rule makes rational.

## Try it now

About 15 minutes.

1. Pick one behavior you want more of: in your team, your household or yourself.
2. Write the hoped-for behavior (B) in one sentence.
3. List what is actually rewarded or punished today in that setting: formal (pay, ratings) and informal (praise, blame, effort saved, being left alone). Mark each as rewarding B, rewarding something else (A), or neutral.
4. Find one A that competes with B. Write down what a rational person would do given that payoff.
5. Propose one change that makes B pay at least as well as A. Then write how someone could satisfy your new rule without delivering B.

**How to check:** your list should include at least one informal payoff. Your proposal should name a way it could be gamed. If you cannot think of one, ask someone who would be subject to it.

**Changed case:** now assume you cannot change pay or ratings at all. Redo step 5 using only information, defaults or effort: make B easier, make A more visible or slower. Note which lever you reached for first and why.

## Limits and counterexamples

- **Not the only driver.** Capability, opportunity, norms, identity and intrinsic motivation all shape behavior. Kerr himself notes that some people, such as soldiers, presidents and orphanage directors, act well without formal reward.
- **Measurement limits.** Most goals cannot be fully measured, so any explicit incentive rewards a proxy. See Goodhart's law.
- **Ethics and law.** Incentives explain misconduct; they do not excuse it. The Wells Fargo order fined the bank and required changes; it did not treat the incentives as a defense.
- **Prediction is directional, not precise.** The model predicts which way behavior will tilt, not by how much. Test changes on a small scale where possible.
- **Professional advice.** For compensation design with legal, tax or regulatory effects, or for personal financial and medical decisions, consult qualified professionals.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Organizations often reward A while hoping for B, with predictable results | Case collection and one firm-level description (Kerr, 1975; full text read) | Persuasive and widely replicated in later case work, but Kerr's examples are qualitative and from the 1970s. |
| Sales targets and pay incentives drove large-scale unauthorized account openings at Wells Fargo | US regulator findings (CFPB press release, 2016) | Official findings in a consent order. Counts are from the bank's own analysis as reported by the CFPB. |
| Principal–agent gaps create costs in firms | Foundational economic theory (Jensen & Meckling, 1976) | Bibliographic details verified only; the text was not read here, so no specific claim from it is made. |
| External rewards can crowd out intrinsic motivation | Research literature not opened in this pass | **Unverified in this note.** Treat it as a hypothesis to check before relying on it. |

## Connections

- **explains** [Goodhart's law](../systems/goodhart-law.md) — when a reward is tied to a measure, agents shift effort toward moving the measure itself, which is the causal route by which a proxy stops tracking the goal it once indicated.
- **limits** [COM-B](../learning/com-b.md) — incentives act only on motivation; COM-B warns that if capability or opportunity is missing, paying more changes nothing, so diagnose which component is absent before redesigning rewards.
- **complements** [Second-order thinking](../decision/second-order-thinking.md) — the first-order effect of a reward is more of the rewarded act; second-order thinking asks what people will stop doing, and how they will game it, once that payoff exists.
- **complements** [Inversion](../reasoning/inversion.md) — asking "how could someone collect this reward while harming the real goal?" inverts incentive design and surfaces gaming routes before launch.
- **limits** [Working Backwards](../product/working-backwards.md) — a customer-outcome document is undermined if the team is still rewarded for launches or feature counts; the payoffs, not the press release, decide where effort goes.
- **complements** [First-principles thinking](../decision/first-principles-thinking.md) — first principles asks what must be true about the problem; the incentive lens asks what the people involved are paid to believe and do, which often explains why an inherited constraint persists.
- **limits** [Hanlon's razor](../reasoning/hanlons-razor.md) — the malice-or-stupidity choice leaves out people acting wrongly on purpose because the reward system makes it locally rational; there, fix the payoff rather than judge the person.

## Sources

- Kerr, S. (1975). On the folly of rewarding A, while hoping for B. *Academy of Management Journal*, 18(4), 769–783. [doi:10.5465/255378](https://doi.org/10.5465/255378). Full text read from a course copy hosted at web.mit.edu. Supports: the central claim and quotations; the insurance-firm and university examples; the four causes; the remedies; the "fortunate bystander" limit. Reprinted 1995 in *Academy of Management Executive* 9(1), 7–14 (doi:10.5465/ame.1995.9503133466; metadata confirmed via Crossref).
- Jensen, M. C., & Meckling, W. H. (1976). Theory of the firm: managerial behavior, agency costs and ownership structure. *Journal of Financial Economics*, 3(4), 305–360. [doi:10.1016/0304-405X(76)90026-X](https://doi.org/10.1016/0304-405X(76)90026-X). Bibliographic details confirmed via Crossref; full text not accessible, so cited only as the standard reference on agency costs.
- US Consumer Financial Protection Bureau (2016-09-08). [CFPB fines Wells Fargo $100 million for widespread illegal practice of secretly opening unauthorized accounts](https://www.consumerfinance.gov/about-us/newsroom/consumer-financial-protection-bureau-fines-wells-fargo-100-million-widespread-illegal-practice-secretly-opening-unauthorized-accounts/). Supports all figures and quotations in the case study.
- Farnam Street (Shane Parrish) popularises this model in its mental-models collection. It was used for discovery only.
