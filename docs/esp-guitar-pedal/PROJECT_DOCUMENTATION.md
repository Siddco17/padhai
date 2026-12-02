# ESP32-S3 Digital Guitar Pedal — Project Documentation

**Repository:** [github.com/jaywalk11/esp-guitar-pedal](https://github.com/jaywalk11/esp-guitar-pedal)  
**Target Platform:** ESP32-S3-WROOM-1 (N16R8 — 16 MB Flash, 8 MB Octal PSRAM)  
**Target Application:** High-Fidelity Programmable Digital Stompbox (Delay with Soft-Clipping, Looper, AFE Buffer)  
**Academic / Club Track:** VNIT ECE Mini-Project & Technical Club Open-Round Engineering Project

---

## 1. Executive Summary & Architecture Overview

The **ESP32-S3 Guitar Pedal** is an embedded real-time audio digital signal processing (DSP) system designed to process passive electric guitar signals with low latency, studio-grade dynamic range, and digital effect flexibility.

The project bridges three core engineering domains:
1. **Analog Signal Conditioning (AFE):** JFET-input buffer providing $\ge 1\text{ M}\Omega$ input impedance and mid-rail DC bias for single-supply ADC conversion.
2. **Mixed-Signal High-Resolution Conversion:** Dedicated TI PCM1808 (24-bit $\Delta\Sigma$ ADC) and TI PCM5102A (32-bit $\Delta\Sigma$ DAC) interfaced over standard digital audio Inter-IC Sound (I2S) with DMA streaming.
3. **Real-Time DSP & Memory Architecture:** ESP32-S3 running at 240 MHz utilizing external 8 MB Octal PSRAM for long circular buffer delay lines, non-linear saturation ($\tanh$), peak dynamic limiting, and DC-offset filtering.

```
+----------------------------------------------------------------------------------------------------+
|                                         SIGNAL CHAIN ARCHITECTURE                                   |
+----------------------------------------------------------------------------------------------------+

 [Guitar] 
    │ (High-Z, ~100mV-1V peak, 10k-50k source Z)
    ▼
 [TL072 JFET Input Buffer] ────► 1 MΩ Zin, AC Coupling (0.1µF), Vcc/2 (1.65V) Bias Divider
    │ (Low-Z output, 0 - 3.3V centered at 1.65V)
    ▼
 [TI PCM1808 ADC] ─────────────► 24-bit 44.1 kHz Delta-Sigma Sampling (Hardware Slave Mode)
    │
    │ I2S Bus (MCLK: GPIO2, BCLK: GPIO5, WS: GPIO6, DIN: GPIO15)
    ▼
 [ESP32-S3 Dual-Core DSP] ─────► DMA Ping-Pong Buffer (256 samples)
    │                             ├── Noise Gate Thresholding (deadband 8000)
    │                             ├── Float Normalization & Headroom Padding
    │                             ├── 8 MB Octal PSRAM Circular Delay Line (2.0s max)
    │                             ├── Non-Linear Soft Saturation: tanhf(dry + wet * feedback)
    │                             ├── Attack/Release Dynamic Peak Limiter
    │                             └── DC-Blocking IIR Filter: y[n] = x[n] - x[n-1] + 0.995*y[n-1]
    │
    │ I2S Bus (DOUT: GPIO7, Shared BCLK/WS/MCLK)
    ▼
 [TI PCM5102A DAC] ────────────► 32-bit Delta-Sigma Conversion (Internal PLL Mode, Charge-Pump Rail)
    │ (2.1 Vrms Ground-Centered True Bipolar Line Out)
    ▼
 [TL072 Output Buffer Stage] ──► Low-Z reconstruction / Line-Out Driver (~100 Ω)
    │
    ▼
 [Guitar Amp / Audio Interface]
```

---

## 2. Complete Hardware Specifications & Bill of Materials (BOM)

### 2.1 Bill of Materials Breakdown

| Component | Part / Spec | Function in Circuit | Critical Design Consideration |
|---|---|---|---|
| **MCU** | ESP32-S3-N16R8 | Core DSP, I2S Master, Control Logic | 16 MB Flash, 8 MB Octal PSRAM required for uncompressed delay/loop buffers |
| **ADC** | Texas Instruments PCM1808 | Single-ended Stereo 24-bit $\Delta\Sigma$ ADC | Requires dedicated system master clock (MCLK = $256 \times f_s = 11.2896\text{ MHz}$) |
| **DAC** | Texas Instruments PCM5102A | Stereo 32-bit 384 kHz $\Delta\Sigma$ DAC | Integrated charge pump produces true ground-centered bipolar output; internal PLL mode |
| **Op-Amp** | TI TL072 (Dual Op-Amp) | Input buffer + Output line driver | JFET inputs ($10^{12}\,\Omega$ input resistance, $I_B \approx 65\text{ pA}$) prevent tone loading |
| **LDO Regulator** | AMS1117-3.3 | DC 5V/9V to 3.3V Step-down | Powers ESP32, ADC, DAC, and bias divider; heat dissipation considerations |
| **Potentiometers** | 2x 100k Linear (B100K) | Live parameter control (Mix, Feedback/Time)| Wired exclusively to **ADC1** pins (GPIO1, GPIO3) to avoid Wi-Fi/SAR2 conflicts |
| **Display** | 1.3" I2C OLED (SH1106 / SSD1306) | UI / Preset / BPM / Status display | 4-pin I2C bus (SDA: GPIO8, SCL: GPIO18) with $4.7\text{ k}\Omega$ pull-ups |
| **Footswitches** | 2x 3PDT Latching + 1x SPST Momentary | Bypass / Mode select + Tap-Tempo / Loop trigger | Debounced via firmware; pull-up configured |
| **Jacks** | 2x 6.35 mm (1/4") TRS/TS Jacks | Instrument Input and Output | Isolated chassis ground to avoid earth ground hum |
| **Passives** | $1\text{ M}\Omega$ Resistor | Input impedance definition | Fixes DC bias point at input grid and prevents pickup floating |
| **Passives** | 2x $100\text{ k}\Omega$ Resistors | Mid-rail bias divider | Generates virtual ground $V_{ref} = 3.3\text{V} / 2 = 1.65\text{V}$ |
| **Passives** | $0.1\,\mu\text{F}$ & $10\,\mu\text{F}$ Film/Ceramic Caps | AC coupling & supply rail decoupling | Removes DC offset from guitar pickups and bypasses high-frequency supply ripple |

---

## 3. Hardware Interfacing & Pin Mapping

### 3.1 Pin Assignment Matrix

| Subsystem | Signal Name | ESP32-S3 GPIO | Direction / Type | Hardware Configuration / Target Pin |
|---|---|---|---|---|
| **I2S Bus** | MCLK (Master Clock) | **GPIO 2** | Output (Clock) | PCM1808 Pin 6 (SCK) — 11.2896 MHz ($256 \cdot f_s$) |
| **I2S Bus** | BCLK (Bit Clock) | **GPIO 5** | Output (Clock) | PCM1808 Pin 7 (BCK) & PCM5102 Pin 2 (BCK) — 2.8224 MHz |
| **I2S Bus** | WS / LRCLK (Word Select) | **GPIO 6** | Output (Clock) | PCM1808 Pin 8 (LRCK) & PCM5102 Pin 3 (LRCK) — 44.1 kHz |
| **I2S Bus** | DIN (Audio In from ADC) | **GPIO 15** | Input (Data) | PCM1808 Pin 9 (DOUT) |
| **I2S Bus** | DOUT (Audio Out to DAC) | **GPIO 7** | Output (Data) | PCM5102 Pin 4 (DIN) |
| **I2C Display** | I2C SDA | **GPIO 8** | Bi-directional | 1.3" OLED SDA (with internal/external pull-up) |
| **I2C Display** | I2C SCL | **GPIO 18** | Output (Clock) | 1.3" OLED SCL |
| **Controls** | Pot 1 (Mix / Level) | **GPIO 3** | Analog Input | ADC1 Channel 2 (Safe from Wi-Fi interference) |
| **Controls** | Pot 2 (Feedback / Depth) | **GPIO 1** | Analog Input | ADC1 Channel 0 (Safe from Wi-Fi interference) |
| **Footswitches**| Footswitch 1 (3PDT Select) | **GPIO 11** | Digital Input | Internal Pull-up enabled; active LOW |
| **Footswitches**| Footswitch 2 (Tap-Tempo) | **GPIO 12** | Digital Input | Internal Pull-up enabled; active LOW |
| **Footswitches**| Momentary (Loop Trigger) | **GPIO 13** | Digital Input | External cable-routed footswitch; pull-up enabled |
| **Status LED** | Onboard Diagnostic LED | **GPIO 21** | Digital Output | Visual heartbeat / status indicator |

### 3.2 Codec Hardware Configuration Strapping

#### PCM1808 (ADC):
- `MD0` (Pin 3), `MD1` (Pin 4): Tied to **GND** $\implies$ I2S Slave Mode (24-bit standard).
- `FMT` (Pin 5): Tied to **GND** $\implies$ I2S Format Output.
- `BYPAS` (Pin 11): Decoupled with $10\,\mu\text{F} \parallel 0.1\,\mu\text{F}$ to analog ground.

#### PCM5102A (DAC):
- `SCK` (Pin 12): Tied to **GND** $\implies$ **Enables Internal PLL Mode**. The DAC automatically synthesizes its internal high-frequency system clock from the incoming Bit Clock (BCK), removing the requirement for a physical MCLK trace to the DAC.
- `FMT` (Pin 13): Tied to **GND** $\implies$ Standard I2S Format (MSB-first, 1-bit BCLK delay).
- `FLT` (Pin 14): Tied to **GND** $\implies$ Normal latency digital filter (FIR filter mode).
- `DEMP` (Pin 15): Tied to **GND** $\implies$ De-emphasis filter disabled.
- `XSMT` (Pin 16): Tied to **3.3V** $\implies$ Soft Unmute enabled (grounding mutes output smoothly).

---

## 4. Analog Front-End (AFE) Circuit Theory

```
Guitar In ────||────+────────────+─────► Non-Inverting Op-Amp Pin (+)
           Cin=0.1µF│            │
                   [Rin=1M]     [R1=100k]
                    │            │
                   GND          +3.3V Rail
                                 │
                                [R2=100k]
                                 │
                                GND
```

1. **Input Impedance Matching:**
   A standard passive electric guitar pickup consists of thousands of wire turns around permanent magnets, forming an equivalent circuit of an AC voltage source in series with an inductor ($L \approx 2\text{ to }6\text{ H}$), a series resistor ($R \approx 6\text{ to }15\text{ k}\Omega$), and parallel cable/winding capacitance ($C \approx 500\text{ to }1000\text{ pF}$).
   This forms a second-order underdamped low-pass filter with a resonant peak typically between $2\text{ kHz}$ and $4.5\text{ kHz}$. If loaded by a conventional line-in impedance ($10\text{ k}\Omega - 47\text{ k}\Omega$), the damping factor surges, collapsing the resonant peak and attenuating high frequencies ("tone suck"). The $1\text{ M}\Omega$ input resistance preserves the pickup's natural frequency response.

2. **Single-Supply Biasing & AC Coupling:**
   Because the system operates from a unipolar $+3.3\text{V}$ supply, negative excursions of the guitar signal would cause clipping and substrate diode conduction in the PCM1808.
   The dual $100\text{ k}\Omega$ divider establishes a virtual ground reference:
   $$V_{ref} = V_{CC} \times \frac{R_2}{R_1 + R_2} = 3.3\text{V} \times \frac{100\text{k}}{200\text{k}} = 1.65\text{V}$$
   The input coupling capacitor $C_{in} = 0.1\,\mu\text{F}$ blocks any external DC voltage while forming a high-pass filter:
   $$f_{c} = \frac{1}{2\pi R_{in} C_{in}} = \frac{1}{2\pi \times 1\text{ M}\Omega \times 0.1\,\mu\text{F}} \approx 1.59\text{ Hz}$$
   Since the lowest fundamental frequency on a standard-tuned guitar is Low E ($E_2 \approx 82.41\text{ Hz}$), $1.59\text{ Hz}$ passes all audio frequencies with zero phase distortion in the audible band.

---

## 5. Firmware & DSP Architecture

The firmware (`guitar_pedal_effects.ino`) leverages the ESP-IDF standard I2S driver (`driver/i2s_std.h`) with FreeRTOS DMA background transfers.

### 5.1 Real-Time Audio Processing Pipeline

```
[I2S RX DMA] ──► Read 256 Stereo Frames (32-bit int)
                   │
                   ▼
[Noise Gate] ──► Threshold = 8000. Values below |8000| set to 0
                   │
                   ▼
[Float Normalization] ──► sample = (sampleL + sampleR) / 2.0 * (1 / 2^31) * 0.8
                   │
                   ▼
[PSRAM Delay Line] ────► Read from (WriteIdx - DelaySamples) % MaxSamples
                   │     Write to DelayBuffer[WriteIdx]:
                   │     toStore = tanhf(sample + delayed * feedback)
                   │     Mix: processed = sample*(1 - mix) + delayed*mix
                   │
                   ▼
[Peak Limiter] ────────► Envelope Follower (Attack=0.35, Release=0.0005)
                   │     Threshold = 0.95. Dynamic attenuation applied
                   │
                   ▼
[DC-Block Filter] ─────► y[n] = x[n] - x[n-1] + 0.995 * y[n-1]
                   │
                   ▼
[Hard Clamp & Quantize] ► Clamp [-1.0, 1.0] -> Scale to int32_t -> Dual Channel
                   │
                   ▼
[I2S TX DMA] ──► Write 256 Stereo Frames to PCM5102A DAC
```

### 5.2 Mathematical Analysis of DSP Blocks

#### A. Soft-Saturation via Hyperbolic Tangent ($\tanh$):
In digital delay algorithms, setting feedback $\ge 1.0$ causes mathematical divergence (infinite overflow or harsh integer wrapping). To solve this, the feedback path employs:
$$\text{toStore} = \tanh(x) \quad \text{where } x = \text{sample} + \text{delayed} \times \text{feedback}$$
- **Mathematical Bound:** For all $x \in (-\infty, +\infty)$, $\tanh(x) \in (-1.0, +1.0)$.
- **Harmonic Profile:** Taylor series expansion around $x = 0$:
  $$\tanh(x) \approx x - \frac{x^3}{3} + \frac{2x^5}{15} - \dots$$
  This generates natural odd harmonics (3rd, 5th, etc.) identical to the dynamic compression of vintage analog tape machines and overdriven triode vacuum tubes.

#### B. Dynamic Peak Limiter / Envelope Follower:
Tracks the absolute peak magnitude using an asymmetric first-order leaky peak detector:
$$\text{env}[n] = \begin{cases} \text{env}[n-1] + \alpha_{att} \cdot (|x[n]| - \text{env}[n-1]), & \text{if } |x[n]| > \text{env}[n-1] \\ \text{env}[n-1] + \alpha_{rel} \cdot (|x[n]| - \text{env}[n-1]), & \text{if } |x[n]| \le \text{env}[n-1] \end{cases}$$
With $\alpha_{att} = 0.35$ (fast attack to catch transients) and $\alpha_{rel} = 0.0005$ (slow transparent recovery).
Gain factor:
$$G[n] = \begin{cases} \frac{0.95}{\text{env}[n]}, & \text{if } \text{env}[n] > 0.95 \\ 1.0, & \text{otherwise} \end{cases}$$

#### C. DC-Blocking IIR Filter:
Non-linear operations like $\tanh$ and ADC DC offsets introduce non-zero mean values that waste dynamic range and cause thumps.
The difference equation implemented is:
$$y[n] = x[n] - x[n-1] + R \cdot y[n-1] \quad (R = 0.995)$$
Taking the Z-transform:
$$Y(z) = X(z)(1 - z^{-1}) + R \cdot z^{-1} Y(z)$$
$$H(z) = \frac{Y(z)}{X(z)} = \frac{1 - z^{-1}}{1 - 0.995 z^{-1}}$$
- **Poles and Zeros:**
  - Zero at $z = 1$ ($\omega = 0$, infinite attenuation at DC).
  - Pole at $z = 0.995$ (strictly inside unit circle, stable).
- **Cutoff Frequency:**
  $$f_c \approx \frac{(1 - R) \cdot f_s}{2\pi} = \frac{(1 - 0.995) \cdot 44100}{2\pi} \approx \frac{220.5}{6.283} \approx 35.1\text{ Hz}$$
  This suppresses sub-audible DC drift while leaving the guitar's lowest fundamental ($E_2 \approx 82.4\text{ Hz}$) untouched.

---

## 6. Memory Allocation & PSRAM Strategy

The ESP32-S3 internal SRAM is 512 KB, of which only $\sim 300\text{ KB}$ is available for application heap.
- Storing uncompressed 16-bit audio at $44.1\text{ kHz}$ requires:
  $$\text{Data Rate} = 44100\text{ samples/sec} \times 2\text{ bytes/sample} = 88.2\text{ KB/s}$$
- Internal SRAM could at best hold $\sim 2.5\text{ seconds}$ of mono audio, leaving zero heap for OS overhead.
- By utilizing the **8 MB Octal PSRAM** via `heap_caps_malloc(..., MALLOC_CAP_SPIRAM)`:
  - 2-second delay requires: $88200 \times 2\text{ bytes} = 176.4\text{ KB}$.
  - A 60-second looper requires: $60 \times 88200 = 5.292\text{ MB}$, easily fitting inside the 8 MB memory map with ample room for undo/overdub layers!

---

## 7. Verification & Diagnostic Test Firmware

The repository includes modular diagnostic sketches used to isolate hardware stages during bring-up:

1. **`DACtest.ino` (Direct Digital Synthesis Audio Output Test):**
   - Synthesizes a pure 440 Hz sinusoidal test tone (`TONE_FREQ = 440.0f`) using software phase accumulation:
     $$\Delta\theta = \frac{2\pi \cdot 440}{44100} \approx 0.06269\text{ rad/sample}$$
   - Outputs over I2S to the PCM5102A DAC.
   - Verifies DAC functionality, internal PLL lock, power rails, and output jack wiring without requiring an external instrument.

2. **`ADCtest.ino` (Pass-Through Loopback Test):**
   - Reads incoming frames from PCM1808 ADC via DMA, applies a noise gate, and immediately writes the raw samples to PCM5102A DAC.
   - Validates the entire analog input buffer, MCLK clock generation, and ADC-to-DAC pass-through timing with minimal latency ($\sim 5.8\text{ ms}$).

---

## 8. Development Roadmap & Next Milestones

- [x] Sourcing of components and perfboard prototype validation
- [x] ADC and DAC I2S clocking and DMA driver integration
- [x] Real-time delay algorithm with $\tanh$ soft-clipping and DC blocker
- [ ] Active looper state machine (Record $\to$ Play $\to$ Overdub $\to$ Clear) in PSRAM
- [ ] Tap-tempo footswitch ISR with rolling average delta calculation
- [ ] 1.3" OLED UI rendering (State, Delay Time, Feedback %, Mix %)
- [ ] KiCad schematic capture, PCB layout, and 1590BB aluminum stompbox enclosure integration
