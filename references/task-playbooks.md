# Task Playbooks for SEO/GEO

Use this reference for complete work. Do not deliver generic checklists. Decide what matters based on the website, intent, risk and available evidence.

## Contents

1. Complete and technical audits
2. Keyword/intent research, briefs and URL optimization
3. Content creation, architecture and competitive analysis
4. GEO/AEO and vertical playbooks
5. Migrations, traffic drops and reporting
6. Product-led organic growth and programmatic SEO

## 1. Complete SEO/GEO Audit

1. Define scope: domain, subdomains, country, language, CMS, goal, period, competitors and available sources.
2. Collect signals:
   - Sitemap, robots, status codes, canonicals, meta robots and rendered HTML.
   - Existing crawl or own crawl when viable.
   - GSC: clicks, impressions, CTR, position, indexation, sitemaps, CWV and manual actions.
   - Bing Webmaster Tools: search performance, indexation and AI Performance when available.
   - Analytics: organic traffic, conversions, revenue or leads and landing pages.
   - Ahrefs, Semrush or Sistrix: keywords, backlinks, top pages and competitors.
   - SERPs: intent, formats, features and real competitors.
   - Logs: bots, crawl waste, status codes and frequency.
3. Diagnose by layers:
   - Technical: crawl, index, render, canonical, redirects, architecture, performance, mobile, schema and hreflang.
   - Content: intent, quality, coverage, E-E-A-T, differentiation, freshness, thin content, duplication and cannibalization.
   - Authority: links, mentions, internal links, topical authority and reputation.
   - GEO: citable content, entity clarity, visible HTML, sources, consistency and AI citations.
4. Prioritize P0/P1/P2/P3 with impact, effort, risk, evidence and owner.
5. Deliver an action plan, not an infinite inventory.

Track coverage with `reviewed`, `partial`, `unavailable` or `not applicable` for each relevant area: crawl/index/render; architecture/international; performance; content/intent/trust; keywords/competitors; schema; links/brand/local; AI search; analytics/conversion; UX/accessibility. Record the evidence, URL/template sample, date and limit. Do not turn missing access into a passing score. Delegate independent areas only when useful and allowed; never simulate tool or agent execution.

Choose a risk-based sample across page families, languages/markets, high-value URLs, low-traffic/empty states, pagination/facets and recently changed routes. State inventory size, examined count and exclusions. Reconcile sitemap/crawl with GSC, analytics and logs where available to discover orphans; a sitemap alone cannot prove the full URL universe.

Use priority by consequence, not by issue name: `P0` for verified critical loss of eligibility, transactions or trust; `P1` for material high-value impact; `P2` for meaningful improvement; `P3` for incremental work. A single expected noindex, duplicate title or noncanonical URL is not automatically P0. Track inaccessible data and the decision it prevents. Adapt the report to material findings rather than filling empty chapters.

## 2. Technical Audit

Review:

- robots.txt: blocks, sitemap declaration, rules by user agent and AI bots when relevant.
- Sitemaps: indexable URLs, 200 status, self-canonicals, honest lastmod and exclusion of noindex, redirects and 404s.
- Status: 200, 3xx, 4xx, 5xx and soft 404s.
- Indexability: meta robots, X-Robots-Tag, accidental noindex and wrong canonical.
- Canonicals: duplicates, parameters, variants, pagination and international versions.
- Redirects: chains, loops, permanence matching the intended move and lost mapping. A 302 is not inherently an error.
- JS/rendering: initial HTML, final DOM, links in DOM, critical content and hydration errors.
- Architecture: depth, hubs, breadcrumbs, orphan pages and links to money pages.
- Facets/parameters: index, noindex, canonical or block depending on demand and value.
- Performance: LCP, INP, CLS, images, JS, fonts, cache and third parties.
- Mobile: layout, tap targets, equivalent content and intrusive interstitials.
- Schema: validity, visible content match, duplication and correct types.
- Hreflang: codes, reciprocity, compatible canonicals and x-default.
- Security: HTTPS, mixed content, malware and hacked pages.

Minimum output: issue, evidence, affected URLs, impact, technical action and validation.

For batch metadata and source/render comparisons, use [metadata-audit.md](metadata-audit.md). For performance, sample relevant templates on mobile/desktop, record URL-level versus origin-level field coverage and separate field percentiles from lab diagnostics. A PageSpeed score is not a ranking prediction. Use lab traces to locate causes when field data is absent, not to invent field results.

