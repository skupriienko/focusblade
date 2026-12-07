# Miller-Guillotine Paradox Focus

Attention optics and scope-pruning toolkit: Miller's Law WIP limiter, Guillotine deadline solver, Pareto reducer, and Peak-End reframe scorer.

[![CI](https://github.com/skupriienko/miller-guillotine-paradox-focus/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/miller-guillotine-paradox-focus/actions/workflows/ci.yml) [![Python 3.11+](https://img.shields.io/badge/python-3.11+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/) [![Safe Rust](https://img.shields.io/badge/rust-%23![forbid(unsafe__code)]-DEA584.svg?logo=rust&logoColor=black)](rust/Cargo.toml) [![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg)](pyproject.toml) [![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg)](https://modelcontextprotocol.io/) [![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

## Why It Exists & First-Principles Architecture

Backlog bloat and context switching destroy deep work. `miller-guillotine-paradox-focus` applies cognitive limits (Miller's $7 \pm 2$ working-memory slots), deadline-driven scope amputation (Guillotine solver), Pareto choice pruning, goal refraction, Peak-End session scoring, and Stoic locus-of-control filtering—with Pure Safe Rust core parity.

| Module | Responsibility |
| :--- | :--- |
| `engine.py` / `fallback.py` | Core solvers for WIP limits, Guillotine pruning, Pareto reduction, refraction, Peak-End, and control locus |
| `worker.py` | Stdio JSON client for Pure Safe Rust `miller-guillotine-worker` |
| `cli.py` | 7-subcommand CLI (`miller`, `guillotine`, `pareto`, `refract`, `reframe`, `control`, `verify-license`) |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing 6 focus & scope tools |
| `license_guard.py` | MIT license verification helper |
| `rust/` | Pure Safe Rust (`#![forbid(unsafe_code)]`) core worker with deterministic Python parity |

## Installation

```bash
pip install "git+https://github.com/skupriienko/miller-guillotine-paradox-focus.git"
```

Optional Pure Safe Rust worker build:

```bash
cargo build --release --manifest-path rust/Cargo.toml
```

## CLI Quickstart

```bash
python -m miller_guillotine_paradox_focus.cli miller tasks.json
python -m miller_guillotine_paradox_focus.cli guillotine sprint.json --capacity 24
python -m miller_guillotine_paradox_focus.cli pareto options.json
python -m miller_guillotine_paradox_focus.cli control worries.json
```

## Python API Quickstart

```python
from miller_guillotine_paradox_focus import (
    check_miller_wip,
    apply_guillotine_pruner,
    reduce_paradox_pareto,
    filter_locus_of_control,
)

wip = check_miller_wip(["task-1", "task-2", "task-3"], limit=5)
pruned = apply_guillotine_pruner([{"id": "a", "value": 10, "hours": 4}], budget_hours=4)
```

## MCP Server Configuration

`miller-guillotine-paradox-focus` ships a zero-dependency stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing: `mgp_miller_wip`, `mgp_guillotine_prune`, `mgp_paradox_pareto`, `mgp_refract_goal`, `mgp_reframe_peak_end`, `mgp_control_filter`.

```json
{
  "mcpServers": {
    "miller-guillotine-paradox-focus": {
      "command": "miller-guillotine-paradox-focus-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **MIT**. See [LICENSE](LICENSE) for full terms.
