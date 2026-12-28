# focusblade

[![CI](https://github.com/skupriienko/focusblade/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/focusblade/actions/workflows/ci.yml) ![Version v1.0.1](https://img.shields.io/badge/version-v1.0.1-blue.svg) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

`focusblade` is a zero-dependency deterministic CLI, Python SDK, and Stdio MCP tool designed for reproducible local verification with zero external telemetry.

## The Problem
Stop shipping bloated sprints and context-switching overload: deterministic Miller WIP gate, Guillotine 0/1 knapsack scope pruner, Pareto option reducer, and Peak-End retrospective scorer with Pure Safe Rust parity.

```
Backlog -> [Miller WIP Gate] -> [Guillotine 0/1 Knapsack] -> [Pareto Top-2 + Peak-End]
```

## Installation

```bash
pip install -e .
```

## Quickstart

Run the verified quickstart script:

```bash
python examples/quickstart.py
focusblade --help
```

```python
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
```

## Technical Architecture & Specialist Reference

See [docs/spec.md](docs/spec.md) for the full specification.

| Component | Responsibility |
| :--- | :--- |
| `engine.py` | Miller WIP limiter (`check_miller_wip`), Guillotine 0/1 knapsack pruner (`apply_guillotine_pruner`), Pareto reducer (`reduce_paradox_pareto`), goal refraction (`refract_goal`), Peak-End scorer (`score_peak_end_reframe`), control filter (`filter_locus_of_control`). |
| `cli.py` | 7-subcommand CLI (`miller`, `guillotine`, `pareto`, `refract`, `reframe`, `control`, `verify-license`). |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing focus & scope tools. |
| `rust/` | Pure Safe Rust (`#![forbid(unsafe_code)]`) core crate `miller_guillotine_core`. |

- **CLI subcommands:** `miller`, `guillotine`, `pareto`, `refract`, `reframe`, `control`, `verify-license`
- **MCP server:** `focusblade-mcp` (stdio JSON-RPC 2.0)

## Competitive Comparison Matrix

| Capability | `focusblade` | Google OR-Tools | `multiobjective-knapsack` | Jira / Linear |
| :--- | :---: | :---: | :---: | :---: |
| Miller `FOCUS-3` WIP gate | Deterministic | No | No | Soft column limits |
| Guillotine 0/1 knapsack pruning | Exact DP | Industrial MIP/CP | Yes | None |
| Pareto option reduction | Built-in (`top_two`) | Custom model | Yes | None |
| Pure Safe Rust + MCP stdio | Yes (`forbid(unsafe_code)`) | C++ core | No | Cloud SaaS |

See [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for details.

## When NOT to Use

- You need an interactive Kanban board, Jira/Linear sync, or multi-user sprint planning UI.
- Your tasks have continuous fractional effort or complex DAG precedence constraints beyond 0/1 knapsack budgets.
- You want probabilistic or LLM-based prioritization rather than deterministic mathematical pruning.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/
