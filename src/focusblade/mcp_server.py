"""Zero-dependency Stdio JSON-RPC 2.0 MCP Server (protocolVersion 2026-07-28)."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from .engine import (
    apply_guillotine_pruner,
    check_miller_wip,
    filter_locus_of_control,
    reduce_paradox_pareto,
    refract_goal,
    score_peak_end_reframe,
)

SERVER_NAME = "focusblade-mcp"
SERVER_VERSION = "1.0.2"
PROTOCOL_VERSION = "2026-07-28"
MAX_STDIN_LINE_BYTES = 4_194_304

TOOLS: list[dict[str, Any]] = [
    {
        "name": "mgp_miller_wip",
        "description": "Enforce Miller's Law WIP gate (focus3 <= 3, miller7 <= 7).",
        "inputSchema": {
            "type": "object",
            "required": ["items"],
            "properties": {"items": {"type": "array"}, "mode": {"type": "string"}},
        },
    },
    {
        "name": "mgp_guillotine_prune",
        "description": "Solve Guillotine 0/1 knapsack deadline scope-amputation.",
        "inputSchema": {
            "type": "object",
            "required": ["budget", "tasks"],
            "properties": {"budget": {"type": "integer"}, "tasks": {"type": "array"}},
        },
    },
    {
        "name": "mgp_paradox_pareto",
        "description": "Collapse option overload to top-2 Pareto-optimal winners.",
        "inputSchema": {
            "type": "object",
            "required": ["options"],
            "properties": {"options": {"type": "array"}},
        },
    },
    {
        "name": "mgp_refract_goal",
        "description": "Split a vague multi-clause goal into atomic spectrum deliverables.",
        "inputSchema": {
            "type": "object",
            "required": ["goal"],
            "properties": {"goal": {"type": "string"}},
        },
    },
    {
        "name": "mgp_reframe_peak_end",
        "description": "Compute Kahneman Peak-End sprint retrospective score.",
        "inputSchema": {
            "type": "object",
            "required": ["events"],
            "properties": {"events": {"type": "array"}},
        },
    },
    {
        "name": "mgp_control_filter",
        "description": "Separate controllable levers from external noise.",
        "inputSchema": {
            "type": "object",
            "required": ["items"],
            "properties": {"items": {"type": "array"}},
        },
    },
]


def _call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "mgp_miller_wip":
        return check_miller_wip(
            [str(x) for x in args["items"]], mode=str(args.get("mode", "focus3"))
        )
    if name == "mgp_guillotine_prune":
        return apply_guillotine_pruner(int(args["budget"]), list(args["tasks"]))
    if name == "mgp_paradox_pareto":
        return reduce_paradox_pareto(list(args["options"]))
    if name == "mgp_refract_goal":
        return refract_goal(str(args["goal"]))
    if name == "mgp_reframe_peak_end":
        return score_peak_end_reframe([float(x) for x in args["events"]])
    if name == "mgp_control_filter":
        return filter_locus_of_control(list(args["items"]))
    raise KeyError(f"Unknown tool {name!r}")


def handle_rpc_request(req: dict[str, Any]) -> dict[str, Any] | None:
    req_id = req.get("id")
    method = req.get("method")
    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = req.get("params") or {}
        try:
            payload = _call_tool(str(params.get("name", "")), dict(params.get("arguments") or {}))
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload)}],
                    "isError": False,
                },
            }
        except (KeyError, TypeError, ValueError, OSError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                    "isError": True,
                },
            }
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def run_stdio_server(stdin: TextIO | None = None, stdout: TextIO | None = None) -> None:
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        if len(line.encode("utf-8")) > MAX_STDIN_LINE_BYTES:
            resp: dict[str, Any] | None = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Request line exceeds 4 MiB guard"},
            }
        else:
            raw = line.strip()
            if not raw:
                continue
            try:
                req = json.loads(raw)
                resp = handle_rpc_request(req)
            except json.JSONDecodeError as exc:
                resp = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32700, "message": str(exc)},
                }
        if resp is not None:
            out_stream.write(json.dumps(resp) + "\n")
            out_stream.flush()


def main() -> None:
    run_stdio_server()


if __name__ == "__main__":
    main()