Check publication intent before robots/noindex/canonical changes. A blocked page may not expose noindex to crawlers. A canonical signal does not prove Google's selection, and `site:` is not an exact index count. Avoid link disavow based solely on a third-party toxicity score; require evidence of meaningful link-spam risk and review current official guidance.

### Resolve common technical conflicts

Use the relevant [source registry](source-of-truth.md) entries before changing live behavior.

| Case | Decide and verify |
|---|---|
| Page should be found | Inspect real incoming hrefs, robots access, final HTTP status, rendered content, headers/meta, canonical, sitemap and selected canonical/index state if available. Check important links exist without typing, scrolling, consent or clicking a load button. |
| Duplicate, retirement or private data | Keep a useful duplicate accessible with a consistent preferred equivalent. For a permanent move redirect to the relevant successor in one hop and update all signals. For a removed URL with no replacement return a genuine missing-resource response. For public exclusion allow discovery of noindex. Protect private data with access control. |
| Pagination or infinite scroll | Give each useful page its own stable URL, canonical and sequential hrefs. Test a deep page directly and traverse without scrolling. Do not canonicalize an entire sequence to page one. |
| Facets or internal search | Identify valuable combinations, control link generation and parameter permutations, and protect product discovery. For crawlable nonsense, duplicate filters, empty filter results and nonexistent page numbers follow Google's 404 guidance. Distinguish a temporarily out-of-stock product with lasting demand. Blocking crawl is different from removing an indexed URL. |
| Localization | Check translated main content and local terms, correct lang, same-language canonical where applicable, absolute self and reciprocal hreflang, optional fallback x-default, language switcher, geo redirects, destination currency, sitemap consistency and local internal anchors. Check actual pairs. |
| CMS, Shopify, plugin or JS template | Locate the owner of head fields, article body, theme and app-injected schema. Prevent conflicting generators and duplicated H1/brand. Diff source and rendered captures across normal, translated and edge examples. Preserve the platform's URL conventions. Avoid site-wide fixes for isolated bad data. |
| Images, video, News or Discover | Inspect actual asset loading, dimensions, responsive candidates, crawlability, attribution, captions, previews and secondary content. When video search is the goal check the watch page and thumbnail separately. Check current feature-specific preview, image, byline, date and transparency requirements. Separate Discover volatility from a loss in Web Search. |
| Product variants | Identify the exact selectable variant, SKU and market. Compare landing URL, selected state, availability, pricing, currency, structured data and feed. Distinguish single-page and multi-page variant models before choosing canonicals and ProductGroup markup. Verify an unavailable variant. |

For a template fix capture a failing example, a working control and an edge state. Repeat after the change in the same environment. For a move test the mapping, final canonical, incoming links, alternates, deep links, rollback path and monitoring. Never redirect all removed URLs to the homepage.

## 3. Keyword Research and Intent

Apply [query evidence and assignment](editorial-workflow.md) before choosing a target. Do not start with volume. Start with business and intent.

1. Define offer, ICP, market, funnel and conversions.
2. Build universes:
   - Problem or pain.
   - Solution or category.
   - Product or service.
   - Comparisons.
   - Alternatives.
   - Competitors.
   - Integrations.
   - Local.
   - Expert informational.
   - Objections and questions.
3. Classify intent: informational, commercial, transactional, navigational, local or support.
4. Validate SERP: page types, features, depth, freshness, brand/directories/marketplace dominance and whether a new page or existing page improvement is needed.
5. Assign one primary intent per URL. Secondary intents can support it, but avoid near-duplicate pages.
6. Prioritize by business potential, offer fit, real competition, current gap, authority needed and effort.

Terms such as "ownership" and "cannibalization" are internal language. Do not publish them on final pages.

## 4. SEO/GEO Brief

A brief must let a writer, developer or client implement without guessing.

For public content, use the complete contract in [content-system.md](content-system.md). Do not start from keywords or headings alone. First decide whether to create, update, consolidate, redirect, noindex or avoid the URL.

Include:

- Proposed URL and canonical.
- Page type.
- User, circumstance, job and acceptance criteria.
- Primary intent and secondary intents.
- User, funnel, offer and CTA.
- Main keyword/entity and variants.
- Entities and questions.
- SERP observations and competitors.
- Differentiated angle.
- Required proof.
- Information-delta and claim ledgers.
- H1/H2/H3 structure.
- Answer format, decisive qualification and supporting source where useful.
- Internal links.
- External links.
- Schema.
- Media.
- Components, states, mobile and accessibility requirements.
- Journey role, next action, activation/business event and distribution.
- Owner, review date and update/consolidation triggers.
- Risks.
- Metrics.
- QA requirements.

