"""Practice 01: Ohm's Law, Power Dissipation & Safe Resistor Limits."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

OUT_DIR = Path(__file__).resolve().parent


def draw_circuit(out_path: Path) -> None:
    """Draw a simple DC source + resistor circuit."""
    d = schemdraw.Drawing(show=False)
    v_src = d.add(elm.SourceV().label("Vin\n(3.3V / 5V / 12V)", loc="left"))
    d.add(elm.Line().right(2).label("I", loc="top"))
    d.add(elm.Resistor().down().label("R", loc="right"))
    d.add(elm.Ground())
    d.add(elm.Line().to(v_src.start))
    d.save(str(out_path))


def plot_ohms_law(out_path: Path) -> None:
    """Plot Current and Power vs Resistance for 3.3V, 5V, and 12V rails."""
    r_vals = np.logspace(1, 3.5, 400)  # 10 Ohm to ~3.16 kOhm
    rails = [3.3, 5.0, 12.0]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)

    for v in rails:
        current_ma = (v / r_vals) * 1000.0
        power_mw = ((v**2) / r_vals) * 1000.0
        ax1.semilogx(r_vals, current_ma, linewidth=2, label=f"Vin = {v}V")
        ax2.semilogx(r_vals, power_mw, linewidth=2, label=f"Vin = {v}V")

    ax1.axhline(20.0, color="red", linestyle="--", linewidth=1, label="GPIO Max (~20 mA)")
    ax1.set_ylabel("Current I (mA)")
    ax1.set_ylim(0, 150)
    ax1.set_title("Ohm's Law: Current & Power vs. Resistance")
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend()

    ax2.axhline(250.0, color="red", linestyle="--", linewidth=1.5, label="0.25W (250 mW) Resistor Limit")
    ax2.set_xlabel("Resistance R (Ω)")
    ax2.set_ylabel("Power P (mW)")
    ax2.set_ylim(0, 600)
    ax2.grid(True, which="both", alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    draw_circuit(OUT_DIR / "schematic_ohms_law.svg")
    plot_ohms_law(OUT_DIR / "ohms_law_plot.png")
    print(f"Generated schematic_ohms_law.svg and ohms_law_plot.png in {OUT_DIR}")
