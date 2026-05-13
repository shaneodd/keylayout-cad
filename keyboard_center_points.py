def create_keyboard_dxf(json_data):

    unit_width = 19.04
    center_points = []
    
    unit_height = 19.04  # key height
    # Compute y position per row: each row index * unit_height plus any fractional 'y' offset from the row dict
    
    for row_index, row in enumerate(json_data):
        if isinstance(row, list):
            row_dict = row[0] if isinstance(row[0], dict) else {}
            
            x_start = row_dict.get('x', 0)
            y_offset = row_dict.get('y', 0)
            # Base Y position for this row (rows go downwards)
            row_y = -row_index * unit_height + y_offset
            
            current_x = x_start
            key_override = None
            
            for item in row[1:]:
                if isinstance(item, str):
                    if item == "":
                        continue
                    
                    key_w = 1
                    override_x = 1
                    
                    if key_override is not None:
                        if 'x' in key_override:
                            override_x = key_override['x']
                        if 'w' in key_override:
                            key_w = key_override['w']
                        key_override = None
                    
                    
                    x_offset = current_x + (key_w * unit_width) + (override_x+unit_width)
                    center_points.append([x_offset, row_y])
                    current_x += (key_w * unit_width) + (override_x+unit_width)
                
                elif isinstance(item, dict):
                    if 'w' not in item and 'x' in item:
                        pass
                    else:
                        key_override = item
            
            # No cumulative y offset; each row's y is absolute

    scad_array = "data = [\n"
    for point in center_points:
        scad_array += f"  [{point[0]}, {point[1]}],\n"
    scad_array = scad_array.rstrip(",\n")
    scad_array += "\n];"

    print(scad_array)


json_data = [
    [
    {
      "r": -10,
      "y": -3,
      "x": 9.75,
      "a": 4
    },
    "F7",
    "F8",
    "F9",
    "F10",
    {
      "x": 1
    },
    "F11",
    "F12"
  ],
  [
    {
      "y": 0.25,
      "x": 9.75
    },
    "&\n7",
    "*\n8",
    "(\n9",
    ")\n0",
    "_\n-",
    "+\n=",
    {
      "w": 2
    },
    "Backspace"
  ],
  [
    {
      "x": 9.25
    },
    "Y",
    "U",
    "I",
    "O",
    "P",
    "{\n[",
    "}\n]",
    {
      "w": 1.5
    },
    "|\n\\"
  ],
  [
    {
      "x": 9.5
    },
    "H",
    "J",
    "K",
    "L",
    ":\n;",
    "\"\n'",
    {
      "w": 2.25
    },
    "Enter"
  ],
  [
    {
      "x": 10
    },
    "N",
    "M",
    "<\n,",
    ">\n.",
    "?\n/",
    {
      "w": 2.75
    },
    "Shift"
  ],
  [
    {
      "x": 12.75,
      "w": 1.25
    },
    "Alt",
    {
      "w": 1.25
    },
    "Win",
    {
      "w": 1.25
    },
    "Menu",
    {
      "w": 1.25
    },
    "Ctrl"
  ]
]

unit_height = 19.04
create_keyboard_dxf(json_data)
