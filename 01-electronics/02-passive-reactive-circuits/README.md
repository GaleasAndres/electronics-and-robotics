# 01.2 — Passive & Reactive Circuits (RC, RL, Filters)

## Topics to Investigate (In Order)
1. **Capacitors (Energy in Electric Field):**
   - Constitutive equation: $I = C \frac{dV}{dt}$. Voltage across a capacitor **cannot change instantaneously**.
   - **Decoupling / Bypass Capacitors:** Why every IC needs a $0.1\ \mu\text{F}$ ceramic cap right next to its $V_{CC}/GND$ pins (acts like a local L1 cache for sudden current bursts).
2. **RC Circuits & Time Constants:**
   - Charging ODE: $V_C(t) = V_{\text{in}}\left(1 - e^{-t/\tau}\right)$ where $\tau = R C$.
   - Discharging ODE: $V_C(t) = V_0 e^{-t/\tau}$.
   - Practical uses: hardware switch debouncing, reset delays, RC low-pass filters.
3. **Inductors (Energy in Magnetic Field):**
   - Constitutive equation: $V = L \frac{dI}{dt}$. Current through an inductor **cannot change instantaneously**.
   - **Inductive Kickback:** When you suddenly open a switch driving a motor or relay ($\frac{dI}{dt} \to -\infty$), $V = L \frac{dI}{dt}$ spikes to hundreds of volts and destroys transistors/MCUs unless clamped!
4. **AC, Frequency Domain & Filters:**
   - Complex impedance: $Z_R = R$, $Z_C = \frac{1}{j\omega C}$, $Z_L = j\omega L$ where $\omega = 2\pi f$.
   - RC Low-pass cutoff frequency: $f_c = \frac{1}{2\pi R C}$ ($-3\text{ dB}$ point, where $|H(j\omega)| = \frac{1}{\sqrt{2}}$).

## Practice Labs
- [`lab-01-rc-transient-and-filter/`](lab-01-rc-transient-and-filter/README.md) — Numerically solve the RC ODE, plot step response & Bode magnitude in Python, and test an RC low-pass filter in Falstad.
