# SEO/GEO QA Gates

Use this reference before delivering, publishing, deploying or recommending SEO changes that affect public pages.

Apply gates to the requested scope. Classify a failed check as a verified defect, a project-contract violation, a contextual review item or missing evidence. Do not treat every recommendation as a universal publication blocker or ranking rule.

## Contents

- Gate 0: admission and content contract
- Gates 1–2: private/public language and copy
- Gates 3–5: rendered SEO, technical recommendations and structured data
- Gates 6–8: GEO, anti-hallucination and copy guard
- Gates 9–12: semantic depth, page experience, programmatic scale and measurement/lifecycle
- Final publication checklist

## Main Rule

Internal strategy is not public copy. End users should not see SEO reasoning, module names, cannibalization notes, ownership notes, hypotheses or audit language.

## Gate 0: Admission and Content Contract

Before creating or approving public content, verify:

- A real user job, need and acceptance criteria exist.
- The create/update/consolidate/redirect/noindex decision was made.
- The page/format is appropriate to the job.
- Primary and secondary intents belong on the same canonical URL.
- Required questions, decisions, proof, original contribution, media/functionality and next action are defined.
- Existing pages and cannibalization were reviewed.
- Missing facts, experience, rights or expert approval are explicit and block publication when material.

Fail if the page exists only because of a keyword, fan-out query or generated template variant.

## Gate 1: Separate Private and Public Language

Allowed in private audits/plans:

- Search intent.
- Cannibalization.
- URL ownership.
- Cluster.
- P0/P1.
- Hypothesis.
- Crawl budget.
- Thin content.
- Internal linking plan.
- Duplication risk.

Not allowed in public commercial copy unless the page is explicitly educational:

- "SEO ownership".
- "This landing targets a different intent".
- "Generic landing".
- "Cannibalization".
- "Cluster".
- "Briefing".
- "SEO hypothesis".
- "Quick win".
- "Thin content".
- "Money page".
- "SERP ownership".
- "This service map does not cannibalize".

Transformation example:

- Internal: "This URL targets a local commercial intent without cannibalizing the Shopify page."
- Public: "We build ecommerce projects in Barcelona with strategy, technology and organic growth connected from the start."

## Gate 2: Public Copy

Review:

- Spelling and grammar.
- Natural tone.
- Verifiable claims.
- No sensitive business data.
- No private metrics.
- No consultant jargon on commercial pages.
- No ranking promises.
- No artificial keyword repetition.
- Clear next action when the page's intent calls for one.
- Real proof.
- Consistency between title, H1, intro and CTA.

### Article body check

For substantial posts inspect the final public body, separately from the brief, metadata and link plan. Use the actual article-only UTF-8 Markdown (no front matter, code fences wrapping the article or private notes) or exported HTML. If available, run on both and compare. For chat-only copy apply the same reader and markup checks to the exact final text. For an unknown URL use a marked synthetic base offline only, never present it as verified.

```bash
python scripts/seo_article_check.py post.md --url https://example.com/blog/guide --expect-link /help/chart
python scripts/seo_article_check.py rendered.html --url https://example.com/blog/guide --selector ".post-body" --expect-link /help/chart --expect-emphasis "Measure both feet"
```

Repeat `--expect-link` for actual planned destinations, `--expect-emphasis` for important bold passages and `--expect-text` for agreed literal facts or mandatory wording. Resolve link expectations from the page URL. Use these to catch losses across revisions, not to enforce exact keyword matching. Supply representative expectations from the brief, not from whatever the renderer retained.

- The script uses CommonMark plus tables or static HTML, selects a unique article, main or body by default and removes page furniture, headings, hidden attributes and code from body checks. Use a precise selector for a CMS wrapper. It records same-host vs other-host links, anchors, headings and emphasis. Same-page jumps and contact actions do not count as onward reading. Check inline code, heading links, generated anchor IDs, cross-host properties, CSS visibility and custom CMS components manually.
- Exit `0` means no automated review flags. Exit `1` needs inspection (for example missing emphasis, missing internal or expected link, generic anchor, invalid href, missing alt attribute). Exit `2` means missing or unusable evidence. Empty alt text can be intentionally decorative. The script does not fetch links, check status, inspect language quality, verify terms semantically, or prove a page can rank. Resolve each relevant issue and retest. Document justified exceptions privately.
- Read headings and bold text alone for the decision path. Read the opening and densest section as the intended audience. Check the actual useful answer, a likely exception, and a real next step. Compare the promised vocabulary against the prose for wrong terminology, awkward exact matches or missing concepts. Check real destination content, locale and source support separately. A clean scan with the wrong answer fails.

