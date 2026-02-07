from launch.actions import DeclareLaunchArgument
from launch import LaunchDescription    # Launch启动文件的描述类
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import Command, LaunchConfiguration
import launch_ros
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node      # 节点启动的描述类
import os

def generate_launch_description():   # 自动生成launch启动文件的函数
    # 功能包名称 
    package_name = 'r1_robotic_arm'

    #1.Set the path to different files and folders.
    pkg_path = get_package_share_directory(package_name)
    urdf_path = os.path.join(pkg_path,'urdf','r1_robotic_arm.urdf.xacro')
    rviz_path = os.path.join(pkg_path,'rviz','r1_robotic_arm.rviz')
    launch_path = os.path.join(pkg_path, 'launch')
    robot_name_in_urdf = package_name

    #2.Launch configuration variables specific to simulation
    gui = LaunchConfiguration('gui')
    model_urdf = LaunchConfiguration('model_urdf')
    rviz_config = LaunchConfiguration('rviz_config')
    use_robot_state_pub = LaunchConfiguration('use_robot_state_pub')
    use_rviz = LaunchConfiguration('use_rviz')
    use_sim_time = LaunchConfiguration('use_sim_time')

    #3.Declare the launch arguments  
    declare_use_joint_state_publisher_cmd = DeclareLaunchArgument(
      name='gui',
      default_value='True',
      description='Flag to enable joint_state_publisher_gui')

    declare_urdf_path_cmd = DeclareLaunchArgument(
      name='model_urdf', 
      default_value=urdf_path, 
      description='Absolute path to robot urdf file')
 
    declare_rviz_config_file_cmd = DeclareLaunchArgument(
      name='rviz_config',
      default_value=rviz_path,
      description='Full path to the RVIZ config file to use')

    declare_use_robot_state_pub_cmd = DeclareLaunchArgument(
      name='use_robot_state_pub',
      default_value='True',
      description='Whether to start the robot state publisher')
 
    declare_use_rviz_cmd = DeclareLaunchArgument(
      name='use_rviz',
      default_value='True',
      description='Whether to start RVIZ')
 
    declare_use_sim_time_cmd = DeclareLaunchArgument(
      name='use_sim_time',
      default_value='False',
      description='Use simulation (Gazebo) clock if true')

    #4.Specify the actions
    # Publish the joint state values for the non-fixed joints in the URDF file.
    start_joint_state_publisher_cmd = Node(
      condition=UnlessCondition(gui),
      package='joint_state_publisher',
      executable='joint_state_publisher',
      name='joint_state_publisher')

    # A GUI to manipulate the joint state values
    start_joint_state_publisher_gui_node = Node(
      condition=IfCondition(gui),
      package='joint_state_publisher_gui',
      executable='joint_state_publisher_gui',
      name='joint_state_publisher_gui')
 
    # Subscribe to the joint states of the robot, and publish the 3D pose of each link.
    # 首先读取URDF文件内容
    with open(urdf_path, 'r') as file:
        robot_description = file.read()

    start_robot_state_publisher_cmd = Node(
        condition=IfCondition(use_robot_state_pub),
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description}]
    )
    
    # Launch RViz
    start_rviz_cmd = Node(
      condition=IfCondition(use_rviz),
      package='rviz2',
      executable='rviz2',
      name='rviz2',
      output='screen',
      arguments=['-d', rviz_path]
    )

    # Create the launch description and populate
    ld = LaunchDescription()

    # Declare the launch options
    ld.add_action(declare_use_joint_state_publisher_cmd)
    ld.add_action(declare_urdf_path_cmd)
    ld.add_action(declare_rviz_config_file_cmd)
    ld.add_action(declare_use_robot_state_pub_cmd)
    ld.add_action(declare_use_rviz_cmd)
    ld.add_action(declare_use_sim_time_cmd)

    # Add any actions
    ld.add_action(start_joint_state_publisher_cmd)
    ld.add_action(start_joint_state_publisher_gui_node)
    ld.add_action(start_robot_state_publisher_cmd)
    ld.add_action(start_rviz_cmd)

    return ld