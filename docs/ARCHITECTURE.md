# Architecture: `focusblade` (v1.0.2)

`focusblade` prevents bloated sprints and context-switching overload via a deterministic **Miller WIP gate**, **Guillotine 0/1 knapsack scope pruner**, **Pareto option reducer**, **goal refraction**, **Peak-End retrospective scorer**, and **locus-of-control filter**—backed by zero-dependency Python (`>=3.11`), a **`#![forbid(unsafe_code)]` Pure Safe Rust crate (`miller_guillotine_core`)**, a 7-subcommand CLI, and a Stdio MCP server (`focusblade-mcp`, `protocolVersion: 2026-07-28`).

## System Pipeline (ASCII Architecture)

```text
+-----------------------------------------------------------------------+
|  Entrypoints: CLI (`focusblade`) | MCP (`focusblade-mcp`) | SDK       |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Plane 1: Scope & Focus Engine (`src/focusblade/engine.py`)           |
|    - `check_miller_wip`        : Miller 7+/-2 & FOCUS-3 WIP limit     |
|    - `apply_guillotine_pruner` : Exact 0/1 knapsack DP scope pruning  |
|    - `reduce_paradox_pareto`   : Pareto frontier top-2 option reducer |
|    - `refract_goal`            : Decompose goal into atomic items     |
|    - `score_peak_end_reframe`  : Kahneman Peak-End session scoring    |
|    - `filter_locus_of_control` : Separate controllable vs. external   |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Plane 2: Dual-Backend Core (`rust/`: `miller_guillotine_core`)       |
|  - `#![forbid(unsafe_code)]` Pure Safe Rust acceleration              |
|  - Exact-parity pure-Python fallback when Rust binary is absent       |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Plane 3: Deterministic JSON / CLI / Stdio MCP (`2026-07-28`)         |
|  - Zero runtime dependencies (`dependencies = []`, MIT licensed)      |
+-----------------------------------------------------------------------+
```

## Module Layout & Real Symbols

| Module Path | Responsibility | Key Symbols / Contracts |
| :--- | :--- | :--- |
| `src/focusblade/engine.py` | Core focus & scope API | `check_miller_wip`, `apply_guillotine_pruner`, `reduce_paradox_pareto`, `refract_goal`, `score_peak_end_reframe`, `filter_locus_of_control` |
| `src/focusblade/cli.py` | CLI entrypoint (`focusblade`) | 7 subcommands (`miller`, `guillotine`, `pareto`, `refract`, `reframe`, `control`, `verify-license`) |
| `src/focusblade/mcp_server.py` | Stdio MCP server (`focusblade-mcp`) | JSON-RPC 2.0 (`2026-07-28`) tool interface |
| `src/focusblade/py.typed` | PEP 561 typing marker | Full `mypy --strict` coverage (`python_version = "3.11"`) |
| `rust/` | Pure Safe Rust crate | `miller_guillotine_core` (`#![forbid(unsafe_code)]`) |

## Core Correctness Invariants

1. **Exact 0/1 Knapsack Optimality:** `apply_guillotine_pruner` maximizes delivered value strictly within the integer effort budget using dynamic programming—no greedy approximation traps.
2. **Miller WIP Bounds:** `check_miller_wip` enforces deterministic `FOCUS-3` and `7+/-2` working-memory caps.
3. **Pareto Dominance Correctness:** `reduce_paradox_pareto` eliminates dominated options before selecting `top_two` candidates.
4. **Peak-End Determinism:** `score_peak_end_reframe` produces reproducible retrospective scores from numeric session series.
5. **Pure Safe Rust Parity:** `miller_guillotine_core` compiles under `#![forbid(unsafe_code)]` with exact pure-Python parity.
6. **Zero Runtime Dependencies:** `dependencies = []` in `pyproject.toml`, MIT licensed.

## End-to-End Execution Flow

