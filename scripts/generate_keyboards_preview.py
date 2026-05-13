#!/usr/bin/env python3
"""
Generate an HTML preview of all QMK keyboards.
The script scans the `keyboards` directory for `keyboard.json` files,
extracts the layout coordinates, and creates a simple SVG representation
for each keyboard. The resulting HTML file (`keyboards_preview.html`) is
written to the repository root.

Usage:
    python3 scripts/generate_keyboards_preview.py
"""
import json
import pathlib
import urllib.parse
from typing import List, Dict, Any

# Constants for drawing keys (in pixels)
KEY_UNIT = 50   # size of a single key unit
SPACING = 5     # space between keys

def load_keyboard_json(path: pathlib.Path) -> Dict[str, Any]:
    """Load a keyboard.json file and return the parsed JSON dictionary."""
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def layout_entries(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Return the list of key entries for the primary layout.

    QMK keyboards may contain multiple named layouts. The most common name is
    ``LAYOUT`` but some keyboards use a custom name. This helper prefers the
    ``LAYOUT`` entry and falls back to the first available one.
    """
    layouts = data.get("layouts", {})
    if not layouts:
        return []
    # Prefer explicit LAYOUT key, otherwise pick an arbitrary layout
    primary = layouts.get("LAYOUT") or next(iter(layouts.values()))
    return primary.get("layout", [])

def svg_for_layout(entries: List[Dict[str, Any]]) -> str:
    """Generate an SVG string for a list of key entries.

    Each entry contains ``x`` and ``y`` coordinates (in key units) and optionally a
    ``w`` field that defines the width in key units. The function draws a rectangle
    for each key with a simple border and fills it with a light gray colour.
    """
    if not entries:
        return ""
    # Determine canvas size based on max coordinates
    max_x = max((e.get("x", 0) + e.get("w", 1)) for e in entries)
    max_y = max(e.get("y", 0) + 1 for e in entries)
    width_px = int(max_x * KEY_UNIT + SPACING)
    height_px = int(max_y * KEY_UNIT + SPACING)

    # SVG header with viewBox to make it scalable
    svg_parts: List[str] = []
    svg_parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width_px}" height="{height_px}" '
        f'viewBox="0 0 {width_px} {height_px}">'
    )
    # Simple style for keys
    svg_parts.append('<style>rect.key{stroke:#222;fill:#ddd;stroke-width:1}</style>')

    for e in entries:
        x = e.get("x", 0) * KEY_UNIT + SPACING // 2
        y = e.get("y", 0) * KEY_UNIT + SPACING // 2
        w_units = e.get("w", 1)
        rect_width = int(w_units * KEY_UNIT - SPACING)
        rect_height = KEY_UNIT - SPACING
        svg_parts.append(
            f'<rect class="key" x="{x}" y="{y}" width="{rect_width}" height="{rect_height}" />'
        )
    svg_parts.append('</svg>')
    return "\n".join(svg_parts)

def generate_html(previews: List[Dict[str, str]]) -> str:
    """Create a full HTML page with lazy‑loaded SVG previews.

    Each preview is placed in a ``<div class="preview" data-svg="...">`` container.
    JavaScript using an IntersectionObserver injects the SVG when the element enters
    the viewport and removes it when it leaves, keeping memory usage low.
    """
    # Start HTML structure (head and opening body)
    html_parts = [
        '<!DOCTYPE html>',
        '<html lang="en">',
        '<head>',
        '  <meta charset="UTF-8">',
        '  <title>QMK Keyboard Layout Previews (lazy)</title>',
        '  <style>',
        '    .preview { min-height: 200px; margin-bottom: 2rem; border: 1px solid #ccc; }',
        '  </style>',
        '</head>',
        '<body>',
        '  <h1>QMK Keyboard Layout Previews (lazy load)</h1>',
    ]
    # Add preview sections
    for p in previews:
        encoded_svg = urllib.parse.quote(p["svg"])
        html_parts.append(f'  <h2>{p["name"]}</h2>')
        html_parts.append(f'  <div class="preview" data-svg="{encoded_svg}"></div>')
        html_parts.append('<hr/>')
    # Append script after all previews so observers can find elements
    html_parts.extend([
        '  <script>',
        '    const observer = new IntersectionObserver((entries) => {',
        '      entries.forEach(entry => {',
        '        const div = entry.target;',
        '        if (entry.isIntersecting) {',
        '          if (!div.dataset.loaded) {',
        '            div.innerHTML = decodeURIComponent(div.dataset.svg);',
        '            div.dataset.loaded = "true";',
        '          }',
        '        } else {',
        '          if (div.dataset.loaded) {',
        '            div.innerHTML = ""; // unload to free memory',
        '            delete div.dataset.loaded;',
        '          }',
        '        }',
        '      });',
        '    }, { rootMargin: "200px" });',
        '    document.querySelectorAll(".preview").forEach(div => observer.observe(div));',
        '  </script>',
        '</body>',
        '</html>'
    ])
    for p in previews:
        # Escape SVG content for inclusion in a data attribute
        # Encode SVG for safe inclusion in a data attribute
        encoded_svg = urllib.parse.quote(p["svg"])
        html_parts.append(f'  <h2>{p["name"]}</h2>')
        html_parts.append(f'  <div class="preview" data-svg="{encoded_svg}"></div>')
        html_parts.append('<hr/>')
    html_parts.extend(['</body>', '</html>'])
    return "\n".join(html_parts)

def main():
    # Repository root (qmk_firmware)
    repo_root = pathlib.Path(__file__).parents[1]
    keyboards_dir = repo_root / "keyboards"
    keyboard_json_paths = list(keyboards_dir.rglob("keyboard.json"))

    # Collect previews for lazy‑loaded single page
    previews: List[Dict[str, str]] = []
    count = 0
    for json_path in keyboard_json_paths:
        try:
            data = load_keyboard_json(json_path)
        except Exception as exc:
            print(f"[WARN] Could not read {json_path}: {exc}")
            continue
        name = data.get("keyboard_name") or json_path.parent.name
        entries = layout_entries(data)
        if not entries:
            # No layout information – skip this keyboard
            continue
        svg = svg_for_layout(entries)
        previews.append({"name": name, "svg": svg})
        count += 1
    # Generate single HTML with lazy loading
    html_content = generate_html(previews)
    out_path = repo_root / "keyboards_lazy.html"
    out_path.write_text(html_content, encoding="utf-8")
    # Remove old large preview file if present
    old_large = repo_root / "keyboards_preview.html"
    if old_large.is_file():
        try:
            old_large.unlink()
            print(f"Removed outdated large preview: {old_large}")
        except Exception as e:
            print(f"[WARN] Could not remove {old_large}: {e}")
    # Summary output
    print(f"Generated lazy‑load preview for {count} keyboards → {out_path}")

if __name__ == "__main__":
    main()
