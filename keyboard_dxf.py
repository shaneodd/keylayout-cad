import ezdxf

def create_keyboard_dxf(json_data):
    """
    Creates a DXF file representing a keyboard layout based on the provided JSON data.
    """

    doc = ezdxf.new()
    msp = doc.modelspace()

    x_offset = 0  # Initial x-coordinate
    y_offset = 0  # Initial y-coordinate
    key_width = 14  # Default key width
    key_height = 14 #Default Key Height
    unit_width = 19.04
    unit_height = 19.04

    margin_width = (unit_width-key_width)/2
    margin_height = (unit_height-key_height)/2

    orig_key_width = key_width
    orig_key_height = key_height

    unit_aware_margin_width = 0;

    center_points = []

    for row in json_data:
        x_offset = 0 #Reset x offset for each row
        for key_data in row:
            has_output_key = False
            if isinstance(key_data, str):  # It's a key label
                key_label = key_data
                x_offset += unit_aware_margin_width
                # Create a rectangle for the key
                msp.add_lwpolyline([(x_offset, y_offset), (x_offset + key_width, y_offset),
                                    (x_offset + key_width, y_offset + key_height),
                                    (x_offset, y_offset + key_height)],
                                   close=True)
                
                # Calculate the center point
                center_x = x_offset + key_width / 2
                center_y = y_offset + key_height / 2
                center_points.append([center_x, center_y])

                # Add text (key label) to the key
                msp.add_text(key_label, dxfattribs={'insert': (x_offset + key_width / 2, y_offset + key_height / 2),
                                                     'height': 5})
                #if unit_aware_margin_width > 0:
                x_offset += unit_aware_margin_width

                key_width = orig_key_width
                key_height = orig_key_height
                has_output_key = True
                unit_aware_margin_width = 0
            elif isinstance(key_data, dict):  # It's a key modifier (x, w, etc.)
                if 'x' in key_data:
                    x_offset += (unit_width*key_data['x'])
                if 'w' in key_data:
                    unit_aware_margin_width = ((unit_width*key_data['w'])-unit_width)/2
                if 'y' in key_data:
                    y_offset -= (unit_height*key_data['y'])
            if has_output_key == True:
                x_offset += unit_width  # Move to the next key in the row
        y_offset -= unit_height  # Move to the next row

    # Create the OpenSCAD array string
    scad_array = "data = [\n"
    for point in center_points:
        scad_array += f"  [{point[0]}, {point[1]}],\n"
    scad_array = scad_array.rstrip(",\n")  # Remove trailing comma and newline
    scad_array += "\n];"

    print(scad_array)

    doc.saveas("keyboard_layout.dxf")
    print("DXF file 'keyboard_layout.dxf' created successfully.")


# Load your JSON data
json_data = [
    ["Esc", {"x": 1}, "F1", "F2", "F3", "F4", {"x": 0.5}, "F5", "F6", "F7", "F8", {"x": 0.5}, "F9", "F10", "F11", "F12", {"x": 0.25}, "PrtSc", "Scroll Lock", "Pause\nBreak"],
    [{"y": 0.5}, "~`", "!1", "@2", "#3", "$4", "%5", "^6", "&7", "*8", "(9", ")0", "_-", "+=", {"w": 2}, "Backspace", {"x": 0.25}, "Insert", "Home", "PgUp"],
    [{"w": 1.5}, "Tab", "Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P", "{\n[", "}\n]", {"w": 1.5}, "|\n\\", {"x": 0.25}, "Delete", "End", "PgDn"],
    [{"w": 1.75}, "Caps Lock", "A", "S", "D", "F", "G", "H", "J", "K", "L", ":\n;", "\"\n'", {"w": 2.25}, "Enter"],
    [{"w": 2.25}, "Shift", "Z", "X", "C", "V", "B", "N", "M", "<\n,", ">\n.", "?\n/", {"w": 2.75}, "Shift", {"x": 1.25}, "↑"],
    [{"w": 1.25}, "Ctrl", {"w": 1.25}, "Win", {"w": 1.25}, "Alt", {"a": 7, "w": 6.25}, "", {"a": 4, "w": 1.25}, "Alt", {"w": 1.25}, "Win", {"w": 1.25}, "Menu", {"w": 1.25}, "Ctrl", {"x": 0.25}, "←", "↓", "→"]

]

# Create the DXF file
create_keyboard_dxf(json_data)
