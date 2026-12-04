# ROS 2 Robotic Arm: URDF, Simulation and Hardware Control

## Environment
- Ubuntu 22.04, **ROS 2 Humble**, **Gazebo Fortress** (`ign gazebo`)
- Note: the assignment mentions Jazzy and `gz sim`. Humble pairs with
  Fortress, so `ign_ros2_control` is used instead of `gz_ros2_control`.

## Packages (`src/`)
| Package | Content |
|---|---|
| arm_description | URDF (xacro), RViz launch |
| arm_gazebo | Gazebo launch, ros2_control config |
| arm_control | Trajectory publisher, slider GUI |
| arm_hardware | Serial bridge node |
| firmware | Arduino sketch |

## Dependencies
```bash
sudo apt install ros-humble-xacro ros-humble-joint-state-publisher-gui \
  ros-humble-ros-gz ros-humble-ign-ros2-control ros-humble-ros2-controllers \
  ros-humble-robot-state-publisher ros-humble-controller-manager \
  python3-serial python3-tk
sudo usermod -a -G dialout $USER   # then log out and in
```

## Build
```bash
git clone <repo-link> arm_assignment
cd arm_assignment
source /opt/ros/humble/setup.bash
colcon build --symlink-install
source install/setup.bash
```

## Run
1. RViz only: `ros2 launch arm_description display.launch.py`
2. Gazebo + RViz + controllers:
   ```bash
   export IGN_GAZEBO_SYSTEM_PLUGIN_PATH=$IGN_GAZEBO_SYSTEM_PLUGIN_PATH:/opt/ros/humble/lib
   ros2 launch arm_gazebo sim.launch.py
   ```
3. Publisher: `ros2 run arm_control trajectory_publisher`
4. Slider GUI: `ros2 run arm_control slider_gui`
5. Hardware bridge: `ros2 run arm_hardware serial_bridge`
   (parameters: `port`, `baud`, `joints`)

## Hardware communication
- **Transport:** USB serial, 115200 baud (`/dev/ttyACM0`)
- **Format:** one text line per command: `S,<a1>,<a2>\n`
  (servo angles in degrees, 0 to 180)
- **Conversion:** `servo_deg = 90 + degrees(rad)`, clamped to 0..180
  (0 rad = 90 deg, joint limits are +/-90 deg)
- Only joint1 and joint2 drive real servos. joint3 and joint4 move in
  simulation only.

## Wiring
| Arduino Uno | Connects to |
|---|---|
| D9 | Servo 1 signal (joint1, base rotation) |
| D10 | Servo 2 signal (joint2, arm joint) |
| GND | External supply GND + servo GND (common ground) |
| USB | PC (board power + serial) |

Servo power (+5V) comes from an external 5V adapter (red wires only).

## Firmware
`src/firmware/arm_firmware/arm_firmware.ino`. Upload with the Arduino IDE
(Board: Arduino Uno).
