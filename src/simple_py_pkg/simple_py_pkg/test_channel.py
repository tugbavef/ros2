#!/usr/bin/env python3
import rclpy
from rclpy.node import Node 
from example_interfaces.msg import String


class TestChannelNode(Node):
    def __init__(self):
        super().__init__("test_channel_node")

        self.greeting_ = "İyi günler sayın izleyiciler :)"
        self.publisher_= self.create_publisher(String, "test_channel", 10)
        self.timer_=self.create_timer(0.5, self.publish_channel)
        self.get_logger().info("Test Channel yayınlanıyor !")

    def publish_channel(self):    
        msg=String()
        msg.data= str(self.greeting_) + "\nTest Channel'a Hoşgeldiniz!"
        self.publisher_.publish(msg)
        
def main(args=None):
    rclpy.init(args=args)
    node = TestChannelNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()