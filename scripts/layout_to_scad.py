#!/usr/bin/env python3
"""Generate layout.scad — the pure-literal view of layout.json for OpenSCAD.

The canonical Layout Doc is layout.json (schema: layout.schema.json). OpenSCAD
has no JSON, file-read, or string-slice primitives, so keeb-test.scad consumes
this generated file instead (see docs/adr/0001, decision 12). layout.scad is a
derived artifact: regenerate it, never hand-edit it.

Usage: python3 scripts/layout_to_scad.py [layout.json]
Defaults to layout.json at the repo root. Aborts without writing if the
Layout Doc fails schema validation.
"""
import json
import sys
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "layout.schema.json"
OUT_PATH = ROOT / "layout.scad"

HEADER = """// GENERATED FILE - DO NOT EDIT.
// Produced by scripts/layout_to_scad.py from layout.json (the canonical Layout
// Doc, schema: layout.schema.json). Regenerate after editing layout.json:
//     python3 scripts/layout_to_scad.py
//
// OpenSCAD has no maps, so rows are positional (see docs/adr/0001):
//   layout_keys:  [x, y, w, rot, stab, label]
//       key units; y positive downward; x,y = as-placed center;
//       rot = degrees about the key's own center; stab in {0, 2, 6.25, 7}
//   layout_ports: [x, side]   x in key units, side in {"L", "R"}
"""


def num(v: float) -> str:
    """Shortest SCAD-safe literal: integers bare, floats round-trip exact."""
    if v == int(v):
        return str(int(v))
    return repr(float(v))


def main(argv: list[str]) -> int:
    src = Path(argv[0]) if argv else ROOT / "layout.json"
    doc = json.loads(src.read_text())
    schema = json.loads(SCHEMA_PATH.read_text())
    errors = sorted(
        jsonschema.Draft7Validator(schema).iter_errors(doc),
        key=lambda e: list(e.absolute_path),
    )
    if errors:
        for e in errors:
            loc = "/".join(str(p) for p in e.absolute_path) or "(root)"
            print(f"{src}: {loc}: {e.message}", file=sys.stderr)
        print(f"{src}: schema validation failed; {OUT_PATH.name} not written", file=sys.stderr)
        return 1

    lines = [HEADER, "layout_keys = ["]
    for k in doc["keys"]:
        row = [
            num(k["x"]),
            num(k["y"]),
            num(k.get("w", 1)),
            num(k.get("rot", 0)),
            num(k.get("stab", 0)),
            json.dumps(k.get("label", "")),
        ]
        lines.append("  [" + ", ".join(row) + "],")
    lines += ["];", "", "layout_ports = ["]
    for p in doc.get("ports", []):
        lines.append(f"  [{num(p['x'])}, {json.dumps(p['side'])}],")
    lines += ["];", ""]

    OUT_PATH.write_text("\n".join(lines))
    print(f"{OUT_PATH.name}: wrote {len(doc['keys'])} keys, {len(doc.get('ports', []))} ports from {src.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
