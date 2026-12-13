# SEO · GEO · AEO Pro for Claude and Codex

[![CI](https://github.com/minorityre/seo-geo-pro/actions/workflows/ci.yml/badge.svg)](https://github.com/minorityre/seo-geo-pro/actions/workflows/ci.yml)
[![Codex Skill](https://img.shields.io/badge/Codex-Skill-0099ff)](SKILL.md)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-C96442)](#claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![SEO/GEO](https://img.shields.io/badge/SEO%2FGEO-Pro-14B8A6)](references/task-playbooks.md)
[![AI Search](https://img.shields.io/badge/AI%20Search-ready-7C3AED)](references/source-of-truth.md)

```text
  ███████╗███████╗ ██████╗      ██████╗ ███████╗ ██████╗      ██████╗ ██████╗  ██████╗
  ██╔════╝██╔════╝██╔═══██╗    ██╔════╝ ██╔════╝██╔═══██╗    ██╔══██╗██╔══██╗██╔═══██╗
  ███████╗█████╗  ██║   ██║    ██║  ███╗█████╗  ██║   ██║    ██████╔╝██████╔╝██║   ██║
  ╚════██║██╔══╝  ██║   ██║    ██║   ██║██╔══╝  ██║   ██║    ██╔═══╝ ██╔══██╗██║   ██║
  ███████║███████╗╚██████╔╝    ╚██████╔╝███████╗╚██████╔╝    ██║     ██║  ██║╚██████╔╝
  ╚══════╝╚══════╝ ╚═════╝      ╚═════╝ ╚══════╝ ╚═════╝     ╚═╝     ╚═╝  ╚═╝ ╚═════╝

                   Search and AI visibility for Claude and Codex
```

**SEO/GEO Pro is a shared skill for Claude Code, Claude web, Cowork and OpenAI Codex.** Use it to prioritize organic growth, audit a site, diagnose traffic loss, review migrations, write content and check how AI answers cite a source.

**Version 5.0** adds [project strategy and resource allocation](references/project-direction.md), [competitor and authority research](references/competitive-intelligence.md), [technical operations](references/technical-operations.md) and [offline migration and search performance checks](references/offline-checks.md).

For individual pages, use [editorial and keyword workflows](references/editorial-workflow.md), [answer quality and citation measurement](references/answers.md), and an [offline article body check](references/qa-gates.md#article-body-check).

It is built for operators who want the judgment of a senior SEO strategist inside an agent workflow: official-source discipline, clear evidence labels, business prioritization, migration awareness, public-copy QA, and small executable helpers for safer URL inspection.

## Table of Contents

- [Who This Is For](#who-this-is-for)
- [Why SEO/GEO Pro](#why-seogeo-pro)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Prompt Commands](#prompt-commands)
- [Features](#features)
- [Compared to Manual / Agency / Commercial Tools](#compared-to-manual--agency--commercial-tools)
- [Use Cases](#use-cases)
- [Sample Output](#sample-output)
- [Architecture](#architecture)
- [Methodology](#methodology)
- [Requirements](#requirements)
- [Helper Scripts](#helper-scripts)
- [Limitations](#limitations)
- [Documentation](#documentation)
- [FAQ](#faq)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Who This Is For

**SEO consultants and agencies.** Use the skill for audits, briefs, migration QA, content plans and client-ready prioritization.

**Founders and builders.** If you are shipping SaaS, ecommerce, marketplaces, directories or local-service sites, SEO/GEO Pro helps turn product context into organic growth work that engineers and writers can actually implement.

**In-house SEO and growth teams.** Use it before releases, migrations, content refreshes and reporting cycles to catch indexation risk, weak evidence, schema mismatch, AI-search gaps and public-copy leakage.

**Technical operators.** The skill is useful when SEO decisions touch rendered HTML, canonicals, robots, structured data, crawl paths, JavaScript rendering, Core Web Vitals, URL mapping or production QA.

## Why SEO/GEO Pro

- **Shared instructions.** Claude and Codex use the same `SKILL.md`, references and helper scripts. Codex also reads its UI metadata in `agents/openai.yaml`.
- **Evidence-first recommendations.** Findings are labeled as `Confirmed`, `Probable`, `Hypothesis`, `Experimental` or `Missing data`, so the reader knows what is proven and what still needs validation.
- **SEO and GEO together.** AI Overviews, AI Mode, Copilot and ChatGPT Search are treated as search surfaces built on discoverability, clarity, trust, citations, entities and technical accessibility, not as a magic replacement for SEO.
- **Falsifiable, not promotional.** Important recommendations should include the observation, dependency, failure check, leading indicator and business metric.
- **Public-copy safety.** Internal SEO language such as "ownership", "cannibalization", "quick win", "thin content" and "money page" should stay in private plans, not leak into landing pages.
- **Semantic depth instead of word-count theater.** A mandatory content contract covers the user job, decisions, evidence, original contribution, design, product value, conversion and lifecycle. A short page may pass; a padded 5,000-word article may fail.
- **Product organic growth.** Visibility is connected to task success, activation, conversion, distribution and retention rather than treated as the finish line.
- **Fail-closed programmatic SEO.** Scaled page families require real data or utility, project-specific indexation predicates, pilots, rendered sample QA and stop/rollback rules.
- **Operator-friendly outputs.** The templates are written for action: affected URLs, evidence, priority, owner, dependencies, implementation risk and validation.
- **Lightweight execution.** The helper scripts cover safe URL checks, HTML fetches, SEO parsing, optional rendering and public-copy scanning without turning the skill into a heavy crawler.

## Installation

### Claude Code

For a new personal installation, clone the repository into the [personal skills folder](https://code.claude.com/docs/en/skills). On Windows PowerShell, run

```powershell
git clone https://github.com/minorityre/seo-geo-pro.git "$HOME\.claude\skills\seo-geo-pro"
```

On macOS or Linux, run

```bash
git clone https://github.com/minorityre/seo-geo-pro.git ~/.claude/skills/seo-geo-pro
```

For a project-only installation, use `.claude/skills/seo-geo-pro` inside the project. To update a clean Git installation, run `git pull --ff-only` from that skill folder. In a regular Claude Code session, type `/seo-geo-pro` followed by the request.

### Claude web and Cowork

Create the upload file from a repository checkout. Run this command from the root of the checkout to package the committed instructions, references and helpers under one correctly named folder.

```bash
git archive --format=zip --prefix=seo-geo-pro/ --output=../seo-geo-pro.zip HEAD SKILL.md references scripts requirements.txt LICENSE
```

In Claude, open **Plugins → Add → Upload plugin**, select the ZIP and check that the skill is enabled. In the Customize layout, use **Customize → Skills → + → Create skill → Upload a skill**. Enable code execution and file creation where required. Start a new conversation and ask Claude to use `seo-geo-pro`. Account skills also apply to Cowork. See [Anthropic's upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [Claude Code skill locations](https://code.claude.com/docs/en/skills).

### Codex and Skills CLI

The `npx skills add` CLI scans this repository and installs the `seo-geo-pro` skill directly.

```bash
npx skills add https://github.com/minorityre/seo-geo-pro --skill seo-geo-pro
```

To install it globally for your user-level Codex skills:

```bash
npx skills add https://github.com/minorityre/seo-geo-pro --skill seo-geo-pro --global
```

To list the available skills in the repo before installing:

```bash
npx skills add https://github.com/minorityre/seo-geo-pro --list
```

### Manual Codex installation

Use this only if you prefer not to use the skills CLI. Clone the repository and copy it into your Codex skills directory.

Windows PowerShell:

```powershell
git clone https://github.com/minorityre/seo-geo-pro.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.codex\skills\seo-geo-pro" | Out-Null
Copy-Item -Recurse -Force .\seo-geo-pro\* "$env:USERPROFILE\.codex\skills\seo-geo-pro\"
```

macOS / Linux:

```bash
git clone https://github.com/minorityre/seo-geo-pro.git
mkdir -p ~/.codex/skills/seo-geo-pro
cp -R seo-geo-pro/* ~/.codex/skills/seo-geo-pro/
```

Restart Codex after installing or updating the skill.

### Optional Script Dependencies

The skill works as instructions without dependencies. The helper scripts need Python 3.10+.

```bash
pip install -r requirements.txt
```

For JavaScript rendering:

```bash
playwright install chromium
```

## Quick Start

Invoke `/seo-geo-pro` in Claude Code or `$seo-geo-pro` in Codex. In a Claude chat, mention the skill by name.

```text
Use seo-geo-pro to take charge of organic growth. Inspect our current markets, offer, site and results. Choose the most valuable next action within our capacity, explain the tradeoff and define how we will verify it.
```

```text
Audit https://example.com for technical SEO and GEO. Prioritize only issues with evidence.
```

```text
Create an SEO/GEO brief for a SaaS comparison page targeting "best CRM for agencies".
```

```text
Optimize this landing page title, H1, intro, internal links and AI-search answer blocks.
```

```text
Diagnose why organic traffic dropped after the migration. Separate confirmed evidence from hypotheses.
```

```text
Review this public copy before publishing and remove internal SEO language.
```

```text
Create a definitive guide for this user job. Do not draft until the page, evidence, depth, design, product-growth and publication contracts are complete.
```

## Prompt Commands

SEO/GEO Pro does not require slash commands. These prompt patterns work well:

| Prompt | What It Produces |
|---|---|
| `Run a complete SEO/GEO audit for <domain>` | Executive summary, source limitations, technical/content/authority/GEO findings and roadmap. |
| `Create an SEO brief for <topic>` | Intent, SERP angle, structure, entities, links, schema, media and QA. |
| `Optimize <URL> for search and AI answers` | Before/after title, description, H1, intro, FAQs, links, schema and citable blocks. |
| `Plan a migration from <old site> to <new site>` | Baseline, URL mapping, pre-launch, launch, post-launch and rollback checks. |
| `Diagnose this traffic drop` | Segmentation, confirmed causes, probable causes, hypotheses and validation. |
| `Check this page before publishing` | Rendered SEO QA and public-copy leakage checks. |

## Features

### Technical SEO

- Crawlability and indexability reasoning.
- robots.txt, meta robots and X-Robots-Tag checks.
- Canonicals, redirects, soft 404s and status-code diagnosis.
- Sitemap and URL inventory guidance.
- JavaScript rendering and initial HTML vs rendered DOM review.
- Hreflang, international SEO and migration QA.
- Core Web Vitals framing: LCP, INP and CLS.

### Content Strategy

- Keyword and entity research from business value and intent, not volume alone.
- Page admission and complete SEO/GEO briefs for editorial, SaaS, ecommerce, local, comparison and support pages.
- Topical maps, hubs, clusters and internal linking plans.
- Content refresh, consolidation and cannibalization workflows.
- Differentiation requirements: proof, examples, data, cases, expert judgment and limitations.
- Semantic coverage gates that prevent skeletal or padded AI copy without imposing a universal word count.
- Page-family contracts for definitions, guides, landings, use cases, reviews, categories, research, tools and entity pages.

### Product Organic Growth and Page Experience

- Search-to-value journeys covering task success, activation, conversion, retention and business outcomes.
- Product-led content, tools, templates, integrations, original research, digital PR and lifecycle portfolios.
- Content design, mobile, media, accessibility and agent-readiness requirements.
- Distribution, experimentation, guardrail metrics, ownership and update/retirement rules.
- Programmatic SEO with page-worthiness, data freshness, pilots and fail-closed indexation.

### GEO / AI Search Visibility

- AI-search readiness grounded in SEO fundamentals.
- Citable answer blocks, definitions, structured headings and entity consistency.
- Guidance for AI Overviews, AI Mode, Copilot and ChatGPT Search.
- Clear crawler-control distinctions: search bots, training bots and user-initiated agents.
- Current measurement workflow: Search Console Generative AI reports when available, Bing AI Performance, assistant referrals, verified logs, cited pages, grounding queries, brand mentions and assisted conversions—with platform limits and causality kept explicit.

### Structured Data

- Organization, LocalBusiness, Person, Article, Product, Offer, Review, BreadcrumbList, WebSite, Event, Course, JobPosting, SoftwareApplication, VideoObject and ImageObject guidance.
- Live feature-resolution workflow: verify current platform support and requirements before recommending a type.
- Visible-content alignment.
- Risk warnings for fake authors, fake ratings, fake prices, expired jobs, non-visible FAQs and unsupported claims.

### Public Copy QA

- Private SEO reasoning stays private.
- Public pages should sound like commercial/editorial copy, not a consultant audit.
- The copy guard catches internal terms before they ship.

## Compared to Manual / Agency / Commercial Tools

| | Manual Audit | Agency Engagement | Commercial SEO Tool | SEO/GEO Pro |
|---|---|---|---|---|
| Speed | Slow but nuanced | Slowest | Fast crawl/report | Fast agent-assisted reasoning |
| Judgment | Depends on analyst | Depends on team | Rule-based | Senior protocol + evidence labels |
| Data ownership | Local | Often external | Vendor platform | Local by default |
| GEO awareness | Varies | Varies | Often lagging | Built into workflow |
| Falsifiability | Rare | Rare | Usually absent | Expected for key recommendations |
| Public-copy QA | Manual | Manual | Usually absent | Built in |
| Best use | Deep expert review | Full service | Large-scale crawling/data | Agent-led strategy, QA and implementation planning |

Claude and Codex can use available reports from Screaming Frog, Ahrefs, Semrush, Sistrix, Search Console or Bing Webmaster Tools to prioritize action.

## Use Cases

**SaaS launch.** Build use-case, alternative, comparison and integration pages without inventing competitor claims or publishing generic copy.

**Shopify/ecommerce growth.** Plan category pages, product schema, internal links, faceted navigation rules, product copy improvements and Merchant Center-aware content.

**Local-service SEO.** Review service-area pages, NAP, local proof, Google Business Profile alignment, LocalBusiness schema and doorway-page risk.

**Migration QA.** Build URL inventories, redirect maps, pre-launch checks, launch smoke tests, post-launch monitoring and rollback criteria.

**AI-search visibility.** Improve entity clarity, self-contained answers, citations, sources, author trust and technical accessibility without selling unverified GEO hacks.

**Publishing workflow.** Scan public content before release so internal strategy terms do not leak into landing pages.

## Sample Output

```markdown
## Technical Diagnosis

| Priority | Area | Evidence | Evidence Label | Affected URLs | Action | Impact | Effort | Risk | Validation |
|---|---|---|---|---|---|---|---|---|---|
| P0 | Indexability | Rendered page includes noindex | Confirmed | /pricing | Remove accidental noindex before launch | High | Low | Medium | Re-fetch rendered HTML and inspect robots directives |

## GEO / AI Search

| Priority | Area | Evidence | Evidence Label | Action | Metric |
|---|---|---|---|---|---|
| P1 | Citability | Key service page has no direct definition or source-backed answer block | Confirmed | Clarify the answer and place supporting evidence beside it | AI referrals, cited page tracking, branded search |

## Roadmap

| Priority | Action | Owner | Dependencies | Time | Leading Indicator | Business Metric |
|---|---|---|---|---|---|---|
| P0 | Fix noindex and validate canonical | Developer | Deploy access | Same day | URL appears as indexable in inspection | Organic landing-page eligibility |
```

## Architecture

```text
seo-geo-pro/
  SKILL.md
  references/
    project-direction.md
    competitive-intelligence.md
    technical-operations.md
    offline-checks.md
    operating-loop.md
    metadata-audit.md
    answers.md
    editorial-workflow.md
    source-of-truth.md
    task-playbooks.md
    content-system.md
    organic-growth.md
    programmatic-seo.md
    output-templates.md
    qa-gates.md
  scripts/
    seo_url_safety.py
    seo_fetch.py
    seo_parse_html.py
    seo_render_page.py
    seo_public_copy_guard.py
    seo_article_check.py
    seo_metadata_audit.py
    seo_csv.py
    seo_migration_check.py
    seo_search_delta.py
  tests/
  agents/
    openai.yaml
```

The entry point links to the guidance for each task. Claude and Codex load the relevant references as needed.

## Methodology

SEO/GEO Pro follows eight phases:

1. **Define** the user/business outcome and proof of completion.
2. **Inspect** the real site, product, evidence, templates and constraints.
3. **Research** live SERPs, current platform guidance and decisive sources.
4. **Decide** the correct URL, format and product/page response.
5. **Contract** technical or content depth, evidence, design, growth and lifecycle requirements.
6. **Execute** the smallest complete authorized change.
7. **Validate** rendered output, technical states, claims, page experience and measurement.
8. **Refute and iterate** against omissions, filler, regressions, edge cases and unsupported causality.

Evidence labels:

| Label | Meaning |
|---|---|
| Confirmed | Proved by inspected source, crawl, rendered page, log, official documentation or first-party tool output. |
| Probable | Strongly supported, but not fully proven. |
| Hypothesis | Plausible and worth testing, but needs validation. |
| Experimental | Useful only as a controlled test, not a guaranteed result. |
| Missing data | Required data was not available. |

## Requirements

- Claude Code, a Claude account with custom skills enabled, or Codex with skill support.
- Python 3.10+ for helper scripts.
- Optional Playwright Chromium for rendered checks.

## Helper Scripts

### Project and article checks

```bash
python scripts/seo_search_delta.py cohorts.csv
python scripts/seo_migration_check.py plan.csv capture.csv
python scripts/seo_article_check.py post.md --url https://example.com/blog/post
python scripts/seo_metadata_audit.py --manifest captures.json --report audit.json
```

Read the [CSV formats and interpretation](references/offline-checks.md), [article check](references/qa-gates.md#article-body-check) and [capture manifest](references/metadata-audit.md) before running these commands.

### Safe URL Validation

```bash
python scripts/seo_url_safety.py https://example.com --strict --json
```

### Fetch HTML Safely

```bash
python scripts/seo_fetch.py https://example.com --json
python scripts/seo_fetch.py https://example.com --output page.html
```

### Parse SEO Elements

```bash
python scripts/seo_parse_html.py page.html --base-url https://example.com --json
```

Extracts title, description, robots, canonical, H1/H2/H3, hreflang, Open Graph, Twitter metadata, JSON-LD, images, links and word count.

### Render JavaScript Pages

```bash
python scripts/seo_render_page.py https://example.com --mode auto --json
python scripts/seo_render_page.py https://example.com --mode always --output rendered.html
```

Modes:

- `auto`: fetch raw HTML first and render only if it looks like an SPA shell.
- `always`: force Playwright rendering.
- `never`: raw HTML only.

### Public Copy Guard

```bash
python scripts/seo_public_copy_guard.py ./src ./content
```

The guard flags internal SEO language such as `SEO ownership`, `cannibalization`, `generic landing`, `SEO hypothesis`, `quick win`, `thin content`, `money page`, `SERP ownership` and `crawl budget`.

## Limitations

- SEO/GEO Pro is not a crawler replacement. Use dedicated crawlers for large URL inventories.
- It does not include proprietary keyword, backlink or traffic data. Bring your own exports from GSC, Bing, Ahrefs, Semrush, Sistrix or analytics.
- It does not guarantee rankings, traffic or AI citations.
- Script output is scoped. A single URL parse does not prove site-wide indexation or performance.
- The skill avoids unverified GEO claims. If official guidance changes, update `references/source-of-truth.md`.
- Semantic gates reduce shallow output but do not manufacture first-hand experience, proprietary data, expert approval or missing product truth. Those gaps remain explicit publication blockers.

## Documentation

- [Main skill](SKILL.md)
- [Project direction](references/project-direction.md)
- [Competitive intelligence](references/competitive-intelligence.md)
- [Technical operations](references/technical-operations.md)
- [CSV inputs and interpretation](references/offline-checks.md)
- [Operating loop](references/operating-loop.md)
- [Article workflow](references/editorial-workflow.md)
- [Answer quality](references/answers.md)
- [Metadata audit](references/metadata-audit.md)
- [Source of truth](references/source-of-truth.md)
- [Task playbooks](references/task-playbooks.md)
- [Content and page production system](references/content-system.md)
- [Product-led organic growth](references/organic-growth.md)
- [Programmatic SEO gate](references/programmatic-seo.md)
- [Output templates](references/output-templates.md)
- [QA gates](references/qa-gates.md)
- [Tests](tests/)

## FAQ

### How can I check that Claude loaded the skill?

Look for `/seo-geo-pro` in the Claude Code command menu. In Claude web, check that the skill is enabled in your account. Try a request with an attached report and ask which skill and evidence informed the recommendation.

### Does this optimize for AI Overviews and ChatGPT Search?

Yes, but through evidence-first SEO fundamentals: discoverability, indexability, clear entities, visible HTML, useful structure, trust, sources and citable passages.

### Does it require 2,000-word articles?

No. Google does not prescribe an ideal word count. SEO/GEO Pro requires a page-specific coverage and evidence contract: the work is complete only when the user can finish the defined job without material omissions or filler.

### Does it recommend `llms.txt`?

It can mention `llms.txt` as low-cost optionality, especially for developer documentation, but it should not be sold as a guaranteed citation lever.

### Can it run a complete site crawl?

The helpers support scoped URL fetches, parsing and rendering. For a full crawl, provide an export from a dedicated crawler.

### Is it safe to use on private projects?

Review data before sharing it with an assistant or committing it. Keep private exports, credentials and customer records in the project's approved workspace.

## Contributing

Contributions are welcome. Keep the project practical:

- Prefer official sources and direct evidence.
- Avoid SEO myths and unverified GEO hacks.
- Keep public-copy QA strict.
- Add tests for scripts when behavior changes.
- Do not commit credentials, private exports or customer data.

Run before opening a PR:

```bash
python -m pytest -q
```

## Author

Built by **[Armand Mainou](https://github.com/minorityre)**, founder/operator behind **[PIXELWOLF](https://pixelwolf.es/)** and **[Beetter](https://www.beetter.co/)**.

Armand builds and scales ecommerce systems, automation workflows, SaaS products and organic-growth infrastructure from Barcelona. This skill packages the kind of practical SEO/GEO operating system used when technical execution, content quality, search visibility and business outcomes need to live in the same workflow.

Links:

- [GitHub: minorityre](https://github.com/minorityre)
- [PIXELWOLF](https://pixelwolf.es/)
- [Beetter](https://www.beetter.co/)
- [LinkedIn](https://es.linkedin.com/in/armand-mainou-gobierno)

## License

MIT License. See [LICENSE](LICENSE) for details.
