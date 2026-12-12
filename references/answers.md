# Answer quality and generative visibility

Use for featured snippets, conversational discovery, AI citation audits and answer accuracy. For an ordinary page apply the reader test in section 1. Run a measurement study only when it serves the task. Reopen relevant [platform sources](source-of-truth.md) before relying on changing controls, features or metrics.

## 1. Write answers that survive being read separately

Work from real support questions, search evidence, objections and the decisions in the brief. Include a relevant follow-up or ambiguity where it changes the result. Do not invent demand or publish a page for every paraphrase.

| Reader needs | Give first | Then make it usable |
|---|---|---|
| Definition or eligibility | Precise category or yes/no with governing condition | Distinguish the nearest confusion, give an example and exception |
| Procedure or error | Outcome, prerequisite or diagnostic fork | Ordered actions, expected state, failure branch and recovery |
| Choice | Recommendation for a named situation | Same criteria and units for all candidates, case where another option wins |
| Price, duration or quantity | Scoped figure or determining variables | Currency, tax, unit, period, inputs, calculation, exclusions and dated evidence |
| Local or time-sensitive fact | Verified provider, locality, service and applicable date | Source of availability, exception, contact or next step |

Read the likely extracted passage without the prior paragraph. Can the reader tell who/what it describes, where/when it applies, which condition changes it and why it is credible? Keep qualifications alongside the claim and proof immediately reachable. Put essential table definitions in headers or captions. Use consistent names and roles across page, profiles, structured data and feeds. Repair contradictory or stale facts at the source. Never add hidden answers, machine-only duplicate pages, prompt instructions, artificial quotations or invented testimonials.

Example: “Sí, hasta 30 días” loses the object, the time origin and the exclusion. If the policy actually says so, write “Puedes devolver un abrigo sin usar durante los 30 días siguientes a la entrega. Los arreglos a medida quedan excluidos.” Link the governing policy. Do not turn a fictional example into a real policy.

For Google featured snippets the system chooses eligible content. There is no opt-in markup or fixed answer length. Useful questions may be headings, sentences, comparisons or instructions. Do not append a redundant FAQ or sell FAQPage as Google rich-result eligibility. Respect snippet restrictions and the publisher's rights decisions before recommending changes.

## 2. Diagnose the missing step

- **No search or answer observed:** log surface and mode. An ordinary response without visible citations cannot prove whether a page was retrieved. Do not “fix” schema on that evidence.
- **Access or eligibility issue:** verify user agent purpose, robots rules, actual response and CDN behavior, index state where observable, readable evidence and snippet/owner controls. Inspect the intended country and canonical version. Keep training permissions separate. Do not change settings to maximize traffic without authorization.
- **Competitor cited instead:** inspect the actual cited URL and the claim it supports. Compare topic match, original evidence, freshness, applicability, format and external corroboration. Recommend the smallest useful change or hold. A citation alone does not establish why a source was selected.
- **Brand mentioned without link:** record both independently. Verify identity and whether an intermediary (review, directory, partner, marketplace) supplied the facts. Correct owned data first. Propose genuine corrections or source assets when relevant. No fake endorsements, mass mentions or unauthorized outreach.
- **Wrong attribution:** preserve prompt, response, date, linked passage and affected version. Classify supported, partial, contradicted or unverifiable. If our source is ambiguous, fix it. If the source is accurate, document the discrepancy and the platform's feedback option. Do not distort correct copy to match a generated answer.
- **Cited with little business impact:** compare referring traffic and qualified outcomes, attribution limits, zero-click task satisfaction and the next step. Do not hide useful answers to force visits.

## 3. Measure a panel honestly

Define a fixed panel of representative tasks with market, language, persona, branded/non-branded, stage, prompt, paraphrase, intended page and comparable control before changes. Use independent sessions as appropriate, repeat on comparable dates and preserve raw observations and exceptions. Record account state, model/interface, search mode, date, device and location where known. Use permitted interfaces only. Without access deliver a protocol or analyze supplied captures, never invented runs.

Record per run: valid response or failure, answer feature shown, visible search evidence, brand named, recommended or not, linked domain and final URL, supported assertion, fidelity, rival sources and any missing evidence. Separate provider metrics from manual sampling. Treat prompts and paraphrases as related observations. Show counts and denominators by engine and intent. Do not blend different surfaces or infer population share from a convenience sample.

- Citation presence = valid responses linking the chosen domain at least once / all valid responses in that panel. Count a domain once per response. If also reporting presence conditional on an answer feature, label its smaller denominator. Report failed attempts separately.
- Claim support = fully supported checked claims / all checked claims. Show partial, conflicting and unverifiable counts too. Separate whether an answer even cited us from whether it got the facts right.
- Example: 12 attempts, 2 errors, 6 answer features and 3 responses linking the site among those 6 yield 3/10 overall and 3/6 conditional. Neither measures market share, CTR or sales. A zero denominator is unavailable.
- Check variability, unequal repetitions, update dates, controls and instrumentation before describing a trend. If the result flips across repeats, report instability. Pair Search Console/Bing evidence with analytics and business records using the [operating loop](operating-loop.md). Never infer individual query revenue from aggregates.
