
// Layout Doc adapter. The canonical Layout Doc is layout.json (schema:
// layout.schema.json); OpenSCAD has no JSON/file-read/string-slice primitives,
// so this module consumes its generated pure-literal view, layout.scad.
// Regenerate it after any edit to layout.json:  python3 scripts/layout_to_scad.py
// This header is the adapter: key units -> mm (PITCH), y-positive-downward used
// as-is, plate mirrored in x. Convention changes stop here (see docs/adr/0001).
include <layout.scad>  // layout_keys: [x, y, w, rot, stab, label]; layout_ports: [x, side]
PITCH = 19.05;  // mm per key unit (Cherry MX grid)
MARGIN = 10;    // plate margin around key extents, mm (not part of the Layout Doc)
STAB_PAIR_SPACING = 15;  // mm between the two PCB-mount holes on each side of a stabilizer

keys = layout_keys;
ports = layout_ports;

assert(len(keys) > 0, "layout has no keys");

// Positional field accessors (OpenSCAD arrays are index-only)
function key_x(k) = k[0];
function key_y(k) = k[1];
function key_w(k) = k[2];
function key_rot(k) = k[3];
function key_stab(k) = k[4];
function port_x(p) = p[0];

// stab must be one of 0, 2, 6.25, 7 — no silent fallback
stab_ok = [for (k = keys) let (s = key_stab(k)) (s == 0 || s == 2 || s == 6.25 || s == 7) ? 1 : 0];
assert(min(stab_ok) == 1, "stab must be one of 0, 2, 6.25, 7");

// Lookup function for stabilizer mounting spacing based on U size
function get_stab_spacing(stab_u) = 
stab_u == 2 ? 24 :
stab_u == 6.25 ? 100 :
stab_u == 7 ? 114 :
undef;  // invalid values are rejected by the assert above

// ---- Shared geometry modules --------------------------------------------

// The canonical per-key frame (docs/adr/0001): the one place where key units
// become mm, x is mirrored, y-positive-down is applied as-is, and rot turns
// the key about its own center. Usage: for (k = keys) place_key(k) { ... }
// (The loop stays at the call site because a module's loop variable does not
// reach children() in OpenSCAD 2021.01; only the frame expression lives here.)
module place_key(k) {
    // x,y is the as-placed center: translate first, then rotate around the key's own center
    translate([-(key_x(k) * PITCH + 5), key_y(k) * PITCH + 5, 0])
        rotate(-key_rot(k))
            children();
}

// Cherry MX switch cutout, plate layer
module key_void() {
    translate([0,0,5.3]) cube([16, 16, 5.1], true);
    translate([0,0,8.2]) cube([14, 14, 1.1], true);
}

// Plate-layer clearance for a PCB-mount Cherry stabilizer: a tall slot at
// each wire end plus bar clearance behind the switch
module stab_void(stab_u) {
    s = get_stab_spacing(stab_u);
    half_s = s / 2;
    translate([-half_s, 0, 5]) cube([7.2, 20.2, 10], center=true); // left pair
    translate([ half_s, 0, 5]) cube([7.2, 20.2, 10], center=true); // right pair
    translate([0, 5+4, 5]) cube([s, 3, 3], center=true);           // bar clearance
}

// PCB-layer holes for a PCB-mount Cherry stabilizer: round wire holes in
// front (d=3.4 for the 3.0 wire), rectangular socket pockets behind
module stab_pcb_holes(stab_u) {
    half_s = get_stab_spacing(stab_u) / 2;
    translate([-half_s, -STAB_PAIR_SPACING/2, 0])       cylinder(h=10, d=3.4, $fn=50);
    translate([-half_s,  STAB_PAIR_SPACING/2+0.5, 4])   cube([3.6, 3.8, 5], center=true);
    translate([-half_s,  STAB_PAIR_SPACING/2+0.5, 1])   cube([3.6, 6.4, 5], center=true);
    translate([ half_s, -STAB_PAIR_SPACING/2, 0])       cylinder(h=10, d=3.4, $fn=50);
    translate([ half_s,  STAB_PAIR_SPACING/2+0.5, 4])   cube([3.6, 3.8, 5], center=true);
    translate([ half_s,  STAB_PAIR_SPACING/2+0.5, 1])   cube([3.6, 6.4, 5], center=true);
}

