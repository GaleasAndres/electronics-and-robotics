# 05.1 — ROS 2 Core Architecture

## Topics to Investigate (In Order)
1. **Computation Graph:** Nodes, Topics (pub/sub), Services (req/resp), Actions (long-running goal + feedback + cancel).
2. **Interfaces & DDS QoS:** `.msg`, `.srv`, `.action` definitions; Reliable vs. Best-Effort QoS (why sensor streams use Best-Effort).
3. **Tooling:** `ros2 topic`, `ros2 node`, `rqt_graph`, `rosbag2` (recording & replaying sensor logs), Python `rclpy` & C++ `rclcpp`, Launch files.
