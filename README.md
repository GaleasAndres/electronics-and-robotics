# Electronics, Robotics & Physical AI — Learning Base

A structured, simulation-first engineering repository for going from **zero electronics knowledge** (with a Computer Science background) to **building autonomous, AI-driven physical systems**.

## How This Repository Works
- **Read & Investigate:** Each module and submodule contains a `README.md` with ordered topics, key equations, CS mental models, and investigation prompts.
- **Simulate & Build:** Every submodule pairs theory with runnable **labs** (Python simulations, `schemdraw` schematics, Falstad circuits, Wokwi + PlatformIO firmware, `build123d` 3D prints, ROS 2 / MuJoCo sims).
- **Persistent AI Tutor Memory:** The [`antigravity/`](antigravity/HANDOVER.md) folder tracks progress, reinforcement areas, tools, and hardware inventory across sessions.

## Curriculum Roadmap

| Phase | Folder | Core Focus | Primary Simulators / Tools |
| :--- | :--- | :--- | :--- |
| **01** | [`01-electronics/`](01-electronics/README.md) | DC, RC/RL, Semiconductors, Op-Amps | Falstad, `ngspice`, Python (`schemdraw`, `numpy`, `matplotlib`) |
| **02** | [`02-microcontrollers/`](02-microcontrollers/README.md) | GPIO, Timers, ISRs, ADC/PWM, I2C/SPI/UART, RTOS | VS Code + PlatformIO + **Wokwi** (ESP32, RP2040) |
| **03** | [`03-iot/`](03-iot/README.md) | Wi-Fi, MQTT, REST/WebSockets, OTA, Deep Sleep | Wokwi Virtual Wi-Fi + Local Mosquitto / Docker |
| **04** | [`04-cad-mechatronics/`](04-cad-mechatronics/README.md) | Parametric CAD, Motors, Drivers, PID Control | `build123d` + **Bambu Lab A1 Mini**, Python control sims |
| **05** | [`05-ros2-gazebo/`](05-ros2-gazebo/README.md) | ROS 2, URDF, TF2, Kinematics, SLAM, Nav2 | ROS 2 + Gazebo |
| **06** | [`06-physical-ai/`](06-physical-ai/README.md) | Physics RL, Imitation Learning, VLAs, Sim-to-Real | MuJoCo, LeRobot, PyBullet / Isaac Lab |

## Python Environment
Run all Python labs using the pre-configured CAD/electronics virtual environment:
```bash
/home/agcypher/.venv/cad/bin/python3 <script.py>
```
