#include "ros/ros.h"
#include "ros_basic_tutorials/sumar.h"  // ¡Atención al nombre del archivo!

int main(int argc, char **argv) {
    ros::init(argc, argv, "cliente_suma");
    ros::NodeHandle nh;

    // Usa ros_basic_tutorials::Sumar 
    ros::ServiceClient client = nh.serviceClient<ros_basic_tutorials::sumar>("sumar");
    ros_basic_tutorials::sumar srv;  
    srv.request.a = 5;
    srv.request.b = 3;

    if (client.call(srv)) {
        ROS_INFO("Suma: %ld", srv.response.suma);
    } else {
        ROS_ERROR("Error al llamar al servicio.");
    }

    return 0;
}