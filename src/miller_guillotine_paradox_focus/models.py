"""Immutable data models for miller-guillotine-paradox-focus."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class MillerWipReport:
    """Miller's Law (#227) working-memory WIP gate output."""

    mode: str
    limit: int
    item_count: int
    overflow: int
    passed: bool
    kept_items: tuple[str, ...]
    deferred_items: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class GuillotineReport:
    """Guillotine (#264) deadline scope-amputation output."""

    budget: int
    used_effort: int
    delivered_value: int
    kept_tasks: tuple[dict[str, Any], ...]
    amputated_tasks: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class ParetoReport:
    """Choice Without Choice (BLUE #4) Pareto frontier reducer output."""

    input_count: int
    frontier_count: int
    top_two: tuple[dict[str, Any], ...]
    eliminated: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class RefractionSpectrum:
    """Refraction (GREEN #100) optical goal prism output."""

    original_goal: str
    atomic_count: int
    atomic_deliverables: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class PeakEndReport:
    """Reframe (BLUE #2) Peak-End sprint retrospective score."""

    event_count: int
    peak_score: float
    end_score: float
    peak_end_score: float
    arithmetic_mean: float
    sentiment_delta: float
    verdict: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class ControlFilterReport:
    """Control (GREEN #122) Stoic locus-of-control filter output."""

    controllable_count: int
    noise_count: int
    controllable_levers: tuple[dict[str, Any], ...]
    external_noise: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
