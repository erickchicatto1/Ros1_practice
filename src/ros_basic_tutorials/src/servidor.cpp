#include "ros/ros.h"
#include "ros_basic_tutorials/sumar.h"  // ¡Atención al nombre del archivo!

// Usa ros_basic_tutorials::Sumar
bool sumar(ros_basic_tutorials::sumar::Request &req, ros_basic_tutorials::sumar::Response &res) {
    res.suma = req.a + req.b;
    ROS_INFO("Petición: a=%ld, b=%ld", req.a, req.b);
    ROS_INFO("Respuesta: suma=%ld", res.suma);
    return true;
}

int main(int argc, char **argv) {
    ros::init(argc, argv, "servidor_suma");
    ros::NodeHandle nh;

    ros::ServiceServer service = nh.advertiseService("sumar", sumar);
    ROS_INFO("Servicio listo para sumar.");
    ros::spin();

    return 0;
}