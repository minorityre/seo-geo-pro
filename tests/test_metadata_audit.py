import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import Mock

import pytest

from scripts import seo_metadata_audit as audit


HTML = """<!doctype html><html><head><title>Acme setup | Acme</title>
<meta name="description" content="Setup guide."><link rel="canonical" href="/guide">
<meta property="og:title" content="Start your project today">
<meta name="twitter:description" content="A guide for social readers">
<script type="application/ld+json">{"@type":"Organization","name":"Acme"}</script>
</head><body><h1>Setup</h1><h1>Further help</h1></body></html>"""


def options(*args):
    return audit.argument_parser().parse_args(args)


def xml(kind, *locations):
    tag = "url" if kind == "urlset" else "sitemap"
    return f'<{kind} xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<{tag}><loc>{value}</loc></{tag}>" for value in locations) + f"</{kind}>"


def mock_fetch(monkeypatch, pages):
    fetched = []

    def fetch(url, **kwargs):
        fetched.append(url)
        value = pages[url]
        if isinstance(value, Exception):
            raise value
        return value, "text/html" if not url.endswith(".xml") else "application/xml"

    monkeypatch.setattr(audit, "fetch_text", fetch)
    return fetched


def test_metadata_review_does_not_treat_editorial_choices_as_ranking_errors():
    row = audit.analyze_page(HTML, "https://example.com/guide", "rendered_dom", brand="Acme")
    codes = {item["code"] for item in row["findings"]}
    assert row["evidence_mode"] == "rendered_dom"
    assert row["canonical"] == "https://example.com/guide"
    assert row["h1_count"] == 2
    assert row["schema"][0]["name"] == "Acme"
    assert {"h1_review", "social_text_differs", "description_length_review"} <= codes
    assert "repeated_brand_suffix" not in codes
    assert "canonical_differs" not in codes
    assert all(item["severity"] == "review" for item in row["findings"])


def test_missing_canonical_description_h1_and_schema_are_review_only():
    row = audit.analyze_page("<html><head><title>A</title></head><body>Text</body></html>", "https://example.com/", "initial_html")
    assert {item["code"] for item in row["findings"]} == {"missing_description", "missing_canonical", "h1_review"}
    assert all(item["severity"] == "review" for item in row["findings"])


@pytest.mark.parametrize("title, repeated", [
    ("Acme setup | Acme", False), ("Acme guide to Acme | Acme", False),
    ("Setup | Acme | Acme", True), ("Setup — ACME – Acme", True),
    ("Setup | Acme Labs", False),
])
def test_brand_suffix_detects_whole_segments_only(title, repeated):
    row = audit.analyze_page(f"<html><head><title>{title}</title></head><body><h1>Setup</h1></body></html>", "https://example.com/", "initial_html", brand="Acme")
    assert any(item["code"] == "repeated_brand_suffix" for item in row["findings"]) is repeated


def test_duplicate_title_cores_and_descriptions_need_review():
    first = audit.analyze_page(HTML, "https://example.com/one", "initial_html", brand="Acme")
    second = audit.analyze_page(HTML.replace("Acme setup | Acme", "Acme setup | Acme | Acme"), "https://example.com/two", "initial_html", brand="Acme")
    findings = audit.duplicate_findings([first, second], "Acme")
    assert {item["code"] for item in findings} == {"duplicate_title_core", "duplicate_description"}
    assert all(len(item["urls"]) == 2 and item["severity"] == "review" for item in findings)


def test_canonical_preserves_trailing_slash_and_resolves_base():
    row = audit.analyze_page('<html><head><base href="https://EXAMPLE.com:443/sub/"><title>A</title><link rel="canonical" href="page/"></head><body></body></html>', "https://example.com/sub/page", "initial_html")
    assert row["canonical"] == "https://EXAMPLE.com:443/sub/page/"
    assert any(item["code"] == "canonical_differs" for item in row["findings"])
    assert audit.normalized_url("https://EXAMPLE.com:443/#fragment") == "https://example.com/"


def test_invalid_jsonld_and_explicit_contracts():
    row = audit.analyze_page(HTML + '<script type="application/ld+json">{bad}</script>', "https://example.com/guide", "initial_html", expect={"h1_count": 1, "title": "Acme setup | Acme", "canonical": "/guide"})
    errors = [item for item in row["findings"] if item["severity"] == "error"]
    assert len(errors) == 1 and errors[0]["field"] == "h1_count"
    assert row["invalid_jsonld"][0]["block"] == 2
    assert any(item["code"] == "invalid_jsonld" and item["severity"] == "review" for item in row["findings"])


def test_nonstandard_json_constants_do_not_corrupt_report():
    row = audit.analyze_page(HTML + '<script type="application/ld+json">{"value":NaN}</script>', "https://example.com/guide", "initial_html")
    assert len(row["invalid_jsonld"]) == 1
    assert len(row["schema"]) == 1
    json.dumps(row, allow_nan=False)


