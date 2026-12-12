# Recurring SEO/GEO Decisions

Use for prioritizing the next intervention, weekly/monthly reviews, monitoring and experiment readouts. The cadence controls when to look; it does not force a change or imply that SEO effects mature within one week.

## Contents

1. Minimum operating record
2. Reconcile search and business data
3. Select the intervention
4. Run and assess the loop
5. Decision and change templates

## 1. Minimum Operating Record

Reuse the project's existing records. If none exist, a small local folder is enough:

- `business-brief.md`: offer, audience, markets, page roles, conversion/activation definitions, capacity, value/quality guardrails, data sources and owner.
- `baseline.json` or the existing table: URL/segment, metric definition, source, extraction time, complete observation period, denominator, attribution window and missing-data state. Preserve the baseline tied to each intervention; do not overwrite it with current values.
- `changes.jsonl` or a dated Markdown log: append decisions, exact changes, affected URLs, authorization scope, release timestamp, verification, observation window and outcome. Add corrections as new entries, preserving history.

Store raw exports/capture references so an important decision can be reproduced. Keep project/customer data out of the installed skill and its repository. Do not store credentials in the records. A file name is a convention, not a required application architecture.

## 2. Reconcile Search and Business Data

For comparable cohort exports use [the offline comparison](offline-checks.md#search-performance). For an active loss follow [incident diagnosis](technical-operations.md#traffic-loss-and-attribution). For projected business value apply [resource allocation](project-direction.md#4-allocate-scarce-resources).

Before ranking opportunities:

1. Confirm that the conversion event fires on the intended success state. Define its denominator and qualified outcome; a CTA click is not automatically a signup or qualified lead. Separate events, users, sessions, transactions and revenue.
2. Align observation period, time zone, market, device and channel. Compare organic cohorts with organic search, rather than blending paid/direct traffic into an organic conversion rate. Record consent/tracking loss and sales/CRM lag.
3. Map Search Console's canonical URL to the actual landing URL with explicit rules for protocol, host, redirects and parameters. Preserve meaningful language, facet and product variants. Do not merge distinct routes by lowercasing paths or stripping all queries.
4. Retrieve complete dates and comparable aggregation. Google recommends daily partitions for bulk Search Analytics retrieval; pagination and row caps still apply. Log omitted/anonymized query detail and top-row limits. Totals and detailed rows may differ.
5. Check `dataState` and freshness metadata on the exact interface/API. Final data may lag, while recent/hourly views can be preliminary. Never hard-code that today's data cannot exist, or count an unavailable row as zero.
6. Do not join aggregate search queries to individual users or sales. GSC clicks and analytics sessions have different definitions; explain material discrepancies. A URL-level association is not keyword-level revenue attribution.
7. Keep AI clicks, impressions, CTR, groups and citations separate from analytics sessions and conversions. See [platform-specific scopes](source-of-truth.md) before extraction. Confirm whether AI activity is already included in overall Search totals before adding anything together. Do not assume a UI report is exposed by an API.

For lead-generation sites, reconcile the owner's count with dated, deduplicated receipts for the same period and intake channels when available. Separate buyer enquiries, vendor pitches, internal tests and unresolved contacts. Keep self-reported discovery, measured session source, first landing and form/CTA origin in separate fields. A receipt can verify buyer intent and the converting CTA even when consent or missing tags leave the acquisition channel unknown. Preserve that journey while testing adjacent improvements. Report aggregate counts or anonymized buyer needs.

To select a commercial URL using ordinary query-level GSC data, filter the exact query and target country, then inspect the Pages dimension (or request query × page in one API call). Compare each URL's own clicks, impressions and position across equivalent periods. Record the search type exactly as displayed. The generative AI scope does not support this query breakdown. Multiple URLs can earn impressions on the same result, so use the property total for overall demand observed on the site. Summing page rows double-counts some impressions. [Google's aggregation definitions](https://support.google.com/webmasters/answer/17011364)

No usable analytics: deliver a provisional priority based on intent, evidence and business fit, plus the measurement gap. Do not fabricate conversion rates. For a new site, select a viable offer/use-case page and supporting asset from observed needs, then establish measurement; historical performance is not a prerequisite for all SEO work.

Primary documentation (original extraction review 2026-09-23, generative scope updated 2026-12-12):

- [Search Analytics retrieval and limits](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data): daily partitions, pagination, aggregation and partial detail.
- [Search Analytics query](https://developers.google.com/webmaster-tools/v1/searchanalytics/query): available data states and incomplete-date metadata.
- [Google AI performance report](https://support.google.com/webmasters/answer/16984139): reported metrics and aggregation limits.
- [Generative AI API scope](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) and [Insights groups](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights).

Recheck these when implementing a connector; numbers, availability and interfaces can change.

## 3. Select the Intervention

First check for urgent eligibility, transaction, tracking or trust failures. These can outrank a page optimization. Do not require a full audit to fix an isolated verified issue, and do not skip a requested full audit in favor of this loop.

For normal prioritization, compare a small candidate set:

| URL/cohort | User job and offer fit | Search opportunity and live SERP fit | Direct/assisted value and denominator | Evidence gap | Intervention and cost/risk | Decision |
|---|---|---|---|---|---|---|

Use `act`, `act after prerequisite`, `investigate` or `hold`. Explain the evidence; avoid a composite score that conceals weak data.

- Existing qualified conversions and a plausible search opportunity are useful signals, not guarantees that more rankings produce more revenue.
- Read the actual SERP and decisive competitors. If the expected page type differs, reconsider the target/query or page experience before editing metadata.
- Zero direct conversions requires diagnosis of page role, assisted journeys, sample size, lag and instrumentation. An informational page may be valuable; a high conversion rate from three visitors is unstable.
- Include margin, lead quality, sales capacity, refunds and maintenance when they affect value. Use estimates as ranges with stated assumptions.
- Check authority, inventory, product/offer or UX constraints before proposing more prose.
- Select one coherent intervention per evaluable unit where practical. A unit can be one page, a template or a cohort; related fixes can ship together when delaying them would prolong a critical problem. Record the bundle and reduce causal confidence accordingly.

## 4. Run and Assess the Loop

1. Refresh data, noting completeness, changed definitions and access failures.
2. Compare with the saved baseline and appropriate control/comparison. Check for regressions and for indexing/crawl delay before judging downstream effects.
3. Review active observation windows before proposing another intervention on the same unit.
4. Make the next decision: implement within existing authorization, prepare a reviewable draft, investigate, continue observing or stop/roll back. A scheduled review does not authorize production edits or outreach by itself.
5. Record what actually changed, when it became live, and how the live result was checked. A merged commit is not proof of deployment or recrawl.
6. At the predeclared assessment point, classify `positive observed`, `negative observed`, `inconclusive` or `invalid measurement`, with uncertainty and alternative causes. Reserve causal wording for a defensible design.

For each intervention, set hypothesis, eligible unit/segment, baseline/control, main metric, guardrails, observation window and decision criteria before reviewing results. Choose the window from traffic volume, conversion lag and crawl/index latency; do not promise statistical power or set a universal minimum duration.

Keep query panels, extraction definitions, scoring instructions and model/interface details stable during a comparison, or record their changes as confounders. Seasonality, algorithm/model changes, promotions and concurrent releases can explain movement. Do not repeatedly peek and declare a win at the first favorable number.

One change at a time improves traceability, not causal identification. A ranking increase without an immediately recorded sale is not necessarily a failure; a higher conversion rate from a tiny sample is not necessarily a win. Review total qualified outcomes, denominators and guardrails together.

When the user asks for scheduling, use the environment's supported automation tool. Preserve notification intent; by default, remain quiet on unchanged/non-actionable checks and notify on meaningful changes, completion, failure or required action. Set bounded retrieval/cost limits, avoid overlapping runs, and stop retries at access, quota or data-integrity failures. Do not create a recurring job merely because this reference was loaded.

## 5. Decision and Change Templates

Use only the fields needed for the current decision:

```markdown
Date / project / owner:
Data period, completeness, source and snapshot:
Decision: act | act after prerequisite | investigate | hold
Selected URL/cohort and why:
Alternative considered and why deferred:
Hypothesis and exact intervention:
Baseline, denominator, attribution and comparison/control:
Metric, guardrails and observation window:
Authorization already held / unresolved decision:
Live change timestamp and verification:
Known concurrent changes and limitations:
Assessment: positive observed | negative observed | inconclusive | invalid measurement
Evidence, next action and next review trigger:
```

For machine-readable logs, use one object per event, stable IDs and explicit null/missing states. Reuse the existing project schema instead of inventing another storage layer. The operation is complete when the current decision is evidenced, the state/history reflects it, and the next observation or action is unambiguous.
