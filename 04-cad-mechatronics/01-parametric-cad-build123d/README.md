# 04.1 — Parametric CAD with `build123d` (Bambu Lab A1 Mini)

## Topics to Investigate (In Order)
1. **CAD as Code (`build123d`):**
   - Sketches, extrusions, fillets, chamfers, boolean operations, patterns, and parametric variables.
2. **Design for FDM 3D Printing (A1 Mini — 180×180×180 mm build volume):**
   - Clearances & tolerances ($0.2\text{ mm}$ snug fit, $0.3\text{–}0.4\text{ mm}$ sliding fit).
   - Wall thickness, overhangs ($45^\circ$ rule), orientation for layer strength, M3 heat-set inserts vs. captive nuts.
3. **Electro-Mechanical Co-Design:**
   - Designing enclosures with standoffs, ventilation, cable routing, and snap-fits around real PCB/sensor dimensions.

## Practice Lab Idea (Python + Bambu Studio)
- Write a parametric `build123d` script for an **SG90 Servo Mount + Bracket** or **ESP32 DevKit Snap-Fit Case**, export `.stl`/`.step`, slice in Bambu Studio, and print on your A1 Mini!
