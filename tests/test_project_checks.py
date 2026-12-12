import csv
import json
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
OLD = "https://shop.example/fr/old?color=blue"
NEW = "https://shop.example/fr/new?color=blue"
PLAN = ["source", "action", "target", "expected_canonical"]
OBS = ["url", "status", "location", "indexable", "canonical"]
METRICS = ["cohort", "before_clicks", "before_impressions", "after_clicks", "after_impressions"]


def write_csv(path, header, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)
    return path


def invoke(script, *paths, code=0):
    run = subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, paths)],
                         capture_output=True, text=True)
    assert run.returncode == code, (run.stdout, run.stderr)
    return json.loads(run.stdout)


def migration(tmp_path, plan, observed, code=0):
    return invoke("seo_migration_check.py", write_csv(tmp_path / "plan.csv", PLAN, plan),
                  write_csv(tmp_path / "capture.csv", OBS, observed), code=code)


def test_move_keep_retire_and_intentional_shared_canonical(tmp_path):
    base = "https://shop.example/fr/new"
    rows = [[OLD, "move", NEW, base], [base, "keep", "", base], [OLD + "2", "retire", "", ""]]
    obs = [[OLD, 308, "/fr/new?color=blue", "", ""], [NEW, 200, "", "yes", "/fr/new"],
           [base, 200, "", "yes", base], [OLD + "2", 410, "", "", ""]]
    result = migration(tmp_path, rows, obs)
    assert result["matched"] == result["planned"] == 3
    assert result["issues"] == []


@pytest.mark.parametrize("target,issue", [
    ([NEW, 200, "", "no", NEW], "excluded"),
    ([NEW, 200, "", "unknown", NEW], "unknown_indexability"),
    ([NEW, 301, OLD, "", ""], "redirect_loop"),
    ([NEW, 302, "/somewhere", "", ""], "redirect_chain"),
    ([NEW, 500, "", "", ""], "target_status"),
    ([NEW, 200, "", "yes", "/fr/New?color=blue"], "canonical_mismatch"),
    ([NEW, 200, "", "yes", ""], "missing_canonical"),
])
def test_bad_destination(tmp_path, target, issue):
    result = migration(tmp_path, [[OLD, "move", NEW, NEW]], [[OLD, 301, NEW, "", ""], target], 1)
    assert issue in {item["code"] for item in result["issues"]}
    assert result["matched"] == 0


def test_wrong_locale_lost_query_and_no_capture(tmp_path):
    rows = [[OLD, "move", NEW, NEW], [OLD + "2", "keep", "", ""]]
    obs = [[OLD, 302, "/en/new", "", ""]]
    result = migration(tmp_path, rows, obs, 1)
    assert {i["code"] for i in result["issues"]} >= {
        "move_status", "wrong_destination", "missing_source", "missing_target"}


def test_chain_in_plan_and_unexpected_retention(tmp_path):
    rows = [[OLD, "move", NEW, ""], [NEW, "retire", "", ""]]
    obs = [[OLD, 301, NEW, "", ""], [NEW, 200, "", "yes", NEW]]
    result = migration(tmp_path, rows, obs, 1)
    assert {i["code"] for i in result["issues"]} >= {"target_not_retained", "retirement_status"}


def test_long_loop_detected_even_with_valid_first_redirect(tmp_path):
    rows = [[OLD, "move", NEW, ""]]
    obs = [[OLD, 301, NEW, "", ""], [NEW, 301, "/x", "", ""],
           ["https://shop.example/x", 308, NEW, "", ""]]
    result = migration(tmp_path, rows, obs, 1)
    assert "redirect_loop" in {i["code"] for i in result["issues"]}


@pytest.mark.parametrize("plan,obs", [
    ([], [[OLD, 200, "", "yes", OLD]]),
    ([[OLD, "move", NEW, ""]], []),
    ([[OLD, "keep", "", ""]] * 2, [[OLD, 200, "", "yes", OLD]]),
    ([[OLD, "keep", "", ""]], [[OLD, 200, "", "yes", OLD]] * 2),
    ([[OLD, "move", "", ""]], [[OLD, 301, NEW, "", ""]]),
    ([[OLD, "move", OLD, ""]], [[OLD, 301, NEW, "", ""]]),
    ([[OLD, "keep", "", ""]], [[OLD, "unknown", "", "", ""]]),
])
def test_invalid_migration_input(tmp_path, plan, obs):
    assert "error" in migration(tmp_path, plan, obs, 2)


def compare(tmp_path, rows, code=0):
    return invoke("seo_search_delta.py", write_csv(tmp_path / "gsc.csv", METRICS, rows), code=code)


def test_loss_offset_and_equal_weight_decomposition(tmp_path):
    out = compare(tmp_path, [["Été", 400, 10000, 200, 5000], ["B", 300, 10000, 400, 10000],
                             ["C", 100, 1000, 100, 2000]])
    assert out["click_delta"] == -100
    assert out["gains"] == 100
    assert out["losses"] == -200
    rows = {r["cohort"]: r for r in out["rows"]}
    assert rows["Été"]["exposure_component"] == pytest.approx(-200)
    assert rows["B"]["ctr_component"] == pytest.approx(100)
    assert rows["C"]["exposure_component"] == pytest.approx(75)
    for r in rows.values():
        assert r["exposure_component"] + r["ctr_component"] == pytest.approx(r["click_delta"])


def test_no_exposure_is_undefined_not_zero_ctr(tmp_path):
    result = compare(tmp_path, [["new", 0, 0, 80, 800], ["gone", 30, 600, 0, 0]])
    assert result["click_delta"] == 50
    for row in result["rows"]:
        assert row["ctr_component"] is None and row["exposure_component"] is None
        assert None in (row["before_ctr"], row["after_ctr"])


@pytest.mark.parametrize("rows", [[], [["a", 0, 1, "", 3]], [["b", 1, 0, 4, 8]],
                                  [["x", 5, 6, 6, -1]], [["z", 1, 2, 1, 3]] * 2,
                                  [["extra", 3, 5, 4, 6, 7]], [["a", 2, 3, 4]]])
def test_unusable_search_inputs(tmp_path, rows):
    assert "error" in compare(tmp_path, rows, code=2)