// The mounting pattern every layer shares: 4 corner positions + 2 evenly
// spaced along each long edge + 1 centered on each short edge, all 5mm
// inside the plate outline. Diameter encodes function:
//   3.0 = M3 screw bites into the plastic (top plate)
//   3.2 = screw pass-through clearance (socket layer, base bosses)
//   7   = solid stem boss (its own pass-through hole is subtracted separately)
module mounting_pattern(d, z, h) {
    spacing = (width - 10) / 3;
    for (a = [0 : 3]) {
        corner_x = (a % 2 == 0) ? -width + 5 : -5;
        corner_y = (a < 2) ? 5 : height - 5;
        translate([corner_x, corner_y, z]) cylinder(h=h, d=d, $fn=50);
    }
    for (a = [1 : 2]) {
        x = -width + 5 + spacing * a;
        translate([x, 5, z]) cylinder(h=h, d=d, $fn=50);
        translate([x, height - 5, z]) cylinder(h=h, d=d, $fn=50);
    }
    translate([-width + 5, height/2, z]) cylinder(h=h, d=d, $fn=50);
    translate([-5, height/2, z]) cylinder(h=h, d=d, $fn=50);
}

module socket_holder() {
    cylinder_nubbins = 3.4;
    cylinder_nubbins_height = 5;
    main_body_width = 11.10;
    main_body_height = 6.1;
    solder_tab_width = 2.7;
    cylinder(h = cylinder_nubbins_height, d = 4.4, $fn=100);

    union() {
        // this is clearance for the addl pegs some switches have
        cube([12, 2.2, 10], center=true);
        translate([ 2.54,5.08]) {
            cylinder(h = cylinder_nubbins_height, d = cylinder_nubbins, $fn=100);
        }
        translate([ -3.81,2.54]) {
            cylinder(h = cylinder_nubbins_height, d = cylinder_nubbins, $fn=100);
        }

        translate([ 6.3,5.08,1.85/2]) {
            cube([solder_tab_width, solder_tab_width, 1.85],true);
        }

        translate([ -7.3,2.54,1.85/2]) {
            cube([solder_tab_width, solder_tab_width, 1.85],true);
        }
        translate([ -6.055,0.725]) {
            cube([main_body_width, main_body_height, 1.85]);
        }
    }
}

// Plate is derived from key extents + margin, never stored in the Layout Doc.
width = max([for (k = keys) key_x(k) + key_w(k) / 2]) * PITCH + MARGIN;
height = max([for (k = keys) key_y(k) + 0.5]) * PITCH + MARGIN;

// main key switch 
difference()  {

    // keyswitch plate
    translate([-width,0,3.7]){
         minkowski() {
            cube([width, height, 5-1]);
           sphere(r=1);
        }
    }
 
        for (k = keys) place_key(k) {
            key_void();
            if (key_stab(k) > 0) stab_void(key_stab(k));
        }
        
        // Screw holes through the top plate: M3 bites into the plastic
        mounting_pattern(3, -2, 10);
        
} // diff



// pcb holder
translate([0,0,-2.5]) {
    difference() {
        // socket layer
        translate([-width,0,.71+1]){
            minkowski() {
            cube([width, height, 3-1]);
                   sphere(r=1);
                }
        }
        // Screw pass-through clearance for the socket layer
        mounting_pattern(3.2, -5, 10);

        for (k = keys) place_key(k) {
            translate([0,0,1.4/2]){
                // socket holder
                socket_holder();
            }
            // Stabilizer holes (PCB-mount Cherry compatible): 2 holes per
            // side (4 total) — round wire holes in front, socket pockets behind
            if (key_stab(k) > 0) stab_pcb_holes(key_stab(k));
        }
    }
}


//  Base
translate([0,0,-2.5]) {
     difference()  { 
     union() {
        difference()  {
           
                translate([-width,0,-10]){
                    minkowski() {
                        cube([width, height, 10-1]);
                        sphere(r=1);
                    }
                }
                // inner   
            translate([-width+4,4,-9]){
                cube([width-8, height-8, 9.2]);
            }
            
            // Port cutouts (panel mount, bottom cover layer)
            for (p = ports) {
                rotate(a=[90,0,0]) { 
                    x = port_x(p) * PITCH;
                    
                    // USB-C cable hole (8.3 × 3.35mm)
                    translate([x*-1, -4.1, -3]) {
                        minkowski() {
                            cube([11.4, 8.3, 10], center=true);
                            sphere(r=1);
                        }

                    }
                    
                    // 2 mounting holes (3.2mm, 4mm offset from port center)
                    translate([(x*-1) - (17/2), -4.1, -6]) { cylinder(h=10, d=3.2, $fn=50); }
                    translate([(x*-1) + (17/2), -4.1, -6]) { cylinder(h=10, d=3.2, $fn=50); }
                }
            }
        
            
        } // difference
        // Stems under each mounting hole (KEPT — add to base shape)
        mounting_pattern(7, -10.1, 10);
    }// union
        // Screw pass-through clearance through the stems
        mounting_pattern(3.2, -13, 15);
    }// difference
        

        
    } // translate

    for (k = keys) place_key(k) {
        // switch peg
        translate([0, 3, -13]) {
            cylinder(r=3,h=10);
        }
    }
    



