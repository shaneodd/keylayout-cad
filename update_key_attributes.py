#!/usr/bin/env python3
"""Update key attributes in keyboard layout JSON files."""

import json
import sys
from pathlib import Path


def load_keyboard_json(json_path):
    """Load a keyboard JSON file."""
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_keyboard_json(json_path, data):
    """Save data to a keyboard JSON file with formatting."""
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)


def update_key_by_matrix(data, matrix_row, matrix_col, updates):
    """
    Update attributes for a key by its matrix position.
    
    Args:
        data: The keyboard layout JSON data (list of dicts)
        matrix_row: The matrix row index
        matrix_col: The matrix column index
        updates: Dict of attributes to update (e.g., {'x': 5, 'y': 2, 'w': 2})
    
    Returns:
        True if key was found and updated, False otherwise
    """
    for entry in data:
        if isinstance(entry.get('matrix'), list):
            if entry['matrix'][0] == matrix_row and entry['matrix'][1] == matrix_col:
                entry.update(updates)
                return True
    return False


def update_key_by_index(data, key_index, updates):
    """
    Update attributes for a key by its index in the list.
    
    Args:
        data: The keyboard layout JSON data (list of dicts)
        key_index: The index of the key to update (0-based)
        updates: Dict of attributes to update
    
    Returns:
        True if key was found and updated, False otherwise
    """
    if 0 <= key_index < len(data):
        data[key_index].update(updates)
        return True
    return False


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python update_key_attributes.py <json_file> [options]")
        print("\nOptions:")
        print("  --matrix <row> <col> <attr1> <value1> ...")
        print("  --index <idx> <attr1> <value1> ...")
        print("\nExamples:")
        print("  python update_key_attributes.py store/keeb.json --matrix 0 0 x 5 y 3")
        print("  python update_key_attributes.py store/keeb.json --index 0 w 2")
        sys.exit(1)
    
    json_path = Path(sys.argv[1])
    
    if not json_path.exists():
        print(f"Error: File not found: {json_path}")
        sys.exit(1)
    
    data = load_keyboard_json(json_path)
    
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == '--matrix':
            if i + 4 > len(sys.argv):
                print("Error: --matrix requires at least 4 arguments")
                sys.exit(1)
            
            matrix_row = int(sys.argv[i+1])
            matrix_col = int(sys.argv[i+2])
            updates = {}
            
            j = i + 3
            while j < len(sys.argv) and not sys.argv[j].startswith('--'):
                if j + 1 >= len(sys.argv):
                    break
                attr = sys.argv[j]
                value = sys.argv[j+1]
                
                try:
                    updates[attr] = float(value)
                except ValueError:
                    updates[attr] = value
                
                j += 2
            
            found = update_key_by_matrix(data, matrix_row, matrix_col, updates)
            if found:
                print(f"Updated key at matrix [{matrix_row}, {matrix_col}]: {updates}")
            else:
                print(f"Key not found at matrix [{matrix_row}, {matrix_col}]")
            
            i = j
        
        elif sys.argv[i] == '--index':
            if i + 3 > len(sys.argv):
                print("Error: --index requires at least 3 arguments")
                sys.exit(1)
            
            key_index = int(sys.argv[i+1])
            updates = {}
            
            j = i + 2
            while j < len(sys.argv) and not sys.argv[j].startswith('--'):
                if j + 1 >= len(sys.argv):
                    break
                attr = sys.argv[j]
                value = sys.argv[j+1]
                
                try:
                    updates[attr] = float(value)
                except ValueError:
                    updates[attr] = value
                
                j += 2
            
            found = update_key_by_index(data, key_index, updates)
            if found:
                print(f"Updated key at index {key_index}: {updates}")
            else:
                print(f"Key not found at index {key_index}")
            
            i = j
        
        else:
            i += 1
    
    save_keyboard_json(json_path, data)
    print(f"\nSaved updates to: {json_path}")


if __name__ == '__main__':
    main()
