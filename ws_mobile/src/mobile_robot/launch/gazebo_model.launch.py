"""Launch the differential-drive robot in Gazebo Sim."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    """Start Gazebo, spawn the robot, and bridge its ROS topics."""
    package_name = 'mobile_robot'
    package_share = get_package_share_directory(package_name)
    ros_gz_sim_share = get_package_share_directory('ros_gz_sim')

    robot_xacro = os.path.join(package_share, 'model', 'robot_xacro')
    default_world = os.path.join(package_share, 'worlds', 'empty.sdf')
    bridge_config = os.path.join(
        package_share,
        'parameters',
        'bridge_parameters.yaml',
    )
    gazebo_launch = os.path.join(
        ros_gz_sim_share,
        'launch',
        'gz_sim.launch.py',
    )

    world = LaunchConfiguration('world')
    use_sim_time = LaunchConfiguration('use_sim_time')
    spawn_x = LaunchConfiguration('x')
    spawn_y = LaunchConfiguration('y')
    spawn_z = LaunchConfiguration('z')
    spawn_yaw = LaunchConfiguration('yaw')

    robot_description = ParameterValue(
        Command(['xacro ', robot_xacro]),
        value_type=str,
    )

    declare_world = DeclareLaunchArgument(
        'world',
        default_value=default_world,
        description='Gazebo world filename or absolute path',
    )
    declare_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use the Gazebo simulation clock',
    )
    declare_x = DeclareLaunchArgument(
        'x',
        default_value='0.0',
        description='Robot spawn position on the x-axis',
    )
    declare_y = DeclareLaunchArgument(
        'y',
        default_value='0.0',
        description='Robot spawn position on the y-axis',
    )
    declare_z = DeclareLaunchArgument(
        'z',
        default_value='0.05',
        description='Robot spawn height',
    )
    declare_yaw = DeclareLaunchArgument(
        'yaw',
        default_value='0.0',
        description='Robot spawn yaw angle in radians',
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(gazebo_launch),
        launch_arguments={
            'gz_args': ['-r -v 3 ', world],
            'on_exit_shutdown': 'true',
        }.items(),
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[
            {
                'robot_description': robot_description,
                'use_sim_time': ParameterValue(use_sim_time, value_type=bool),
            }
        ],
    )

    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        name='spawn_differential_drive_robot',
        output='screen',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'differential_drive_robot',
            '-allow_renaming', 'false',
            '-x', spawn_x,
            '-y', spawn_y,
            '-z', spawn_z,
            '-Y', spawn_yaw,
        ],
    )

    topic_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='ros_gz_bridge',
        output='screen',
        parameters=[
            {'config_file': bridge_config},
            {'use_sim_time': ParameterValue(use_sim_time, value_type=bool)},
        ],
    )

    return LaunchDescription([
        declare_world,
        declare_use_sim_time,
        declare_x,
        declare_y,
        declare_z,
        declare_yaw,
        gazebo,
        robot_state_publisher,
        spawn_robot,
        topic_bridge,
    ])