def test_sitemap_index_deduplicates_and_labels_http_evidence(monkeypatch):
    fetched = mock_fetch(monkeypatch, {
        "https://example.com/sitemap.xml": xml("sitemapindex", "https://example.com/a.xml", "https://example.com/b.xml", "https://example.com/a.xml"),
        "https://example.com/a.xml": xml("urlset", "https://example.com/guide"),
        "https://example.com/b.xml": xml("urlset", "https://example.com/guide", "https://example.com/other"),
        "https://example.com/guide": HTML,
        "https://example.com/other": HTML,
    })
    report = audit.audit(options("--sitemap", "https://example.com/sitemap.xml"))
    assert report["coverage_complete"] and report["exit_code"] == 0
    assert report["totals"]["audited_pages"] == 2
    assert report["evidence_modes"] == {"initial_html": 2}
    assert len(fetched) == 5
    assert report["nap"]["status"] == "requires_human_review"


def test_sitemap_rejects_external_origin_and_fails_closed_on_url_limit(monkeypatch):
    fetched = mock_fetch(monkeypatch, {
        "https://example.com/sitemap.xml": xml("urlset", "https://example.com/guide", "https://example.com/other", "http://169.254.169.254/latest"),
        "https://example.com/guide": HTML,
    })
    report = audit.audit(options("--sitemap", "https://example.com/sitemap.xml", "--max-urls", "1"))
    assert report["exit_code"] == 1 and not report["coverage_complete"]
    assert {item["code"] for item in report["errors"]} == {"url_limit", "sitemap_entry"}
    assert fetched == ["https://example.com/sitemap.xml", "https://example.com/guide"]


@pytest.mark.parametrize("limit,value,error", [("--max-depth", "0", "sitemap_depth"), ("--max-sitemaps", "1", "sitemap_limit")])
def test_sitemap_discovery_limits_are_explicit_failures(monkeypatch, limit, value, error):
    fetched = mock_fetch(monkeypatch, {"https://example.com/sitemap.xml": xml("sitemapindex", "https://example.com/a.xml")})
    report = audit.audit(options("--sitemap", "https://example.com/sitemap.xml", limit, value))
    assert report["exit_code"] == 1
    assert error in {item["code"] for item in report["errors"]}
    assert len(fetched) == 1


@pytest.mark.parametrize("sitemap", ["<urlset></urlset>", "<urlset>", '<!DOCTYPE urlset [<!ENTITY a "x">]><urlset/>'])
def test_empty_or_malformed_sitemap_is_not_success(monkeypatch, sitemap):
    mock_fetch(monkeypatch, {"https://example.com/sitemap.xml": sitemap})
    report = audit.audit(options("--sitemap", "https://example.com/sitemap.xml"))
    assert report["exit_code"] == 1 and report["totals"]["audited_pages"] == 0


def test_partial_network_failure_is_incomplete(monkeypatch):
    mock_fetch(monkeypatch, {
        "https://example.com/sitemap.xml": xml("urlset", "https://example.com/guide", "https://example.com/broken"),
        "https://example.com/guide": HTML,
        "https://example.com/broken": ValueError("HTTP 404"),
    })
    report = audit.audit(options("--sitemap", "https://example.com/sitemap.xml"))
    assert report["totals"]["audited_pages"] == 1
    assert not report["coverage_complete"] and report["exit_code"] == 1


def test_fetch_is_bounded_and_never_follows_redirects(monkeypatch):
    response = Mock(status_code=200, headers={"content-type": "text/html; charset=utf-8"}, encoding="utf-8")
    response.iter_content.return_value = [b"123", b"456"]
    get = Mock(return_value=response)
    monkeypatch.setattr(audit, "safe_requests_get", get)
    with pytest.raises(ValueError, match="max_bytes"):
        audit.fetch_text("https://example.com/", timeout=7, max_bytes=5)
    assert get.call_args.kwargs["timeout"] == 7
    assert get.call_args.kwargs["allow_redirects"] is False
    response.close.assert_called_once()
    response.status_code = 302
    with pytest.raises(ValueError, match="HTTP 302"):
        audit.fetch_text("https://example.com/")


def test_private_network_target_is_blocked_before_transport(monkeypatch):
    import requests

    get = Mock(side_effect=AssertionError("network must not be called"))
    monkeypatch.setattr(requests, "get", get)
    with pytest.raises(ValueError, match="blocked"):
        audit.fetch_text("http://169.254.169.254/latest")
    get.assert_not_called()


