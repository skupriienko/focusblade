# miller-guillotine-paradox-focus

Zero-dependency Python 3.11+ & Pure Safe Rust (`#![forbid(unsafe_code)]`) Attention Optics and Scope-Pruning toolkit consolidating six BWI concepts:

1. **#227 Miller's Law WIP Limiter**: Enforces `FOCUS-3` (`<=3`) or `MILLER-7` (`<=7`) working-memory WIP caps.
2. **#264 Guillotine**: Hard-deadline 0/1 knapsack scope-amputation solver maximizing delivered value within remaining time budget.
3. **BLUE #4 Choice Without Choice**: Paradox-of-Choice Pareto frontier reducer collapsing arbitrary options down to the top-2 non-dominated choices.
4. **GREEN #100 Refraction**: Optical prism splitting vague multi-clause goals into atomic verifiable deliverables.
5. **BLUE #2 Reframe**: Kahneman Peak-End sprint retrospective scorer `(peak + end) / 2` vs arithmetic mean.
6. **GREEN #122 Control**: Stoic locus-of-control filter separating controllable levers from external noise.

## Verification

```bash
PYTHONPATH=src pytest -W error
ruff check .
mypy --strict src
cargo test --manifest-path rust/Cargo.toml
```

## CLI & MCP Server (`2026-07-28`)

- CLI: `miller-guillotine-paradox-focus {miller,guillotine,pareto,refract,reframe,control}`
- MCP: `miller-guillotine-paradox-focus-mcp` (stdio JSON-RPC 2.0, 4 MiB guard, 6 tools)

## License

MIT License ([`LICENSE`](LICENSE)).
