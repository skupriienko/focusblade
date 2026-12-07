"""Property-based tests for miller-guillotine-paradox-focus."""
from __future__ import annotations

from hypothesis import given, settings
from hypothesis import strategies as st

from miller_guillotine_paradox_focus.engine import (
    apply_guillotine_pruner,
    check_miller_wip,
    reduce_paradox_pareto,
)


@settings(max_examples=15, deadline=None)
@given(items=st.lists(st.text(alphabet="abcdef", min_size=1, max_size=5), min_size=0, max_size=12))
def test_property_miller_kept_plus_deferred_equals_total(items: list[str]) -> None:
    res = check_miller_wip(items, mode="focus3")
    assert len(res["kept_items"]) + len(res["deferred_items"]) == res["item_count"]
    assert len(res["kept_items"]) <= res["limit"]


@settings(max_examples=15, deadline=None)
@given(
    budget=st.integers(min_value=0, max_value=20),
    efforts=st.lists(st.integers(min_value=1, max_value=10), min_size=1, max_size=6),
)
def test_property_guillotine_never_exceeds_budget(budget: int, efforts: list[int]) -> None:
    tasks = [{"id": f"t{i}", "effort": e, "value": e * 2} for i, e in enumerate(efforts)]
    res = apply_guillotine_pruner(budget, tasks)
    assert res["used_effort"] <= budget


@settings(max_examples=15, deadline=None)
@given(n=st.integers(min_value=1, max_value=8))
def test_property_pareto_top_two_never_exceeds_two(n: int) -> None:
    options = [{"id": f"o{i}", "value": float(i + 1), "effort": float(i + 1)} for i in range(n)]
    res = reduce_paradox_pareto(options)
    assert len(res["top_two"]) <= 2
