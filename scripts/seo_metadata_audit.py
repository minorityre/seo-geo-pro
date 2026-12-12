#!/usr/bin/env python3
"""Audit metadata in a bounded sitemap sample or explicitly labelled HTML files."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
from urllib.parse import urljoin, urlsplit, urlunsplit
import xml.etree.ElementTree as ET

from bs4 import BeautifulSoup

try:
    from .seo_fetch import USER_AGENT
    from .seo_parse_html import parse_html
    from .seo_url_safety import safe_requests_get
except ImportError:  # pragma: no cover - direct CLI invocation
    from seo_fetch import USER_AGENT
    from seo_parse_html import parse_html
    from seo_url_safety import safe_requests_get


MODES = {"initial_html", "rendered_dom"}
LIMITS_NOTE = (
    "Coverage applies only to the supplied manifest or discovered sitemap URLs. "
    "HTTP HTML is initial_html, never browser rendering. Manifest evidence_mode is "
    "the producer's declaration, not independently verified. This report does not "
    "prove indexing, Google rendering, rankings, NAP consistency, or whole-site coverage."
)


def normalized_text(value):
    return " ".join(str(value or "").split()).casefold()


def reject_json_constant(value):
    raise ValueError(f"invalid JSON constant: {value}")


def normalized_url(value):
    """Normalize origin and empty path only; preserve query and trailing slash semantics."""
    parsed = urlsplit(value)
    if parsed.scheme.lower() not in {"http", "https"} or not parsed.hostname:
        raise ValueError(f"absolute HTTP(S) URL required: {value!r}")
    if parsed.username or parsed.password:
        raise ValueError("URLs with credentials are not accepted")
    port = parsed.port
    scheme = parsed.scheme.lower()
    host = parsed.hostname.lower()
    host = f"[{host}]" if ":" in host else host
    if port and port != (443 if scheme == "https" else 80):
        host += f":{port}"
    return urlunsplit((scheme, host, parsed.path or "/", parsed.query, ""))


def origin(url):
    parsed = urlsplit(normalized_url(url))
    return parsed.scheme, parsed.netloc


def brand_parts(title, brand):
    """Strip whole brand suffix segments; a natural brand mention is not duplication."""
    parts = re.split(r"\s*[|\u2013\u2014]\s*|\s+-\s+", title.strip())
    count = 0
    while len(parts) > 1 and normalized_text(parts[-1]) == normalized_text(brand):
        parts.pop()
        count += 1
    if count and normalized_text(parts[-1]) == normalized_text(brand):
        count += 1
    return " | ".join(parts), count


def fetch_text(url, *, timeout=20, max_bytes=5_000_000):
    """Use shared public-URL safety; do not follow redirects outside the evidence scope."""
    response = safe_requests_get(
        url, timeout=timeout, allow_redirects=False, stream=True,
        headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml,application/xml,text/xml"},
    )
    try:
        if response.status_code != 200:
            raise ValueError(f"HTTP {response.status_code}; redirects are not followed")
        data = bytearray()
        for chunk in response.iter_content(chunk_size=65536):
            data.extend(chunk)
            if len(data) > max_bytes:
                raise ValueError(f"response exceeds max_bytes={max_bytes}")
        # requests guesses ISO-8859-1 for text/* without charset; honour an explicit
        # charset only, otherwise use UTF-8 (HTML/XML fixtures are also UTF-8).
        content_type = response.headers.get("content-type", "")
        encoding = response.encoding if "charset=" in content_type.lower() else "utf-8"
        return bytes(data).decode(encoding or "utf-8", errors="strict"), content_type
    finally:
        response.close()


def issue(code, message, url=None, severity="review", **extra):
    result = {"code": code, "severity": severity, "message": message}
    if url:
        result["url"] = url
    result.update(extra)
    return result


def discover_sitemap(sitemap, *, max_urls=100, max_sitemaps=20, max_depth=3,
                     timeout=20, max_bytes=5_000_000):
    """Return URLs and explicit coverage errors. Never silently truncate a sitemap."""
    sitemap = normalized_url(sitemap)
    site_origin = origin(sitemap)
    queue = deque([(sitemap, 0)])
    queued = {sitemap}
    pages = []
    seen_pages = set()
    errors = []
    fetched = 0
    while queue:
        current, depth = queue.popleft()
        if fetched >= max_sitemaps:
            errors.append(issue("sitemap_limit", f"max_sitemaps={max_sitemaps} reached; discovery incomplete", severity="error"))
            break
        fetched += 1
        try:
            text, _ = fetch_text(current, timeout=timeout, max_bytes=max_bytes)
            if re.search(r"<!\s*(?:DOCTYPE|ENTITY)\b", text, re.I):
                raise ValueError("DTD/entity declarations are not accepted")
            root = ET.fromstring(text)
            kind = root.tag.rsplit("}", 1)[-1]
            if kind not in {"urlset", "sitemapindex"}:
                raise ValueError(f"unsupported sitemap root: {kind}")
            expected_child = "url" if kind == "urlset" else "sitemap"
            children = [child for child in root if child.tag.rsplit("}", 1)[-1] == expected_child]
            if not children:
                raise ValueError("empty sitemap")
            for child in children:
                locations = [node for node in child if node.tag.rsplit("}", 1)[-1] == "loc"]
                if len(locations) != 1 or not (locations[0].text or "").strip():
                    errors.append(issue("sitemap_entry", "Entry requires one nonempty loc", current, "error"))
                    continue
                raw = locations[0].text.strip()
                try:
                    location = normalized_url(raw)
                    if origin(location) != site_origin:
                        raise ValueError("sitemap entry is outside the starting origin")
                except ValueError as exc:
                    errors.append(issue("sitemap_entry", str(exc), current, "error", value=raw))
                    continue
                if kind == "sitemapindex":
                    if location in queued:
                        continue
                    if depth >= max_depth:
                        errors.append(issue("sitemap_depth", f"max_depth={max_depth} reached", location, "error"))
                    elif len(queued) >= max_sitemaps:
                        errors.append(issue("sitemap_limit", f"max_sitemaps={max_sitemaps} reached; discovery incomplete", location, "error"))
                    else:
                        queue.append((location, depth + 1))
                        queued.add(location)
                elif location not in seen_pages:
                    seen_pages.add(location)
                    if len(pages) < max_urls:
                        pages.append(location)
                    elif not any(item["code"] == "url_limit" for item in errors):
                        errors.append(issue("url_limit", f"max_urls={max_urls} reached; page coverage incomplete", severity="error"))
        except Exception as exc:
            errors.append(issue("sitemap_fetch_or_parse", str(exc), current, "error"))
    if not pages:
        errors.append(issue("no_pages", "No page URLs discovered", severity="error"))
    return pages, errors, fetched, len(seen_pages)


def analyze_page(html, url, evidence_mode, *, brand="", title_max=68,
                 description_min=80, expect=None, require_self_canonical=False):
    if evidence_mode not in MODES:
        raise ValueError("evidence_mode must be initial_html or rendered_dom")
    soup = BeautifulSoup(html, "html.parser")
    if not html.strip() or soup.html is None or soup.head is None or soup.head.parent is not soup.html:
        raise ValueError("complete HTML document with html/head required; empty files, XML, PDF and fragments are not page evidence")
    base = soup.find("base", href=True)
    base_url = urljoin(url, base["href"]) if base else url
    extracted = parse_html(html, base_url)
    title = extracted["title"] or ""
    description = extracted["meta_description"] or ""
    canonical = extracted["canonical"]
    h1_nodes = soup.find_all("h1")
    findings = []

    def add(code, message, **extra):
        findings.append(issue(code, message, url, **extra))

    title_tags = soup.find_all("title")
    descriptions = soup.find_all("meta", attrs={"name": re.compile(r"^description$", re.I)})
    canonical_tags = [node for node in soup.find_all("link") if "canonical" in [str(token).lower() for token in (node.get("rel") or [])]]
    if not title:
        add("missing_title", "No nonempty title extracted")
    if not description:
        add("missing_description", "No nonempty meta description extracted; assess snippet needs")
    for label, nodes in (("title", title_tags), ("description", descriptions), ("canonical", canonical_tags)):
        if len(nodes) > 1:
            add(f"multiple_{label}_tags", f"Found {len(nodes)} {label} tags; review intended value")
    if not canonical:
        add("missing_canonical", "No canonical extracted; assess whether a declared canonical is needed")
    else:
        try:
            if normalized_url(canonical) != normalized_url(url):
                add("canonical_differs", "Declared canonical differs from page URL; confirm intended consolidation", canonical=canonical)
        except ValueError as exc:
            add("invalid_canonical", str(exc), canonical=canonical)
    if len(h1_nodes) != 1 or not extracted["h1"]:
        add("h1_review", "Review heading structure and page purpose; count is not a universal ranking rule", h1_count=len(h1_nodes))
    if title_max and len(title) > title_max:
        add("title_length_review", f"Title exceeds the configured review threshold ({title_max} characters); this is not a Google limit")
    if description_min and description and len(description) < description_min:
        add("description_length_review", f"Description is below the configured review threshold ({description_min} characters)")
    title_core, brand_count = brand_parts(title, brand) if brand else (title, 0)
    if brand_count >= 2:
        add("repeated_brand_suffix", "Repeated whole brand suffix segments", brand=brand)
    for network, fields in (("og", extracted["open_graph"]), ("twitter", extracted["twitter_card"])):
        for name, reference in (("title", title), ("description", description)):
            value = fields.get(f"{network}:{name}")
            if value and reference and normalized_text(value) != normalized_text(reference):
                add("social_text_differs", "Social copy differs from search metadata; intentional differences are valid", field=f"{network}:{name}", value=value)
    invalid_jsonld = []
    for index, node in enumerate(soup.find_all("script", attrs={"type": re.compile(r"^application/ld\+json$", re.I)}), 1):
        try:
            json.loads(node.string or node.get_text(), parse_constant=reject_json_constant)
        except (ValueError, TypeError) as exc:
            invalid_jsonld.append({"block": index, "error": str(exc)})
    if invalid_jsonld:
        add("invalid_jsonld", "JSON-LD syntax could not be parsed; this does not validate schema semantics", blocks=invalid_jsonld)
    # The shared parser accepts Python's nonstandard NaN/Infinity JSON constants.
    # Keep the report valid JSON and identify the source blocks above instead.
    schema = []
    for block in extracted["schema"]:
        try:
            json.dumps(block, allow_nan=False)
            schema.append(block)
        except ValueError:
            pass

    expected = dict(expect or {})
    if require_self_canonical:
        if "canonical" in expected and normalized_url(urljoin(base_url, expected["canonical"])) != normalized_url(url):
            raise ValueError("manifest canonical contract conflicts with --require-self-canonical")
        expected["canonical"] = url
    actual = {"title": title, "description": description, "canonical": canonical, "h1_count": len(h1_nodes)}
    for field, value in expected.items():
        if field not in actual:
            raise ValueError(f"unknown expectation field: {field}")
        if field == "h1_count":
            if type(value) is not int or value < 0:
                raise ValueError("expected h1_count must be a nonnegative integer")
            matches = actual[field] == value
        elif not isinstance(value, str):
            raise ValueError(f"expected {field} must be a string")
        elif field == "canonical":
            try:
                matches = bool(canonical) and normalized_url(canonical) == normalized_url(urljoin(base_url, value))
            except ValueError:
                matches = False
        else:
            matches = actual[field] == value
        if not matches:
            add("contract_mismatch", "Explicit metadata contract failed", severity="error", field=field, expected=value, actual=actual[field])
    return {
        "url": url, "evidence_mode": evidence_mode, "title": title,
        "title_core": title_core, "description": description, "canonical": canonical,
        "h1": extracted["h1"], "h1_count": len(h1_nodes),
        "open_graph": extracted["open_graph"], "twitter_card": extracted["twitter_card"],
        "schema": schema, "invalid_jsonld": invalid_jsonld,
        "findings": findings,
    }


def duplicate_findings(rows, brand=""):
    findings = []
    fields = ["title", "description"] + (["title_core"] if brand else [])
    for field in fields:
        groups = defaultdict(list)
        for row in rows:
            value = normalized_text(row[field])
            if value:
                key = row["evidence_mode"], value
                if row["url"] not in groups[key]:
                    groups[key].append(row["url"])
        for (mode, value), urls in groups.items():
            if len(urls) > 1:
                findings.append(issue(f"duplicate_{field}", "Shared metadata needs intent/canonical review; duplication alone does not prove cannibalization", evidence_mode=mode, value=value, urls=urls))
    return findings


def audit(args):
    rows, errors, entries = [], [], []
    source = "manifest" if args.manifest else "sitemap"
    sitemap_count, discovered = 0, 0
    if args.manifest:
        manifest = Path(args.manifest).resolve()
        try:
            if manifest.stat().st_size > args.max_bytes:
                raise ValueError("manifest exceeds max_bytes")
            entries = json.loads(manifest.read_text(encoding="utf-8"), parse_constant=reject_json_constant)
            if not isinstance(entries, list) or not entries:
                raise ValueError("manifest must be a nonempty JSON array")
            discovered = len(entries)
            if len(entries) > args.max_urls:
                errors.append(issue("url_limit", f"max_urls={args.max_urls} reached; manifest coverage incomplete", severity="error"))
                entries = entries[:args.max_urls]
        except Exception as exc:
            errors.append(issue("manifest_read", str(exc), severity="error"))
            entries = []
    else:
        try:
            urls, discovery_errors, sitemap_count, discovered = discover_sitemap(
                args.sitemap, max_urls=args.max_urls, max_sitemaps=args.max_sitemaps,
                max_depth=args.max_depth, timeout=args.timeout, max_bytes=args.max_bytes,
            )
            errors.extend(discovery_errors)
            entries = [{"url": url, "evidence_mode": "initial_html"} for url in urls]
        except Exception as exc:
            errors.append(issue("sitemap_input", str(exc), severity="error"))
    seen, site_origin = set(), None
    for index, entry in enumerate(entries, 1):
        url = None
        try:
            if not isinstance(entry, dict):
                raise ValueError("manifest entry must be an object")
            url = normalized_url(entry["url"])
            if site_origin is None:
                site_origin = origin(url)
            if origin(url) != site_origin:
                raise ValueError("manifest mixes origins; use separate runs")
            mode = entry["evidence_mode"]
            if mode not in MODES:
                raise ValueError("evidence_mode must be initial_html or rendered_dom")
            if (url, mode) in seen:
                raise ValueError("duplicate URL/evidence_mode record; provide one record per URL per mode")
            seen.add((url, mode))
            if not isinstance(entry.get("expect", {}), dict):
                raise ValueError("expect must be an object")
            if source == "manifest":
                html_file = (manifest.parent / entry["html_file"]).resolve()
                if html_file.stat().st_size > args.max_bytes:
                    raise ValueError("HTML file exceeds max_bytes")
                html = html_file.read_text(encoding="utf-8")
            else:
                html, content_type = fetch_text(url, timeout=args.timeout, max_bytes=args.max_bytes)
                media_type = content_type.split(";", 1)[0].strip().lower()
                if media_type not in {"text/html", "application/xhtml+xml"}:
                    raise ValueError(f"HTML content type required; received {content_type!r}")
            row = analyze_page(
                html, url, mode, brand=args.brand, title_max=args.title_max,
                description_min=args.description_min, expect=entry.get("expect"),
                require_self_canonical=args.require_self_canonical,
            )
            if source == "manifest":
                row["html_file"] = str(html_file)
            rows.append(row)
        except Exception as exc:
            errors.append(issue("page_acquisition_or_extraction", str(exc), url, "error", entry=index))
    if not rows:
        errors.append(issue("no_evidence", "No page HTML was successfully audited", severity="error"))
    findings = [item for row in rows for item in row["findings"]]
    findings.extend(duplicate_findings(rows, args.brand))
    all_errors = errors + [item for item in findings if item["severity"] == "error"]
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "scope": str(args.manifest or args.sitemap),
        "coverage_complete": not errors,
        "limitations": LIMITS_NOTE,
        "nap": {"status": "requires_human_review", "instruction": "Compare visible contact/legal details and Organization/LocalBusiness data against owner-confirmed name, address and phone. Never invent missing data."},
        "totals": {"discovered_entries": discovered, "requested_pages": len(entries), "audited_pages": len(rows), "sitemaps_requested": sitemap_count, "errors": len(all_errors), "review_findings": sum(item["severity"] == "review" for item in findings)},
        "evidence_modes": dict(Counter(row["evidence_mode"] for row in rows)),
        "errors": all_errors,
        "findings": [item for item in findings if item["severity"] == "review"],
        "pages": rows,
        "exit_code": 1 if all_errors else 0,
    }


def argument_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--sitemap", help="Absolute public HTTP(S) sitemap URL")
    source.add_argument("--manifest", help="JSON array with url, html_file, evidence_mode and optional expect")
    parser.add_argument("--brand", default="", help="Whole brand suffix used for duplicate-title review")
    parser.add_argument("--max-urls", type=int, default=100)
    parser.add_argument("--max-sitemaps", type=int, default=20)
    parser.add_argument("--max-depth", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=20, help="Connect/read timeout in seconds per HTTP request")
    parser.add_argument("--max-bytes", type=int, default=5_000_000, help="Maximum bytes per response or local input file")
    parser.add_argument("--title-max", type=int, default=68, help="Review threshold; 0 disables")
    parser.add_argument("--description-min", type=int, default=80, help="Review threshold; 0 disables")
    parser.add_argument("--require-self-canonical", action="store_true", help="Explicit contract: every page must declare its own URL as canonical")
    parser.add_argument("--report", help="Write full JSON report to this file")
    parser.add_argument("--summary", action="store_true", help="Omit per-page extraction from stdout only")
    return parser


def main(argv=None):
    parser = argument_parser()
    args = parser.parse_args(argv)
    for name in ("max_urls", "max_sitemaps", "timeout", "max_bytes"):
        if getattr(args, name) < 1:
            parser.error(f"--{name.replace('_', '-')} must be positive")
    for name in ("max_depth", "title_max", "description_min"):
        if getattr(args, name) < 0:
            parser.error(f"--{name.replace('_', '-')} must not be negative")
    report = audit(args)
    if args.report:
        try:
            target = Path(args.report)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError as exc:
            print(f"Unable to save report: {exc}", file=sys.stderr)
            return 1
    output = {key: value for key, value in report.items() if key != "pages"} if args.summary else report
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return report["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