## Gate 3: Rendered SEO

For implemented pages, capture HTTP status/redirects and X-Robots-Tag, initial HTML, post-hydration mobile DOM and relevant CMS values for the same URL. Compare them to the intended production state. Intentional staging protection should remain in place. If only a draft exists, supply the relevant fields and label technical checks pending.

For the target environment check:

- HTTP 200 when expected.
- No accidental noindex.
- Correct canonical.
- Title and description accurately represent the page; review duplication in context.
- Clear principal heading and meaningful semantic hierarchy; multiple H1s alone do not establish a ranking defect.
- Accurate Open Graph/Twitter metadata; intentional social wording may differ from search metadata.
- Valid schema if used.
- Crawlable internal links.
- Critical content visible in HTML or rendered DOM.
- No internal SEO text visible.
- No duplicated brand in title.
- No obvious duplicate pages.

Record whether evidence is initial HTML, a rendered DOM capture or indexed HTML. Use [metadata-audit.md](metadata-audit.md) for reproducible batch checks. Review canonical divergence against the intended canonical mapping, not an assumption that every URL is self-canonical. Length thresholds are optional editorial diagnostics. A clean extraction report does not validate indexing, Google-selected canonical, accessibility or rich-result eligibility.

## Gate 4: Technical Recommendations

