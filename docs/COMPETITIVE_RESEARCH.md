# Competitive Research: `focusblade`

## Executive Summary

Sprint planning and personal focus tools split between **collaborative project-management SaaS** (Jira, Linear), **operations-research optimization suites** (**Google OR-Tools**, **`jonah-ernest/multiobjective-knapsack-algorithms`**, **`mahdi-y/Knapsack`**), and **behavioral psychology literature** (**Miller's Law** 1956, **Little's Law** 1961, **Kahneman Peak-End Rule** 1993, **Schwartz Paradox of Choice** 2002/2004). `focusblade` packages **exact 0/1 knapsack pruning, Miller `FOCUS-3` WIP gating, Pareto `top_two` reduction, goal refraction, Peak-End scoring, and locus-of-control filtering** into a zero-dependency MIT Python + Pure Safe Rust (`miller_guillotine_core`) CLI and Stdio MCP server.

## Key Research Findings (Cited)

1. **Miller's Law (1956) established working-memory bounds (`7 ± 2`).** George A. Miller (*Psychological Review*, DOI `10.1037/h0043158`) showed human cognitive processing capacity is strictly bounded—the theoretical root of WIP limits ([doi:10.1037/h0043158](https://doi.org/10.1037/h0043158)).
2. **Little's Law (1961) mathematically proves why WIP limits cut lead time.** John D. C. Little (*Operations Research*, DOI `10.1287/opre.9.3.383`) proved $L = \lambda W$: lowering WIP ($L$) directly reduces cycle time ($W$) for fixed throughput ($\lambda$) ([doi:10.1287/opre.9.3.383](https://doi.org/10.1287/opre.9.3.383)).
3. **Kahneman's Peak-End Rule (1993) explains retrospective evaluation bias.** Fredrickson & Kahneman (DOI `10.1037/0022-3514.65.1.45`) and Kahneman et al. (DOI `10.1111/j.1467-9280.1993.tb00589.x`) demonstrated duration neglect and peak/end dominance in how people remember episodes ([doi:10.1037/0022-3514.65.1.45](https://doi.org/10.1037/0022-3514.65.1.45), [doi:10.1111/j.1467-9280.1993.tb00589.x](https://doi.org/10.1111/j.1467-9280.1993.tb00589.x)).
4. **Barry Schwartz (2002, 2004) formalized the Paradox of Choice.** Excess options increase decision fatigue and reduce satisfaction (*Scientific American*, DOI `10.1038/scientificamerican0404-70`; *JPSP*, DOI `10.1037/0022-3514.83.5.1178`) ([doi:10.1038/scientificamerican0404-70](https://doi.org/10.1038/scientificamerican0404-70), [doi:10.1037/0022-3514.83.5.1178](https://doi.org/10.1037/0022-3514.83.5.1178)).
5. **Open-source knapsack solvers provide DP and Pareto-frontier building blocks.** `mahdi-y/Knapsack` compares DP/Branch-and-Bound/GA; `jonah-ernest/multiobjective-knapsack-algorithms` computes multi-objective Pareto sets; Google OR-Tools scales to enterprise integer programming ([google/or-tools](https://github.com/google/or-tools), [mahdi-y/Knapsack](https://github.com/mahdi-y/Knapsack), [multiobjective-knapsack-algorithms](https://github.com/jonah-ernest/multiobjective-knapsack-algorithms)).
6. **Zero-dependency Rust+Python parity makes mathematical scope pruning directly callable by AI agents.** `focusblade-mcp` (`2026-07-28`) exposes deterministic WIP and knapsack gates without cloud SaaS lock-in.

## Competitor Profiles

### 1. Google OR-Tools (`google/or-tools`)
- **Architecture:** C++ operations-research suite with Python bindings for LP, MIP, CP-SAT, and knapsack optimization.
- **Strengths:** Industrial-scale solving with complex precedence DAGs, multi-resource constraints, and fractional/integer variables.
- **Limitations:** Heavy compiled dependency footprint; no cognitive-psychology gates (Miller WIP, Peak-End, locus-of-control) or MCP server.

### 2. `jonah-ernest/multiobjective-knapsack-algorithms` & `mahdi-y/Knapsack`
- **Architecture:** Open-source Python educational/research solvers for single- and multi-objective 0/1 knapsack.
- **Strengths:** Clean reference implementations of DP, Branch-and-Bound, and Pareto frontier methods.
- **Limitations:** Algorithm libraries only—no CLI, no MCP server, no Miller WIP or Peak-End scoring.

### 3. Jira / Linear (Collaborative PM SaaS)
- **Architecture:** Cloud issue-tracking, Kanban boards, and sprint-planning web apps.
- **Strengths:** Team collaboration, git/PR sync, roadmaps, and soft column WIP warnings.
- **Limitations:** No exact 0/1 knapsack DP pruner, no Pareto `top_two` reducer, cloud SaaS dependency.

### 4. Spreadsheets (Excel / Google Sheets)
- **Architecture:** Manual backlog scoring tables and ad-hoc formulas.
- **Strengths:** Universal familiarity and flexible ad-hoc editing.
- **Limitations:** Brittle DP formulas, no automated CLI/MCP integration, no Safe Rust core.

## Competitive Comparison Matrix

| Dimension | `focusblade` | Google OR-Tools | `multiobjective-knapsack` | Jira / Linear | Spreadsheets |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Exact 0/1 Knapsack Pruner** | **Built-in (DP)** | **Industrial MIP/CP** | **Yes** | No | Fragile |
| **Miller `FOCUS-3` WIP Gate** | **Built-in** | No | No | Soft column limit | Manual |
| **Pareto `top_two` Reducer** | **Built-in** | Via custom model | **Yes** | No | Manual chart |
| **Peak-End Retrospective Scorer** | **Built-in** | No | No | No | Manual |
| **Goal Refraction & Control Filter** | **Built-in** | No | No | No | No |
| **Complex DAG / Continuous LP** | No | **Yes** | Partial | No | Solver add-in |
| **Pure Safe Rust Core** | Yes (`forbid(unsafe_code)`) | C++ core | No | Cloud SaaS | No |
| **Stdio MCP Server** | **Built-in** | No | No | Separate | No |
| **Runtime Dependencies** | `dependencies = []` | Heavy wheel | Python | SaaS | Desktop/Cloud |
| **License** | MIT | Apache-2.0 | Open source | Proprietary | Proprietary |

## When Competitors Are Strictly Superior

- **Choose Google OR-Tools** when optimizing large-scale schedules with continuous/fractional effort, multi-team resource pools, or complex DAG precedence constraints.
- **Choose Jira or Linear** when you need collaborative Kanban boards, multi-user sprint UIs, and issue-tracker synchronization.
- **Choose `jonah-ernest/multiobjective-knapsack-algorithms`** for academic research into multidimensional multi-objective knapsack algorithms.
- **Choose LLM prioritization** only when qualitative prose synthesis matters more than exact mathematical DP optimality.

## Verified Primary Sources

1. The Magical Number Seven, Plus or Minus Two — Miller (1956): https://doi.org/10.1037/h0043158
2. A Proof for the Queuing Formula $L = \lambda W$ — Little (1961): https://doi.org/10.1287/opre.9.3.383
3. Duration neglect in retrospective evaluations — Fredrickson & Kahneman (1993): https://doi.org/10.1037/0022-3514.65.1.45
4. When more pain is preferred to less — Kahneman et al. (1993): https://doi.org/10.1111/j.1467-9280.1993.tb00589.x
5. The tyranny of choice — Schwartz (*Scientific American*, 2004): https://doi.org/10.1038/scientificamerican0404-70
6. Maximizing versus satisficing — Schwartz et al. (*JPSP*, 2002): https://doi.org/10.1037/0022-3514.83.5.1178
7. `google/or-tools`: https://github.com/google/or-tools
8. `mahdi-y/Knapsack`: https://github.com/mahdi-y/Knapsack
9. `jonah-ernest/multiobjective-knapsack-algorithms`: https://github.com/jonah-ernest/multiobjective-knapsack-algorithms
10. `modelcontextprotocol/python-sdk` (MCP transport reference): https://github.com/modelcontextprotocol/python-sdk

## Evaluation & Adoption Rubric

| Criterion | Question to Ask Before Adopting `focusblade` | Target Answer |
| :--- | :--- | :--- |
| **Hard Scope Pruning** | Do you need exact 0/1 knapsack value maximization under a budget? | Yes — `apply_guillotine_pruner` |
| **Cognitive WIP Caps** | Do you want enforceable `FOCUS-3` / `7±2` gates? | Yes — `check_miller_wip` |
| **Complex DAG Scheduling** | Do tasks have intricate precedence graphs & continuous resources? | No — use Google OR-Tools |
| **Zero-Dep Local Core** | Do you want zero Python deps + Safe Rust parity? | Yes — `dependencies = []`, MIT |

## Recommended Integration Workflow
1. Check active tasks with `focusblade miller` before pulling new work into a sprint.
2. Run `focusblade guillotine` to prune candidate backlog items to the exact highest-value subset within integer budget.
3. Reduce competing architecture/product choices to `top_two` using `focusblade pareto`.
4. Score completed sessions with `focusblade reframe` (Peak-End) to guide retrospectives.

## Summary of Differentiators
1. **Psychology + Operations Research:** Unifies Miller, Little, Kahneman, and Schwartz principles with exact 0/1 knapsack DP.
2. **Pure Safe Rust core:** `miller_guillotine_core` (`#![forbid(unsafe_code)]`) with exact pure-Python parity.
3. **Zero runtime dependencies:** `dependencies = []`, Python 3.11–3.13, MIT licensed.
4. **7-subcommand CLI + MCP:** `focusblade` and `focusblade-mcp` (`2026-07-28`).
5. **Interactive AI Lab:** Live browser demo at `https://skupriienko.github.io/#ai-lab`.
6. **Strict QA:** `mypy --strict`, `ruff`, `pytest -W error`, `hypothesis>=6.100.0`.

## Quick Selection Guide
- **Deterministic WIP gate + 0/1 knapsack pruning + Pareto `top_two` (CLI/MCP)** -> `focusblade`
- **Enterprise DAG / MIP / fractional optimization** -> Google OR-Tools
- **Collaborative Kanban & issue tracking** -> Jira / Linear
- **Academic MOKP algorithm benchmarking** -> `multiobjective-knapsack-algorithms`

## Open Questions for Ongoing Evaluation
1. Benchmarking `miller_guillotine_core` vs. pure-Python DP across large backlog budgets.
2. Adding optional JSON-to-Markdown sprint-cut summaries for PR/issue descriptions.
3. Exploring clean tie-breaking rules when multiple 0/1 knapsack subsets achieve identical value.
4. Keeping `dependencies = []` intact across future Python releases.
5. Collecting real retrospective datasets to validate Peak-End framing insights.

## Adoption Checklist
- [ ] Run `focusblade miller` on your current active task list (`mode="focus3"`).
- [ ] Prune your next sprint backlog with `focusblade guillotine`.
- [ ] Register `focusblade-mcp` in local zero-egress agent configs.
- [ ] Keep `pytest -W error`, `hypothesis`, `ruff`, and `mypy --strict` green.
- [ ] Retain MIT license notice in downstream distributions.

## Key Operational Takeaways
- Little's Law guarantees that capping WIP directly shortens cycle time; `focusblade` turns that insight into a deterministic gate.
- Exact 0/1 knapsack DP beats ad-hoc greedy heuristics when discrete tasks compete for a tight sprint budget.
- Zero external runtime dependencies keep local adoption fast and reproducible.

## Standards & Ecosystem Alignment
- **Miller (1956) & Little (1961):** Cognitive capacity and queueing-theory foundations.
- **Kahneman (1993) & Schwartz (2002/2004):** Retrospective evaluation and choice-reduction grounding.
- **MCP `2026-07-28`:** Native Stdio JSON-RPC 2.0 server.
- **MIT Licensed:** Permissive open-source adoption.

## Release & Maintenance Checklist
- Keep `miller_guillotine_core` and pure-Python DP parity tests green on every change.
- Verify exact 0/1 knapsack optimality against brute-force Hypothesis fixtures.
- Preserve MIT license and `NOTICE` in downstream packages.
- Maintain zero external Python runtime dependencies (`dependencies = []`).
- Direct complex DAG/MIP workloads to Google OR-Tools.
