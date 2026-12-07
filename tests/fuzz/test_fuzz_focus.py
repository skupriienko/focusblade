"""Fuzz and resilience tests for miller-guillotine-paradox-focus."""
from __future__ import annotations

import io
import json

import pytest

from miller_guillotine_paradox_focus.engine import (
    apply_guillotine_pruner,
    reduce_paradox_pareto,
    refract_goal,
)
from miller_guillotine_paradox_focus.mcp_server import MAX_STDIN_LINE_BYTES, run_stdio_server


def test_fuzz_invalid_inputs_raise_value_error() -> None:
    with pytest.raises(ValueError):
        apply_guillotine_pruner(-1, [])
    with pytest.raises(ValueError):
        reduce_paradox_pareto([])
    with pytest.raises(ValueError):
        reduce_paradox_pareto([{"id": "bad", "value": 1, "effort": 0}])
    with pytest.raises(ValueError):
        refract_goal("   ")


def test_fuzz_mcp_invalid_json_and_4mib_guard() -> None:
    oversized = "{" + ("z" * (MAX_STDIN_LINE_BYTES + 16)) + "}\n"
    stdin = io.StringIO("{broken\n" + oversized)
    stdout = io.StringIO()
    run_stdio_server(stdin=stdin, stdout=stdout)
    lines = [json.loads(line) for line in stdout.getvalue().splitlines() if line.strip()]
    assert len(lines) == 2
    assert lines[0]["error"]["code"] == -32700
    assert lines[1]["error"]["code"] == -32600


def test_fuzz_mcp_unknown_tool_returns_is_error() -> None:
    req = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "unknown", "arguments": {}}}
    stdin = io.StringIO(json.dumps(req) + "\n")
    stdout = io.StringIO()
    run_stdio_server(stdin=stdin, stdout=stdout)
    resp = json.loads(stdout.getvalue().strip())
    assert resp["result"]["isError"] is True
