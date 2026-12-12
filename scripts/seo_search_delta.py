"""Compare disjoint search cohorts across two complete, comparable periods."""

import argparse
import csv
import json
from pathlib import Path

if __package__:
    from .seo_csv import records
else:
    from seo_csv import records

FIELDS = ("cohort", "before_clicks", "before_impressions", "after_clicks", "after_impressions")


def period_values(row, prefix):
    raw = [row[f"{prefix}_{name}"] for name in ("clicks", "impressions")]
    if not all(value.isdecimal() for value in raw):
        raise ValueError(f"{row['cohort']}: {prefix} counts must be nonnegative integers")
    clicks, impressions = map(int, raw)
    if clicks and not impressions:
        raise ValueError(f"{row['cohort']}: clicks without impressions require investigation")
    return clicks, impressions, clicks / impressions if impressions else None


def compare(path):
    groups = {}
    for row in records(path, FIELDS):
        name = row["cohort"]
        if not name or name in groups:
            raise ValueError("Each row needs a unique nonempty cohort")
        c0, i0, r0 = period_values(row, "before")
        c1, i1, r1 = period_values(row, "after")
        exposure = response = None
        if r0 is not None and r1 is not None:
            # Average both orders of substitution to share the interaction equally.
            exposure = (i1 - i0) * (r0 + r1) / 2
            response = (r1 - r0) * (i0 + i1) / 2
        groups[name] = {
            "cohort": name,
            "before_clicks": c0, "after_clicks": c1,
            "before_impressions": i0, "after_impressions": i1,
            "before_ctr": r0, "after_ctr": r1,
            "click_delta": c1 - c0,
            "exposure_component": exposure, "ctr_component": response,
        }
    rows = sorted(groups.values(), key=lambda item: item["click_delta"])
    losses = sum(min(0, item["click_delta"]) for item in rows)
    gains = sum(max(0, item["click_delta"]) for item in rows)
    return {
        "scope": "Supplied cohort rows only. Verify coverage, comparability and no overlap.",
        "method": "Symmetric arithmetic decomposition in clicks. Causality requires separate evidence.",
        "losses": losses, "gains": gains, "click_delta": losses + gains,
        "rows": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cohorts", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(args.cohorts), allow_nan=False, indent=2))
    except (OSError, ValueError, OverflowError, csv.Error) as exc:
        print(json.dumps({"error": str(exc)}))
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
