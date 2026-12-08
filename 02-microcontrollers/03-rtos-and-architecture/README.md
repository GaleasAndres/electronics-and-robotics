# 02.3 — RTOS & Microcontroller Architecture

## Topics to Investigate (In Order)
1. **FreeRTOS Fundamentals (Built into ESP-IDF / Arduino-ESP32):**
   - Tasks, priorities, preemption, time slicing.
   - Inter-task communication: **Queues** (thread-safe FIFO), **Semaphores**, **Mutexes** (protecting shared I2C/SPI buses), priority inversion.
2. **Memory & Watchdogs:**
   - Stack overflow per task, heap fragmentation (`String` vs. fixed buffers), Watchdog Timer (WDT) resets.
3. **RP2040 PIO (Programmable I/O):**
   - Deterministic cycle-accurate state machines for quadrature encoders, NeoPixels, or custom protocols without CPU overhead.

## Practice Lab Idea (Wokwi)
- Refactor a single-loop ESP32 sensor + display + serial logger into 3 FreeRTOS tasks pinned to cores, communicating via a `QueueHandle_t`.
