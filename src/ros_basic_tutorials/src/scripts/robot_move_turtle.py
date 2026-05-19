#!/usr/bin/env python

#subscriber for the topic that will show the location of the robot
#publisher to the topic that will make the robot move

#What is the topic of the position
#what is the topic that make the robot move
#what is the content of the msg

import rospy
#from std_msgs.msg import String
from geometry_msgs.msg import Twist

def move():
    rospy.init_node('robot_mover',anonymous=True)
    speed_publisher = rospy.Publisher('/turtle1/cmd_vel',Twist,queue_size=10)
    rate = rospy.Rate(10)

    twist = Twist()
    twist.linear.x = 1.0
    twist.angular.z = 0.5

    rospy.loginfo("Moviendo el robot...")
    
    while not rospy.is_shutdown():
        speed_publisher.publish(twist)
        rate.sleep()
        
       

if __name__ == '__main__':
    try:
        move()
    except rospy.ROSInterruptException:
        pass
