#!/usr/bin/env python3

import rclpy
from rclpy.node import Node 
from example_interfaces.msg import String


class TestControllerNode(Node):
    def __init__(self):
        super().__init__("test_controller_node") #2
        self.subscriber_=self.create_subscription(String, "test_channel", self.callback, 10)
        self.get_logger().info("Test Controller'a abone olundu")

    def callback(self,msg):
        self.get_logger().info(msg.data)

def main(args=None):
    rclpy.init(args=args)
    node = TestControllerNode() #3
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
