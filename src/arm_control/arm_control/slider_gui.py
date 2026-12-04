import math
import tkinter as tk
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration

JOINTS = ['joint1', 'joint2', 'joint3', 'joint4']
LIMIT_DEG = 90


class SliderGui(Node):
    def __init__(self):
        super().__init__('slider_gui')
        self.pub = self.create_publisher(
            JointTrajectory, '/arm_controller/joint_trajectory', 10)
        self.root = tk.Tk()
        self.root.title('Arm Sliders')
        self.sliders = []
        for name in JOINTS:
            s = tk.Scale(self.root, from_=-LIMIT_DEG, to=LIMIT_DEG,
                         orient=tk.HORIZONTAL, length=400, label=name + ' (deg)',
                         command=self.on_change)
            s.set(0)
            s.pack()
            self.sliders.append(s)

    def on_change(self, _value):
        msg = JointTrajectory()
        msg.joint_names = JOINTS
        point = JointTrajectoryPoint()
        point.positions = [math.radians(s.get()) for s in self.sliders]
        point.time_from_start = Duration(sec=0, nanosec=300000000)
        msg.points = [point]
        self.pub.publish(msg)

    def run(self):
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0)
            self.root.update_idletasks()
            self.root.update()


def main():
    rclpy.init()
    node = SliderGui()
    try:
        node.run()
    except (KeyboardInterrupt, tk.TclError):
        pass
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
