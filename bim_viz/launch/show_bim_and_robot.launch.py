from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg = get_package_share_directory('bim_viz')
    rviz_cfg = os.path.join(pkg, 'rviz', 'bim_viz_v1.rviz')

    markers = Node(
        package='bim_viz',
        executable='bim_and_robot_markers.py',
        name='bim_and_robot_markers',
        parameters=[{
            # 'frame_id': 'map',
            # 'mesh_resource': 'package://bim_viz/meshes/building.stl',
            # 'building_scale': 1.0,
            # 'robot_scale': 0.01,
            # 'robot_offset_xyz': [1.0, 0.0, 0.0],  # move small robot to the side
        }],
        output='screen'
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', rviz_cfg],
        output='screen'
    )

    return LaunchDescription([markers, rviz])
