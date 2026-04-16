import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math

class Chaser(Node):
    def __init__(self):
        super().__init__('chaser')

        self.pose_turtle1 = None
        self.pose_turtle2 = None

        self.create_subscription(Pose, '/turtle1/pose', self.update_t1, 10)
        self.create_subscription(Pose, '/turtle2/pose', self.update_t2, 10)

        self.publisher = self.create_publisher(Twist, '/turtle2/cmd_vel', 10)

        self.timer = self.create_timer(0.1, self.chase)

    def update_t1(self, msg):
        self.pose_turtle1 = msg

    def update_t2(self, msg):
        self.pose_turtle2 = msg

    def chase(self):
        if self.pose_turtle1 is None or self.pose_turtle2 is None:
            return

        dx = self.pose_turtle1.x - self.pose_turtle2.x
        dy = self.pose_turtle1.y - self.pose_turtle2.y

        distance = math.sqrt(dx**2 + dy**2)
        angle = math.atan2(dy, dx)

        error_angle = angle - self.pose_turtle2.theta
        error_angle = math.atan2(math.sin(error_angle), math.cos(error_angle))

        msg = Twist()
        msg.linear.x = min(1.0, 0.8 * distance)
        msg.angular.z = 2.0 * error_angle

        self.publisher.publish(msg)

def main():
    rclpy.init()
    node = Chaser()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
