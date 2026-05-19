#!/usr/bin/env python
import rospy
from geometry_msgs.msg import Twist

class MovementMachine:
    def __init__(self):
        # Inicialización de ROS
        rospy.init_node('robot_mover', anonymous=True)
        self.speed_publisher = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
        
        # Estados posibles
        self.STATES = ["line", "circle", "square"]
        self.current_state = "line"
        
        # Configuración de movimientos
        self.movement_config = {
            "line": {"linear": 1.0, "angular": 0.0, "duration": 2.0, "next_state": "circle"},
            "circle": {"linear": 1.0, "angular": 0.5, "duration": 4.0, "next_state": "square"},
            "square": {"linear": 1.0, "angular": 0.4, "duration": 8.0, "next_state": "line"}
        }
        
        # Tasa de publicación
        self.rate = rospy.Rate(10)
        
    def get_state(self) -> str:
        return self.current_state
        
    def execute_movement(self):
        while not rospy.is_shutdown():
            config = self.movement_config[self.current_state]
            twist = Twist()
            
            # Configurar movimiento según el estado actual
            twist.linear.x = config["linear"]
            twist.angular.z = config["angular"]
            
            # Publicar comandos durante el tiempo especificado
            start_time = rospy.get_time()
            rospy.loginfo(f"Estado actual: {self.current_state}")
            
            while (rospy.get_time() - start_time) < config["duration"]:
                self.speed_publisher.publish(twist)
                self.rate.sleep()
            
            # Transición al siguiente estado
            self.current_state = config["next_state"]
            
            # Pequeña pausa entre movimientos
            rospy.sleep(0.5)

if __name__ == '__main__':
    try:
        robot = MovementMachine()
        robot.execute_movement()
    except rospy.ROSInterruptException:
        rospy.loginfo("Nodo detenido")