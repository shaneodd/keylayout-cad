#!/usr/bin/env python3
"""
Convert points.yaml to an OpenSCAD-friendly data array.
Usage: python points_to_openscad.py [input_yaml] > output.scad
If no input file is given, it defaults to 'points.yaml' in the same directory.
The script prints a Python-like list named `data` containing [x, y, r] for each entry.
"""
import sys, os
try:
    import yaml
except ImportError:
    print('PyYAML is required. Install with: pip install pyyaml', file=sys.stderr)
    sys.exit(1)

def load_points(file_path):
    with open(file_path) as f:
        content = yaml.safe_load(f)
    pts=[]
    # Initialise extrema
    min_x, max_x = float('inf'), -float('inf')
    min_y, max_y = float('inf'), -float('inf')
    for name,attrs in content.items():
        if isinstance(attrs, dict):
            x=attrs.get('x'); y=attrs.get('y'); r=attrs.get('r')
            if x is not None and y is not None and r is not None:
                xf, yf, rf = float(x), float(y), float(r)
                pts.append([xf, yf, rf])
                # Update extrema
                min_x = min(min_x, xf)
                max_x = max(max_x, xf)
                min_y = min(min_y, yf)
                max_y = max(max_y, yf)
    # Return both the points list and the computed ranges
    return pts, (min_x, max_x, min_y, max_y)

def main():
    input_path = sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__), 'points.yaml')
    data, (min_x, max_x, min_y, max_y) = load_points(input_path)
    print('data = {}'.format(data))
    print(f'x_min = {min_x};')
    print(f'x_max = {max_x};')
    print(f'y_min = {min_y};')
    print(f'y_max = {max_y};')

if __name__=='__main__':
    main()
