from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # Read the installed Burger URDF (Humble ships .urdf, not .xacro)
    tb3_urdf_path = os.path.join(
        get_package_share_directory('turtlebot3_description'),
        'urdf', 'turtlebot3_burger.urdf'
    )
    with open(tb3_urdf_path, 'r') as f:
        tb3_urdf = f.read().replace('${namespace}', '')  # strip literal if present

    # Publishes the TF tree for the robot links at zero joint angles
    tb3_rsp = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='tb3_rsp',
        parameters=[{'robot_description': tb3_urdf}],
        output='screen',
    )

    # Launch RViz with a config that already points to base_link
    rviz_cfg = os.path.join(get_package_share_directory('bim_viz'), 'rviz', 'robot_only.rviz')
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', rviz_cfg],
        # If your GPU/driver makes RViz freeze, uncomment the next line:
        # env={'LIBGL_ALWAYS_SOFTWARE': '1'},
        parameters=[{'robot_description': tb3_urdf}],
        output='screen'
    )

    return LaunchDescription([tb3_rsp, rviz])
