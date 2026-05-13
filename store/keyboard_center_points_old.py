# -*- coding: utf-8 -*-
"""
Utility script to compute the center points of keyboard keys from a JSON layout.
It mirrors the logic in `keyboard_dxf.py` but does not create any DXF files.
The function `get_center_points(json_data)` returns a list of [x, y] coordinates for each key's centre.
If run as a script, it will print an OpenSCAD compatible array representation.
"""

import sys
import json
from typing import List, Any


def get_center_points(json_data) -> List[List[float]]:
    """Calculate the centre points of keys in the keyboard layout.

    Supports two input formats:
    1. Legacy list‑of‑rows format (list of lists containing strings and dict modifiers).
    2. New flat dict format where each entry contains explicit ``x``/``y`` coordinates and optional ``w``.
    """
    # Configuration values – must stay in sync with keyboard_dxf.py
    unit_width = 19.04
    unit_height = 19.04
    key_width = 14
    key_height = 14
    orig_key_width = key_width
    orig_key_height = key_height
    margin_width = (unit_width - key_width) / 2
    margin_height = (unit_height - key_height) / 2

    # Detect format: if the first element is a dict with location keys, assume flat dict layout.
    if json_data and isinstance(json_data[0], dict) and ("x" in json_data[0] or "matrix" in json_data[0]):
        # New format – each entry directly describes a key position.
        points: List[List[float]] = []
        for entry in json_data:
            # Compute centre based on explicit coordinates.
            if "matrix" in entry:
                # matrix format provides row and column; use these directly for positioning.
                row, col = entry.get("matrix", [0, 0])
                x_units = col
                y_units = row
            else:
                x_units = entry.get("x", 0)
                y_units = entry.get("y", 0)
            w_units = entry.get("w", 1)  # default width is one unit
            # X centre: start of key + half its width (in units), then scale to mm.
            center_x = (x_units * unit_width) + (w_units * unit_width) / 2.0
            # Y coordinate – match original script where y grows downwards (negative values)
            center_y = -(y_units * unit_height) + key_height / 2.0
            points.append([center_x, center_y])
        return points
    else:
        # Legacy format – same algorithm as before.
        unit_aware_margin_width = 0
        x_offset = 0
        y_offset = 0
        center_points: List[List[float]] = []
        for row in json_data:
            x_offset = 0  # reset each row
            for key_data in row:
                has_output_key = False
                if isinstance(key_data, str):  # plain label – a visible key
                    # Apply any pending margin from a previous width modifier
                    x_offset += unit_aware_margin_width
                    # Calculate centre based on current offsets and key size
                    center_x = x_offset + key_width / 2
                    center_y = y_offset + key_height / 2
                    center_points.append([center_x, center_y])
                    # Reset width‑related state for the next iteration
                    unit_aware_margin_width = 0
                    has_output_key = True
                elif isinstance(key_data, dict):  # modifier – adjust offsets but do not emit a point
                    if 'x' in key_data:
                        x_offset += unit_width * key_data['x']
                    if 'w' in key_data:
                        # Width modifiers affect the margin that will be added **before** the next key
                        unit_aware_margin_width = ((unit_width * key_data['w']) - unit_width) / 2
                    if 'y' in key_data:
                        y_offset -= unit_height * key_data['y']
                # After processing a visible key, move to the next slot horizontally
                if has_output_key:
                    x_offset += unit_width
            # End of row – move vertically for the next line
            y_offset -= unit_height
        return center_points


def _print_scad_array(points: List[List[float]]) -> None:
    """Print an OpenSCAD‑compatible array declaration called `data`."""
    scad = "data = [\n"
    for p in points:
        scad += f"  [{p[0]}, {p[1]}],\n"
    # Strip the trailing comma/newline from the last element
    scad = scad.rstrip(",\n") + "\n];"
    print(scad)


if __name__ == "__main__":
    import os
    import argparse
    parser = argparse.ArgumentParser(description="Compute keyboard key centre points from a JSON layout")
    parser.add_argument('json_file', nargs='?', default=None, help='Path to the layout JSON file')
    args = parser.parse_args()
    # Determine JSON path: command‑line argument > store/keeb.json fallback
    json_path = args.json_file if args.json_file else os.path.join(os.path.dirname(__file__), "store", "keeb.json")
    with open(json_path, "r", encoding="utf-8") as f:
        json_data = json.load(f)
    pts = get_center_points(json_data)
    _print_scad_array(pts)
    # Also expose the points on stdout as raw Python list for piping.
    print("# Raw points list:")
    print(pts)
