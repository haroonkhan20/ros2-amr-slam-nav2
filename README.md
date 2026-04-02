# haroon-bot — ROS2 AMR with SLAM & Autonomous Navigation

A custom differential drive Autonomous Mobile Robot built in ROS2 Humble.
Simulated in Gazebo with 2D LiDAR-based SLAM mapping and Nav2 autonomous navigation.

![Nav2 Active — costmap and path planning in RViz](docs/nav2_active.png)

---

## What this does

- Custom URDF robot model with accurate inertial, collision, and visual properties
- 360° LiDAR simulation in Gazebo (10 Hz, 0.1–10 m range)
- 2D SLAM mapping using SLAM Toolbox (online async mode)
- Autonomous navigation using Nav2 — global costmap, DWB local planner, inflation layers
- Full TF2 frame tree: map → odom → base_link → lidar_link
- Differential drive odometry via libgazebo_ros_diff_drive plugin

---

## Demo

| SLAM Map (RViz) | Nav2 Active — Costmap + Path Planning |
|---|---|
| ![SLAM map](docs/slam_map.png) | ![Nav2 costmap](docs/nav2_active.png) |

Gazebo simulation running at ~38 FPS, Real Time Factor ~0.99.
Nav2 Navigation: active · Localization: active — autonomous goal-following with zero collisions.

---

## Package structure

```
ros2_ws/src/
├── haroon_bot_description/     # Robot URDF, SLAM config, launch files
│   ├── urdf/haroon_bot.urdf    # Full robot model — base, wheels, LiDAR + Gazebo plugins
│   ├── config/slam.yaml        # SLAM Toolbox parameters
│   └── launch/
│       └── display.launch.py  # Launch robot_state_publisher + RViz
├── robot_py/                   # ROS2 Python node — robot status publisher
│   └── robot_py/robot_node.py
└── vision_py/                  # ROS2 Python node — OpenCV camera publisher
    └── vision_py/camera_node.py
```

---

## How to run

### Prerequisites
- ROS2 Humble
- Gazebo Classic
- `slam_toolbox`, `nav2_bringup`, `turtlebot3_gazebo`

```bash
# Install dependencies
sudo apt install ros-humble-slam-toolbox ros-humble-nav2-bringup ros-humble-turtlebot3-gazebo
```

### Build
```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
```

### Terminal 1 — Launch Gazebo with TurtleBot3 world + your robot
```bash
export TURTLEBOT3_MODEL=waffle
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

### Terminal 2 — Launch SLAM Toolbox
```bash
ros2 launch slam_toolbox online_async_launch.py \
  params_file:=~/ros2_ws/src/haroon_bot_description/config/slam.yaml \
  use_sim_time:=true
```

### Terminal 3 — Launch Nav2
```bash
ros2 launch nav2_bringup navigation_launch.py use_sim_time:=true
```

### Terminal 4 — Launch RViz
```bash
ros2 launch haroon_bot_description display.launch.py
```

Set a Nav2 goal in RViz using the **Nav2 Goal** button.

---

## Robot specs

| Property | Value |
|---|---|
| Base dimensions | 0.4 × 0.3 × 0.1 m |
| Wheel radius | 0.05 m |
| Wheel separation | 0.3 m |
| LiDAR samples | 360 (full 360°) |
| LiDAR range | 0.1 – 10.0 m |
| SLAM resolution | 0.05 m/cell |

---

## Author

**Mohammed Haroon Khan** — Robotics & Embedded Engineer  
[LinkedIn](https://www.linkedin.com/in/haroon-khan-43031531a) · Bengaluru, India
