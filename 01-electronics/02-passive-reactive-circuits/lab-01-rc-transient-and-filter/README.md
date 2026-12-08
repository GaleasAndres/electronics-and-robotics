# Lab 01.2 — RC Transient Response & Low-Pass Filter

## Objectives
1. Connect the first-order ODE $R C \frac{dV_C}{dt} + V_C = V_{\text{in}}$ to physical capacitor charging.
2. Visualize the $-3\text{ dB}$ cutoff frequency $f_c = \frac{1}{2\pi R C}$ on a Bode magnitude plot.
3. Verify the step response and AC filtering in **Falstad**.

## Part 1: Run the Python Simulation
```bash
/home/agcypher/.venv/cad/bin/python3 simulate.py
```
This script generates:
- `schematic_rc.svg` — RC Low-Pass Filter schematic.
- `rc_response.png` — Time-domain step response + frequency-domain Bode magnitude plot.

## Part 2: Verify in Falstad (<https://www.falstad.com/circuit/>)
1. Build an RC circuit with $R = 1\text{ k}\Omega$ and $C = 1\ \mu\text{F}$ ($\tau = R C = 1\text{ ms}$, $f_c \approx 159.15\text{ Hz}$).
2. Drive it with a `100 Hz` Square Wave ($0\text{–}5\text{ V}$) and view the capacitor voltage on the scope.
3. Now switch to a Sine Wave and sweep frequency from `10 Hz` to `2000 Hz`. Observe the amplitude drop to $70.7\%$ ($-3\text{ dB}$) and $45^\circ$ phase lag right at $f_c \approx 159\text{ Hz}$.
