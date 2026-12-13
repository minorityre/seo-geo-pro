# Batch metadata evidence

Use `scripts/seo_metadata_audit.py` for duplicates and per-page metadata review. It reuses `seo_parse_html.py` and the shared public-URL safety helper. Run from the skill directory with the Python environment that already has `requirements.txt` dependencies. A browser is not required for this helper.

## Two evidence inputs

HTTP acquisition accepts an absolute public sitemap or sitemap-index URL:

```powershell
python scripts/seo_metadata_audit.py --sitemap https://example.com/sitemap.xml --brand Example --max-urls 100 --report metadata-report.json --summary
```

Every downloaded page is labelled `initial_html`. A sitemap index is traversed to configured limits; duplicate page and sitemap URLs are visited once. The origin (scheme, host, effective port) must match the initial sitemap. HTTP redirects are reported as acquisition failures and never followed; supply the final sitemap/page location after investigating the redirect separately.

For locally captured browser DOM or saved HTTP HTML, provide a UTF-8 JSON array. `html_file` resolves relative to the manifest directory, or can be absolute. Offline identifiers may use localhost; the manifest path never fetches URLs.

```json
[
  {
    "url": "https://example.com/services",
    "html_file": "captures/services.html",
    "evidence_mode": "rendered_dom",
    "expect": {
      "title": "Services | Example",
      "canonical": "https://example.com/services",
      "h1_count": 1
    }
  },
  {
    "url": "https://example.com/about",
    "html_file": "captures/about.html",
    "evidence_mode": "initial_html"
  }
]
```

```powershell
python scripts/seo_metadata_audit.py --manifest captures/manifest.json --brand Example --report metadata-report.json
```

Each manifest entry requires `url`, `html_file`, and `evidence_mode` (`initial_html` or `rendered_dom`). Use one record per URL per mode, with all pages on the same origin. Two records for the same URL with different modes retain both HTTP/browser captures. Duplicate metadata groups use distinct URLs within the same evidence mode. Run separate manifests for before/after evidence with the same mode. Retain capture timestamps, navigation URL, viewport and browser context in the surrounding audit evidence: a mode label is the producer's declaration and this helper cannot verify how a file was captured.

`expect` is optional and makes a project requirement executable. Allowed keys: `title`, `description`, `canonical` (strings), and `h1_count` (nonnegative integer). Title/description contracts use exact text. Canonical contracts resolve relative URLs, normalize origin/default ports/empty path, and remove fragments; trailing path slashes and queries remain significant. `--require-self-canonical` applies an explicit self-canonical contract to every page; use it only when the site's canonical policy requires it. It conflicts with a different per-page canonical expectation.

## Options

| Option | Default | Meaning |
|---|---|---|
| `--sitemap URL` | none | Public absolute sitemap URL; mutually exclusive with manifest |
| `--manifest FILE` | none | Offline JSON array; one input source is required |
| `--brand TEXT` | empty | Whole suffix token for repeated branding and title-core groups |
| `--max-urls N` | 100 | Maximum page evidence records per run (a manifest with both modes counts twice) |
| `--max-sitemaps N` | 20 | Maximum sitemap documents requested |
| `--max-depth N` | 3 | Maximum child-index depth, root at 0 |
| `--timeout N` | 20 | Connect/read timeout seconds for each HTTP request |
| `--max-bytes N` | 5000000 | Maximum bytes for each response, manifest or HTML file |
| `--title-max N` | 68 | Character threshold for editorial review; 0 disables |
| `--description-min N` | 80 | Character threshold for editorial review; 0 disables |
| `--require-self-canonical` | false | Explicitly require each page's canonical to equal its URL |
| `--report FILE` | none | Save full JSON report |
| `--summary` | false | Hide per-page extraction in stdout; saved report remains complete |

Counts/timeouts/byte limits must be positive, except depth and length thresholds can be zero. There is no private-network override. HTTP requests use the existing DNS-pinned safety helper, disable redirects, cap response size, and close responses. Timeout is a connect/read inactivity bound, not a total wall-clock deadline. Concurrency is sequential. Limit requests for the site's capacity; this is not a production-scale crawler.

## Findings and completion

The report contains exact duplicate title/description groups and title cores after a whole brand suffix, missing/multiple metadata tags, canonical differences, H1 structure, existing OG/Twitter text, repeated suffixes and invalid JSON-LD syntax. `Acme setup | Acme` is a natural brand mention; `Setup | Acme | Acme` is repeated suffix branding. Duplicate titles or cores require intent and canonical review before a cannibalization conclusion.

These are `review` findings. Character thresholds are configurable heuristics, multiple H1 elements are not an automatic ranking failure, missing canonical/schema can be legitimate, and social copy can intentionally differ. Optional schema and social tags are not required. JSON-LD syntax parsing does not establish schema validity, rich-result eligibility or Google support.

Exit `0` means all selected evidence was acquired and explicit contracts passed, even if review findings remain. Exit `1` means empty/malformed/incomplete inputs, acquisition/extraction failures, unsaved reports, or explicit contract failures. Invalid CLI arguments exit `2`. A reached sitemap/page/depth/byte limit, missing local file, off-origin entry, invalid content type or HTTP failure cannot silently pass. The report's `coverage_complete` concerns evidence acquisition; it can be true while an explicit metadata contract fails.

Sitemap discovery does not crawl links or prove all site pages exist in the sitemap. Manifest count is provided records; sitemap discovered count is unique page URLs observed in visited documents. Neither mode proves indexing, Google rendering, ranking effects, complete site coverage, or successful publication. Compare observed HTML to source/code and Search Console evidence as separate steps.

NAP remains a human check: compare visible footer/contact/legal details with Organization/LocalBusiness data and owner-confirmed identity. The script marks it `requires_human_review`; absence is never repaired with invented data.

## Limits

The helper accepts XML `urlset`/`sitemapindex`; compressed sitemap files and DTD/entities are not supported. It requires HTTP 200 HTML (`text/html` or `application/xhtml+xml`) for pages. Both local and HTTP evidence must contain an explicit `html` element with a direct `head` child; save full documents, not fragments. XML/PDF/plaintext or empty payloads cannot pass as page evidence even if served as HTTP 200 HTML. Files use UTF-8; responses use an explicit charset or UTF-8. Encoding failures are explicit errors. It does not execute JavaScript, inspect response indexing headers, validate hreflang, evaluate image cards, check robots policy, emulate Googlebot, compare user-agent variants, or run schema-type validation. Use the corresponding technical/GEO workflow when those are in scope.

In a full repository checkout, run `python -m pytest tests/test_metadata_audit.py -q`. Tests use HTML fixtures, mocked network responses and the real CLI against a temporary offline manifest.
