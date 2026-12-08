# Practice 01 — Ohm's Law, Power & Safe Limits

## 1. Run the `ngspice` SPICE Simulation
Simulate a DC voltage sweep ($0\text{ V} \to 12\text{ V}$) across a $100\ \Omega$ resistor using `ngspice`:
```bash
ngspice -b ohms_law.cir
```
Look at the `i(vin)` (current, negative by SPICE source convention) and `p_res` (power in Watts) columns in the terminal output. Notice at what voltage $P > 0.25\text{ W}$!

## 2. Run the Python Analysis & Schematic Generator
```bash
/home/agcypher/.venv/cad/bin/python3 explore.py
```
This generates:
- `schematic_ohms_law.svg` — Clean circuit schematic.
- `ohms_law_plot.png` — Current $I(R)$ and Power $P(R)$ curves with the $0.25\text{ W}$ resistor burn threshold marked.

## 3. Visualize Electron Flow in Falstad
1. Open <https://www.falstad.com/circuit/> (or inside Antigravity IDE via **Simple Browser: Show**).
2. Click **File $\to$ Import From Text...** and paste the contents of `falstad_ohms_law.txt`.
3. Double-click the resistor to change its value from `330` $\Omega$ to `100` $\Omega$ and `1000` $\Omega$ — watch the speed of the current dots change!

## Challenges to Test Yourself
1. **Challenge 1 (Modify `ohms_law.cir`):** Change `R1` to `220` $\Omega$ and re-run `ngspice -b ohms_law.cir`. At what voltage does power exceed $0.25\text{ W}$?
2. **Challenge 2 (GPIO Safety):** On a $3.3\text{ V}$ ESP32 pin (max $12\text{ mA}$), what is the *smallest* standard resistor value ($100, 220, 330, 470, 1000\ \Omega$) you can safely connect to `GND`?
3. **Challenge 3 (Short Circuit):** In `explore.py`, check what happens to $P$ as $R \to 1\ \Omega$ on a $12\text{ V}$ battery.
