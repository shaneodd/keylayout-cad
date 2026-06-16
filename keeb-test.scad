
module socket_holder() {
cylinder_nubbins = 3.4;
cylinder_nubbins_height = 5;
main_body_width = 11.10;
main_body_height = 6.1;
solder_tab_width = 2.7;
#cylinder(h = cylinder_nubbins_height, d = 4.4, $fn=100);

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
  [290.2, 128.5, 0, 0],  // metadata: width, height, z, rotation
  [19.0, 19.0, 0, 0],
  [57.0, 19.0, 0, 0],
  [76.0, 19.0, 0, 0],
  [95.0, 19.0, 0, 0],
  [114.0, 19.0, 0, 0],
  [142.5, 19.0, 0, 0],
  [161.5, 19.0, 0, 0],
  [180.5, 19.0, 0, 0],
  [199.5, 19.0, 0, 0],
  [228.0, 19.0, 0, 0],
  [247.0, 19.0, 0, 0],
  [266.0, 19.0, 0, 0],
  [285.0, 19.0, 0, 0],
  [19.0, 47.5, 0, 0],
  [38.0, 47.5, 0, 0],
  [57.0, 47.5, 0, 0],
  [76.0, 47.5, 0, 0],
  [95.0, 47.5, 0, 0],
  [114.0, 47.5, 0, 0],
  [133.0, 47.5, 0, 0],
  [152.0, 47.5, 0, 0],
  [171.0, 47.5, 0, 0],
  [190.0, 47.5, 0, 0],
  [209.0, 47.5, 0, 0],
  [228.0, 47.5, 0, 0],
  [247.0, 47.5, 0, 0],
  [285.0, 47.5, 0, 0],
  [28.5, 66.5, 0, 0],
  [47.5, 66.5, 0, 0],
  [66.5, 66.5, 0, 0],
  [85.5, 66.5, 0, 0],
  [104.5, 66.5, 0, 0],
  [123.5, 66.5, 0, 0],
  [142.5, 66.5, 0, 0],
  [161.5, 66.5, 0, 0],
  [180.5, 66.5, 0, 0],
  [199.5, 66.5, 0, 0],
  [218.5, 66.5, 0, 0],
  [237.5, 66.5, 0, 0],
  [256.5, 66.5, 0, 0],
  [285.0, 66.5, 0, 0],
  [33.3, 85.5, 0, 0],
  [52.3, 85.5, 0, 0],
  [71.2, 85.5, 0, 0],
  [90.3, 85.5, 0, 0],
  [109.3, 85.5, 0, 0],
  [128.3, 85.5, 0, 0],
  [147.2, 85.5, 0, 0],
  [166.3, 85.5, 0, 0],
  [185.3, 85.5, 0, 0],
  [204.3, 85.5, 0, 0],
  [223.3, 85.5, 0, 0],
  [242.3, 85.5, 0, 0],
  [285.0, 85.5, 0, 0],
  [42.8, 104.5, 0, 0],
  [61.8, 104.5, 0, 0],
  [80.8, 104.5, 0, 0],
  [99.8, 104.5, 0, 0],
  [118.8, 104.5, 0, 0],
  [137.8, 104.5, 0, 0],
  [156.8, 104.5, 0, 0],
  [175.8, 104.5, 0, 0],
  [194.8, 104.5, 0, 0],
  [213.8, 104.5, 0, 0],
  [232.8, 104.5, 0, 0],
  [285.0, 104.5, 0, 0],
  [23.8, 123.5, 0, 0],
  [47.5, 123.5, 0, 0],
  [71.2, 123.5, 0, 0],
  [190.0, 123.5, 0, 0],
  [213.8, 123.5, 0, 0],
  [237.6, 123.5, 0, 0],
  [261.4, 123.5, 0, 0],
  [285.2, 123.5, 0, 0]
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
     
        
        translate([-width-6,6,3.7]){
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
        /*translate([-350,-20,.7]){
            cube([width, height, 3]);
        }*/
      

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
        /*translate([-350,-20,-4.3]){
            cube([width, height, 5]);
        }
        // inner   
        translate([-346,-16,-4.2]){
            cube([width-8, height-8, 5]);
        }*/
        
        

        /*for (a = [ 0 : len(data) - 1 ]) 
        {
              point=data[a];
              translate([point[0]*-1,point[1],0])
              {
                
                    translate([0,0,1.4/2]){
                            //rotate([0,0,point[2]]){
                                //cube([14.1, 14.1, 1.7],true);
                            //}
                           
                            
                        // switch peg
                        cylinder(r=1.4,h=10);
                        // socket holder
                        socket_holder();
                    }
                }
          }*/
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