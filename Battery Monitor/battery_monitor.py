import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class BatteryMonitor(Node):

    def __init__(self):
        super().__init__('battery_monitor')

        self.subscription = self.create_subscription(
            Int32,
            '/battery_level',
            self.battery_callback,
            10
        )

    def battery_callback(self, msg):

        battery = msg.data

        if battery > 20:
            self.get_logger().info(
                f'Battery OK: {battery}%'
            )
        else:
            self.get_logger().warn(
                f'LOW BATTERY: {battery}%'
            )


def main(args=None):
    rclpy.init(args=args)

    node = BatteryMonitor()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()