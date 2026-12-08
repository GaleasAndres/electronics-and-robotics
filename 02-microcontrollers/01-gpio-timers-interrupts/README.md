# 02.1 — GPIO, Timers & Interrupts

## Topics to Investigate (In Order)
1. **Memory-Mapped I/O & GPIO Modes:**
   - `INPUT`, `OUTPUT`, `INPUT_PULLUP`, `INPUT_PULLDOWN`, Open-Drain.
   - Current limits per pin ($\sim 12\text{–}20\text{ mA}$ on ESP32/RP2040) and total package limits.
2. **Non-Blocking Firmware Architecture:**
   - Why `delay()` is an anti-pattern in robotics.
   - Cooperative multitasking using `millis()` / `micros()` and Finite State Machines (FSMs).
3. **Switch Debouncing:**
   - Mechanical contact bounce ($5\text{–}20\text{ ms}$) and software debouncing state machines vs. hardware RC debouncing.
4. **Hardware Timers & Interrupt Service Routines (ISRs):**
   - Rising/falling/change edge triggers.
   - `volatile` keyword, keeping ISRs short (set a flag or push to a queue, never do I/O or `Serial.print` inside an ISR), and race conditions.

## Practice Lab Idea (Wokwi)
- Simulate an **ESP32** with 2 buttons (hardware-interrupt driven) and 3 LEDs running independent frequencies using a non-blocking FSM—zero `delay()` calls.
