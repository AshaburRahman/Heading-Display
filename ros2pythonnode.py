import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
import serial
import math

class YawToArduino(Node):
    def __init__(self):
        super().__init__('yaw_to_arduino')

        self.ser = serial.Serial('/dev/ttyUSB0', 115200)

        self.subscription = self.create_subscription(
            Imu,
            '/mavros/imu/data',
            self.callback,
            10
        )

    def callback(self, msg):
        q = msg.orientation

        # Quaternion → yaw
        siny_cosp = 2 * (q.w * q.z + q.x * q.y)
        cosy_cosp = 1 - 2 * (q.y * q.y + q.z * q.z)
        yaw = math.atan2(siny_cosp, cosy_cosp)

        yaw_deg = yaw * 180.0 / 3.14159

        self.ser.write(f"{int(yaw_deg)}\n".encode())

def main(args=None):
    rclpy.init(args=args)
    node = YawToArduino()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()