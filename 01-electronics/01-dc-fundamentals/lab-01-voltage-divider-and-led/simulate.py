"""Lab 01.1: Voltage Divider Loading Effect & LED Current Limiting."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

OUT_DIR = Path(__file__).resolve().parent


def draw_loaded_divider(out_path: Path) -> None:
    """Draw a loaded voltage divider schematic using schemdraw."""
    d = schemdraw.Drawing(show=False)
    v_in = d.add(elm.SourceV().label("5V", loc="left"))
    d.add(elm.Line().right(1.5))
    d.add(elm.Resistor().down().label("R1"))
    d.add(elm.Dot())
    d.push()
    d.add(elm.Resistor().down().label("R2"))
    d.add(elm.Ground())
    d.add(elm.Line().to(v_in.start))
    d.pop()
    d.add(elm.Line().right(2).label("Vout", loc="top"))
    d.add(elm.Resistor().down().label("R_load", loc="right"))
    d.add(elm.Ground())
    d.save(str(out_path))


def simulate_divider_loading(out_path: Path) -> None:
    """Simulate and plot Vout vs R_load for two divider stiffnesses."""
    v_in = 5.0
    r_load = np.logspace(1, 6, 400)  # 10 Ohm to 1 MOhm

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)

    for r_div, label in [(10_000.0, "R1=R2=10 kΩ (weak)"), (100.0, "R1=R2=100 Ω (stiff)")]:
        # Parallel combination of R2 and R_load
        r_bottom = (r_div * r_load) / (r_div + r_load)
        v_out = v_in * (r_bottom / (r_div + r_bottom))
        i_total = v_in / (r_div + r_bottom)
        p_wasted_mw = (v_in * i_total - (v_out**2 / r_load)) * 1000.0

        ax1.semilogx(r_load, v_out, linewidth=2, label=label)
        ax2.semilogx(r_load, p_wasted_mw, linewidth=2, label=label)

    ax1.axhline(2.5, color="gray", linestyle="--", linewidth=1, label="Ideal 2.5V (no load)")
    ax1.set_ylabel("Vout (V)")
    ax1.set_title("Voltage Divider Loading Effect (Vin = 5V)")
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend()

    ax2.set_xlabel("Load Resistance R_load (Ω)")
    ax2.set_ylabel("Power Wasted in Divider (mW)")
    ax2.grid(True, which="both", alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close(fig)


def print_led_calculations() -> None:
    """Print LED resistor sizing for 3.3V and 5V logic rails."""
    print("=== LED Current-Limiting Resistor Sizing ===")
    for v_rail in (3.3, 5.0):
        v_led = 2.0  # Typical Red LED forward voltage
        i_target = 0.010  # 10 mA
        r_exact = (v_rail - v_led) / i_target
        p_resistor_mw = (i_target**2) * r_exact * 1000.0
        print(f"Rail={v_rail:.1f}V, Vf={v_led:.1f}V, I=10mA -> R={r_exact:.0f} Ω, P_R={p_resistor_mw:.1f} mW")


if __name__ == "__main__":
    draw_loaded_divider(OUT_DIR / "schematic_divider.svg")
    simulate_divider_loading(OUT_DIR / "divider_loading.png")
    print_led_calculations()
    print(f"Generated schematic_divider.svg and divider_loading.png in {OUT_DIR}")
