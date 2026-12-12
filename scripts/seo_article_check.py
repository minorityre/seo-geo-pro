"""Offline inventory of article body markup and explicit editorial expectations."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from urllib.parse import unquote, urldefrag, urljoin, urlsplit

from bs4 import BeautifulSoup
from soupsieve import SelectorSyntaxError

GENERIC_ANCHORS = {
    "click here", "here", "read more", "learn more", "more info",
    "aquí", "haz clic aquí", "clic aquí", "pincha aquí", "leer más", "ver más",
    "fes clic aquí", "clica aquí", "llegir més", "veure més",
}


def clean(text):
    return " ".join(text.split())


def visible(node):
    return clean(node.get_text(" ", strip=True))


def read_document(path):
    raw = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".md":
        from markdown_it import MarkdownIt

        raw = MarkdownIt("commonmark").enable("table").render(raw)
    elif path.suffix.lower() not in {".htm", ".html"}:
        raise ValueError("Provide Markdown (.md) or captured HTML (.html or .htm)")
    return BeautifulSoup(raw, "html.parser")


def inspect_article(path, url, *, selector=None, links=(), emphasis=(), phrases=()):
    page, _ = urldefrag(url)
    origin = urlsplit(page)
    if origin.scheme not in ("https", "http") or not origin.hostname:
        raise ValueError("Use the full intended page URL")
    doc = read_document(path)
    base_tag = doc.find("base", href=True)
    base = urljoin(page, base_tag["href"]) if base_tag else page
    for node in doc.select("head,nav,footer,aside,script,style,noscript,template,[hidden],pre,code,[role=navigation]"):
        node.decompose()
    roots = doc.select(selector) if selector else (doc.select("article") or doc.select("main") or [doc.body or doc])
    if len(roots) != 1:
        raise ValueError("Choose exactly one article body with --selector")
    root = roots[0]
    headings = [visible(h) for h in root.select("h1,h2,h3,h4,h5,h6")]
    ids = {tag["id"] for tag in doc.select("[id]")}
    for node in root.select("h1,h2,h3,h4,h5,h6"):
        node.decompose()
    body = visible(root)
    if not body:
        raise ValueError("No body text found")
    strong = [visible(t) for t in root.select("strong,b") if visible(t)]
    found, review = [], {}

    def flag(code, detail):
        review.setdefault(code, []).append(detail)

    for a in root.select("a"):
        href = a.get("href", "").strip()
        label = visible(a) or clean(a.get("aria-label", "")) or clean(" ".join(i.get("alt", "") for i in a.select("img")))
        if href.lower().startswith(("mailto:", "tel:", "sms:")):
            continue
        target = urljoin(base, href)
        dest, fragment = urldefrag(target)
        parsed = urlsplit(dest)
        if not href or href == "#" or parsed.scheme not in ("https", "http") or not parsed.hostname:
            flag("invalid_href", [label, href])
            continue
        if not label:
            flag("empty_anchor", target)
        elif label.casefold().rstrip(".…") in GENERIC_ANCHORS:
            flag("generic_anchor", [label, target])
        if dest == page:
            if fragment and unquote(fragment) not in ids:
                flag("broken_fragment", target)
            elif not fragment:
                flag("self_link", target)
            continue
        found.append({"anchor": label, "url": target,
                      "kind": "internal" if origin.hostname == parsed.hostname else "external",
                      "rel": a.get("rel", [])})
    for img in root.select("img:not([alt])"):
        flag("missing_alt", img.get("src"))
    if not found:
        flag("no_body_link", "Check related pages and sources")
    elif not any(item["kind"] == "internal" for item in found):
        flag("no_internal_body_link", "Check related pages and cross-host destinations")
    if not strong:
        flag("no_body_emphasis", "Review the scanning path")
    for href in links:
        if not href.strip() or urljoin(page, href) not in {item["url"] for item in found}:
            flag("missing_link", href)
    for expected in emphasis:
        if not clean(expected) or not any(clean(expected).casefold() in item.casefold() for item in strong):
            flag("missing_emphasis", expected)
    for phrase in phrases:
        if not clean(phrase) or clean(phrase).casefold() not in body.casefold():
            flag("missing_text", phrase)
    return {"scope": "offline_body_only", "headings": headings, "emphasis": strong,
            "links": found, "review": review}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--url", required=True, help="Intended absolute page URL for link resolution only")
    parser.add_argument("--selector", help="CSS selector for the article body")
    for key in ("link", "emphasis", "text"):
        parser.add_argument("--expect-" + key, action="append", default=[])
    args = parser.parse_args()
    try:
        report = inspect_article(args.file, args.url, selector=args.selector, links=args.expect_link,
                                 emphasis=args.expect_emphasis, phrases=args.expect_text)
    except (OSError, ValueError, ImportError, SelectorSyntaxError) as exc:
        print(json.dumps({"error": str(exc)}))
        return 2
    print(json.dumps(report, indent=2))
    return int(bool(report["review"]))


if __name__ == "__main__":
    raise SystemExit(main())
