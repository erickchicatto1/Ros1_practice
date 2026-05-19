#!/usr/bin/env python
import rospy
from ros_basic_tutorials.msg import MyMessage
from std_msgs.msg import Header

def publisher():
    pub = rospy.Publisher('my_topic',MyMessage,queue_size=10)
    rospy.init_node('message_publisher',anonymous=True)
    rate = rospy.Rate(10)

    msg = MyMessage()
    msg.header = Header()
    msg.header.stamp = rospy.Time.now()
    msg.message_content = "Hello ROS"
    msg.id = 42
    msg.value = 3.14
    msg.data_array = [1.1,2.2,3.3]

    while not rospy.is_shutdown():
        pub.publish(msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        publisher()
    except rospy.ROSInterruptException:
        pass





