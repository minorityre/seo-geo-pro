# Offline evidence checks

Run from the skill folder with its Python dependencies. Use local, UTF-8 CSV files with the exact column names shown, one header and no grouping separators in numbers. Quote fields containing commas. Keep exports, tokens, customer data and reports in the project's permitted workspace. Both commands read files and return JSON to stdout. Exit 2 means invalid, duplicate, empty or unreadable input. Check exit status before interpreting output.

## Search performance

For a traffic comparison first confirm equivalent complete dates, timezone, property, device, search type, country, scope and aggregation. Capture source filters and data completeness separately. Build **disjoint** cohorts at a consistent grain. Include known zeroes only when verified. A missing export row, redacted query or truncated report is unknown. Never combine all-search rows with AI subsets, property totals with page rows, or alternative dimensions of the same observations.

```csv
cohort,before_clicks,before_impressions,after_clicks,after_impressions
categories,600,12000,360,9000
products,210,7000,270,9000
```

```bash
python scripts/seo_search_delta.py cohorts.csv
```

Exit 0 returns the change in clicks over supplied rows, gross gains, signed losses and rows sorted by change. CTR is a ratio. When both periods have exposure, the helper splits the click delta exactly apart from floating-point rounding.

- Exposure component in clicks = change in impressions × mean of the two CTRs.
- CTR component in clicks = change in CTR × mean of the two impression counts.
- With zero impressions in a period, its CTR and both components are null. Report the click delta and investigate new, lost or unobserved segments separately.

In this example categories lost 240 clicks (−135 from the impressions term, −105 from the CTR term), products gained 60, and the net change was −180. The split is an arithmetic description that shares the interaction equally. Investigate changes in rank, query mix, demand, eligibility, SERP features and competition with [technical operations](technical-operations.md). Reconcile totals with the source at the same grain. The helper cannot detect overlapping cohorts or missing populations.

## Migration map

Use for permanent moves to intended indexable HTML pages, unchanged indexable pages and permanent retirements. Verify temporary redirects, files with different status expectations, client-side navigation, fragment destinations and deliberately excluded final pages separately. Keep one environment and capture window per run. Use the actual inventory as the denominator, independently of the capture. The checker reads only the supplied rows and makes no requests.

**plan.csv** is the intended behavior. Use absolute HTTP(S) URLs without fragments. For `keep` the source itself must return 200. For `move` give a different target expected in a single 301/308. For `retire` leave target and canonical empty, expecting 404/410. An empty expected canonical skips that comparison. Set it explicitly for every URL with a known contract.

```csv
source,action,target,expected_canonical
https://old.example/es/a,move,https://new.example/es/a,https://new.example/es/a
https://new.example/es/a,keep,,https://new.example/es/a
https://old.example/ended,retire,,
```

**capture.csv** records each independently observed URL once, including intermediate and final responses. Use the first HTTP status at each URL and the actual Location, preserving meaningful parameters. For final pages, mark `yes` only after confirming intended crawler access and absence of effective exclusion in headers and markup. Use `no` for a confirmed exclusion and `unknown` or blank when evidence is incomplete. Report the declared canonical, resolving any document base before export. Investigate conflicting declarations before choosing a value. Include captures for intermediate hops to identify loops.

```csv
url,status,location,indexable,canonical
https://old.example/es/a,301,https://new.example/es/a,,
https://new.example/es/a,200,,yes,/es/a
https://old.example/ended,410,,,
```

```bash
python scripts/seo_migration_check.py plan.csv capture.csv
```

The helper normalizes host, scheme, default port and empty path, preserving case-sensitive paths, slash and query details. It resolves relative response locations against the captured URL. Exit 1 reports mismatches or missing evidence, including missing planned destinations, redirect loops observed in the supplied paths, chains, wrong locale/parameter destinations, incorrect statuses, unknown or excluded final indexability and broken canonical contracts. Count affected source URLs using planned minus matched, since one source can have several findings. Exit 0 means the supplied rows match. Review omitted routes, many-to-one relevance, active rules, rendered content, alternate links, availability, orders, actual indexed versions and rollback separately before recommending launch.
