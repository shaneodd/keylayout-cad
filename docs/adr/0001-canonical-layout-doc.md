# 1. Canonical Layout Doc across the HTML → Python → SCAD seam

Status: accepted — 2026-12-24

## Context

The pipeline that turns a keyboard design into a plate has no shared data format.
`keyboardbuilder.html` offers three serializers (JSON export, center-points array,
SCAD array) in three dialects; `keeb-test.scad` carries a fourth dialect as a
hand-pasted `data` literal (the only producer in practice is
`updateCenterPoints` → textarea → paste, and that literal is still edited by hand
in the working tree). Three Python center-point scripts disagree with each other
and with production on units, origin, y-sign, `w` default, and matrix-vs-x/y
authority. The unit scale has four spellings (`19.04`, `19.05`, `19.0`, `1u=10`),
`get_stab_spacing` silently falls back to 99 mm for unknown U sizes, and an
`esc()`-hand-rolled JSON writer plus a schema comment (HTML L115) that the code
does not honor. Every convention change is an N-place edit across all files.

## Decision

One canonical artifact — the **Layout Doc** (`layout.json`, schema
`layout.schema.json`, both at the repo root) — is the only thing that crosses the
seam. See `GLOSSARY.md` for the defined terms.

### Format

1. **Shape**: flat list of key objects with **named** fields; no positional
   row-arrays, no magic metadata rows for plate size, no 5-field positional rows.
2. **Axes**: y positive **downward** (the builder's convention); each consumer
   that wants y-up negates inside its adapter — one line in one place.
3. **Units**: x/y/w in **key units** only; mm exists solely inside mm-speaking
   consumers via their own `PITCH = 19.05` constant. `19.04` was a typo; `1u=10`
   and the `×1.9` SCAD scale die.
4. **Fields**: exactly `{label?, x, y, w = 1, rot = 0, stab = 0}`.
5. **`matrix` is out**: firmware/KLE addressing is editing state, kept only in the
   builder save. It joins the Layout Doc the day firmware crosses the seam.
6. **`ports` in, `edges` out**: top-level `"ports": [{"x", "side"}]` is
   manufacturing data (a list — the format does not hardcode one port); joined
   edges are builder editing state, never in the Layout Doc.
7. **Plate is derived**: no stored plate dimensions, no stored margin. The 10 mm
   margin is a SCAD-side constant until a UI control proves it varies per design.
8. **`stab` ∈ {0, 2, 6.25, 7}** — exactly the values `get_stab_spacing` can
   render. Anything else is a validation error, never a silent 99 mm hole.
9. **`rot`**: degrees around the key's **own center**; `x, y` is the final,
   as-placed center (the producer rotates positions; `rot` never re-orbits them).

### Producers and consumers

10. The builder gets **one Export Layout Doc button** — a single serializer of
    `keys[]` + `ports[]`. The three legacy export buttons (including the
    center-points textarea that feeds today's paste workflow) are deleted in this
    effort, not kept "just in case".
11. The builder also **imports** a Layout Doc: missing editing fields get default
    values; no new save mechanism ships in this effort.
12. **SCAD consumes a generated pure-literal view**: `include <layout.scad>`,
    where `layout.scad` is generated from `layout.json` by
    `scripts/layout_to_scad.py` with positional rows (keys
    `[x, y, w, rot, stab, label]`, ports `[x, side]`).
    *Amended 2026-12-24*: the original decision — `json_decode(read(layout_file))`
    with `-D` override — is impossible. OpenSCAD has never shipped `json_decode`,
    `read()`, or any string-slicing primitive (verified empirically on 2021.01
    and the 2026.12.22 dev snapshot; no such function in the user manual).
    2021.01 also lacks `is_def()` and `sum()`; the adapter is restricted to
    long-established builtins (`len`, `min`, `max`, `let`).
    `layout.json` stays canonical; `layout.scad` is a derived artifact that is
    regenerated, never hand-edited, and the generator refuses to write it when
    the Layout Doc fails schema validation. The hand-pasted `data` literal, the
    matrix strings, `parse_keys`/`parse_matrix_rows`, and the `[1.9, 1.9]` scale
    are deleted. Hand-editing the literal is treated as a workaround for the
    missing file channel, not a workflow to preserve.
13. **Ports stay in the doc** even though their only consumer (the socket-holder
    block in SCAD) is currently commented out and buggy: a live producer and a
    drafted consumer say finish the plumbing, not drop the data.
14. **SCAD fixes a latent bug while migrating**: `rotate(-point[3])` currently
    runs *before* `translate(...)`, rotating around the plate origin instead of
    the key center. The adapter translates first, then rotates in place — invisible
    on today's all-zero-rot fixture, correct for future rotated sections.

### Validation

15. `layout.schema.json` is the spec and the documentation (it replaces the
    schema-lie comment at HTML L115).
16. Enforcement: `scripts/validate_layout.py` (uses the installed `jsonschema`)
    validates the working file before rendering; SCAD additionally `assert`s the
    `stab` enum so the silent-99 cannot happen even when the validator is skipped.
    The builder is trusted as producer; no validation ships inside it.

### Migration

17. **Clean break, SCAD first**: no legacy-format readers anywhere. Old artifacts
    (`keeb.json`, the three Python center-point dialects, `update_key_attributes.py`)
    are archived to `store/` — SCAD becomes the only live consumer, and a Python
    reader of `layout.json` gets rebuilt in candidate #2 only if a real need returns.
18. **Order**, each step leaving the pipeline working, with the STL eyeball-check
    as the regression gate at steps 2 and 3:
    1. `layout.schema.json` + hand-convert the current `data` literal into
       `layout.json` (production geometry as the golden fixture).
    2. `keeb-test.scad` switches to reading the file; render and compare against
       `keeb-test.stl`.
    3. Builder gains Export Layout Doc; re-export and re-render proves
       builder → file → SCAD with no hand-pasting.
    4. Delete the legacy: old export buttons, matrix strings, SCAD parsers, scale
       hacks, and the stranded Python scripts → `store/`.

## Consequences

- A convention change (pitch, field, axis rule) is a one-line edit at each edge,
  not an N-place hunt through four files; the deletion test now passes on every
  serializer but the one.
- The Layout Doc can be hand-written, diffed, and versioned; the SCAD file stops
  being a second editor for the same data.
- Rotated layouts become possible without a double-rotation bug.
- The three Python scripts and `update_key_attributes.py` leave the working tree
  (archive, not delete) — acceptable while no live consumer exists; reviving the
  DXF path means writing a fresh `layout.json` reader, which is exactly the point.
- Risk accepted: nothing enforces the schema inside the builder itself — a future
  builder feature could emit docs that fail `validate_layout.py` until the
  validator catches them at render time.
- Splits need one file per half from day one; today's single-file paste workflow
  for SPLITLEFT/SPLITEIGHT does not survive — by design, because it never actually
  described two plates anyway.
