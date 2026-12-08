# Hardware Inventory & Toolchain

## Physical Hardware Owned
| Item | Model / Specs | Status | Notes |
| :--- | :--- | :--- | :--- |
| **3D Printer** | Bambu Lab A1 Mini | Active | Used for enclosures, brackets, gears, and mechanical prototypes (`04-cad-mechatronics`). |
| **Multimeter** | — | Not yet acquired | Recommended first hardware purchase when transitioning out of pure simulation. |
| **Microcontrollers** | — | Not yet acquired | Practicing in Wokwi + PlatformIO first (ESP32 / RP2040). |

## Software & Simulation Environment (Arch Linux)
- **OS / Editor:** Arch Linux, VS Code, Terminal, Git
- **Python Environment:** `/home/agcypher/.venv/cad/bin/python3`
  - Installed & verified: `schemdraw` (0.23), `numpy` (2.5.4), `matplotlib` (3.11.2), `skidl`, `gerbonara`, `build123d`
- **Circuit Simulators:**
  - Falstad Circuit Simulator (interactive visual circuit intuition)
  - `ngspice` / KiCad (optional SPICE & PCB layout)
- **Embedded Simulators & Build Tools:**
  - Wokwi (VS Code extension & web simulator for ESP32 / RP2040 / Arduino + Wi-Fi/MQTT)
  - PlatformIO (VS Code extension for embedded C++ / MicroPython)
- **Robotics & Physical AI (for Modules 05–06):**
  - ROS 2 + Gazebo, MuJoCo / PyBullet / LeRobot
