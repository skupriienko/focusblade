# focusblade Technical Specification

**Version:** `1.0.1`  
**License:** `MIT`  
**Package:** `focusblade`

## 1. Problem & Scope

Stop shipping bloated sprints and context-switching overload: deterministic Miller WIP gate, Guillotine 0/1 knapsack scope pruner, Pareto option reducer, and Peak-End retrospective scorer with Pure Safe Rust parity.

## 2. Module Architecture

- **`engine.py`**: Miller WIP limiter (`check_miller_wip`), Guillotine 0/1 knapsack pruner (`apply_guillotine_pruner`), Pareto reducer (`reduce_paradox_pareto`), goal refraction (`refract_goal`), Peak-End scorer (`score_peak_end_reframe`), control filter (`filter_locus_of_control`).
- **`cli.py`**: 7-subcommand CLI (`miller`, `guillotine`, `pareto`, `refract`, `reframe`, `control`, `verify-license`).
- **`mcp_server.py`**: Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing focus & scope tools.
- **`rust/`**: Pure Safe Rust (`#![forbid(unsafe_code)]`) core crate `miller_guillotine_core`.

## 3. CLI & MCP Interface

- **CLI binary:** `focusblade` (subcommands: `miller`, `guillotine`, `pareto`, `refract`, `reframe`, `control`, `verify-license`)
- **MCP server:** `focusblade-mcp` (stdio JSON-RPC 2.0, protocol `2026-07-28`)

## 4. Invariants

- Zero third-party runtime dependencies (`dependencies = []`).
- Deterministic outputs for identical inputs.
- Strict type checking (`mypy --strict`) and zero-warning test suite (`pytest -q`).
