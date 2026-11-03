from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, RegisterEventHandler
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    pkg = get_package_share_directory('robot_arm_description')
    ros_gz_pkg = get_package_share_directory('ros_gz_sim')
    urdf_path = os.path.join(pkg, 'urdf', 'robot_arm.urdf')
    world_path = os.path.join(pkg, 'worlds', 'robot_arm_world.sdf')

    with open(urdf_path, 'r') as f:
        robot_description = f.read()

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description, 'use_sim_time': True}],
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(ros_gz_pkg, 'launch', 'gz_sim.launch.py')),
        launch_arguments={'gz_args': f'-r -v 3 {world_path}'}.items(),
    )

    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        output='screen',
        arguments=['-name', 'robot_arm', '-topic', '/robot_description', '-x', '0', '-y', '0', '-z', '0.001'],
    )

    joint_state_broadcaster = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster', '--controller-manager', '/controller_manager', '--controller-manager-timeout', '60'],
        output='screen',
    )

    arm_controller = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['arm_controller', '--controller-manager', '/controller_manager', '--controller-manager-timeout', '60'],
        output='screen',
    )

    gripper_controller = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['gripper_controller', '--controller-manager', '/controller_manager', '--controller-manager-timeout', '60'],
        output='screen',
    )

    # Start controllers only after the robot has been spawned into Gazebo.
    start_jsb = RegisterEventHandler(OnProcessExit(target_action=spawn_robot, on_exit=[joint_state_broadcaster]))
    start_arm = RegisterEventHandler(OnProcessExit(target_action=joint_state_broadcaster, on_exit=[arm_controller]))
    start_gripper = RegisterEventHandler(OnProcessExit(target_action=arm_controller, on_exit=[gripper_controller]))

    return LaunchDescription([
        robot_state_publisher,
        gazebo,
        spawn_robot,
        start_jsb,
        start_arm,
        start_gripper,
    ])
