import math
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory
import serial


class SerialBridge(Node):
    def __init__(self):
        super().__init__('serial_bridge')
        self.declare_parameter('port', '/dev/ttyACM0')
        self.declare_parameter('baud', 115200)
        self.declare_parameter('joints', ['joint1', 'joint2'])
        port = self.get_parameter('port').value
        baud = self.get_parameter('baud').value
        self.joints = list(self.get_parameter('joints').value)
        self.ser = serial.Serial(port, baud, timeout=0.1)
        self.get_logger().info(f'Opened {port} @ {baud}')
        self.create_subscription(
            JointTrajectory, '/arm_controller/joint_trajectory', self.cb, 10)

    def cb(self, msg):
        if not msg.points:
            return
        pos = dict(zip(msg.joint_names, msg.points[-1].positions))
        angles = []
        for j in self.joints:
            rad = pos.get(j, 0.0)
            deg = 90.0 + math.degrees(rad)
            angles.append(int(max(0, min(180, round(deg)))))
        line = 'S,' + ','.join(str(a) for a in angles) + '\n'
        self.ser.write(line.encode())
        self.get_logger().info(f'Sent: {line.strip()}')


def main():
    rclpy.init()
    node = SerialBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.ser.close()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
