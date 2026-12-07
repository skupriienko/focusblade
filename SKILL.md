---
name: miller-guillotine-paradox-focus
description: Attention Optics & Scope-Pruning toolkit with Miller's Law WIP gate, Guillotine deadline solver, Paradox-of-Choice Pareto reducer, Refraction goal prism, Peak-End Reframe scorer, and Control locus filter.
---

# miller-guillotine-paradox-focus

Use this skill to enforce cognitive WIP limits, amputate overdue scope, collapse option overload to top-2 Pareto winners, split vague goals, score Peak-End retrospectives, and filter controllable levers.

## CLI Usage

```bash
miller-guillotine-paradox-focus miller --items "A,B,C,D" --mode focus3
miller-guillotine-paradox-focus guillotine --budget 8 --tasks '[{"id":"t1","effort":5,"value":9},{"id":"t2","effort":6,"value":4}]'
miller-guillotine-paradox-focus pareto --options '[{"id":"o1","value":9,"effort":2},{"id":"o2","value":7,"effort":4},{"id":"o3","value":5,"effort":6}]'
miller-guillotine-paradox-focus refract --goal "Improve onboarding speed and reduce churn"
miller-guillotine-paradox-focus reframe --events '[2, 9, 4, 8]'
miller-guillotine-paradox-focus control --items '[{"id":"c1","controllable":true,"impact":8},{"id":"n1","controllable":false,"impact":9}]'
```

## MCP Server

Run `miller-guillotine-paradox-focus-mcp` over stdio (JSON-RPC 2.0, MCP `2026-07-28`, 4 MiB guard).
Exposed tools: `mgp_miller_wip`, `mgp_guillotine_prune`, `mgp_paradox_pareto`, `mgp_refract_goal`, `mgp_reframe_peak_end`, `mgp_control_filter`.
