sudo apt install ros-humble-turtlebot3-description



## documentation
### ros official
https://docs.ros.org/en/humble/Tutorials/Intermediate/URDF/URDF-Main.html




## run


ros2 launch bim_viz show_bim_and_robot.launch.py tb3_model:=burger building_scale:=0.001


xacro ~/xiontech/BIM_ws/ros2_bim_vis/ros_ws/install/bim_viz/share/bim_viz/urdf/building.urdf.xacro \
      scale:=0.001 \
  > /tmp/building.urdf

  xacro ~/xiontech/BIM_ws/ros2_bim_vis/ros_ws/install/bim_viz/share/bim_viz/urdf/building.urdf.xacro scale:=0.001 > /tmp/building.urdf
xacro ~/xiontech/BIM_ws/ros2_bim_vis/ros_ws/install/bim_viz/share/bim_viz/urdf/building.urdf.xacro > /tmp/building.urdf
ls /opt/ros/humble/share/turtlebot3_description/urdf/turtlebot3_burger.urdf.xacro
ls /opt/ros/humble/share/turtlebot3_description/urdf/


ros2 launch bim_viz show_bim_and_robot.launch.py tb3_model:=burger building_scale:=0.001


ros2 launch bim_viz robot_only.launch.py
ros2 launch bim_viz robot_only_no_rviz.launch.py

source /opt/ros/humble/setup.bash
ros2 run tf2_ros static_transform_publisher \
  --x 0 --y 0 --z 0 --qx 0 --qy 0 --qz 0 --qw 1 \
  --frame-id map --child-frame-id base_footprint

source /opt/ros/humble/setup.bash
URDF=/opt/ros/humble/share/turtlebot3_description/urdf/turtlebot3_burger.urdf
ros2 run robot_state_publisher robot_state_publisher \
  --ros-args -p robot_description:="$(sed 's/\${namespace}//g' "$URDF")"

source /opt/ros/humble/setup.bash
# If your 3D view freezes, prepend:  LIBGL_ALWAYS_SOFTWARE=1
rviz2 --ros-args -p robot_description:="$(sed 's/\${namespace}//g' /opt/ros/humble/share/turtlebot3_description/urdf/turtlebot3_burger.urdf)"

pkill -f rviz2; pkill -f robot_state_publisher; pkill -f static_transform_publisher || true

rm -rf ~/.rviz2

chmod +x src/bim_viz/scripts/bim_and_robot_markers.py
ros2 pkg executables bim_viz