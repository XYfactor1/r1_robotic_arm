cmake_minimum_required(VERSION 3.5)
project(r1_robotic_arm)

# 寻找依赖
find_package(ament_cmake REQUIRED)
find_package(urdf REQUIRED)
find_package(xacro REQUIRED)

# 安装目录规则 (非常重要！)
install(DIRECTORY config launch meshes urdf rviz
  DESTINATION share/${PROJECT_NAME}
)

# 导出依赖
ament_export_dependencies(urdf xacro)

ament_package()