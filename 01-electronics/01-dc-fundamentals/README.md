# 01.1 — DC Fundamentals

## Topics to Investigate (In Order)
1. **Charge, Current, Voltage, Resistance:**
   - Current $I = \frac{dQ}{dt}$ (Amperes). Think: flow rate.
   - Voltage $V$ (Volts): electric potential *difference* between two nodes. Think: pressure difference (always relative to a reference node, usually `GND` = 0 V).
   - Resistance $R$ (Ohms, $\Omega$): opposition to current flow.
2. **Ohm's Law & Power:**
   - $V = I R$
   - Power dissipation: $P = V I = I^2 R = \frac{V^2}{R}$ (Watts). Why resistors burn up when undersized (most through-hole resistors are rated for $0.25\text{ W}$).
3. **Kirchhoff's Laws (The Graph Theory of Circuits):**
   - **KCL (Node Law):** $\sum I_{\text{in}} = \sum I_{\text{out}}$ at any node (conservation of charge).
   - **KVL (Loop Law):** $\sum V = 0$ around any closed loop (conservation of energy).
4. **Series vs. Parallel & Voltage Dividers:**
   - Series: $R_{\text{eq}} = \sum R_i$. Parallel: $\frac{1}{R_{\text{eq}}} = \sum \frac{1}{R_i}$.
   - Voltage divider: $V_{\text{out}} = V_{\text{in}} \frac{R_2}{R_1 + R_2}$.
   - **Loading Effect (Critical!):** Why a voltage divider fails when you draw significant current from $V_{\text{out}}$, and why it cannot be used as a power supply.
5. **Thevenin Equivalent & Pull-up / Pull-down Resistors:**
   - Any linear 2-terminal network reduces to one ideal voltage source $V_{\text{th}}$ in series with one resistor $R_{\text{th}}$.
   - Why floating digital inputs read random noise, and how $10\text{ k}\Omega$ pull-ups/pull-downs tie them deterministically.

## Practice Labs
- [`lab-01-voltage-divider-and-led/`](lab-01-voltage-divider-and-led/README.md) — Simulate LED current limiting, voltage divider loading effects, and generate schematics in Python + Falstad.
