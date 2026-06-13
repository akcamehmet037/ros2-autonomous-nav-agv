import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    # Dosya yollarını tanımlayalım
    launch_file_dir = os.path.join(get_package_share_directory('turtlebot3_gazebo'), 'launch')
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')
    
    
    world = os.path.join(
    get_package_share_directory('robot_projesi'),
    'worlds',
    'oda_test.world'
    )   

    return LaunchDescription([
        # 1. Gazebo'yu senin odanla başlat
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(pkg_gazebo_ros, 'launch', 'gazebo.launch.py')
            ),
            launch_arguments={'world': world}.items(),
        ),

        # 2. TurtleBot3'ü (Waffle Pi) odaya ekle
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([launch_file_dir, '/robot_state_publisher.launch.py']),
            launch_arguments={'use_sim_time': 'true'}.items(),
        ),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([launch_file_dir, '/spawn_turtlebot3.launch.py']),
            launch_arguments={
                'x_pos': '0.0',
                'y_pos': '0.0',
                'z_pos': '0.01'
            }.items(),
        ),
    ])
