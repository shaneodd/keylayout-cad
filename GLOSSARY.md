# Glossary

Domain vocabulary for the keyboard pipeline (builder → Layout Doc → OpenSCAD → STL).
See `docs/adr/0001-canonical-layout-doc.md` for the decisions behind these terms.

## Layout Doc
The one canonical description of **one physical plate**, as `layout.json`: a flat,
named-field document of exactly `{keys: [Layout Key], ports: [Port]}`. Everything
else (plate dimensions, mm positions, DXF, STL) is derived from it by consumers.
One Layout Doc per plate — a split keyboard is two docs, nothing links them.

## Layout Key
One entry in a Layout Doc's `keys`: exactly `{label?, x, y, w = 1, rot = 0, stab = 0}`.
No other fields. `matrix` and joined `edge` data are editing state, never Layout Keys.

## key unit (1u)
The unit of every length in a Layout Doc (`x`, `y`, `w`). The doc never stores mm.

## pitch
The physical size of one key unit: **19.05 mm**, defined once per mm-speaking
consumer as `PITCH`. Each consumer converts at its own edge; nothing downstream of
the Layout Doc may invent a different pitch. (The `19.04` in the legacy
`keyboard_center_points.py` was a typo; `19.0`, `1u = 10`, `×1.9` were scale games.)

## Port
Where a cable jack sits on a plate: `{"x": <units>, "side": "L" | "R"}`, top-level
in the Layout Doc. Manufacturing data for splits. A Layout Doc may carry zero or
more ports.

## stabilizer (stab)
A Layout Key's stabilizer, expressed as its **U size**, valid only in
`{2, 6.25, 7}` (`0` or absent = none). Each value maps to a hole spacing in one
table (`2 → 24`, `6.25 → 100`, `7 → 114` mm). Any other value is a validation
error — the legacy silent fallback to 99 mm is forbidden.

## rot
A Layout Key's orientation in degrees, around **the key's own center**. `x, y` is
always the key's final, as-placed center: the producer rotates positions, `rot`
never re-orbits them.

## plate
The physical plate, **derived** from key extents plus a margin — its dimensions are
never stored anywhere. The margin (currently 10 mm) is a SCAD-side style constant,
not Layout Doc data.

## editing state
Data only the builder needs to keep editing a design: joined edges (splits),
`matrix` addressing, selection, ports' localStorage copies. Lives in the builder
(textarea round-trip), never in a Layout Doc. Importing a Layout Doc into the
builder defaults all missing editing fields.

## adapter
The code at one consumer's edge that turns Layout Doc units/axes into that
consumer's frame — e.g. SCAD's `PITCH` multiply, y-flip, and plate mirroring, plus
translate-before-rotate for `rot`. All unit and axis convention lives here, nowhere
else in the consumer. The Layout Doc itself is y-positive-downward, key units, named fields.

## producer
The builder (`keyboardbuilder.html`) as author of a Layout Doc. Trusted to emit
schema-valid output by construction; validation is enforced at the consumer edge
(`scripts/validate_layout.py` against `layout.schema.json`, plus SCAD asserts).
