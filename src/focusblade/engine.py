"""Core Attention Optics & Scope-Pruning engines with Pure Safe Rust parity."""

from __future__ import annotations

import re
from typing import Any

from .models import (
    ControlFilterReport,
    GuillotineReport,
    MillerWipReport,
    ParetoReport,
    PeakEndReport,
    RefractionSpectrum,
)

CONJUNCTION_SPLIT_RE = re.compile(r"\s*(?:,|;|\band\b|\bthen\b|\bplus\b)\s*", re.IGNORECASE)


def check_miller_wip(items: list[str], mode: str = "focus3") -> dict[str, Any]:
    """Enforce #227 Miller's Law WIP gate (focus3 <= 3, miller7 <= 7)."""
    norm_mode = mode.strip().lower()
    if norm_mode not in {"focus3", "miller7"}:
        raise ValueError("mode must be 'focus3' or 'miller7'")
    limit = 3 if norm_mode == "focus3" else 7
    clean_items = [item.strip() for item in items if item.strip()]
    overflow = max(0, len(clean_items) - limit)
    report = MillerWipReport(
        mode=norm_mode,
        limit=limit,
        item_count=len(clean_items),
        overflow=overflow,
        passed=len(clean_items) <= limit,
        kept_items=tuple(clean_items[:limit]),
        deferred_items=tuple(clean_items[limit:]),
    )
    return report.to_dict()


def apply_guillotine_pruner(budget: int, tasks: list[dict[str, Any]]) -> dict[str, Any]:
    """Solve #264 Guillotine 0/1 knapsack scope-amputation within integer time ``budget``."""
    if budget < 0:
        raise ValueError("budget must be non-negative")
    n = len(tasks)
    parsed: list[tuple[int, int, dict[str, Any]]] = []
    for task in tasks:
        effort = int(task.get("effort", 0))
        value = int(task.get("value", 0))
        if effort < 0 or value < 0:
            raise ValueError("task effort and value must be non-negative")
        parsed.append((effort, value, dict(task)))

    dp: list[list[int]] = [[0] * (budget + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        effort, value, _ = parsed[i - 1]
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            if effort <= w:
                cand = dp[i - 1][w - effort] + value
                dp[i][w] = max(dp[i][w], cand)

    selected_indices: set[int] = set()
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_indices.add(i - 1)
            w -= parsed[i - 1][0]

    kept = tuple(parsed[i][2] for i in range(n) if i in selected_indices)
    amputated = tuple(parsed[i][2] for i in range(n) if i not in selected_indices)
    used_effort = sum(parsed[i][0] for i in selected_indices)

    report = GuillotineReport(
        budget=budget,
        used_effort=used_effort,
        delivered_value=dp[n][budget],
        kept_tasks=kept,
        amputated_tasks=amputated,
    )
    return report.to_dict()


def reduce_paradox_pareto(options: list[dict[str, Any]]) -> dict[str, Any]:
    """Reduce option overload to non-dominated Pareto frontier and top-2 winners."""
    if not options:
        raise ValueError("options must not be empty")

    enriched: list[dict[str, Any]] = []
    for idx, opt in enumerate(options):
        val = float(opt.get("value", 0.0))
        eff = float(opt.get("effort", 1.0))
        if eff <= 0:
            raise ValueError("option effort must be positive")
        enriched.append(
            {
                "id": str(opt.get("id", f"opt_{idx + 1}")),
                "value": val,
                "effort": eff,
                "efficiency": round(val / eff, 6),
            }
        )

    frontier: list[dict[str, Any]] = []
    dominated: list[dict[str, Any]] = []
    for i, a in enumerate(enriched):
        is_dom = False
        for j, b in enumerate(enriched):
            if i == j:
                continue
            if (b["value"] >= a["value"] and b["effort"] <= a["effort"]) and (
                b["value"] > a["value"] or b["effort"] < a["effort"]
            ):
                is_dom = True
                break
        if is_dom:
            dominated.append(a)
        else:
            frontier.append(a)

    frontier.sort(key=lambda x: (-x["efficiency"], -x["value"], x["effort"]))
    top_two = tuple(frontier[:2])
    eliminated = tuple(frontier[2:] + dominated)

    report = ParetoReport(
        input_count=len(enriched),
        frontier_count=len(frontier),
        top_two=top_two,
        eliminated=eliminated,
    )
    return report.to_dict()


def refract_goal(goal: str) -> dict[str, Any]:
    """Split a vague multi-clause goal into atomic deliverables via goal refraction."""
    clean = goal.strip()
    if not clean:
        raise ValueError("goal must not be empty")
    parts = [p.strip(" .") for p in CONJUNCTION_SPLIT_RE.split(clean) if p.strip(" .")]
    if not parts:
        parts = [clean]
    bands = ("RED_URGENT", "AMBER_CORE", "GREEN_VERIFY", "BLUE_SCALE", "VIOLET_POLISH")
    deliverables = tuple(
        {
            "index": idx + 1,
            "spectrum_band": bands[idx % len(bands)],
            "atomic_goal": part,
            "done_criterion": f"Verify '{part}' with a deterministic test or metric.",
        }
        for idx, part in enumerate(parts)
    )
    report = RefractionSpectrum(
        original_goal=clean,
        atomic_count=len(deliverables),
        atomic_deliverables=deliverables,
    )
    return report.to_dict()


def score_peak_end_reframe(events: list[float]) -> dict[str, Any]:
    """Compute Kahneman Peak-End retrospective score (Reframe)."""
    if not events:
        raise ValueError("events must not be empty")
    vals = [float(x) for x in events]
    peak = max(vals)
    end = vals[-1]
    peak_end = (peak + end) / 2.0
    mean = sum(vals) / len(vals)
    delta = peak_end - mean
    verdict = (
        "STRONG_FINISH"
        if peak_end >= 7.0
        else ("RECOVERABLE" if peak_end >= 4.0 else "NEGATIVE_MEMORY")
    )
    report = PeakEndReport(
        event_count=len(vals),
        peak_score=round(peak, 6),
        end_score=round(end, 6),
        peak_end_score=round(peak_end, 6),
        arithmetic_mean=round(mean, 6),
        sentiment_delta=round(delta, 6),
        verdict=verdict,
    )
    return report.to_dict()


def filter_locus_of_control(items: list[dict[str, Any]]) -> dict[str, Any]:
    """Separate controllable levers from external noise (Control)."""
    levers: list[dict[str, Any]] = []
    noise: list[dict[str, Any]] = []
    for item in items:
        copy = dict(item)
        if bool(copy.get("controllable", False)):
            levers.append(copy)
        else:
            noise.append(copy)
    levers.sort(key=lambda x: -float(x.get("impact", 0.0)))
    noise.sort(key=lambda x: -float(x.get("impact", 0.0)))
    report = ControlFilterReport(
        controllable_count=len(levers),
        noise_count=len(noise),
        controllable_levers=tuple(levers),
        external_noise=tuple(noise),
    )
    return report.to_dict()