## 5. Existing URL Optimization

1. Identify the real goal of the URL.
2. Review current performance when available: GSC, analytics, conversions and rankings.
3. Review current SERP and intent.
4. Detect mismatch in title, H1, intro, proof, entities, thin content, duplication, CTA, links or schema.
5. Propose before/after only for elements that need changing: title, description, H1, intro, headings, useful questions, links or supported schema. Do not add FAQs or GEO blocks by default.
6. Validate intent, cannibalization, quality and absence of internal language.

## 6. Content Creation

Load [content-system.md](content-system.md) and [editorial-workflow.md](editorial-workflow.md) and follow its admission, contract, depth, evidence, design and publication gates.

Critical rules:

1. Decide whether the URL deserves to exist.
2. Define the user's job, required questions/decisions and acceptance criteria.
3. Inspect live SERPs and sources without cloning their structure or consensus.
4. Define a material information delta and the evidence/assets required to support it.
5. Design the whole page experience: content, components, media, product contribution, CTA, mobile, accessibility and states.
6. Build a coverage matrix before drafting complete long-form work.
7. Draft and reconcile every required unit.
8. Run reverse-outline, second-search, specificity and deletion tests.
9. Fact-check body, metadata, schema, links and media provenance.
10. Keep the artifact in draft/review when decisive facts, experience, rights, method or expert approval are missing.

Never use word count as the quality gate. A short page may pass; a long page may fail. Do not write generic text that could belong to any domain.

## 7. Architecture and Topical Authority

Build maps with pillar pages, support pages, transactional pages, informational pages, comparison pages, local pages, entity pages, hubs, breadcrumbs, vertical/horizontal links, anchors, priority and cannibalization risk.

Rules:

- Do not create pages if there is no differentiated intent or value.
- Do not split by keyword when users expect one answer.
- Consider consolidation when overlap harms the user journey or visibility and neither URL has a distinct job. Shared keywords, similar titles or appearing for one query do not alone prove harmful cannibalization.
- Create a new page when SERP, user, offer or expected format is different.
- Link from pages with authority and context.

For each proposed internal link, identify source URL, destination URL, contextual placement, anchor and user purpose. Confirm the destination is canonical and useful, the anchor is descriptive, and a real crawlable link exists. Prioritize orphans and important journeys without fixed quotas or forced exact-match anchors. Preserve existing route conventions unless evidence justifies changing them.

## 8. Competitive Analysis

Classify competitors as business/offer competitors, organic competitors for a specific intent, or sources cited/recommended by an AI surface. They may differ. Record query/prompt, market, language, device, engine and date before comparing them. Read decisive pages in full; do not invent findings from search snippets.

Review intent, page type, depth, structure, proof, authorship, trust, internal links, schema, UX, performance, entities, snippets, backlinks, freshness, visual assets, offer, CTA and exploitable gaps.

The opportunity is not always "write more text". It may be better proof, architecture, UX, clarity, offer or specialization.

When the objective is to overtake competitors, keep a small fixed panel of buyer queries paired with the site's intended URL and the observed rival URL. For repeatable localized observations, record which URL appears ahead on each query and any changes in result type. An unlocalized web search can identify candidates to inspect. Leave the relative position unknown until measured in the target market and device. Track qualified outcomes alongside the panel.

## 9. GEO/AEO

Apply [answer quality and measurement](answers.md) and the [current platform controls](source-of-truth.md). Match the intervention to the failing step and verify the factual accuracy of any claimed citation.

## 10. Ecommerce SEO

Priorities:

- Indexable categories with demand.
- Products with unique content and correct data.
- Controlled facets.
- Proper variant handling.
- Coherent canonicals.
- Pagination and links to products.
- Product/Offer/Review schema when real.
- Merchant Center/product feeds when relevant.
- Optimized images.
- Visible stock, price and shipping.
- Real reviews.
- Internal linking from hubs, categories and guides.
- Templates that do not create thin content.

Facets: index only combinations with demand, useful content and enough inventory. Use noindex, canonical or blocking depending on the case. Avoid thousands of crawlable URLs without value.

## 11. SaaS SEO

Common clusters:

- Use cases.
- Industries.
- Roles.
- Problems.
- Alternatives.
- Comparisons.
- Integrations.
- Templates.
- Calculators.
- Documentation.
- Security and compliance.

Rules:

- Do not create "alternative to X" pages without honest comparison.
- Do not invent competitor features.
- Connect content with product and conversion.
- Include proof: screenshots, flows, integrations, limits and cases.
- Link TOFU to MOFU to BOFU to signup/demo.

