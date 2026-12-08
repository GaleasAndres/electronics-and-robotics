# 02.2 — ADC, PWM & Serial Buses (UART, I2C, SPI)

## Topics to Investigate (In Order)
1. **ADC (Analog-to-Digital Conversion):**
   - Resolution ($10$-bit = $0\text{–}1023$, $12$-bit = $0\text{–}4095$), quantization error, reference voltage ($V_{\text{ref}}$), sampling rate.
   - ESP32 quirk: ADC2 cannot be used when Wi-Fi is active; use ADC1 (GPIO 32–39).
2. **PWM Hardware Peripherals:**
   - Frequency vs. duty cycle resolution tradeoff ($f_{\text{PWM}} = \frac{f_{\text{clk}}}{2^N}$).
   - Servo control ($50\text{ Hz}$, $1\text{–}2\text{ ms}$ pulse width) vs. DC motor PWM ($15\text{–}25\text{ kHz}$ ultrasonic to avoid audible whine).
3. **UART (Asynchronous Serial):**
   - TX/RX crossover, baud rate, 8N1 framing, logic levels (3.3V vs. 5V).
4. **I2C (2-Wire Bus — Sensors & OLEDs):**
   - Open-drain `SDA`/`SCL` requiring pull-up resistors ($2.2\text{ k}\Omega\text{–}4.7\text{ k}\Omega$), 7-bit addressing, ACK/NACK, clock stretching.
5. **SPI (High-Speed Synchronous Bus — Displays, IMUs, SD Cards):**
   - `MOSI`, `MISO`, `SCLK`, `CS` (Chip Select), full-duplex, SPI modes (CPOL/CPHA).

## Practice Lab Idea (Wokwi)
- Connect a virtual **MPU6050 IMU** (I2C) + **SSD1306 OLED** (I2C) + **Potentiometer** (ADC) + **Servo** (PWM) to an ESP32 in Wokwi, reading/plotting tilt angles in real time.
