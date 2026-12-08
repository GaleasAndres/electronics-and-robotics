# Lab 01.1 — Voltage Divider Loading & LED Current Limiting

## Objectives
1. See why a resistor voltage divider **cannot** be used as a power supply (loading effect).
2. Calculate the exact current-limiting resistor and power rating for an LED on a 3.3 V or 5 V microcontroller pin.
3. Generate publication-quality schematics with `schemdraw` and verify the behavior in **Falstad**.

## Part 1: Run the Python Simulation
```bash
/home/agcypher/.venv/cad/bin/python3 simulate.py
```
This script generates:
- `schematic_divider.svg` — Loaded voltage divider circuit.
- `divider_loading.png` — Plot of $V_{\text{out}}$ and wasted quiescent power as $R_{\text{load}}$ varies.

## Part 2: Verify in Falstad (<https://www.falstad.com/circuit/>)
1. Open Falstad and clear the canvas (`Circuits` $\to$ `Blank Circuit`).
2. Add a `5 V` DC Voltage Source (`v`), two `10 kΩ` resistors (`r`) in series to Ground (`g`) to build a 2.5 V divider.
3. Probe the midpoint: it reads `2.5 V`.
4. Now attach a `1 kΩ` load resistor from the midpoint to Ground (simulating a circuit drawing ~2.5 mA).
   - **Observe:** What happens to $V_{\text{out}}$? Why does it collapse?
   - **Challenge:** Repeat with `100 Ω` divider resistors. Why does $V_{\text{out}}$ hold better, and what is the power cost ($P = V^2 / R$)?

## Engineering Questions to Answer
1. If an ESP32 GPIO outputs $3.3\text{ V}$ and you drive a red LED ($V_f = 2.0\text{ V}$) at $10\text{ mA}$, what resistor value $R$ do you need?
2. What is the Thevenin equivalent ($V_{\text{th}}, R_{\text{th}}$) of a $5\text{ V}$ source with $R_1 = 10\text{ k}\Omega$ and $R_2 = 10\text{ k}\Omega$?