1. **Ingest:** Accept active WIP list, candidate tasks (`id`, `effort`, `value`), options, goals, or session scores via CLI or `focusblade-mcp`.
2. **WIP Gate:** Check active task count against `focus3` or Miller `7+/-2` limits (`check_miller_wip`).
3. **Knapsack Prune:** Select the exact highest-value subset fitting inside `budget` (`apply_guillotine_pruner`).
4. **Pareto Reduce:** Filter dominated alternatives and return `top_two` (`reduce_paradox_pareto`).
5. **Refract / Reframe / Control:** Split goals into atomic deliverables, score Peak-End, and isolate controllable items.
6. **Emit:** Return deterministic JSON or CLI output with clean exit code.

## Typing, Quality & Verification Gates

- **Type Checking:** `mypy --strict` (`python_version = "3.11"`, `warn_return_any = true`, `warn_unused_configs = true`).
- **Linting & Style:** `ruff` (`line-length = 100`, `target-version = "py311"`).
- **Testing Matrix:** `pytest -W error` + `hypothesis>=6.100.0`.
- **Compatibility:** POSIX Linux & macOS, Python 3.11–3.13. MIT licensed (`LICENSE`, `NOTICE`).

## Performance & Resource Profile

| Operation | Complexity | Memory Profile | Network Egress |
| :--- | :---: | :---: | :---: |
| `check_miller_wip` | `O(n)` tasks | Constant | None (0 bytes) |
| `apply_guillotine_pruner` | `O(n * budget)` DP | `O(n * budget)` | None (0 bytes) |
| `reduce_paradox_pareto` | `O(m^2)` options | Linear | None (0 bytes) |
| `score_peak_end_reframe` | `O(k)` samples | Constant | None (0 bytes) |

## AIAG-VDA FMEA (Failure Modes & Effects Analysis)

| # | Failure Mode | Effect | S | O | D | RPN | Mitigation |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | Huge budget passed to DP knapsack | High memory/latency | 7 | 2 | 2 | 28 | Explicit integer budget validation & bounds |
| 2 | Negative effort or value in task | Invalid DP transition | 7 | 2 | 2 | 28 | Precondition guard on task inputs |
| 3 | Empty task/option list | Undefined `top_two` / score | 5 | 3 | 2 | 30 | Clean empty-input handling |
| 4 | Fractional effort passed to 0/1 DP | Truncation / type error | 6 | 3 | 2 | 36 | Documented integer 0/1 contract |
| 5 | Rust core unbuilt locally | Slower large DP runs | 3 | 4 | 2 | 24 | Exact-parity pure-Python fallback |
| 6 | Treated as DAG scheduler | Ignores precedence edges | 6 | 3 | 2 | 36 | Explicit `When NOT to Use` note |
| 7 | Non-UTF-8 input | Decode crash | 4 | 3 | 2 | 24 | Clean UTF-8 boundary |

## Security & Operational Boundaries

- **Zero Egress:** Strictly local computation with no Jira/Linear cloud sync or telemetry.
- **Non-Goals:** `focusblade` is not an interactive Kanban board, not a continuous/DAG optimizer (use Google OR-Tools), and not a probabilistic LLM prioritizer.

## Interactive Showcase & Packaging
- Live browser lab: `https://skupriienko.github.io/#ai-lab`
- Console scripts: `focusblade` and `focusblade-mcp`.
- Build backend: `setuptools>=75.0.0`, MIT licensed (`LICENSE`, `NOTICE`).

## 7-Subcommand Summary
- `miller`, `guillotine`, `pareto`, `refract`, `reframe`, `control`, `verify-license`.
- Zero external runtime dependencies (`dependencies = []`).
- Pure Safe Rust core (`miller_guillotine_core`) with `#![forbid(unsafe_code)]`.

## Compatibility & Verification Matrix
- Python `3.11`, `3.12`, `3.13` (POSIX Linux & macOS).
- Rust edition 2021 (`miller_guillotine_core`, `#![forbid(unsafe_code)]`).
- `pytest -W error`, `hypothesis>=6.100.0`, `ruff`, `mypy --strict`.
- License: MIT (`LICENSE`, `NOTICE`).
