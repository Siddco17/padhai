# VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR
## DEPARTMENT OF ELECTRONICS & COMMUNICATION ENGINEERING
### ECL204: MEASUREMENT AND INSTRUMENTATION LABORATORY
### LABORATORY MINI-PROJECT REPORT
# Design and Study of an ESP32-S3 Guitar Pedal

---

## Candidate & Course Details

| Field | Detail |
|:---|:---|
| **Candidate Names / Roll Nos:** | **Thrishanth Arunan (Roll 34) & Siddharth Sharma (Roll 68)** |
| **Branch / Section / Batch:** | B.Tech ECE, 3rd Semester, Section A, Batch 2 |
| **Course Faculty / In-Charge:** | Dr. Surender Sir (Coordinator) & Er. Pratik Khapre Sir (Lab In-Charge) |
| **Project Repository:** | [github.com/jaywalk11/esp-guitar-pedal](https://github.com/jaywalk11/esp-guitar-pedal) |

---

### 1. Aim

To achieve audio passthrough and Digital signal processing using multi-bit delta sigma ADC and DAC and ESP-32.

---

### 2. Apparatus & Components

| S.No. | Component / Module | Specification |
|:---:|:---|:---|
| 1 | Microcontroller Board | ESP32-S3-WROOM-1 (240 MHz, 8MB PSRAM) |
| 2 | Audio ADC Module | TI PCM1808 (24-bit ΔΣ, 96 kHz) |
| 3 | Audio DAC Module | TI PCM5102A (32-bit ΔΣ, 384 kHz) |
| 4 | Operational Amplifier IC | TI TL072 (Dual JFET Input) |
| 5 | Voltage Regulator | AMS1117-3.3 LDO (3.3V DC Rail) |
| 6 | Passives & Transducer | 1MΩ, 100kΩ Resistors, 0.1µF, 10µF Capacitors, Guitar Pickup |
| 7 | Controls & Readout | 100k Linear Potentiometers, 1.3" I2C OLED Display |

---

### 3. Circuit Diagrams & Pin Mapping

#### 3.1 Schematic & Architecture Diagram

![Circuit Diagram](circuit_diagram.png)

*Figure 1: (Top) Analog Front-End TL072 JFET Buffer Schematic with 1.65V Virtual Ground; (Bottom) System Interconnect & Synchronous I2S Bus Architecture.*

#### 3.2 Pin Mapping Table

| Function / Subsystem | Signal Name | GPIO / Connection |
|:---|:---|:---:|
| **I2S Shared Clock** | BCLK (Bit Clock) | `GPIO 5` |
| **I2S Shared Clock** | WS / LRCLK (Word Select) | `GPIO 6` |
| **I2S to DAC (PCM5102)** | DOUT (Data Out) | `GPIO 15` |
| **I2S from ADC (PCM1808)** | DIN (Data In) | `GPIO 7` |
| **I2S Master Clock** | SCK / MCLK (PCM1808) | `GPIO 2` |
| **OLED Display (I2C)** | SDA | `GPIO 8` |
| **OLED Display (I2C)** | SCL | `GPIO 18` |
| **Footswitch 1 (3PDT)** | Digital In (Loop/Effect Select) | `GPIO 11` |
| **Footswitch 2** | Digital In (Tap-Tempo) | `GPIO 12` |
| **Momentary Switch** | Digital In (Loop Trigger) | `GPIO 13` |
| **Potentiometer 1** | ADC1_CH (Mix / Level) | `GPIO 3` |
| **Potentiometer 3** | ADC1_CH (Feedback / Depth) | `GPIO 1` |
| **Common Ground** | Ground (System Common) | `GND Pin` |
| **PCM1808 Mode Select** | MD0, MD1, FMT (Slave Mode, I2S) | `GND Pin` |
| **PCM5102 Mode Select** | FMT, FLT, DEMP (I2S Format) | `GND Pin` |
| **PCM5102 System Clock** | SCK (Grounded enables internal PLL) | `GND Pin` |
| **PCM5102 Soft Mute** | XSMT (High = Soft Unmute) | `3V3 Pin` |

---

### 4. Theory & Working Principles

#### 4.1 Delta-Sigma ($\Delta\Sigma$) Conversion Principles
Delta-Sigma ($\Delta\Sigma$) conversion achieves high-resolution audio digitization through three fundamental processes:
1. **Oversampling:** The input signal is sampled at a frequency significantly higher than the Nyquist rate ($64 \cdot f_s = 2.8224\text{ MHz}$). Oversampling spreads the constant quantization noise power across a much wider frequency spectrum, drastically reducing the noise level within the audible audio band ($20\text{ Hz} - 20\text{ kHz}$).
2. **Noise Shaping:** The feedback modulator acts as a high-pass filter for quantization noise while passing the audio signal unchanged. This pushes most quantization noise into high, inaudible frequencies well above $20\text{ kHz}$.
3. **Decimation & Interpolation:** In the ADC, a digital decimation low-pass filter eliminates out-of-band shaped noise and downsamples the signal to high-resolution (24-bit) PCM words at $44.1\text{ kHz}$. In the DAC, multi-bit digital interpolation reconstructs a smooth, low-distortion analog waveform.

#### 4.2 Texas Instruments PCM1808 Audio ADC
The PCM1808 is a 24-bit stereo Delta-Sigma analog-to-digital converter operating in slave mode:
- **Modulator & Performance:** Features a 64x oversampling delta-sigma modulator delivering 99 dB Signal-to-Noise Ratio (SNR) and 99 dB dynamic range.
- **Master Clock Requirement:** Requires an external system clock of $f_{MCLK} = 256 \cdot f_s = 11.2896\text{ MHz}$, generated precisely by the ESP32-S3 on GPIO 2.
- **Single-Ended Input:** Its analog input operates with an internal 1.65V DC reference ($V_{CC}/2$), seamlessly coupling with the AFE virtual ground.
- **Hardware Mode Selection:** Grounding mode pins MD0, MD1, and FMT hardwires the device to 24-bit standard I2S slave mode.

#### 4.3 Texas Instruments PCM5102A Audio DAC
The PCM5102A is an advanced 32-bit stereo Delta-Sigma digital-to-analog converter with integrated hardware acceleration:
- **Integrated Phase-Locked Loop (PLL):** Tying the SCK input pin to ground instructs the internal PLL to automatically derive its master clock directly from the incoming I2S Bit Clock (BCLK). This eliminates the need for a dedicated external MCLK line to the DAC.
- **DirectPath™ Architecture:** An internal charge pump generates an autonomous negative supply rail. This allows the DAC to output a true ground-centered $2.1\text{ V}_{\text{rms}}$ bipolar audio waveform without DC offset. Consequently, bulky DC-blocking capacitors are eliminated, preserving low-end bass response and avoiding turn-on pop noise.
- **Configuration Strapping:** FMT, FLT, and DEMP are grounded for standard I2S data, low-latency digital filtering, and de-emphasis disabled. XSMT is pulled to +3.3V to release soft mute.

#### 4.4 Inter-IC Sound (I2S) Serial Communication Bus
Communication between the ESP32-S3, ADC, and DAC takes place synchronously over the 3-wire/4-wire I2S bus at $44.1\text{ kHz}$:
- **Bit Clock (BCLK, GPIO 5):** Runs at $f_{BCLK} = 2 \cdot 32 \cdot f_s = 2.8224\text{ MHz}$, clocking each individual data bit.
- **Word Select (WS / LRCLK, GPIO 6):** Runs at $44.1\text{ kHz}$, designating Left channel when LOW and Right channel when HIGH.
- **Data Lines (DIN on GPIO 7, DOUT on GPIO 15):** Synchronous serial data streams transferred directly into and out of ESP32-S3 internal memory using Direct Memory Access (DMA), guaranteeing real-time, jitter-free audio throughput.

---

### 5. Results

1. **Audio passthrough was achieved.**
2. **Intended digital signal processing (delay and loop effect) was successfully implemented.**

---

### 6. Conclusion

A real-time embedded audio signal processing system was successfully designed and tested using the ESP32-S3 microcontroller interfaced with the PCM1808 Delta-Sigma ADC and PCM5102A DAC over the I2S bus. High-fidelity audio passthrough and digital delay/looper effects were achieved with low latency and clean conversion. The project demonstrates the practical application of oversampling converters, hardware clock synchronization, and digital audio communication in embedded instrumentation.
