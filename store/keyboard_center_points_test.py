#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
from pprint import pprint
from collections import defaultdict

# -------------------------------------------------
# 1️⃣  Load the data (you can also read from a file)
# -------------------------------------------------
raw = """
[
    {"matrix": [0, 0], "x": 0,   "y": 0},
    {"matrix": [0, 1], "x": 1,   "y": 0},
    {"matrix": [0, 2], "x": 2,   "y": 0},
    {"matrix": [0, 3], "x": 3,   "y": 0},
    {"matrix": [0, 4], "x": 4,   "y": 0},
    {"matrix": [0, 5], "x": 5,   "y": 0},
    {"matrix": [0, 6], "x": 6,   "y": 0},

    {"matrix": [0, 7], "x": 9,   "y": 0},
    {"matrix": [0, 8], "x": 10,  "y": 0},
    {"matrix": [0, 9], "x": 11,  "y": 0},
    {"matrix": [0,10], "x": 12,  "y": 0},
    {"matrix": [0,11], "x": 13,  "y": 0},
    {"matrix": [0,12], "x": 14,  "y": 0},
    {"matrix": [0,13], "x": 15,  "y": 0, "w": 2},

    {"matrix": [1,14], "x": 17.3, "y": 0},

    {"matrix": [1,0],  "x": 0,   "y": 1, "w": 1.5},
    {"matrix": [1,1],  "x": 1.5, "y": 1},
    {"matrix": [1,2],  "x": 2.5, "y": 1},
    {"matrix": [1,3],  "x": 3.5, "y": 1},
    {"matrix": [1,4],  "x": 4.5, "y": 1},
    {"matrix": [1,5],  "x": 5.5, "y": 1},

    {"matrix": [1,6],  "x": 8.5, "y": 1},
    {"matrix": [1,7],  "x": 9.5, "y": 1},
    {"matrix": [1,8],  "x":10.5, "y": 1},
    {"matrix": [1,9],  "x":11.5, "y": 1},
    {"matrix": [1,10], "x":12.5, "y": 1},
    {"matrix": [1,11], "x":13.5, "y": 1},
    {"matrix": [1,12], "x":14.5, "y": 1},
    {"matrix": [1,13], "x":15.5, "y": 1, "w": 1.5},

    {"matrix": [2,14], "x": 17.3, "y": 1},

    {"matrix": [2,0],  "x": 0,   "y": 2, "w": 1.75},
    {"matrix": [2,1],  "x": 1.75,"y": 2},
    {"matrix": [2,2],  "x": 2.75,"y": 2},
    {"matrix": [2,3],  "x": 3.75,"y": 2},
    {"matrix": [2,4],  "x": 4.75,"y": 2},
    {"matrix": [2,5],  "x": 5.75,"y": 2},

    {"matrix": [2,6],  "x": 8.75,"y": 2},
    {"matrix": [2,7],  "x": 9.75,"y": 2},
    {"matrix": [2,8],  "x":10.75,"y": 2},
    {"matrix": [2,9],  "x":11.75,"y": 2},
    {"matrix": [2,10], "x":12.75,"y": 2},
    {"matrix": [2,11], "x":13.75,"y": 2},
    {"matrix": [2,12], "x":14.75,"y": 2, "w": 2.25},

    {"matrix": [3,14], "x": 17.3, "y": 2},

    {"matrix": [3,0],  "x": 0,   "y": 3, "w": 2.25},
    {"matrix": [3,1],  "x": 2.25,"y": 3},
    {"matrix": [3,2],  "x": 3.25,"y": 3},
    {"matrix": [3,3],  "x": 4.25,"y": 3},
    {"matrix": [3,4],  "x": 5.25,"y": 3},
    {"matrix": [3,5],  "x": 6.25,"y": 3},
    {"matrix": [4,6],  "x": 8.25,"y": 3},
    {"matrix": [3,6],  "x": 9.25,"y": 3},
    {"matrix": [3,7],  "x":10.25,"y": 3},
    {"matrix": [3,8],  "x":11.25,"y": 3},
    {"matrix": [3,9],  "x":12.25,"y": 3},
    {"matrix": [3,10],"x":13.25,"y": 3},
    {"matrix": [3,11],"x":14.25,"y": 3, "w": 1.75},

    {"matrix": [3,13], "x":16.3, "y": 3.25},

    {"matrix": [4,0],  "x": 0,   "y": 4, "w": 1.5},
    {"matrix": [4,2],  "x": 3.25,"y": 4, "w": 1.5},
    {"matrix": [4,4],  "x": 4.75,"y": 4, "w": 2},
    {"matrix": [4,5],  "x": 6.75,"y": 4, "w": 1.25},
    {"matrix": [4,7],  "x": 8.75,"y": 4, "w": 2.75},
    {"matrix": [4,9],  "x":11.5 , "y": 4, "w": 1.5},

    {"matrix": [4,12],"x":15.3, "y": 4.25},
    {"matrix": [4,13],"x":16.3, "y": 4.25},
    {"matrix": [4,14],"x":17.3, "y": 4.25}
]
"""
data = json.loads(raw)