## 12. Local SEO

Review:

- NAP.
- Contact page.
- Google Business Profile.
- Bing Places.
- Reviews.
- Service + location pages.
- Local proof.
- LocalBusiness schema.
- Maps.
- Hours.
- Photos.
- Team.
- Service area.
- Citations/directories.
- Local links.

Distinguish a physical office, a service area and a hybrid business. Check profile eligibility, real-world name, categories, address visibility, hours and appointment destination against owner records. Verify reviews and their provenance. Separate map visibility from local organic performance. Do not create city pages without real capacity, local proof or a specific proposition. Avoid doorway pages.

## 13. Publisher and Editorial SEO

Priorities:

- Topical authority.
- Authors.
- Dates.
- Updates.
- Hubs.
- Internal linking.
- Originality.
- Citations.
- Sources.
- Images.
- Video.
- Discover when relevant.
- Cleanup of obsolete content.

Do not update dates without substantial changes. Do not publish summaries of third-party content without original value.

## 14. Marketplaces and Directories

Risks:

- Thin listings.
- Massive duplication.
- Infinite facets.
- Pages without inventory.
- Poor pagination.
- Low-quality UGC.

Actions:

- Minimum thresholds for indexation.
- Handle empty, duplicate, missing and low-value states according to URL purpose and the technical conflict table.
- Internal linking by categories and locations.
- Schema when appropriate.
- Moderation.
- UGC quality.
- Templates with differentiated content.

For any scalable template family, load [programmatic-seo.md](programmatic-seo.md). Define `index_if`, `noindex_if`, data completeness/freshness, empty-state, canonical, pilot, rendered sample QA, scale/stop and rollback criteria before generation.

## 15. SEO Migrations

Pre-launch:

- Inventory, traffic, conversions, keywords, backlinks, 301 mapping, canonicals, metadata, hreflang, schema, sitemaps, robots, Analytics/GSC/BWT, staging and crawl.

Launch:

- Active 301s, no accidental noindex, correct robots, final canonicals, final sitemaps, active tracking, Search Console/Bing submission and smoke test.

Post-launch:

- Live crawl, 404/5xx, logs, GSC/BWT, rankings, conversions, fix queue, baseline comparison and rollback if a critical failure appears.

## 16. Traffic Drops

1. Confirm it is a real organic drop, not tracking loss.
2. Segment by country, device, page type, query, URL and date.
3. Review technical changes.
4. Review Google/Bing updates.
5. Review indexation.
6. Review competition and SERP changes.
7. Review affected content.
8. Review backlinks and authority.
9. Review seasonality.
10. Separate loss of impressions, CTR, ranking and demand.

Do not attribute a drop to a core update without temporal and comparative evidence.

## 17. Reporting

Structure:

- What changed.
- Why it matters.
- Confirmed cause, probable cause and hypotheses.
- What we did.
- What we will do.
- What we need.
- Risks.
- Business metrics.

Avoid reports with metrics that do not support a decision. Every chart should answer a question.

## 18. Product-Led Organic Growth

Load [organic-growth.md](organic-growth.md).

1. Classify the growth motion: self-serve product-led, sales-assisted, sales/service-led, ecommerce, publisher, local or marketplace.
2. Map organic initiatives across eligibility, visibility, acquisition, task success, activation, conversion, retention/expansion and advocacy/contribution.
3. Build a portfolio across demand capture, expert education, product-led content, tools/templates, integrations/use cases, original research, programmatic/data pages, community/UGC, digital PR and lifecycle support.
4. For each initiative, define the user job, real product contribution, next action, value/activation event, distribution, owner, lifecycle and business metric.
5. Improve existing high-value pages and journeys before creating large inventories.
6. Treat conversion and loop claims as hypotheses until measured. Do not force product mentions or withhold the promised answer to manufacture signups.

## 19. Programmatic SEO

Load [programmatic-seo.md](programmatic-seo.md) before approving or producing scale.

- Scale data, inventory, tools, workflows or real utility; do not scale paraphrased prose.
- Consolidate query variants that share the same user job and result.
- Define a project-specific page-worthiness predicate and fail closed.
- Pilot high, medium, low and missing-data cases.
- Inspect every template/edge state and a risk-based sample of instances in rendered desktop/mobile output.
- Monitor technical eligibility, data quality, qualified task completion/conversion and spam/privacy/brand guardrails.
- Stop, noindex, consolidate, redirect or avoid generation when value or evidence falls below the predicate.
