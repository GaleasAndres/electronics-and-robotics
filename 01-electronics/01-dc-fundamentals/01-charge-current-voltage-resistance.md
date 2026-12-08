---
tags:
  - electronics
  - dc-fundamentals
  - topic-01
module: 01-electronics/01-dc-fundamentals
status: in-progress
---

# 01.1 — Charge, Current, Voltage, and Resistance

> [!NOTE] CS-to-Hardware Mental Model
> If you understand **network traffic** or **fluid pipes**, you already understand DC electricity:
> - **Charge ($Q$)** $\leftrightarrow$ Data packets (or water volume)
> - **Current ($I$)** $\leftrightarrow$ Bandwidth / throughput in packets per second
> - **Voltage ($V$)** $\leftrightarrow$ Pressure difference pushing the packets
> - **Resistance ($R$)** $\leftrightarrow$ A narrow pipe / rate-limiter restricting flow

---

## 1. Electric Charge ($Q$)
Charge is a fundamental physical property of matter (like mass), quantized in units of the elementary charge $e \approx 1.602 \times 10^{-19}\text{ C}$.
- **Unit:** Coulomb ($\text{C}$)
- $1\text{ C} \approx 6.242 \times 10^{18}$ electrons.
- **Conservation of Charge:** Charge is never created or destroyed in a circuit—only moved around.

---

## 2. Electric Current ($I$)
Current is the **rate of flow** of electric charge past a point in a circuit:

$$I = \frac{dQ}{dt}$$

For steady DC (Direct Current), this simplifies to:

$$I = \frac{\Delta Q}{\Delta t}$$

- **Unit:** Ampere ($\text{A}$), where $1\text{ A} = 1\text{ C/s}$.
- **Typical Scales in Robotics:**
  - Microcontroller GPIO pin max: $12\text{–}20\text{ mA}$ ($0.012\text{–}0.020\text{ A}$)
  - Standard indicator LED: $5\text{–}20\text{ mA}$
  - ESP32 with Wi-Fi active: $150\text{–}250\text{ mA}$
  - Small DC motor / servo under load: $500\text{ mA} - 2\text{ A}$

> [!WARNING] Conventional Current vs. Electron Flow
> Electrons are negatively charged and physically flow from `GND` ($-$) to `VCC` ($+$). However, **conventional current** (used in all schematics, datasheets, and equations) is defined as positive charge flowing from **higher potential ($+$) to lower potential ($-$)**. Always trace schematics using conventional current.

---

## 3. Voltage ($V$) — Electric Potential Difference
Voltage is the **energy per unit charge** available to push charge between two points:

$$V = \frac{dW}{dQ}$$

- **Unit:** Volt ($\text{V}$), where $1\text{ V} = 1\text{ Joule} / 1\text{ Coulomb}$.
- **Voltage is ALWAYS relative** (just like `git diff` or `elevation`). Saying "this pin is at $3.3\text{ V}$" actually means: *the potential difference between this pin and the reference node (`GND`, defined as $0\text{ V}$) is $3.3\text{ V}$*.
- No potential difference ($\Delta V = 0$) $\implies$ no current flows!

---

## 4. Resistance ($R$) & Ohm's Law
Resistance is how strongly a material opposes current flow, converting electrical energy into heat.

### Ohm's Law
For a linear resistor:

$$V = I R \quad \Longleftrightarrow \quad I = \frac{V}{R} \quad \Longleftrightarrow \quad R = \frac{V}{I}$$

- **Unit:** Ohm ($\Omega$), where $1\ \Omega = 1\text{ V/A}$.
- **Physical geometry of a wire/resistor:**

$$R = \rho \frac{L}{A}$$

  where $\rho$ is material resistivity ($\Omega\cdot\text{m}$), $L$ is length, and $A$ is cross-sectional area. Longer/thinner wires have more resistance; thicker/shorter wires have less.

---

## 5. Electrical Power ($P$) & Why Resistors Burn
Power is the rate at which electrical energy is converted to heat (or mechanical work):

$$P = \frac{dW}{dt} = \frac{dW}{dQ} \cdot \frac{dQ}{dt} = V \cdot I$$

Substituting Ohm's Law ($V = IR$) gives three equivalent forms:

$$P = V I = I^2 R = \frac{V^2}{R}$$

- **Unit:** Watt ($\text{W}$), where $1\text{ W} = 1\text{ J/s}$.
- **The $0.25\text{ W}$ Rule:** Standard through-hole resistors are rated for $\frac{1}{4}\text{ W}$ ($250\text{ mW}$). Exceeding this causes them to overheat, smoke, and fail!

---

## 6. Worked Examples

### Example A — Protecting an ESP32 GPIO Pin
You connect an ESP32 GPIO pin ($3.3\text{ V}$) directly to `GND` through a resistor $R$. You want to keep current safely below $10\text{ mA}$ ($0.010\text{ A}$).
1. **Minimum $R$:**
   $$R = \frac{V}{I} = \frac{3.3\text{ V}}{0.010\text{ A}} = 330\ \Omega$$
2. **Power dissipated in the resistor:**
   $$P = V I = 3.3\text{ V} \times 0.010\text{ A} = 0.033\text{ W} = 33\text{ mW}$$
   Since $33\text{ mW} \ll 250\text{ mW}$, a standard $0.25\text{ W}$ resistor stays completely cool.

### Example B — Why a "Short Circuit" Destroys Things
Suppose you accidentally wire $5\text{ V}$ directly to `GND` with a jumper wire of resistance $R_{\text{wire}} \approx 0.05\ \Omega$:
$$I = \frac{5\text{ V}}{0.05\ \Omega} = 100\text{ A}, \quad P = 5\text{ V} \times 100\text{ A} = 500\text{ W}$$
The supply browns out, the trace/wire melts, or the regulator shuts down.

---

## 7. Hands-On Practice (Run & Experiment!)

Practice this topic in [`practice-01-ohms-law/`](practice-01-ohms-law/README.md):
1. **SPICE Simulation (`ngspice`):** Run a real SPICE DC sweep on `ohms_law.cir` in your terminal to observe $I$ vs. $R$ and $V$.
2. **Python Interactive Lab:** Run `explore.py` to sweep resistor values, plot $I(R)$ and $P(R)$, and find the exact "burn threshold" where a $0.25\text{ W}$ resistor fails.
3. **Falstad Visual Lab:** Load `falstad_ohms_law.txt` in Falstad to watch electron flow speed up/slow down as you change voltage and resistance.
