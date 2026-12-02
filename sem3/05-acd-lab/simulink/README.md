# Analog Circuit Design (ACD) Lab: Simulink Simulation Models

**Department of Electronics and Communication Engineering**  
**Visvesvaraya National Institute of Technology, Nagpur**  
**Course**: ACD Lab (ECL308 / ECLA303)  
**Assigned Submissions**:
1. **Roll No. 68**: Siddharth Sharma (`BT25ECE068`) &mdash; **Circuit 34: Triangular Wave Generator**
2. **Roll No. 34**: Thrishanth Arunan (`BT25ECE034`) &mdash; **Circuit 17: PhotoFET Detector**

---

## 1. Directory Structure

```text
simulink/
│
├── Circuit34_Triangular_Wave_Generator_BT25ECE068.slx    # Modern Simulink package (Roll 68)
├── Circuit34_Triangular_Wave_Generator_BT25ECE068.mdl    # Universal ASCII model (Roll 68)
├── run_circuit34_simulation.m                            # Automated MATLAB runner & plotting script
├── Circuit34_Triangular_Wave_Generator_BT25ECE068.cir    # Multisim SPICE netlist
├── simulink_triangular_blockdiagram.png                  # Visual block diagram schematic
│
├── Circuit17_PhotoFET_Detector_BT25ECE034.slx            # Modern Simulink package (Roll 34)
├── Circuit17_PhotoFET_Detector_BT25ECE034.mdl            # Universal ASCII model (Roll 34)
├── run_circuit17_simulation.m                            # Automated MATLAB runner & plotting script
├── Circuit17_PhotoFET_Detector_BT25ECE034.cir            # Multisim SPICE netlist
└── simulink_photofet_blockdiagram.png                    # Visual block diagram schematic
```

---

## 2. Circuit 34: Triangular Wave Generator (Roll 68 &mdash; Siddharth Sharma)

### A. Circuit Specifications
* **Architecture**: Op-Amp Schmitt Trigger comparator cascaded with an Inverting Integrator in a closed feedback loop.
* **Component Values**:
  * Schmitt Trigger: $R_1 = 10.0\text{ k}\Omega$, $R_2 = 20.0\text{ k}\Omega$
  * Inverting Integrator: $R = 10.0\text{ k}\Omega$, $C = 0.05\ \mu\text{F} = 50\text{ nF}$
  * Power Supply: Dual $\pm 15.0\text{ V}$, Saturation level $V_{sat} = \pm 14.0\text{ V}$
* **Key Formulas**:
  $$\text{Upper Threshold: } V_{UT} = +\frac{R_1}{R_2} V_{sat} = +\frac{10\text{ k}}{20\text{ k}} \times 14 = +7.0\text{ V}$$
  $$\text{Lower Threshold: } V_{LT} = -\frac{R_1}{R_2} V_{sat} = -\frac{10\text{ k}}{20\text{ k}} \times 14 = -7.0\text{ V}$$
  $$\text{Peak-to-Peak Triangular Amplitude: } V_{pp} = 2 V_{UT} = 14.0\text{ V}$$
  $$\text{Oscillation Frequency: } f_o = \frac{R_2}{4 R_1 R C} = \frac{20\text{ k}}{4 \times 10\text{ k} \times 10\text{ k} \times 0.05\ \mu\text{F}} = 1000\text{ Hz} = 1.00\text{ kHz}$$

### B. Simulink Block Implementation
* **`Schmitt_Trigger_Comparator`** (`Relay` Block):
  * `OnSwitchValue`: `7.0`
  * `OffSwitchValue`: `-7.0`
  * `OnOutputValue`: `14.0`
  * `OffOutputValue`: `-14.0`
* **`Integrator_Gain_Scaling`** (`Gain` Block):
  * `Gain`: `-2000` (representing $-\frac{1}{R C}$)
* **`Continuous_Integrator`** (`Integrator` Block):
  * `InitialCondition`: `0.0`
* **`Oscilloscope_XSC1`** (`Scope` Block):
  * Channel 1: Square Wave $V_1(t)$ ($\pm 14.0\text{ V}$)
  * Channel 2: Triangular Wave $V_o(t)$ ($\pm 7.0\text{ V}$)
* **`ToWorkspace`** Blocks:
  * Logs `v_square`, `v_triangular`, and `sim_time` directly into MATLAB memory.

---

## 3. Circuit 17: PhotoFET Detector (Roll 34 &mdash; Thrishanth Arunan)

### A. Circuit Specifications
* **Architecture**: High-sensitivity optical detector combining an N-Channel PhotoFET (light-sensitive JFET) with an LM741 operational amplifier configured as an inverting Current-to-Voltage ($I$-to-$V$) transresistance amplifier.
* **Component Values**:
  * PhotoFET: Transconductance $g_m = 2.5\text{ mS}$, Gate Responsivity $\mathcal{R}_{opt} = 0.50\text{ A/W}$
  * Gate Bias: $R_G = 1.0\text{ M}\Omega$, $R_S = 1.0\text{ k}\Omega$
  * Transresistance Resistor: $R_f = 20.0\text{ k}\Omega$
  * Compensation Capacitor: $C_f = 100\text{ pF}$
  * DC Offset Compensation: $R_{comp} = R_f \parallel R_G \approx 20\text{ k}\Omega$
