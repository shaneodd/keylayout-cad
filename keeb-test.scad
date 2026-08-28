
module socket_holder() {
cylinder_nubbins = 3.4;
cylinder_nubbins_height = 5;
main_body_width = 11.10;
main_body_height = 6.1;
solder_tab_width = 2.7;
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
            //difference(){
                cube([main_body_width, main_body_height, 1.85]);
                //translate([ 4.9,0]) {
                //    cube([7.4, 1.89, 1.85]);
                //}
                
            //}
        }
    }
}


data = [
  [143, 124, 0, 0],  // metadata: width, height, z, rotation
  [9.5, 9.5, 0, 0],
  [47.5, 9.5, 0, 0],
  [66.5, 9.5, 0, 0],
  [85.5, 9.5, 0, 0],
  [104.5, 9.5, 0, 0],
  [133.0, 9.5, 0, 0],
  [9.5, 38.0, 0, 0],
  [28.5, 38.0, 0, 0],
  [47.5, 38.0, 0, 0],
  [66.5, 38.0, 0, 0],
  [85.5, 38.0, 0, 0],
  [104.5, 38.0, 0, 0],
  [123.5, 38.0, 0, 0],
  [14.3, 57.0, 0, 0],
  [38.0, 57.0, 0, 0],
  [57.0, 57.0, 0, 0],
  [76.0, 57.0, 0, 0],
  [95.0, 57.0, 0, 0],
  [114.0, 57.0, 0, 0],
  [16.6, 76.0, 0, 0],
  [42.8, 76.0, 0, 0],
  [61.7, 76.0, 0, 0],
  [80.8, 76.0, 0, 0],
  [99.8, 76.0, 0, 0],
  [118.9, 76.0, 0, 0],
  [21.4, 95.0, 0, 0],
  [52.3, 95.0, 0, 0],
  [71.3, 95.0, 0, 0],
  [90.3, 95.0, 0, 0],
  [109.3, 95.0, 0, 0],
  [128.3, 95.0, 0, 0],
  [11.9, 114.0, 0, 0],
  [35.7, 114.0, 0, 0],
  [59.5, 114.0, 0, 0],
  [130.8, 114.0, 0, 0]
];

// Auto-calculate dimensions from data array (skip metadata at index 0)
x_min = data[1][0]; x_max = data[1][0];
y_min = data[1][1]; y_max = data[1][1];

for (a = [ 1 : len(data) - 1 ]) 
{
      point=data[a];
      if (point[0] < x_min) { x_min = point[0]; }
      if (point[0] > x_max) { x_max = point[0]; }
      if (point[1] < y_min) { y_min = point[1]; }
      if (point[1] > y_max) { y_max = point[1]; }
}

width = data[0][0];
height = data[0][1];

// this is for gettings the holes for attachment in here
//difference()  {
    
    // main key switch 
    difference()  {
     
        // keyswitch plate
        translate([-width,0,3.7]){
            cube([width, height, 5]);
        }
    
        for (a = [ 1 : len(data) - 1 ]) 
        {
              point=data[a];
              rotate(-point[3])
              translate([point[0]*-1,point[1],0])
              {
              translate([0,0,5.7]){
                    cube([16, 16, 4.1],true);
                }
                translate([0,0,8.2]){
                    cube([14, 14, 1.1],true);
                }
      
                }
          }
    }
    
    //  sockets
   difference()  {
        // socket layer
        translate([-width,0,.71]){
            cube([width, height, 3]);
        }
      

        for (a = [ 1 : len(data) - 1 ]) 
        {
              point=data[a];
              rotate(-point[3])
              translate([point[0]*-1,point[1],0])
              {
                
                    translate([0,0,1.4/2]){
                            
                        // switch peg
                        cylinder(r=1.4,h=10);
                        // socket holder
                        socket_holder();
                    }
                }
          }
    }
    
    //  sockets
    difference()  {
        // socket layer
        translate([-width,0,-5]){
            #cube([width, height, 5]);
        }
        // inner   
        translate([-width+4,4,-4.8]){
            cube([width-8, height-8, 5]);
        }
        
 }

for (a = [ 1 : len(data) - 1 ]) 
{
      point=data[a];
      translate([point[0]*-1,point[1],-4.8])
      {
                // switch peg
                cylinder(r=3,h=5);
        }
  }
    


    /*holes = [
    [-2,17],
    [117,17],
    [202,17],
    [285,17],
    [345,17],
    [-2,-50],
    [282,-50],
    [345,-50],
    [-2,-107],
    [95,-107],
    [168,-107],
    [284,-107],
    [345,-107],
    ];
    for (a = [ 0 : len(holes) - 1 ]) 
        {
            point=holes[a];
    translate([point[0],point[1],0]){
    cylinder(h = 10, d = 3.2, $fn=100);
    }
    }*/
//}