#!/usr/bin/env python
import rospy
from std_msgs.msg import String

def callback(data):
    #Esta funcion se ejecuta cada ves que llega un mensaje al topico 'chatter'
    rospy.loginfo(rospy.get_caller_id() + " - Mensaje recibido: %s", data.data)

def listener():
    #Inicializa el nodo , es anonimo para evitar conflictos
    rospy.init_node('listener',anonymous=True)

    #Se suscribe al topico chatter y llama al callback cuando llega el msg
    rospy.Subscriber('chatter',String,callback)

    # Mantiene el nodo activo hasta que se cierre (Ctrl+C)
    rospy.spin()

if __name__ == '__main__':
    try:
        listener()
    except rospy.ROSInterruptException:
        pass
