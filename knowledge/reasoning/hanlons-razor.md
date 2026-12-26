---
id: hanlons-razor
title: Hanlon's razor
kind: heuristic
domains: [reasoning, engineering, management, communication, health, finance]
aliases: [Hanlon's law, never attribute to malice, assume good intent, charitable interpretation, blameless postmortem mindset]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: folk heuristic of documented but modest origin; supported indirectly by replicated research on correspondence bias and by industry postmortem practice; no direct test of the razor itself
summary: Before concluding that someone acted with bad intent, check whether error, missing information, a bad process or a poor incentive explains the outcome just as well, because people tend to over-read intent and blame suppresses the facts needed to fix things.
---

# Hanlon's razor

## Essence

When something goes wrong and a person seems to be at fault, first check whether a mistake, missing information, a confusing tool or a bad process explains it just as well as deliberate harm. Treat "they meant it" as a claim that needs its own evidence.

## Origins and first principles

The best-known wording is "Never attribute to malice that which is adequately explained by stupidity." Quote Investigator traces this exact form to *Murphy's Law Book Two* (Arthur Bloch, 1980), where it appears under the heading "Hanlon's Razor". QI credits Robert J. Hanlon, described as a computer programmer, who submitted it to Bloch ([Quote Investigator, 2016](https://quoteinvestigator.com/2016/12/30/not-malice/)). Similar ideas are much older and phrased in many ways. QI lists a line in Robert Heinlein's 1941 story "Logic of Empire": "You have attributed conditions to villainy that simply result from stupidity." QI found no support for the popular attribution to Napoleon. The name copies "Occam's razor". I did not open *Murphy's Law Book Two* itself.

First principles. The razor is **a normative heuristic resting on an empirical claim**. The empirical part is that, in most everyday settings, errors are far more common than deliberate sabotage, and that observers tend to over-attribute behaviour to a person's character. Social psychology calls this **correspondence bias**: "the tendency to draw inferences about a person's unique and enduring dispositions from behaviors that can be entirely explained by the situations in which they occur" ([Gilbert & Malone, 1995](https://doi.org/10.1037/0033-2909.117.1.21), abstract). Ross (1977) is commonly credited with naming the related "fundamental attribution error" (unverified here: only the chapter's bibliographic details were checked, not its text).

"Stupidity" is the weakest word in the slogan. A more useful reading is "error, ignorance, overload, a bad tool or a bad process".

## How it works

The mechanism is a correction for a known bias, plus a decision about what to investigate (labelled hypothesis where noted).

1. **Observe a harmful outcome** that a person's action seems to have caused.
2. **Notice the default jump** to "they did it on purpose" or "they are careless people". This is the bias step.
3. **Generate the non-malicious explanations:** what did they know at the time, what did the tool show, what was the time pressure, what did the process or incentive reward?
4. **Ask what evidence would separate the options.** Intent usually leaves different traces from error, such as concealment, repeated patterns after warnings, or personal gain.
5. **Act on the explanation the evidence supports.** Fixing a process prevents the next error. Blaming a person usually does not. Hypothesis: blame also makes people hide information, which the Google SRE book gives as the reason for blameless postmortems.

The Google SRE book's chapter on postmortem culture puts the practical version this way. A blameless postmortem focuses on contributing causes "without indicting any individual or team," assumes everyone "had good intentions and did the right thing with the information they had," and warns that if people fear punishment they "will not bring issues to light" ([Lunney & Lueder, *Site Reliability Engineering*, ch. 15](https://sre.google/sre-book/postmortem-culture/)).

## Case study

**Case type:** synthetic

**Situation.** An engineer runs a database migration on Friday evening. It locks a table and checkout fails for 20 minutes. In the incident channel, a manager writes: "Who approved this? Someone ignored the change freeze on purpose."

**How the razor applies.** The team lists what else explains the event. Was the freeze announced in a place the engineer saw? Did the migration tool warn that the change would lock the table? Did the runbook say the migration was "online"? Investigation shows the runbook was out of date and called the migration lock-free. The freeze notice was posted in a channel the engineer's team did not follow.

**Outcome (synthetic).** The postmortem fixes the runbook, adds a lock check to the migration tool and moves freeze notices into the deploy tool itself. No one is disciplined. Two weeks later, another engineer reports a near-miss with the same tool, which the team says they would have kept quiet about under the old blame culture.

**Counterfactual.** If the manager's first reading had stood, the engineer would have been blamed, the runbook would have stayed wrong, and the next person would have hit the same trap. The razor did not prove the engineer innocent. It moved the investigation to evidence that could tell error from intent.

## Real-world examples

- **Engineering operations (documented practice):** blameless postmortems are an institutional form of the razor ([Google SRE book, ch. 15](https://sre.google/sre-book/postmortem-culture/)). Where it breaks: the SRE chapter does not say "never hold anyone accountable". Repeated, deliberate disregard of safeguards is a different situation.
- **Finance and banking (interpretation of a documented case):** in 2016 the US Consumer Financial Protection Bureau found that Wells Fargo employees, "spurred by sales targets and compensation incentives," opened deposit and credit-card accounts without customers' consent ([CFPB, 2016](https://www.consumerfinance.gov/about-us/newsroom/consumer-financial-protection-bureau-fines-wells-fargo-100-million-widespread-illegal-practice-secretly-opening-unauthorized-accounts/)). This was deliberate misconduct, not "stupidity", so the razor's two options both miss. The useful lesson is the third option the slogan leaves out: a reward system that makes bad acts locally rational.
- **Health care (illustrative):** a medication error is first examined for look-alike packaging, unclear orders or fatigue before it is treated as a person's carelessness. Where it breaks: patient-safety systems still need a route for the rare intentional harm, so the default must stay open to evidence.
- **Everyday communication (illustrative):** a colleague's curt email is more often haste than hostility. Where it breaks: a repeated pattern after you have raised it is evidence, and the razor should yield to it.

## When to use it

- "Did they do this on purpose?"
- "Who broke production, and how do we stop them doing it again?"
- "This vendor keeps getting our invoices wrong. Are they trying to cheat us?"
- "My manager ignored my message. Are they freezing me out?"
- "We need to write the postmortem and people are already pointing fingers."
- Symptoms: anger arrives before facts; a single bad outcome is being read as a character trait; the explanation ends at a person's name and does not touch the tool, process or incentive.
- Necessary conditions: you do not yet have evidence of intent, and mistakes of this kind are plausible here.
- **Not when:** there is direct evidence of intent such as concealment, gain or repetition after warnings; or you are in an adversarial setting such as security monitoring, fraud detection or negotiation, where deliberate actors are part of the base rate. There, investigate both explanations in parallel.

## Common mistakes

- **Using it as an excuse.** "It was only a mistake" does not end the analysis. Mistakes still need causes and fixes.
- **Reading "stupidity" literally.** Calling people stupid is just another trait attribution. The point is to look at the situation.
- **A false two-way choice.** Malice and incompetence are not the only options. Incentives, missing information and system design often explain more.
- **Ignoring base rates in adversarial domains.** In security, assuming accident can be exactly what an attacker wants.
- **Applying it only to people you like.** If you extend the charitable reading to allies and not to opponents, you are not using the razor, only confirming a prior.

## Try it now

About 10 minutes.

1. Recall a recent moment when you felt someone let you down on purpose: a missed handover, a rude reply, a broken promise.
2. Write the malicious explanation in one sentence.
3. Write three non-malicious explanations: one about what they knew, one about their tools or workload, one about what they were rewarded or measured on.
4. For each of the four explanations, write one observable fact that would be more likely if it were true.
5. Decide which fact you can check most cheaply, and check it or plan to.

**How to check:** each explanation should predict something different. If all four predict the same facts, you have not yet found a way to tell them apart.

**Changed case:** now imagine you work in fraud detection and the "someone" is an unknown account moving money in unusual patterns. Redo step 3. Notice how the base rate of deliberate action changes, and why you would investigate the malicious explanation first or in parallel.

## Limits and counterexamples

- **Adversarial settings.** Fraud, security, cheating and some negotiations contain deliberate actors by design. Defaulting to accident there is a known failure mode.
- **Incentive-driven misconduct.** As in the Wells Fargo case, people can act wrongly on purpose because the system rewards it. The razor's slogan hides this middle ground.
- **Accountability still matters.** Blameless analysis is about finding causes, not about removing responsibility for repeated, informed disregard of safeguards.
- **Power and repeated harm.** For someone facing repeated mistreatment, a charitable default can delay action. Patterns are evidence.
- **Serious matters.** For workplace misconduct, legal disputes or patient harm, use the formal processes and qualified professionals designed for them.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| The exact wording first appears as "Hanlon's Razor" in *Murphy's Law Book Two* (1980), credited to Robert J. Hanlon | Quotation research (Quote Investigator, 2016), corroborated by Wikipedia's citation of the same book | Good but secondary; I did not open the 1980 book. Similar ideas date back centuries. |
| People tend to over-attribute behaviour to disposition when the situation can explain it | Review article on correspondence bias (Gilbert & Malone, 1995; abstract only); Ross (1977) bibliographic details only | Robust in social psychology; how much its magnitude varies with setting and culture is not established by the sources opened here (unverified). Not a direct test of the razor. |
| Blameless postmortems improve reporting of problems | Industry practice and reasoning (Google SRE book) | Practitioner experience, not a controlled study. |
| Errors are more common than malice in everyday failures | Plausible but not measured here | Depends heavily on domain. Reversed in adversarial settings. |

## Connections

- **analogous-to** [Occam's razor](occams-razor.md) — both prefer the explanation that assumes less, but the analogy breaks because Hanlon's preference rests on how often error occurs compared with intent, and on the cost of false accusation, rather than on counting entities.
- **requires** [Base rates and conditional probability](../decision/base-rates.md) — applying the razor responsibly needs a rough base rate of error versus deliberate action in this setting; in fraud or security that base rate shifts and the default flips.
- **applies-in** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — the charitable reading is a prior, and concealment, personal gain or repetition after warnings are the evidence that should move it.
- **complements** [COM-B](../learning/com-b.md) — once deliberate harm is set aside, COM-B gives a structured way to ask whether capability, opportunity or motivation was missing, which turns "it was a mistake" into a fix.

## Sources

- Quote Investigator (O'Toole, G.) (2016-12-30). [Never Attribute to Malice That Which Is Adequately Explained by Stupidity](https://quoteinvestigator.com/2016/12/30/not-malice/). Supports: the 1980 *Murphy's Law Book Two* citation and its exact wording; crediting Robert J. Hanlon; the 1941 Heinlein line; no support for Napoleon; many earlier thematic matches.
- Wikipedia contributors. [Hanlon's razor](https://en.wikipedia.org/wiki/Hanlon%27s_razor) (accessed 2026-12-26). Secondary corroboration of the 1980 book (p. 52) and the Jargon File history. Not independently verified.
- Gilbert, D. T., & Malone, P. S. (1995). The correspondence bias. *Psychological Bulletin*, 117(1), 21–38. [doi:10.1037/0033-2909.117.1.21](https://doi.org/10.1037/0033-2909.117.1.21). Abstract only, read via PubMed (PMID 7870861). Supports the definition of correspondence bias and the four mechanisms named in the abstract.
- Ross, L. (1977). The intuitive psychologist and his shortcomings: distortions in the attribution process. *Advances in Experimental Social Psychology*, 10, 173–220. [doi:10.1016/S0065-2601(08)60357-3](https://doi.org/10.1016/S0065-2601(08)60357-3). Bibliographic details confirmed through Crossref only; the text was not accessible, so no specific content is attributed to it.
- Lunney, J., & Lueder, S. (2016). [Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/). In *Site Reliability Engineering* (Google). Supports: the definition of a blameless postmortem, the good-intentions assumption and the argument that blame suppresses reporting.
- US Consumer Financial Protection Bureau (2016-09-08). [CFPB fines Wells Fargo $100 million for widespread illegal practice of secretly opening unauthorized accounts](https://www.consumerfinance.gov/about-us/newsroom/consumer-financial-protection-bureau-fines-wells-fargo-100-million-widespread-illegal-practice-secretly-opening-unauthorized-accounts/). Supports the incentive-driven misconduct example.
- Farnam Street (Shane Parrish) popularises this model. It was used for discovery only.
