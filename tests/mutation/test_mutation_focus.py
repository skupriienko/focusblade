"""Mutation sensitivity tests for miller-guillotine-paradox-focus."""
from __future__ import annotations

import pytest

from miller_guillotine_paradox_focus.engine import (
    apply_guillotine_pruner,
    check_miller_wip,
    score_peak_end_reframe,
)


def test_mutation_miller_mode_limit_boundary() -> None:
    items = ["1", "2", "3", "4"]
    assert check_miller_wip(items, mode="focus3")["passed"] is False
    assert check_miller_wip(items, mode="miller7")["passed"] is True


def test_mutation_guillotine_budget_drop_changes_selection() -> None:
    tasks = [{"id": "a", "effort": 5, "value": 10}, {"id": "b", "effort": 4, "value": 7}]
    assert apply_guillotine_pruner(5, tasks)["delivered_value"] == 10
    assert apply_guillotine_pruner(4, tasks)["delivered_value"] == 7


def test_mutation_peak_end_verdict_boundaries() -> None:
    assert score_peak_end_reframe([7.0, 7.0])["verdict"] == "STRONG_FINISH"
    assert score_peak_end_reframe([4.0, 4.0])["verdict"] == "RECOVERABLE"
    assert score_peak_end_reframe([1.0, 2.0])["verdict"] == "NEGATIVE_MEMORY"
    with pytest.raises(ValueError):
        score_peak_end_reframe([])
