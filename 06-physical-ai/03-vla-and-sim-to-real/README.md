# 06.3 — Vision-Language-Action (VLA) & Sim-to-Real

## Topics to Investigate (In Order)
1. **Connecting LLMs/VLMs to Physical Control:**
   - Hierarchical (VLM planner $\to$ low-level skill/ROS 2 controller) vs. End-to-End **VLA** models (e.g., OpenVLA, $\pi_0$, SmolVLA: camera images + language prompt $\to$ continuous robot actions).
2. **The Sim-to-Real Gap:**
   - Why policies trained in clean simulation fail on real hardware (unmodeled friction, motor backlash, latency, lighting).
   - **Domain Randomization:** Randomizing mass, friction, damping, sensor noise, and latency during training.
   - **System Identification:** Measuring your real 3D-printed robot's motor/inertia parameters and feeding them back into simulation.
