# Module 01: Electronics Fundamentals

Before touching a microcontroller, you need to understand what electricity actually *does* in a circuit. Microcontrollers fail in confusing ways when power rails droop, signals float, or inductive loads spike—this module builds the physical and mathematical intuition to prevent that.

## Submodules (Study in Order)
1. [`01-dc-fundamentals/`](01-dc-fundamentals/README.md) — Voltage, current, resistance, KVL/KCL, power, voltage dividers, Thevenin equivalents.
2. [`02-passive-reactive-circuits/`](02-passive-reactive-circuits/README.md) — Capacitors, inductors, RC/RL ODEs, impedance, decoupling, filters.
3. [`03-semiconductors-and-switching/`](03-semiconductors-and-switching/README.md) — Diodes, flyback protection, BJTs, MOSFETs as switches, PWM power control.
4. [`04-opamps-and-analog-signals/`](04-opamps-and-analog-signals/README.md) — Op-amps, comparators, sensor signal conditioning, anti-aliasing for ADCs.

## Primary Simulators
- **Falstad Circuit Simulator:** <https://www.falstad.com/circuit/> (real-time animated current & voltage).
- **Python (`schemdraw`, `numpy`, `matplotlib`):** Programmatic schematics & numerical ODE/circuit simulations.
- **`ngspice` / KiCad:** Optional SPICE transient/AC analysis.
