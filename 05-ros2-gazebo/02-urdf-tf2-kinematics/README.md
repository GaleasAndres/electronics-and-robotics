# 05.2 — URDF, TF2 & Kinematics

## Topics to Investigate (In Order)
1. **Coordinate Frames & Rigid Body Math:**
   - Homogeneous transformation matrices $T \in SE(3)$, rotation matrices $R \in SO(3)$, Euler angles (gimbal lock) vs. Quaternions.
2. **URDF / Xacro:**
   - Defining links (visual, collision, inertia tensor) and joints (revolute, continuous, prismatic, fixed).
3. **TF2 & Kinematics:**
   - Broadcasting and listening to transform trees (`base_link` $\to$ `lidar_link`, `odom` $\to$ `base_link`).
   - Differential-drive kinematics ($v, \omega \leftrightarrow v_L, v_R$) and 2-DOF/6-DOF arm Forward & Inverse Kinematics (Jacobian).
