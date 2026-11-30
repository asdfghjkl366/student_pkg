#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class DemoNode(Node):
    def __init__(self):
        super().__init__('demo_node')
        self.pub = self.create_publisher(String, '/student_pkg/hello', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.count = 0
        self.get_logger().info('demo_node 已启动')

    def timer_callback(self):
        msg = String()
        msg.data = f'学号: 2025302201067, hello #{self.count}'
        self.pub.publish(msg)
        self.get_logger().info(f'发布: {msg.data}')
        self.count += 1


def main(args=None):
    rclpy.init(args=args)
    node = DemoNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
