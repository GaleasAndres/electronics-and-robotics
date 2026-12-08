"""Lab 01.2: RC Step Response (Euler ODE vs Analytical) & Bode Magnitude Plot."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

OUT_DIR = Path(__file__).resolve().parent


def draw_rc_filter(out_path: Path) -> None:
    """Draw an RC low-pass filter schematic."""
    d = schemdraw.Drawing(show=False)
    v_in = d.add(elm.SourceSin().label("Vin"))
    d.add(elm.Resistor().right().label("R = 1 kΩ"))
    d.add(elm.Dot())
    d.push()
    d.add(elm.Capacitor().down().label("C = 1 µF"))
    d.add(elm.Ground())
    d.add(elm.Line().to(v_in.start))
    d.pop()
    d.add(elm.Line().right(1.5).label("Vout", loc="right"))
    d.save(str(out_path))


def simulate_rc(out_path: Path, r_ohm: float = 1000.0, c_farad: float = 1e-6) -> None:
    """Plot RC step response and frequency-domain Bode magnitude."""
    tau = r_ohm * c_farad
    fc = 1.0 / (2.0 * np.pi * r_ohm * c_farad)

    # Time domain: 5*tau window
    dt = tau / 100.0
    t = np.arange(0.0, 5.0 * tau, dt)
    v_in = 5.0
    v_analytical = v_in * (1.0 - np.exp(-t / tau))

    # Numerical Forward Euler integration of dVc/dt = (Vin - Vc) / (R*C)
    v_euler = np.zeros_like(t)
    for i in range(1, len(t)):
        dv_dt = (v_in - v_euler[i - 1]) / tau
        v_euler[i] = v_euler[i - 1] + dv_dt * dt

    # Frequency domain: 1 Hz to 100 kHz
    freqs = np.logspace(0, 5, 500)
    omega = 2.0 * np.pi * freqs
    mag = 1.0 / np.sqrt(1.0 + (omega * tau) ** 2)
    mag_db = 20.0 * np.log10(mag)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7))

    ax1.plot(t * 1000.0, v_analytical, label="Analytical: 5(1 - e^{-t/τ})", linewidth=2.5)
    ax1.plot(t * 1000.0, v_euler, "--", label="Numerical (Euler ODE)", linewidth=1.5)
    ax1.axvline(tau * 1000.0, color="gray", linestyle=":", label=f"1τ = {tau*1000:.2f} ms (63.2%)")
    ax1.set_xlabel("Time (ms)")
    ax1.set_ylabel("Vc (V)")
    ax1.set_title(f"RC Step Response (R={r_ohm:.0f} Ω, C={c_farad*1e6:.1f} µF, τ={tau*1000:.2f} ms)")
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    ax2.semilogx(freqs, mag_db, linewidth=2)
    ax2.axvline(fc, color="red", linestyle="--", label=f"fc = {fc:.1f} Hz (-3 dB)")
    ax2.axhline(-3.0, color="gray", linestyle=":", linewidth=1)
    ax2.set_xlabel("Frequency (Hz)")
    ax2.set_ylabel("Magnitude |H(jω)| (dB)")
    ax2.set_title("RC Low-Pass Filter Bode Magnitude")
    ax2.grid(True, which="both", alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    draw_rc_filter(OUT_DIR / "schematic_rc.svg")
    simulate_rc(OUT_DIR / "rc_response.png")
    print(f"Generated schematic_rc.svg and rc_response.png in {OUT_DIR}")
