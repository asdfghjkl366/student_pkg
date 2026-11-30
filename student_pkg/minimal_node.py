#!/usr/bin/env python3
"""第9题 最小节点：订阅 /turtle1/pose，累计位移，发布到 /student_pkg/turtle_travel"""
import math

import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from std_msgs.msg import Float64


class MinimalNode(Node):
    def __init__(self):
        super().__init__('minimal_node')
        # 参数1：输出缩放；参数2：发布周期
        self.declare_parameter('travel_scale', 1.0)
        self.declare_parameter('publish_period', 1.0)
        self.publish_period = float(self.get_parameter('publish_period').value)

        self.last_x = None
        self.last_y = None
        self.total = 0.0

        # 订阅 turtlesim 的位姿
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_cb, 10)
        # 发布累计位移到新话题
        self.pub = self.create_publisher(Float64, '/student_pkg/turtle_travel', 10)
        # 定时打印/发布
        self.timer = self.create_timer(self.publish_period, self.timer_cb)

        self.get_logger().info('minimal_node 已启动：订阅 /turtle1/pose，发布 /student_pkg/turtle_travel')

    def pose_cb(self, msg):
        if self.last_x is not None:
            dx = msg.x - self.last_x
            dy = msg.y - self.last_y
            self.total += math.hypot(dx, dy)
        self.last_x = msg.x
        self.last_y = msg.y

    def timer_cb(self):
        # 每次定时器都动态读取参数，保证 ros2 param set 立即生效
        scale = float(self.get_parameter('travel_scale').value)
        out = Float64()
        out.data = self.total * scale
        self.pub.publish(out)
        self.get_logger().info(f'累计位移: {out.data:.3f} m (scale={scale})')


def main(args=None):
    rclpy.init(args=args)
    node = MinimalNode()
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
