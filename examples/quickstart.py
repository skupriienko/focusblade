"""Quickstart example for focusblade."""

from focusblade import (
    apply_guillotine_pruner,
    check_miller_wip,
    reduce_paradox_pareto,
    refract_goal,
    score_peak_end_reframe,
)

wip = check_miller_wip(["auth-fix", "cache-ttl", "docs-sync"], mode="focus3")
assert wip["passed"] is True

pruned = apply_guillotine_pruner(
    budget=5,
    tasks=[
        {"id": "t1", "effort": 2, "value": 8},
        {"id": "t2", "effort": 3, "value": 9},
        {"id": "t3", "effort": 4, "value": 7},
    ],
)
assert pruned["delivered_value"] == 17

pareto = reduce_paradox_pareto(
    [
        {"id": "opt-a", "value": 9, "effort": 2},
        {"id": "opt-b", "value": 5, "effort": 4},
    ]
)
assert pareto["top_two"]

ref = refract_goal("Ship fast auth and clean docs")
assert ref["atomic_deliverables"]

reframe = score_peak_end_reframe([0.4, 0.9, 0.8])
assert "peak_end_score" in reframe
print("focusblade quickstart OK:", [t["id"] for t in pruned["kept_tasks"]])
