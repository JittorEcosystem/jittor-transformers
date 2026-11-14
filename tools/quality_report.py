#!/usr/bin/env python3
"""Freeze a native-only calibration protocol or report paired quality evidence."""
import argparse
import json
from pathlib import Path

from validation.quality_contract import calibrate, report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    calibration = commands.add_parser("calibrate")
    calibration.add_argument("--reference", type=Path, nargs="+", required=True)
    calibration.add_argument("--control", type=Path, nargs="+", required=True)
    calibration.add_argument("--core", required=True)
    validation = commands.add_parser("report")
    validation.add_argument("--protocol", type=Path, required=True)
    validation.add_argument("--reference", type=Path, nargs="+", required=True)
    validation.add_argument("--candidate", type=Path, nargs="+", required=True)
    for command in (calibration, validation):
        command.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    root, output = Path(__file__).resolve().parents[1], args.output.resolve()
    if output == root or root in output.parents:
        parser.error("Protocols and results must stay outside the checkout")
    if args.command == "calibrate":
        if len(args.core) != 40 or any(c not in "0123456789abcdef" for c in args.core):
            parser.error("--core requires a full lowercase source SHA")
        result = calibrate(args.reference, args.control, args.core)
    else:
        result = report(args.protocol, args.reference, args.candidate)
    with output.open("x") as stream:
        stream.write(json.dumps(result, indent=2) + "\n")
    if args.command == "report" and not (result["quality_passed"] and result["same_state_passed"]):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