* **Key Formulas**:
  $$\text{Gate Photocurrent: } I_\lambda = \mathcal{R}_{opt} \cdot P_{opt}$$
  $$\text{Internal PhotoFET Current Gain: } K_{FET} = g_m \cdot R_G = (2.5\text{ mS}) \times (1.0\text{ M}\Omega) = 2500$$
  $$\text{Modulated Drain Current: } \Delta I_D = 50\ \mu\text{A at } P_{opt} = 50.0\ \mu\text{W}$$
  $$\text{Output Voltage: } V_o = \Delta I_D \cdot R_f = (50\times 10^{-6}\text{ A}) \times (20\times 10^3\ \Omega) = 1.00\text{ V}$$
  $$\text{Optical Sensitivity: } S_v = \frac{V_o}{P_{opt}} = \frac{1.00\text{ V}}{50\ \mu\text{W}} = 20.0\text{ mV}/\mu\text{W} = 20.0\text{ V/mW}$$
  $$\text{Upper Cutoff Frequency: } f_H = \frac{1}{2\pi R_f C_f} = \frac{1}{2\pi \times 20\text{ k}\Omega \times 100\text{ pF}} \approx 79.58\text{ kHz}$$
  $$\text{Rise Time: } t_r = 2.2 \tau = 2.2 \times (20\text{ k}\Omega \times 100\text{ pF}) = 4.4\ \mu\text{s}$$

### B. Simulink Block Implementation
* **`Optical_Pulse_Source`** (`PulseGenerator` Block):
  * `Amplitude`: `50e-6` ($50\ \mu\text{W}$)
  * `Period`: `0.001` ($1.0\text{ kHz}$)
  * `PulseWidth`: `50` ($50\%$ duty cycle)
* **`Optical_Responsivity_Ropt`** (`Gain` Block):
  * `Gain`: `1.0` (overall optical-to-drain conversion factor $K = 50\ \mu\text{A} / 50\ \mu\text{W} = 1.0\text{ A/W}$)
* **`LM741_Transresistance_Stage`** (`TransferFcn` Block):
  * `Numerator`: `[-20000]` ($-R_f$)
  * `Denominator`: `[2e-6 1]` ($\tau s + 1$, where $\tau = R_f C_f = 2.0\ \mu\text{s}$)
* **`Magnitude_Normalizer`** (`Gain` Block):
  * `Gain`: `-1` (normalizing inverting output to standard positive voltage $+1.00\text{ V}$)
* **`PhotoFET_Oscilloscope_XSC1`** (`Scope` Block):
  * Channel 1: Incident Optical Power $P_{opt}(t)$ ($0$ to $50\ \mu\text{W}$)
  * Channel 2: Detected Output Voltage $V_o(t)$ ($0$ to $1.00\text{ V}$)
* **`ToWorkspace`** Blocks:
  * Logs `p_opt`, `i_drain`, `v_out`, and `sim_time`.

---

## 4. How to Open and Simulate in MATLAB / Simulink

### Option A: Using the Automated MATLAB Scripts (Recommended)
Open MATLAB, navigate to `sem3/05-acd-lab/simulink/`, and run either script in the MATLAB Command Window:

```matlab
% For Roll 68 (Siddharth Sharma):
run_circuit34_simulation

% For Roll 34 (Thrishanth Arunan):
run_circuit17_simulation
```
Each script will automatically:
1. Load and execute the Simulink model (or execute the continuous-time ODE solver).
2. Plot multi-channel Oscilloscope traces, transfer curves, and frequency spectra.
3. Print full verification metrics and percentage errors against the theoretical values.

### Option B: Opening the Simulink Graphical Canvas Directly
In the MATLAB Command Window:
```matlab
% Modern format (.slx):
open_system('Circuit34_Triangular_Wave_Generator_BT25ECE068.slx');
open_system('Circuit17_PhotoFET_Detector_BT25ECE034.slx');

% Or universal format (.mdl):
open_system('Circuit34_Triangular_Wave_Generator_BT25ECE068.mdl');
open_system('Circuit17_PhotoFET_Detector_BT25ECE034.mdl');
```
Click **Run** (or press `Ctrl+T`) to simulate, and double-click the **Scope** blocks to view the real-time oscilloscope traces.

---

## 5. How to Import into Multisim
For students or faculty using NI Multisim:
1. Open NI Multisim.
2. Select **File $\rightarrow$ Open** (or **Transfer $\rightarrow$ Import SPICE Netlist**).
3. Select `Circuit34_Triangular_Wave_Generator_BT25ECE068.cir` or `Circuit17_PhotoFET_Detector_BT25ECE034.cir`.
4. Multisim will automatically construct the schematic wires and instrument probes.
