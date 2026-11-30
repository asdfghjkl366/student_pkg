cmake_minimum_required(VERSION 3.8)
project(student_pkg)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/Multiply.srv"
)

install(PROGRAMS
  student_pkg/demo_node.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME demo_node
)

install(PROGRAMS
  student_pkg/minimal_node.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME minimal_node
)

install(PROGRAMS
  student_pkg/multiply_server.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME multiply_server
)

install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
  OPTIONAL
)

install(DIRECTORY urdf
  DESTINATION share/${PROJECT_NAME}
)

ament_export_dependencies(rosidl_default_runtime)

ament_package()
