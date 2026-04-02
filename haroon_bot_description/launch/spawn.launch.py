from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
import os

def generate_launch_description():

    urdf_file = os.path.join(
        os.getenv('HOME'),
        'ros2_ws/src/haroon_bot_description/urdf/haroon_bot.urdf'
    )

    return LaunchDescription([

        ExecuteProcess(
            cmd=[
                'gazebo',
                '--verbose',
                '-s',
                'libgazebo_ros_factory.so',
                '/usr/share/gazebo-11/worlds/empty.world'
            ],
            output='screen'
        ),

        Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            arguments=[
                '-entity', 'haroon_bot',
                '-file', urdf_file
            ],
            output='screen'
        )
    ])

