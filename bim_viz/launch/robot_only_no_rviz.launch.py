from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # TB3 Burger URDF
    tb3_urdf_path = os.path.join(
        get_package_share_directory('turtlebot3_description'),
        'urdf', 'turtlebot3_burger.urdf'
    )
    with open(tb3_urdf_path, 'r') as f:
        tb3_urdf = f.read().replace('${namespace}', '')

    # Publish TB3 TF tree
    rsp = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='tb3_rsp',
        parameters=[{'robot_description': tb3_urdf}],
        output='screen',
    )

    # Static TF so Fixed Frame=map works
    map_to_tb3 = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='map_to_tb3',
        arguments=['--x','0','--y','0','--z','0',
                   '--qx','0','--qy','0','--qz','0','--qw','1',
                   '--frame-id','map','--child-frame-id','base_footprint']
    )

    # Start RViz with default config, pass TB3 under a DIFFERENT param name
    from ament_index_python.packages import get_package_share_directory as gpsd
    default_cfg = os.path.join(gpsd('rviz2'), 'default.rviz')
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', default_cfg],
        parameters=[{'robot_description_tb3': tb3_urdf}],
        output='screen'
    )

    return LaunchDescription([rsp, map_to_tb3, rviz])
