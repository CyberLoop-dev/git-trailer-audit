from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from .parser import parse_trailers


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit the final trailer block in a Git commit message.")
    parser.add_argument("message", help="message file path, or - to read stdin")
    parser.add_argument("--json", action="store_true", help="print JSON output")
    parser.add_argument("--strict", action="store_true", help="return exit code 1 for malformed lines too")
    args = parser.parse_args()
    try:
        text = sys.stdin.read() if args.message == "-" else Path(args.message).read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    result = parse_trailers(text)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        if not result["block_found"]:
            print("No trailer block found.")
        for item in result["trailers"]:
            print(f"{item['key']}: {item['value']}")
        for key in result["duplicates"]:
            print(f"ERROR: duplicate {key} trailer")
        for item in result["malformed"]:
            print(f"WARNING: line {item['line']} is not a valid trailer: {item['text']}")
    return 1 if result["duplicates"] or (args.strict and result["malformed"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
