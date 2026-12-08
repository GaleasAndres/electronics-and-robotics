# 03.2 — Edge Services, WebSockets & OTA

## Topics to Investigate (In Order)
1. **HTTP/REST & WebSockets on Embedded:**
   - Hosting a lightweight async web UI/WebSocket server on an ESP32 for low-latency teleoperation.
2. **Over-The-Air (OTA) Updates:**
   - Dual-partition flash layout (`ota_0`, `ota_1`), rollback on boot failure.
3. **Power Budgeting & Deep Sleep:**
   - Active Wi-Fi ($\sim 150\text{–}250\text{ mA}$) vs. Deep Sleep ($\sim 10\text{–}150\ \mu\text{A}$).
   - Calculating battery life: $T_{\text{hours}} \approx \frac{\text{Capacity (mAh)}}{I_{\text{avg}} \text{ (mA)}}$.

## Practice Lab Idea (Wokwi)
- Build a WebSocket-controlled virtual servo/LED dashboard served from a simulated ESP32.
