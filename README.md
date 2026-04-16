# 🐢 ROS2 Turtlesim Run & Chase Project

## 📌 Description
This project demonstrates a simple "Run & Chase" system using ROS2 and turtlesim.

- Turtle1 acts as the target (runner)
- Turtle2 acts as the chaser
- Turtle2 follows Turtle1 using real-time position data

## 🧠 Concepts Used
- ROS2 Nodes
- Publishers & Subscribers
- Topics (`/pose`, `/cmd_vel`)
- Feedback Control System (P-controller)

## 🚀 How to Run

### 1. Start turtlesim
ros2 run turtlesim turtlesim_node

### 2. Spawn second turtle
ros2 service call /spawn turtlesim/srv/Spawn "{x: 2.0, y: 2.0, theta: 0.0, name: 'turtle2'}"

### 3. Run chaser
python3 chaser.py

## 🎯 Output
Turtle2 automatically chases Turtle1 in real-time.

## 📁 Files
- chaser.py → main control logic
