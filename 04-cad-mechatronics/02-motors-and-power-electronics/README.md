# 04.2 — Motors & Power Electronics

## Topics to Investigate (In Order)
1. **Actuator Physics & Selection:**
   - **Brushed DC Motors:** Torque $\propto I$, Speed $\propto V$, stall current, gearboxes.
   - **Stepper Motors (NEMA 17):** Open-loop precision, microstepping, TMC2209 drivers.
   - **Servos & BLDCs:** Internal closed-loop potentiometer vs. FOC (Field-Oriented Control) brushless motors.
2. **H-Bridges & Motor Drivers:**
   - How 4 MOSFETs reverse current direction; shoot-through prevention (dead time).
   - Why L298N is obsolete (high $V_{\text{drop}}$) vs. modern MOSFET drivers (DRV8833, TB6612FNG, BTS7960).
3. **Dual Power Rails & Grounding:**
   - Separating noisy $V_{\text{motor}}$ ($7.4\text{–}24\text{ V}$) from clean $V_{\text{logic}}$ ($3.3\text{ V} / 5\text{ V}$) via buck converters, common ground star topology, and $100\ \mu\text{F}$ bulk capacitors.