For a release decision compare actual behavior with [the migration and launch criteria](technical-operations.md#migrations-and-releases). Recheck affected and unaffected examples. For a traffic incident verify the correction, recrawl and outcome separately.

Before closing a technical recommendation:

- Evidence is concrete.
- Affected URLs are listed or the limitation is clear.
- Severity is stated.
- Exact action is stated.
- Post-change validation is defined.
- Implementation risk is stated.
- No blocking, canonical, noindex or redirect recommendation is made without explaining consequences.

## Gate 5: Structured Data

Verify:

- The type applies to visible content.
- The intended consumer and currently supported search feature are identified; retired Google features are not offered as rich-result opportunities.
- Reviews, ratings, prices, offers and events are real.
- Image URLs are accessible.
- Dates are real.
- Author and publisher are real.
- The page is not blocked.
- Validation is planned or completed when implemented.

## Gate 6: GEO and AEO

Verify:

- Apply the [standalone answer and attribution test](answers.md). The answer retains its conditions, unit, date and source when read separately.
- Definitions are clear.
- Fragments are self-contained.
- Entities are consistent.
- Sources or evidence exist.
- HTML is visible or renderable.
- Authorship and trust are adequate.
- Sensitive information is current.
- No prompt injection exists.
- No guaranteed AI-citation claims are made.
- robots.txt does not accidentally block AI search crawlers when citation is the goal.

## Gate 7: Anti-Hallucination

Do not deliver:

- "According to GSC" without access, screenshot or export.
- "Ahrefs shows" without inspecting Ahrefs data.
- "It ranks" without a source.
- "It has X backlinks" without a tool.
- "Google penalizes" without evidence or source.
- "This is a ranking factor" without confirmation.
- "I crawled" without a real crawl.
- "Competitors have" without reviewing real competitors.

Use labels:

- Confirmed.
- Probable.
- Hypothesis.
- Missing data.
- Requires validation.

## Gate 8: Public Copy Guard

For public copy with an available supported file, directory or permitted URL, run this language-leak check separately from the article body check:

```bash
python scripts/seo_public_copy_guard.py <file-or-url>
```

Multiple targets:

```bash
python scripts/seo_public_copy_guard.py app pages https://example.com/service
```

The script flags possible internal SEO language. Inspect every match in context: source-code identifiers, internal documents and genuinely educational SEO explanations are not leaked commercial copy. Fix confirmed public-copy leaks and recheck the affected artifact; never rewrite valid educational terminology solely to satisfy a string matcher.

## Gate 9: Semantic Depth and Editorial Quality

Do not use word count as the acceptance test. Verify:

- Every required user question and decision maps to final content or a working component.
- The reader can complete the defined job without a predictable second search.
- Material claims have support, scope, date and limitations.
- Material figures, ranges, thresholds and safety recommendations have a primary source, reproducible calculation or accountable professional method.
- Original value is visible: experience, data, case, expert view, comparison, original media, tool, template or decision-making synthesis.
- Examples, objections, errors, exceptions and limits exist where they change the decision.
- Each section adds a distinct answer, proof, decision, example, exception or action.
- Reverse-outline, specificity, second-search and deletion tests were run.
- Repetition, generic filler and keyword-only sections were removed.
- A broad/definitive task was not closed with a skeletal draft merely because headings were filled.

Keep the artifact in draft/review if decisive evidence or differentiation is missing. Do not fabricate “depth.”

Assign a readiness state: `brief-ready`, `copy-complete`, `implementation-pending`, `evidence-blocked`, `review-approved` or `publish-ready`. Fail any “ready to publish/as is” claim if author/reviewer, URL, factual inputs, rights, CTA destination, links, metadata/schema values, implementation or rendered QA remains unresolved. Do not use a draft-generation date as `datePublished`, `dateModified` or “last reviewed.”

## Gate 10: Page Experience, Media, Accessibility and Agents

Review the rendered page, not only text:

- Main answer/value and primary action are clear.
- Information order follows the user job.
- Proof is close to the relevant claim or CTA.
- CTA matches the destination and what happens next.
- Critical price, limitations, evidence or instructions are not hidden unnecessarily.
- Media has a real job, provenance/rights, contextual alt treatment and performance dimensions.
- For long articles, inspect a representative middle section as well as the header: useful semantic lists, selective emphasis, readable line length and paragraph density. When body figures were requested, confirm their actual DOM placement within the text, image loading and caption; a hero or an unrendered CMS field does not pass.
- Test a real reading task on a narrow screen. Start at the introduction, locate a decision in the densest part of the article, and use the rendered example, instructions or data to answer it. Check whether emphasis is visually distinguishable and whether the answer fits the screen. Record the section, the question, the answer you found and any obstacle. Fix obstacles in the copy or renderer and repeat the task. Element counts are diagnostic, not targets.
- Interactive states cover loading, empty, error, success, disabled and permissions as relevant.
- Desktop/mobile, content extremes, zoom/reflow and reduced motion are usable.
- Title, landmarks, headings, reading/focus order, link purpose, keyboard, focus visibility, contrast, labels, errors and media alternatives meet applicable WCAG 2.2 AA requirements.
- An automated accessibility scan is supplemented by manual checks; do not claim conformance from a clean scanner.
- When agent journeys matter, semantic controls, accessible names, DOM/a11y-tree relationships and explicit state changes were inspected.

## Gate 11: Programmatic and Scaled Content

Before a pilot or scale decision, verify:

- The dataset/source of truth, owner and freshness process exist.
- Every URL passes a project-specific page-worthiness predicate.
- `index_if`, `noindex_if`, do-not-generate, canonical, empty-state and redirect/consolidation rules are explicit.
- Pages provide unique data, inventory, calculation, comparison or product utility beyond token substitution.
- Query variants that share one user job are consolidated.
- The pilot covers high, medium, low and missing-data cases.
- Every template/edge state and a risk-based instance sample were crawled, rendered and reviewed.
- Scale, stop and rollback criteria include technical, task-success, business, spam, privacy and brand guardrails.

Fail closed: weak pages must remain ungenerated, noindex, consolidated or redirected as the contract specifies.

## Gate 12: Measurement and Lifecycle

Verify:

- Baseline, source, segment and observation window are clear.
- Eligibility, visibility, acquisition, task success, activation, conversion and retention are not conflated.
- Google/Bing/AI metrics are interpreted within their published limits.
- AI surfaces are measured separately with repetitions and context; one screenshot is not a trend.
- Correlation is not presented as causation.
- Recent/incomplete periods, missing rows, small samples, attribution lag and inconsistent URL/channel definitions are resolved or disclosed; missing data is not zero.
- Owner, review date, update triggers and merge/redirect/delete criteria exist.
- Failure and rollback checks are defined for risky changes.

## Final Publication Checklist

- Page admission and URL decision passed.
- Content contract and coverage matrix reconciled.
- Status is correct.
- Indexability matches the page goal.
- Canonical is correct.
- Title/H1/description are aligned.
- Public copy has no internal SEO jargon.
- Spelling and tone are clean.
- Content has material value without omission or filler.
- Claims, original contribution and evidence are verifiable.
- Product/page utility and critical states work.
- Body links, anchors and incoming discovery routes were verified. No placeholder links or invented destinations.
- Intended query, reader vocabulary, opening answer and selective emphasis were checked against the delivered copy.
- Schema is valid if used.
- HTML/render was checked.
- The intended next action is clear where appropriate.
- Mobile, media and applicable accessibility checks passed.
- Distribution, success metric, owner and lifecycle are defined.
- Readiness is explicitly `publish-ready`; no declared pending dependency contradicts that state.