@pytest.mark.parametrize("body", ["", "<urlset><url><loc>https://example.com/</loc></url></urlset>", "%PDF-1.7 fake", "<title>Fragment</title>"])
def test_invalid_page_body_is_incomplete_even_with_http_200_html_type(monkeypatch, body):
    mock_fetch(monkeypatch, {
        "https://example.com/sitemap.xml": xml("urlset", "https://example.com/guide"),
        "https://example.com/guide": body,
    })
    report = audit.audit(options("--sitemap", "https://example.com/sitemap.xml"))
    assert report["exit_code"] == 1 and not report["coverage_complete"]
    assert report["totals"]["audited_pages"] == 0


def test_duplicate_groups_do_not_mix_evidence_modes_or_repeat_a_url():
    first = audit.analyze_page(HTML, "https://example.com/one", "initial_html", brand="Acme")
    second = audit.analyze_page(HTML, "https://example.com/one", "rendered_dom", brand="Acme")
    third = audit.analyze_page(HTML, "https://example.com/two", "rendered_dom", brand="Acme")
    assert audit.duplicate_findings([first, second], "Acme") == []
    findings = audit.duplicate_findings([first, second, third], "Acme")
    assert len(findings) == 3
    assert all(item["evidence_mode"] == "rendered_dom" for item in findings)
    assert all(item["urls"] == [second["url"], third["url"]] for item in findings)


def test_manifest_cli_is_offline_and_records_modes_and_contract_result(tmp_path):
    script = Path(audit.__file__)
    (tmp_path / "one.html").write_text(HTML, encoding="utf-8")
    (tmp_path / "two.html").write_text(HTML, encoding="utf-8")
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([
        {"url": "http://127.0.0.1:3000/one", "html_file": "one.html", "evidence_mode": "initial_html"},
        {"url": "http://127.0.0.1:3000/two", "html_file": "two.html", "evidence_mode": "rendered_dom", "expect": {"h1_count": 1}},
    ]), encoding="utf-8")
    output = tmp_path / "result.json"
    completed = subprocess.run([sys.executable, str(script), "--manifest", str(manifest), "--report", str(output), "--summary"], capture_output=True, text=True, check=False)
    assert completed.returncode == 1, completed.stderr
    summary = json.loads(completed.stdout)
    report = json.loads(output.read_text(encoding="utf-8"))
    assert "pages" not in summary and len(report["pages"]) == 2
    assert report["coverage_complete"]  # evidence acquired; contract failed
    assert report["evidence_modes"] == {"initial_html": 1, "rendered_dom": 1}
    assert report["errors"][0]["field"] == "h1_count"


@pytest.mark.parametrize("entry", [
    {"url": "https://example.com/", "html_file": "one.html"},
    {"url": "https://example.com/", "html_file": "one.html", "evidence_mode": "rendered"},
    {"url": "https://example.com/", "html_file": "missing.html", "evidence_mode": "initial_html"},
])
def test_manifest_invalid_evidence_is_incomplete(tmp_path, entry):
    (tmp_path / "one.html").write_text(HTML, encoding="utf-8")
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([entry]), encoding="utf-8")
    report = audit.audit(options("--manifest", str(manifest)))
    assert report["exit_code"] == 1 and not report["coverage_complete"]


def test_manifest_without_contract_errors_succeeds_despite_review_findings(tmp_path, monkeypatch):
    monkeypatch.setattr(audit, "fetch_text", Mock(side_effect=AssertionError("must remain offline")))
    (tmp_path / "one.html").write_text(HTML, encoding="utf-8")
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([{"url": "https://example.com/guide", "html_file": "one.html", "evidence_mode": "rendered_dom"}]), encoding="utf-8")
    report = audit.audit(options("--manifest", str(manifest)))
    assert report["exit_code"] == 0 and report["coverage_complete"]
    assert report["totals"]["review_findings"] > 0
    audit.fetch_text.assert_not_called()


def test_require_self_canonical_is_an_explicit_contract(tmp_path):
    (tmp_path / "one.html").write_text(HTML, encoding="utf-8")
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([{"url": "https://example.com/another", "html_file": "one.html", "evidence_mode": "initial_html"}]), encoding="utf-8")
    report = audit.audit(options("--manifest", str(manifest), "--require-self-canonical"))
    assert report["exit_code"] == 1
    assert report["errors"][0]["field"] == "canonical"


def test_manifest_preserves_initial_and_rendered_capture_of_same_url(tmp_path):
    (tmp_path / "one.html").write_text(HTML, encoding="utf-8")
    (tmp_path / "two.html").write_text(HTML.replace("Acme setup | Acme", "Rendered title"), encoding="utf-8")
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([
        {"url": "https://example.com/guide", "html_file": "one.html", "evidence_mode": "initial_html"},
        {"url": "https://example.com/guide", "html_file": "two.html", "evidence_mode": "rendered_dom"},
    ]), encoding="utf-8")
    report = audit.audit(options("--manifest", str(manifest)))
    assert report["exit_code"] == 0 and report["coverage_complete"]
    assert report["pages"][0]["title"] != report["pages"][1]["title"]
    assert not any(item["code"].startswith("duplicate_") for item in report["findings"])
