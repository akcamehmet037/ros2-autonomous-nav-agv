import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    # Paket yolunu ve dosyaları tanımla
    package_name = 'robot_projesi'
    urdf_file = os.path.join(get_package_share_directory(package_name), 'urdf', 'robot.urdf')
    world_file = os.path.expanduser('~/oda_test.world') # Dün kaydettiğin oda dosyası

    # 1. Gazebo'yu dünyayla birlikte başlat
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('gazebo_ros'), 'launch', 'gazebo.launch.py')]),
            launch_arguments={'world': world_file}.items()
    )

    # 2. Robotu Gazebo'ya "Spawn" et (Işınla)
    spawn_entity = Node(package='gazebo_ros', executable='spawn_entity.py',
                        arguments=['-topic', 'robot_description',
                                   '-entity', 'benim_robotum'],
                        output='screen')

    # 3. Robot State Publisher (Robotun iskeletini ROS'a yayınlar)
    node_robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': open(urdf_file).read()}]
    )

    return LaunchDescription([
        gazebo,
        node_robot_state_publisher,
        spawn_entity
    ])
