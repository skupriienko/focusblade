"""miller-guillotine-paradox-focus: Attention Optics & Scope-Pruning toolkit."""
from __future__ import annotations

from .engine import (
    apply_guillotine_pruner,
    check_miller_wip,
    filter_locus_of_control,
    reduce_paradox_pareto,
    refract_goal,
    score_peak_end_reframe,
)
from .license_guard import verify_license_token

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "apply_guillotine_pruner",
    "check_miller_wip",
    "filter_locus_of_control",
    "reduce_paradox_pareto",
    "refract_goal",
    "score_peak_end_reframe",
    "verify_license_token",
]
