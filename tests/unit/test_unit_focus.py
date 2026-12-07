"""Unit tests for miller-guillotine-paradox-focus engines."""
from __future__ import annotations

from miller_guillotine_paradox_focus.engine import (
    apply_guillotine_pruner,
    check_miller_wip,
    filter_locus_of_control,
    reduce_paradox_pareto,
    refract_goal,
    score_peak_end_reframe,
)
from miller_guillotine_paradox_focus.license_guard import verify_license_token


def test_miller_wip_focus3_and_miller7() -> None:
    ok = check_miller_wip(["a", "b", "c"], mode="focus3")
    assert ok["passed"] is True
    assert ok["overflow"] == 0

    over = check_miller_wip(["a", "b", "c", "d", "e"], mode="focus3")
    assert over["passed"] is False
    assert over["overflow"] == 2
    assert over["deferred_items"] == ("d", "e")


def test_guillotine_knapsack_pruner() -> None:
    tasks = [
        {"id": "t1", "effort": 5, "value": 9},
        {"id": "t2", "effort": 6, "value": 4},
        {"id": "t3", "effort": 3, "value": 7},
    ]
    res = apply_guillotine_pruner(8, tasks)
    assert res["delivered_value"] == 16
    assert [t["id"] for t in res["kept_tasks"]] == ["t1", "t3"]
    assert [t["id"] for t in res["amputated_tasks"]] == ["t2"]


def test_paradox_pareto_collapses_to_top_two() -> None:
    options = [
        {"id": "dominant_1", "value": 10, "effort": 2},
        {"id": "dominated", "value": 5, "effort": 4},
        {"id": "dominant_2", "value": 12, "effort": 4},
        {"id": "dominant_3", "value": 14, "effort": 10},
    ]
    res = reduce_paradox_pareto(options)
    assert len(res["top_two"]) == 2
    assert res["top_two"][0]["id"] == "dominant_1"


def test_refract_goal_splits_clauses() -> None:
    res = refract_goal("Speed up CI, fix flaky tests and document MCP")
    assert res["atomic_count"] == 3


def test_peak_end_reframe_and_control_filter() -> None:
    pe = score_peak_end_reframe([2.0, 10.0, 4.0, 6.0])
    assert pe["peak_end_score"] == 8.0
    assert pe["verdict"] == "STRONG_FINISH"

    ctrl = filter_locus_of_control([
        {"id": "tests", "controllable": True, "impact": 9},
        {"id": "competitor_pricing", "controllable": False, "impact": 8},
    ])
    assert ctrl["controllable_count"] == 1
    assert ctrl["noise_count"] == 1
    assert verify_license_token(None)["tier"] == "oss_mit"
