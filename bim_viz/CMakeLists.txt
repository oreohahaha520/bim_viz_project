cmake_minimum_required(VERSION 3.8)
project(bim_viz)

# Required for a resource-only package (launch/urdf/rviz/meshes)
find_package(ament_cmake REQUIRED)

# Install non-code assets so ros2 can find them via ament index
install(DIRECTORY launch urdf rviz meshes
  DESTINATION share/${PROJECT_NAME}
)

# Optional: lint hooks if you want
if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

install(PROGRAMS
  scripts/bim_and_robot_markers.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
