# robot_arm_description (ROS 2 Jazzy)

This package is a ROS 2 conversion of the SolidWorks URDF export.

## First test in RViz

On Ubuntu 24.04 with ROS 2 Jazzy installed:

```bash
mkdir -p ~/robot_arm_ws/src
cd ~/robot_arm_ws/src
# Copy this robot_arm_description folder here.

cd ~/robot_arm_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
ros2 launch robot_arm_description display.launch.py
```

In RViz:
1. Set **Fixed Frame** to `base_link`.
2. Click **Add** -> **RobotModel**.
3. Set the RobotModel description source/topic to `/robot_description` if it is not selected automatically.
4. Use the Joint State Publisher GUI sliders to move the joints.

## Important notes

- The SolidWorks-generated URDF itself is retained except for the robot/package mesh path rename.
- Joint limits and effort/velocity values should later be replaced with measured/design values for the real hardware.
- The two gear joints are currently independent. Do not add a mimic relationship until their correct open/close directions and zero positions are verified in RViz.
- Gazebo/ros2_control is intentionally not included yet. Validate the model in RViz first.
