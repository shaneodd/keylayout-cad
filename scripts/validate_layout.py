#!/usr/bin/env python3
"""Validate a Layout Doc against layout.schema.json.

Usage: python3 scripts/validate_layout.py [layout.json ...]
Defaults to layout.json at the repo root. Exit 0 = all valid.
"""
import json
import sys
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "layout.schema.json"


def main(argv: list[str]) -> int:
    with open(SCHEMA_PATH) as f:
        schema = json.load(f)
    validator = jsonschema.Draft7Validator(schema)

    files = [Path(a) for a in argv] or [ROOT / "layout.json"]
    failed = False
    for path in files:
        try:
            with open(path) as f:
                doc = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            print(f"{path}: unreadable: {e}")
            failed = True
            continue
        errors = sorted(validator.iter_errors(doc), key=lambda e: list(e.absolute_path))
        if not errors:
            print(f"{path}: OK ({len(doc['keys'])} keys, {len(doc.get('ports', []))} ports)")
            continue
        failed = True
        for e in errors:
            loc = "/".join(str(p) for p in e.absolute_path) or "(root)"
            print(f"{path}: {loc}: {e.message}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
