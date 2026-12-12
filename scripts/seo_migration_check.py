"""Compare an independent migration plan with captured HTTP responses offline."""

import argparse
import csv
import json
from pathlib import Path
from urllib.parse import urljoin

if __package__:
    from .seo_csv import records
    from .seo_metadata_audit import normalized_url
else:
    from seo_csv import records
    from seo_metadata_audit import normalized_url

PLAN = ("source", "action", "target", "expected_canonical")
CAPTURE = ("url", "status", "location", "indexable", "canonical")
REDIRECTS = {301, 302, 303, 307, 308}


def url_key(value):
    if any(c.isspace() for c in value) or "#" in value:
        raise ValueError("Use HTTP(S) URLs without fragments or literal spaces")
    return normalized_url(value)


def read_plan(path):
    plan = {}
    for row in records(path, PLAN):
        source = url_key(row["source"])
        action = row["action"]
        if source in plan or action not in {"move", "keep", "retire"}:
            raise ValueError(f"Duplicate source or unknown action for {source}")
        if (action == "move") != bool(row["target"]):
            raise ValueError(f"Provide a target only for moves: {source}")
        if action == "retire" and row["expected_canonical"]:
            raise ValueError(f"Unexpected canonical for retired URL: {source}")
        if row["target"]:
            row["target"] = url_key(row["target"])
            if row["target"] == source:
                raise ValueError(f"Self redirect in plan: {source}")
        if row["expected_canonical"]:
            row["expected_canonical"] = url_key(row["expected_canonical"])
        plan[source] = row
    return plan


def read_capture(path):
    capture = {}
    for row in records(path, CAPTURE):
        url = url_key(row["url"])
        if url in capture:
            raise ValueError(f"Duplicate capture for {url}")
        status = row["status"]
        if len(status) != 3 or not status.isdecimal() or not 100 <= int(status) <= 599:
            raise ValueError(f"Invalid HTTP status for {url}")
        row["status"] = int(status)
        if row["indexable"] not in {"yes", "no", "unknown", ""}:
            raise ValueError(f"Invalid indexability value for {url}")
        for key in ("location", "canonical"):
            if row[key]:
                row[key] = url_key(urljoin(url, row[key]))
        capture[url] = row
    return capture


def loop_paths(capture):
    """Mark paths entering redirect cycles, including paths leading into a cycle."""
    results = {}
    for url in capture:
        path = set()
        current = url
        while current in capture and current not in results and current not in path:
            row = capture[current]
            if row["status"] not in REDIRECTS or not row["location"]:
                break
            path.add(current)
            current = row["location"]
        enters_loop = current in path or results.get(current, False)
        for key in path:
            results[key] = enters_loop
    return {url for url, cycle in results.items() if cycle}


def check_source(source, plan, capture, loops):
    rule = plan[source]
    response = capture.get(source)
    if not response:
        yield "missing_source"
    if source in loops:
        yield "redirect_loop"
    if rule["action"] == "retire":
        if response and response["status"] not in {404, 410}:
            yield "retirement_status"
        return
    target = rule["target"] or source
    if rule["action"] == "move":
        if target in plan and plan[target]["action"] != "keep":
            yield "target_not_retained"
        if response:
            if response["status"] not in {301, 308}:
                yield "move_status"
            if response["location"] != target:
                yield "wrong_destination"
    page = capture.get(target)
    if not page:
        if target != source:
            yield "missing_target"
        return
    if page["status"] != 200:
        if page["status"] in REDIRECTS and target != source:
            yield "redirect_chain"
        else:
            yield "target_status"
        return
    if page["indexable"] == "no":
        yield "excluded"
    elif page["indexable"] != "yes":
        yield "unknown_indexability"
    expected = rule["expected_canonical"]
    if expected and page["canonical"] != expected:
        yield "canonical_mismatch" if page["canonical"] else "missing_canonical"


def compare(plan_path, capture_path):
    plan = read_plan(plan_path)
    capture = read_capture(capture_path)
    loops = loop_paths(capture)
    matched = 0
    issues = []
    for source, rule in plan.items():
        failures = list(check_source(source, plan, capture, loops))
        if not failures:
            matched += 1
        for code in failures:
            issues.append({"source": source, "code": code, "plan": rule,
                           "source_response": capture.get(source),
                           "target_response": capture.get(rule["target"])})
    return {
        "scope": "Only the supplied plan and captures. Verify inventory and business equivalence separately.",
        "planned": len(plan), "captured": len(capture), "matched": matched, "issues": issues,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    try:
        report = compare(args.plan, args.capture)
    except (OSError, ValueError, csv.Error) as exc:
        print(json.dumps({"error": str(exc)}))
        return 2
    print(json.dumps(report, indent=2))
    return int(bool(report["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())
