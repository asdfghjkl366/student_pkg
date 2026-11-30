#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from student_pkg.srv import Multiply


class MultiplyServer(Node):
    def __init__(self):
        super().__init__('multiply_server')
        self.srv = self.create_service(Multiply, '/student_pkg/multiply', self.handle_multiply)
        self.get_logger().info('multiply_server 已启动，服务名 /student_pkg/multiply')

    def handle_multiply(self, request, response):
        response.result = request.a * request.b
        self.get_logger().info(f'{request.a} x {request.b} = {response.result}')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = MultiplyServer()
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
