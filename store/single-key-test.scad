cylinder_nubbins = 3.4;
cylinder_nubbins_height = 5;
main_body_width = 11.10;
main_body_height = 6.1;
solder_tab_width = 2.7;
module socket_holder() {

cylinder(h = cylinder_nubbins_height, d = 4.4, $fn=100);

    union() {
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
            difference(){
                cube([main_body_width, main_body_height, 1.85]);
                //translate([ 4.9,0]) {
                //    cube([7.4, 1.89, 1.85]);
                //}
                
            }
        }
    }
}

difference()  {
                translate([0,0,1.5]){
                cube([18, 18, 3],true);
                }
              //cylinder(r=1.4,h=10);
              #socket_holder();
            }