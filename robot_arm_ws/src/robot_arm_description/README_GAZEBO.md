# Robot arm Gazebo (ROS 2 Jazzy / Gazebo Harmonic)

This package keeps the validated RViz model and adds a Gazebo Sim + ros2_control setup.

## Install runtime dependencies

```bash
sudo apt update
sudo apt install ros-jazzy-ros-gz ros-jazzy-gz-ros2-control ros-jazzy-ros2-control ros-jazzy-ros2-controllers
```

## Build

```bash
cd ~/robot_arm_ws
rm -rf build install log
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
```

## Launch Gazebo

```bash
ros2 launch robot_arm_description gazebo.launch.py
```

## Verify controllers

```bash
ros2 control list_controllers
```

Expected active controllers:
- joint_state_broadcaster
- arm_controller
- gripper_controller

## Small first arm motion test

In a second sourced terminal:

```bash
ros2 action send_goal /arm_controller/follow_joint_trajectory control_msgs/action/FollowJointTrajectory "{trajectory: {joint_names: [shoulder_joint, upper_arm_joint, forearm_joint, wrist_pitch_joint, wrist_roll_joint], points: [{positions: [0.2, 0.0, 0.0, 0.0, 0.0], time_from_start: {sec: 3}}]}}"
```

## Gripper gear test

```bash
ros2 topic pub --once /gripper_controller/commands std_msgs/msg/Float64MultiArray "{data: [0.3]}"
```

The right gear is the commanded joint; the left gear follows through the URDF mimic relationship.
