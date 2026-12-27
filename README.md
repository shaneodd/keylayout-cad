# keylayout-cad

Custom keyboard design pipeline: a canonical JSON layout doc drives a parametric
OpenSCAD plate stack, exported as printable STL.

```
layout.json ──validate──► layout.json ──layout_to_scad.py──► layout.scad (generated)
                                                                     │
                                  keeb-test.scad ◄───────────────────┘
                                  (4-layer stack: plate / foam / PCB / hotswap)
                                     │
                                   STL

keyboardbuilder.html ── save / import / export ──► layout.json
```

## Layout Doc

[`layout.json`](layout.json) is the single source of truth: a flat list of keys
with `{label, x, y, w, rot, stab}` in **key units** (1u = 19.05 mm pitch), plus
`ports` for hand position and rotation groups. Shape is specified by
[`layout.schema.json`](layout.schema.json); the validator adds domain checks:

```sh
python3 scripts/validate_layout.py layout.json
```

## CAD

1. Regenerate the include after editing the layout (generated file, not committed):

   ```sh
   python3 scripts/layout_to_scad.py
   ```

2. Open [`keeb-test.scad`](keeb-test.scad) in OpenSCAD and render/export STL.
   It builds the four-layer sandwich (base plate, case foam, PCB, hotswap
   plate) with key voids, stabilizer cuts, PCB screw holes, and a mounting
   pattern driven by `mounting` in the layout doc.

All model coordinates are key units; STL exports are millimetres.

## Builder

Open [`keyboardbuilder.html`](keyboardbuilder.html) in a browser to place and
edit keys graphically, rotate groups, and export/save the layout doc
(`keyboardLayoutV2`).

## Repo map

| Path | Purpose |
|---|---|
| `layout.json`, `layout.schema.json` | keyboard layout: data + shape contract |
| `scripts/` | validator + Layout-Doc→SCAD adapter (stdlib-only Python) |
| `keeb-test.scad` | parametric keyboard stack (OpenSCAD) |
| `keyboardbuilder.html` | visual layout builder |
| `docs/adr/`, `GLOSSARY.md` | decisions and shared vocabulary |
| `store/` | archive of superseded scripts and artifacts |

Dependencies for archived `store/` scripts only: `pip install -r requirements.txt`.
