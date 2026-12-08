# 01.4 — Op-Amps & Analog Signal Conditioning

## Topics to Investigate (In Order)
1. **Ideal Op-Amp Golden Rules (with Negative Feedback):**
   - Rule 1: Output does whatever it takes to make $V_+ = V_-$.
   - Rule 2: Inputs draw zero current ($I_+ = I_- = 0$).
2. **Core Topologies:**
   - **Voltage Follower (Buffer):** $V_{\text{out}} = V_{\text{in}}$ — solves the voltage-divider loading problem!
   - **Non-Inverting Amplifier:** $A_v = 1 + \frac{R_f}{R_g}$.
   - **Inverting Amplifier:** $A_v = -\frac{R_f}{R_{\text{in}}}$.
   - **Differential Amplifier:** Measuring small voltage across a current-sense shunt resistor.
3. **Comparators (Open-Loop Op-Amps) & Hysteresis:**
   - Schmitt Trigger: adding positive feedback to prevent noisy analog signals from chattering at a threshold.
4. **Preparing Signals for Microcontrollers (ADC):**
   - Scaling & level-shifting sensor outputs (e.g., $\pm 5\text{ V}$ or $0\text{–}10\text{ V}$) into $0\text{–}3.3\text{ V}$.
   - Nyquist-Shannon sampling theorem ($f_s > 2 f_{\max}$) and RC anti-aliasing filters.

## Practice Lab Idea (Falstad)
- Simulate a **Wheatstone bridge + differential amplifier** (how load cells / strain gauges work) and a **Schmitt trigger** with a noisy sine wave input.
