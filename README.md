# ROS 2 Autonomous Mobile Robot (AMR) Navigation & Task Autonomy

This repository contains a fully autonomous navigation and warehouse-delivery scenario developed using **ROS 2 Humble**, **Nav2**, and **Gazebo** for a differential drive mobile robot platform (TurtleBot3 Waffle Pi).

## 🚀 Key Features
* **Graph-Based SLAM:** Mapped a 30m² micro-office environment using `slam_toolbox` and Google's `CeresSolver` with optimized linear speed ($0.12\text{ m/s}$) to minimize odometry drift.
* **Parameter Optimization (Tuning):** Tweaked Nav2 parameters for high agility:
    * Reduced `inflation_radius` from 0.55m to 0.30m for tight obstacle avoidance.
    * Increased `cost_scaling_factor` to 8.0 for maintaining speed near walls.
    * Adjusted `xy_goal_tolerance` to 0.12m to eliminate post-arrival oscillation.
* **Task Autonomy & Scripting:** Implemented Python scripts using the `Nav2 Simple Commander API`:
    * `otonom_gorev.py`: Sequential industrial AGV mission (Go to Point A -> Wait for loading -> Go to Point B).
    * `otonom_dinamik.py`: Dynamic runtime coordinate input via terminal.
* **Dynamic Obstacle Avoidance:** Real-time Local Costmap updates using Lidar sensor streams to bypass unexpected runtime obstacles.

## 🛠️ Tech Stack
* **OS:** Ubuntu 22.04 LTS
* **Framework:** ROS 2 Humble
* **Simulation:** Gazebo 11
* **Navigation:** Nav2 (Navigation 2)
* **Language:** Python 3, C++

## 🔧 Installation & Usage
1. Clone the repository into your ROS 2 workspace.
2. Launch Gazebo environment.
3. Launch Robot State Publisher and Nav2 stack.
4. Run scripts: `python3 otonom_gorev.py`
