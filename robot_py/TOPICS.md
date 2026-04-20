# ROS2 Topics

| Topic | Type | Rate | Description |
|---|---|---|---|
| /robot_status | std_msgs/String | 1 Hz | Robot heartbeat + uptime |
| /scan | sensor_msgs/LaserScan | 10 Hz | LiDAR data |
| /odom | nav_msgs/Odometry | 30 Hz | Wheel odometry |
| /cmd_vel | geometry_msgs/Twist | - | Velocity commands |
| /map | nav_msgs/OccupancyGrid | 1 Hz | SLAM map |