# -------------------------------------------------
# 2️⃣  Determine matrix size (rows × cols)
# -------------------------------------------------
max_row = max(item["matrix"][0] for item in data)
max_col = max(item["matrix"][1] for item in data)

print(f"Matrix dimensions → rows: {max_row+1}, columns: {max_col+1}")

# -------------------------------------------------
# 3️⃣  Build a lookup table  (row, col) → key‑info
# -------------------------------------------------
lookup = {}
for entry in data:
    r, c = entry["matrix"]
    lookup[(r, c)] = entry   # keep the whole dict – we need w/h later

# -------------------------------------------------
# 4️⃣  Create a *full* matrix with centre points.
#     Missing cells become None.
# -------------------------------------------------
full_matrix = []          # list of rows; each row is a list of (x_center, y_center) or None
missing_cells = []        # keep a list of coordinates that have no key

for r in range(max_row + 1):
    row = []
    for c in range(max_col + 1):
        if (r, c) not in lookup:
            row.append(None)
            missing_cells.append((r, c))
            continue

        entry = lookup[(r, c)]

        # -------------------------------------------------
        # 5️⃣  Compute the centre.  The JSON already gives us
        #      the *top‑left* corner of a key (the “x”, “y” you see).
        #      For a regular 1×1 unit key the centre is simply:
        #
        #          cx = x + 0.5   ;   cy = y + 0.5
        #
        #      If the key has an extra width (w) or height (h)
        #      we add half of that extra size to the centre.
        # -------------------------------------------------
        w_extra = entry.get("w", 0)     # horizontal expansion beyond the default 1‑unit width
        h_extra = entry.get("h", 0)     # vertical expansion (not used in your sample)

        cx = entry["x"] + 0.5 + w_extra / 2.0
        cy = entry["y"] + 0.5 + h_extra / 2.0

        row.append((round(cx, 4), round(cy, 4)))   # rounding is optional – helps readability
    full_matrix.append(row)

# -------------------------------------------------
# 6️⃣  Show the result in a human‑readable way
# -------------------------------------------------
print("\n🧭 Centre points (row × col) → (x_center, y_center)")
for r, row in enumerate(full_matrix):
    line = []
    for c, cell in enumerate(row):
        if cell is None:
            line.append("   .   ")               # placeholder for a hole
        else:
            x, y = cell
            line.append(f"{x:5.2f},{y:4.1f}")
    print(f"row {r}: " + "  ".join(line))

# Create the OpenSCAD array string
scad_array = "data = [\n"
for point in full_matrix:
    scad_array += f"  [{point[0]}, {point[1]}],\n"
scad_array = scad_array.rstrip(",\n")  # Remove trailing comma and newline
scad_array += "\n];"

print(scad_array)

print("\n🔎 Missing cells (holes) – you can fill them later:")
pprint(missing_cells)
