"""End-to-end integration tests for CLI and MCP stdio server."""

from __future__ import annotations

import io
import json

import pytest

from focusblade.cli import main as cli_main
from focusblade.mcp_server import PROTOCOL_VERSION, run_stdio_server


def test_integration_cli_all_subcommands(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli_main(["miller", "--items", "A,B,C", "--mode", "focus3"]) == 0
    assert json.loads(capsys.readouterr().out)["passed"] is True

    assert cli_main(["miller", "--items", "A,B,C,D", "--mode", "focus3"]) == 1
    assert json.loads(capsys.readouterr().out)["passed"] is False

    assert (
        cli_main(["guillotine", "--budget", "5", "--tasks", '[{"id":"t1","effort":5,"value":9}]'])
        == 0
    )
    assert json.loads(capsys.readouterr().out)["delivered_value"] == 9

    assert cli_main(["pareto", "--options", '[{"id":"o1","value":9,"effort":2}]']) == 0
    assert len(json.loads(capsys.readouterr().out)["top_two"]) == 1

    assert cli_main(["refract", "--goal", "Ship CLI and docs"]) == 0
    assert json.loads(capsys.readouterr().out)["atomic_count"] == 2

    assert cli_main(["reframe", "--events", "[3, 9, 8]"]) == 0
    assert json.loads(capsys.readouterr().out)["peak_end_score"] == 8.5

    assert cli_main(["control", "--items", '[{"id":"c1","controllable":true,"impact":5}]']) == 0
    assert json.loads(capsys.readouterr().out)["controllable_count"] == 1


def test_integration_mcp_stdio_tools() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "mgp_guillotine_prune",
                "arguments": {
                    "budget": 8,
                    "tasks": [
                        {"id": "a", "effort": 5, "value": 9},
                        {"id": "b", "effort": 3, "value": 7},
                    ],
                },
            },
        },
    ]
    stdin = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout = io.StringIO()
    run_stdio_server(stdin=stdin, stdout=stdout)

    responses = [json.loads(line) for line in stdout.getvalue().splitlines() if line.strip()]
    assert len(responses) == 4
    assert responses[0]["result"]["protocolVersion"] == PROTOCOL_VERSION
    assert len(responses[2]["result"]["tools"]) >= 4
    payload = json.loads(responses[3]["result"]["content"][0]["text"])
    assert payload["delivered_value"] == 16
