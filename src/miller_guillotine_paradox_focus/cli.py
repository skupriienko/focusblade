"""Zero-dependency CLI for miller-guillotine-paradox-focus."""
from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from .engine import (
    apply_guillotine_pruner,
    check_miller_wip,
    filter_locus_of_control,
    reduce_paradox_pareto,
    refract_goal,
    score_peak_end_reframe,
)
from .license_guard import verify_license_token


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="miller-guillotine-paradox-focus",
        description="Attention Optics & Scope-Pruning toolkit.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_miller = sub.add_parser("miller", help="Check Miller's Law WIP limit (focus3 or miller7).")
    p_miller.add_argument("--items", required=True, help="Comma-separated WIP item names.")
    p_miller.add_argument("--mode", default="focus3", choices=["focus3", "miller7"])

    p_guil = sub.add_parser("guillotine", help="Run Guillotine 0/1 knapsack scope-amputation.")
    p_guil.add_argument("--budget", type=int, required=True, help="Remaining time/effort budget.")
    p_guil.add_argument("--tasks", required=True, help="JSON array of {id, effort, value}.")

    p_pareto = sub.add_parser("pareto", help="Reduce options to top-2 Pareto winners.")
    p_pareto.add_argument("--options", required=True, help="JSON array of {id, value, effort}.")

    p_refract = sub.add_parser("refract", help="Split vague goal into atomic spectrum deliverables.")
    p_refract.add_argument("--goal", required=True, help="Goal statement.")

    p_reframe = sub.add_parser("reframe", help="Score Peak-End sprint retrospective.")
    p_reframe.add_argument("--events", required=True, help="JSON array of numeric event scores.")

    p_ctrl = sub.add_parser("control", help="Filter controllable levers from external noise.")
    p_ctrl.add_argument("--items", required=True, help="JSON array of {id, controllable, impact}.")

    p_lic = sub.add_parser("verify-license", help="Verify OSS MIT license status.")
    p_lic.add_argument("--token", default=None)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    payload: dict[str, Any]
    exit_code = 0

    if args.command == "miller":
        items = [x.strip() for x in str(args.items).split(",") if x.strip()]
        payload = check_miller_wip(items, mode=args.mode)
        exit_code = 0 if payload["passed"] else 1
    elif args.command == "guillotine":
        payload = apply_guillotine_pruner(int(args.budget), list(json.loads(args.tasks)))
    elif args.command == "pareto":
        payload = reduce_paradox_pareto(list(json.loads(args.options)))
    elif args.command == "refract":
        payload = refract_goal(args.goal)
    elif args.command == "reframe":
        payload = score_peak_end_reframe([float(x) for x in json.loads(args.events)])
    elif args.command == "control":
        payload = filter_locus_of_control(list(json.loads(args.items)))
    elif args.command == "verify-license":
        payload = verify_license_token(args.token)
    else:  # pragma: no cover
        parser.error(f"Unknown command: {args.command}")
        return 2

    sys.stdout.write(json.dumps(payload, indent=2) + "\n")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
