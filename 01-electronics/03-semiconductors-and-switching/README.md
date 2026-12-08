# 01.3 — Semiconductors & Switching

## Topics to Investigate (In Order)
1. **PN Junction & Diodes:**
   - Forward voltage drop ($V_f \approx 0.7\text{ V}$ silicon, $\approx 0.3\text{ V}$ Schottky, $\approx 1.8\text{–}3.3\text{ V}$ LEDs).
   - **Flyback / Freewheeling Diodes:** Placing a reverse-biased diode across inductive loads (motors, solenoids) to give inductive current a safe recirculation path.
   - Zener diodes & ESD clamping.
2. **Bipolar Junction Transistors (BJTs):**
   - Current-controlled device: $I_C = \beta I_B$ (saturation vs. active region).
   - Low-side NPN switch with base resistor calculation.
3. **MOSFETs (The Workhorse of Modern Robotics):**
   - Voltage-controlled switch ($V_{GS}$ vs. $V_{\text{th}}$).
   - **Logic-level N-channel MOSFETs** (e.g., IRLZ44N, AO3400): why $R_{DS(\text{on})}$ matters for heat ($P = I^2 R_{DS(\text{on})}$).
   - Gate resistor ($100\ \Omega$ to limit ringing/inrush) and gate pull-down resistor ($10\text{ k}\Omega$ so the motor doesn't turn on while the MCU is booting).
4. **PWM (Pulse-Width Modulation):**
   - Controlling average power to a motor or LED using a switching MOSFET: $V_{\text{avg}} = D \cdot V_{\text{supply}}$ where $D \in [0, 1]$ is duty cycle.

## Practice Lab Idea (Falstad + Python)
- Build a **MOSFET Low-Side Motor Switch** in Falstad with a $3.3\text{ V}$ logic pulse, $10\text{ k}\Omega$ gate pull-down, inductive motor load, and a flyback diode. Toggle the flyback diode off in simulation to observe the voltage spike!
