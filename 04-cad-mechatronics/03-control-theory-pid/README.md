# 04.3 — Control Theory & PID

## Topics to Investigate (In Order)
1. **Open-Loop vs. Closed-Loop Control:**
   - Why open-loop fails under disturbances (friction, slope, payload changes).
2. **The PID Controller (Continuous & Discrete):**
   - Continuous: $u(t) = K_p e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d \frac{de(t)}{dt}$.
   - Discrete (in code at sample period $\Delta t$):
     $$u_k = K_p e_k + K_i \sum_{j=0}^{k} e_j \Delta t + K_d \frac{e_k - e_{k-1}}{\Delta t}$$
   - **Real-World Pitfalls:** Integral windup (and clamping), derivative kick (differentiate measurement instead of error), sensor noise on $D$-term (low-pass filtering).
3. **Quadrature Encoders:**
   - Reading $A/B$ channels ($90^\circ$ phase shift) for direction and velocity estimation.

## Practice Lab Idea (Python Simulation)
- Simulate a 2nd-order DC motor / inverted pendulum ODE in Python (`numpy`/`matplotlib`), implement a discrete PID controller with anti-windup, and tune $K_p, K_i, K_d$ to eliminate overshoot and steady-state error.
