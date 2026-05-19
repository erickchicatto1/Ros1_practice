#!/usr/bin/env python
import rospy
#from std_msgs.msg import String
from geometry_msgs.msg import Twist
import time

class MovementMachine:

    def __init__(self):
        self.state = "line"
        #Flags and counters
        self.LineState = False
        self.CircleState = False
        self.SquareState = False
        self.init=rospy.init_node('robot_mover',anonymous=True)
        self.speed_publisher = rospy.Publisher('/turtle1/cmd_vel',Twist,queue_size=10)
        self.twist = Twist()

    def get_state(self)->str:
        return self.state
        
        
    def move_in_line(self):
        rospy.loginfo("Moving in line")
        
        self.twist.linear.x = 1.0
        self.twist.linear.y = 1.0
        self.twist.angular.z = 0.5
        self.rate = rospy.Rate(10)
        self.state = "line"

        for i in range(0,5):
            self.speed_publisher.publish(self.twist)
            self.rate.sleep()
        self.LineState = True

        if self.LineState == True:
            self.state = "circle"
            
    def move_in_circle(self):
        rospy.loginfo("Moving in circle")

        self.twist.linear.x=1.0
        self.twist.linear.z=0.3
        self.twist.angular.z = 0.5
        self.rate = rospy.Rate(5)
        self.state = "Circle"
        self.MoveCircle = False

        for i in range(0,5):
            self.speed_publisher.publish(self.twist)
            self.rate.sleep()
        self.MoveCircle = True

        if self.MoveCircle== True:
            self.state = "square"
    

    def move_in_square(self):
        rospy.loginfo("Moving in square")
        
        self.twist.linear.x=1.0
        self.twist.linear.z=0.4
        self.twist.angular.z = 0.4
        self.rate = rospy.Rate(3)
        self.state = "square"

        for i in range(0,5):
            self.speed_publisher.publish(self.twist)
            self.rate.sleep()

        self.SquareState = True

        if self.SquareState == True:
            self.state = "Line"



if __name__ == '__main__':

    moveRobot = MovementMachine()
    moveRobot.move_in_line()
   



