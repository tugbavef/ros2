#!/usr/bin/env python3
import rclpy
from rclpy.node import Node


class FirstNode(Node):
    def __init__(self):
        super().__init__("first_test_node")
        self.counter_ = 0
        self.timer = self.create_timer(0.5, self.timer_callback)

    def timer_callback(self):
        self.counter_ += 1
        self.get_logger().info(f"Timer callback invoked {self.counter_} times")


def main(args=None):
    rclpy.init(args=args)
    node = FirstNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
    