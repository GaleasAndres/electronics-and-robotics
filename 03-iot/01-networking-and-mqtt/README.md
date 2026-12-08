# 03.1 — Networking & MQTT

## Topics to Investigate (In Order)
1. **Embedded Networking Basics:**
   - Wi-Fi state machine (connecting, disconnects, exponential backoff reconnects—never block the control loop!).
   - DHCP, mDNS, static IP, TLS/SSL memory overhead on MCUs.
2. **MQTT Protocol (The Standard for IoT & Light Robotics):**
   - Broker + Topic hierarchy (e.g., `robots/rover1/telemetry/imu`).
   - QoS 0 (fire-and-forget), QoS 1 (at-least-once), QoS 2 (exactly-once).
   - **Retained Messages** & **Last Will and Testament (LWT)** for detecting offline devices.
3. **Serialization:**
   - JSON (`ArduinoJson`) vs. binary/Protobuf/MsgPack for high-rate sensor streams.

## Practice Lab Idea (Wokwi + Local Python)
- Simulate an ESP32 in Wokwi publishing virtual temperature/IMU telemetry to a public or local MQTT broker, and write a Python subscriber on your machine to log & plot it live.
