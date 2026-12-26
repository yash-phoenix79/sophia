---
id: circle-of-competence
title: Circle of competence
kind: heuristic
domains: [decision-making, finance, investing, engineering, health, careers, learning]
aliases: [know what you know, stay within your competence, competence boundary, know your limits, stick with what you understand]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: practitioner heuristic documented in Buffett's Berkshire Hathaway letters; supported indirectly by research on overconfidence and on the conditions under which expert intuition is reliable, but no study tests the heuristic directly
summary: Act with confidence only where you have tested knowledge of how things work and real feedback on your past judgments, know where that zone ends, and near or beyond the edge slow down, seek expertise or decline.
---

# Circle of competence

## Essence

Your circle of competence is the set of questions on which your judgment has been tested and found reliable. Its size matters less than knowing where it ends. Inside the circle, act with confidence. Near the edge, slow down and add checks. Outside it, learn first, rely on someone whose circle covers it, or pass.

## Origins and first principles

- **Buffett.** Warren Buffett's 1996 letter to Berkshire Hathaway shareholders says that an investor needs to evaluate "selected" businesses, not every business: "You only have to be able to evaluate companies within your circle of competence. The size of that circle is not very important; knowing its boundaries, however, is vital" ([Berkshire Hathaway, 1996 letter](https://www.berkshirehathaway.com/letters/1996.html)). His 1999 letter adds: "If we have a strength, it is in recognizing when we are operating well within our circle of competence and when we are approaching the perimeter" ([1999 letter](https://www.berkshirehathaway.com/letters/1999htm.html)). Farnam Street and Shane Parrish popularize the idea; they are a discovery source here.
- **Research on judgment.** Two findings explain why a boundary matters.
  - Kahneman and Klein (2009) conclude that judging the likely quality of an intuitive judgment requires assessing how predictable the environment is and whether the person had the chance to learn its regularities. They add that subjective experience is not a reliable indicator of accuracy ([Kahneman & Klein, 2009](https://doi.org/10.1037/a0016755); abstract only).
  - Moore and Healy (2008) separate three kinds of overconfidence: overestimating your own performance, placing yourself too high relative to others, and excessive precision in your beliefs. They report that on difficult tasks people tend to overestimate their actual performance, and that overprecision appears to be the most persistent form ([Moore & Healy, 2008](https://doi.org/10.1037/0033-295X.115.2.502); abstract only).
- **First principles.** Reliable judgment needs (1) a domain with learnable regularities, (2) enough experience with those regularities, and (3) feedback that showed you when you were wrong. Remove any one and confidence can grow without accuracy growing. The circle is the region where all three hold. (Kahneman & Klein 2009 name the first two conditions, a sufficiently regular environment and an opportunity to learn it; listing feedback separately is this note's own breakdown.)
- **What kind of claim this is.** A practitioner heuristic. The supporting research is about conditions for reliable expertise and about overconfidence, not about the heuristic itself.

## How it works

Procedure (heuristic):

1. **Name the decision.** What must you predict or judge to make it well?
2. **Test the three conditions.** Is the domain predictable enough? Have you seen many cases like this? Did you get clear feedback on your past calls here?
3. **Locate yourself.** Inside (all three yes), near the edge (one is weak), or outside (two or more are weak).
4. **Act by zone.**
   - Inside: decide, at normal speed.
   - Near the edge: add a margin, a second opinion or a small reversible step.
   - Outside: learn first, defer to someone with a tested record, or decline. Buffett's letters call some problems simply beyond their perimeter.
5. **Keep score.** Write down predictions and check them later. The record shows where the edge really is, which your feeling of confidence cannot.

```mermaid
flowchart TD
  D["Decision"] --> Q{"Predictable domain? Experience? Feedback on past calls?"}
  Q -- "all yes" --> I["Inside: decide"]
  Q -- "one weak" --> E["Edge: add margin, second opinion, small step"]
  Q -- "two or more weak" --> O["Outside: learn, defer, or pass"]
  I --> S["Record prediction and check later"]
  E --> S
  O --> S
```

## Case study (documented)

**Case type:** documented. Buffett explicitly described this decision in terms of his circle of competence.

**Situation.** In the late 1990s, technology stocks rose sharply. Berkshire Hathaway did not own them. In the 1999 letter, Buffett wrote that predicting the long-term economics of companies in fast-changing industries "is simply far beyond our perimeter", and that "we have no insights into which participants in the tech field possess a truly durable competitive advantage". He also stated that this problem was one "we can't solve by studying up" ([1999 letter](https://www.berkshirehathaway.com/letters/1999htm.html)).

**Outcome.** The short-term cost was visible. Berkshire's per-share book value rose 0.5% in 1999, against 21.0% for the S&P 500 with dividends included. Buffett called it the worst absolute performance of his tenure and, relative to the S&P, the worst relative performance as well. In 2000, book value rose 6.5% while the S&P 500 fell 9.1%. The 2000 letter describes the market as a bubble and says "a pin lies in wait for every bubble" ([2000 letter](https://www.berkshirehathaway.com/2000ar/2000letter.html); figures from its performance table).

**How the model applies.** The decision rested on a boundary, not on a forecast that tech would fail. The 1999 letter says Berkshire shared the general view that society would be transformed by tech companies' products. The claim was narrower: Berkshire could not tell which companies would keep a durable advantage.

**Counterfactual and caution.** The 2000 result is consistent with the heuristic, but it does not prove it. Berkshire's results in those years also depended on its insurance businesses and many other factors. Staying outside a domain can also mean missing real winners. Two years are not evidence that the policy is best in general.

## Real-world examples

- **Finance (illustrative):** a person who understands their own industry well may judge an employer's competitors more accurately than a distant sector. Where it breaks: knowing an industry does not protect against concentration risk; being right about a business does not mean the price is right. This is general education, not personal advice; for individual decisions, a qualified, regulated adviser is preferable.
- **Engineering (illustrative):** a team strong in relational databases is asked to run a new distributed stream processor in production. Inside their circle: the data model. At the edge: operating the new system under failure. A sensible move is a small pilot, a managed service, or bringing in someone who has run it before. Where it breaks: if no one learns new systems, the circle shrinks as technology changes.
- **Health (illustrative):** general practitioners refer to specialists when a case is outside their training. For individuals, a symptom search online is outside most people's circle; it can prepare questions, but it should not replace a qualified clinician. Where it breaks: professional boundaries are set by training and regulation, not only by self-assessment.
- **Careers (illustrative):** an engineer promoted to manager finds that excellent technical judgment does not carry over to judging people. The circle is domain-specific.
- **Learning (illustrative):** the circle can grow. Deliberate practice with fast, honest feedback in a predictable domain is how it grows. Buffett's "can't solve by studying up" applies to unpredictable domains, not to all learning.

## When to use it

- "Am I the right person to make this call?"
- "I feel sure about this, but have I ever been tested on it?"
- "Everyone is making money on this and I do not understand why."
- "Should we build this ourselves or bring in someone who has done it before?"
- "My advice is good in my field. Does it transfer to this one?"
- "How do I know when to say 'I don't know'?"
- Symptoms: a decision in a new domain; confidence based on a story rather than a track record; a fast-changing field; social pressure to have an opinion; a person who is expert in one field giving confident opinions in another.
- Necessary conditions: you can describe what reliable judgment in this domain would require, and you have some record (even informal) of your past calls.
- **Not when:** the decision is cheap, reversible and a good way to learn (try it and get feedback, which is how circles grow); or you are the only person available in an emergency and must act with the best judgment you have.

## Common mistakes

- **Confusing familiarity with competence.** Using a product every day is not the same as understanding its economics or its engineering.
- **Treating the circle as fixed.** Circles grow with practice and feedback, and shrink when the domain changes.
- **Using it as an excuse.** "Outside my circle" can hide avoidance of learning that a role requires.
- **Assuming expertise transfers.** Expertise in one field does not make judgments in a neighboring field reliable.
- **Using confidence to locate the edge.** Kahneman and Klein's point is that subjective confidence is not a reliable signal. Use a record of past predictions instead.

## Try it now

About 15 minutes.

1. Write down five decisions you made or advised on in the last six months.
2. For each one, answer: Was the domain predictable? Had I seen many similar cases? Did I get clear feedback on past calls like this?
3. Label each decision inside, edge or outside.
4. For the edge or outside ones, write what you did: added a check, asked someone, or went ahead anyway.
5. For the next decision you face this week, write a prediction with a probability and a date to check it.

**How to check:** your labels should be justified by the three conditions, not by how confident you felt. If all five are "inside", look again; most people's work regularly reaches the edge.

**Changed case:** pick one "outside" decision and write a 30-day plan that would move it toward the edge: specific cases to study, a person to learn from, and a way to get fast feedback. If you cannot design fast feedback, the domain may be one where "studying up" does not help.

## Limits and counterexamples

- **Missed opportunities.** Staying inside the circle can mean missing large gains, and in some fields the circle must expand to keep up.
- **Self-assessment is biased.** People can misjudge where their edge is. A written record of predictions, and outside review, are better guides than introspection.
- **Some domains have no circle.** Where outcomes are mostly luck, nobody's judgment is reliable. The heuristic then says "nobody is inside", not "find the expert".
- **Groups and institutions.** In organizations, the relevant circle may be the team's or the institution's, not one person's.
- **Professional domains.** In medicine, law and finance, competence is also defined by licensing and regulation. For individual decisions, qualified professionals are preferable to a self-assessed circle.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Buffett stated the circle-of-competence idea and used it to explain avoiding tech stocks | Primary documents (1996, 1999 letters; read) | Self-description by the decision-maker. |
| Berkshire's 1999 and 2000 book-value results versus the S&P 500 | Primary document (2000 letter performance table; read) | Two years only; many confounders; not a test of the heuristic. |
| Intuitive judgment is reliable only in predictable environments where the person had a chance to learn; confidence is not a reliable signal | Review and synthesis (Kahneman & Klein, 2009; abstract only) | Framework, not a single experiment. |
| People overestimate their performance on difficult tasks; overprecision is the most persistent form of overconfidence | Theory plus experiments (Moore & Healy, 2008; abstract only) | Direction reverses on easy tasks for overestimation; details not read here. |
| Using the heuristic improves decisions | No direct study opened | Plausible, unmeasured. |

## Connections

- **contrasts** [First-principles thinking](first-principles-thinking.md) — first principles invites reasoning from fundamentals into unfamiliar problems, while the circle of competence warns that such reasoning is least reliable where you lack feedback; use derivation inside or near your circle, and defer or test small outside it.
- **complements** [Margin of safety](../risk/margin-of-safety.md) — near the edge of your circle your estimates are less reliable, so the buffer you demand should grow as your competence shrinks.
- **limits** [Expected value](../probability/expected-value.md) — an expected-value calculation is only as good as its probabilities, and outside your circle you cannot estimate them well enough for the number to guide a decision.
- **applies-in** [Technology and feature judgment](../engineering/technology-selection.md) — choosing a technology the team cannot yet operate under failure puts production outside the team's circle; a pilot or managed option keeps the risk near the edge.
- **applies-in** [Diversification and shared exposure](../finance/diversification.md) — the trade-off between concentrating where you understand and spreading where you do not depends on where your circle ends and how correlated your holdings are.

## Sources

- Buffett, W. E. (1997). [Chairman's letter, 1996 Annual Report](https://www.berkshirehathaway.com/letters/1996.html). Berkshire Hathaway. Supports the definition and the "boundaries are vital" quotation.
- Buffett, W. E. (2000). [Chairman's letter, 1999 Annual Report](https://www.berkshirehathaway.com/letters/1999htm.html). Berkshire Hathaway. Supports the "perimeter" quotations, the reasons for not owning tech stocks, the 0.5% book-value gain and the "worst relative performance" statement.
- Buffett, W. E. (2001). [Chairman's letter, 2000 Annual Report](https://www.berkshirehathaway.com/2000ar/2000letter.html). Berkshire Hathaway. Supports the performance table figures for 1999 (+0.5% vs +21.0%) and 2000 (+6.5% vs −9.1%) and the bubble remarks.
- Kahneman, D., & Klein, G. (2009). Conditions for intuitive expertise: a failure to disagree. *American Psychologist*, 64(6), 515–526. [doi:10.1037/a0016755](https://doi.org/10.1037/a0016755). **Abstract only** (via OpenAlex). Supports the predictability-and-learning conditions and the unreliability of subjective confidence.
- Moore, D. A., & Healy, P. J. (2008). The trouble with overconfidence. *Psychological Review*, 115(2), 502–517. [doi:10.1037/0033-295X.115.2.502](https://doi.org/10.1037/0033-295X.115.2.502). **Abstract only** (via OpenAlex). Supports the three types of overconfidence and the task-difficulty pattern.
- Farnam Street / Shane Parrish: discovery source for the model name only. No content, examples or structure were taken from it.
