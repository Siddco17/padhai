---
title: "MNI Course Assignment: PT100 RTD — Handwritten Submission Master Manuscript"
course: "ECL204 / EEL201 — Measurement and Instrumentation"
topic: "Group 7: Temperature Transducers — PT100 Resistance Temperature Detector (RTD)"
department: "Department of Electronics & Communication Engineering"
institution: "Visvesvaraya National Institute of Technology (VNIT), Nagpur"
semester: "Autumn Term (3rd Semester B.Tech)"
format: "Handwritten-Ready Transcription Master (Optimized for 6 A4 Sheets)"
status: "Completed & Ready to Transcribe"
---

# VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR
## DEPARTMENT OF ELECTRONICS & COMMUNICATION ENGINEERING
### Course: ECL204 / EEL201 — Measurement and Instrumentation
### ASSIGNMENT TOPIC: TEMPERATURE TRANSDUCERS (PT100 RESISTANCE TEMPERATURE DETECTOR)

> **STUDENT TRANSCRIPTION GUIDE:**
> This document is structured into **6 discrete pages** matching standard A4 ruled or blank assignment sheets.
> - **Blue Pen:** Body text, definitions, explanations, and calculations.
> - **Black Pen:** Headings, subheadings, equation numbers, and table borders.
> - **Pencil & Ruler:** Circuit schematics, construction sketches, and final answer result boxes.

---

# [SHEET 1 / PAGE 1]: Title Block, Operating Principle & DIN Alpha

### Candidate & Submission Metadata Block
| Parameter | Submission Details |
|:---|:---|
| **Student Name / Roll Number** | `[Your Name]` / `BT25ECE...` |
| **Course Code & Title** | ECL204 / EEL201 — Measurement and Instrumentation |
| **Branch / Semester** | B.Tech Electronics & Communication Engineering / 3rd Semester |
| **Assigned Group Scope** | Group 7: RTD Construction, 2/3/4-Wire Circuits, PT100 CVD Modeling, Signal Conditioning & Numericals |
| **Date of Submission** | November 2026 |

---

### 1. Objective & Scope
To formulate the microscopic physical principles of platinum resistance thermometry, analyze Callendar-Van Dusen calibration models, mathematically derive lead wire cancellation in 2-wire, 3-wire (Siemens bridge), and 4-wire (Kelvin) topologies, evaluate self-heating thermal dissipation limits, and solve five industrial design problems.

---

### 2. Fundamental Operating Principle (Drude-Lorentz Conduction Theory)
Resistance Temperature Detectors (RTDs) are passive, contact transducers whose electrical resistivity increases monotonically with temperature. This positive temperature coefficient (PTC) is governed by solid-state electron-phonon scattering.

#### 2.1 Drude-Lorentz Metallic Resistivity Model
$$\rho = \frac{m_e}{n_e \cdot e^2 \cdot \tau_c}$$

- $m_e$: Electron effective mass ($9.109 \times 10^{-31}\,\text{kg}$)
- $e$: Elementary charge ($1.602 \times 10^{-19}\,\text{C}$)
- $n_e$: Conduction electron density ($\approx 10^{28}\,\text{m}^{-3}$, constant in pure metals)
- $\tau_c$: Mean relaxation time between scattering collisions

**Physical Mechanism:** As temperature increases, lattice ions undergo vigorous thermal oscillations around their crystal sites, generating quantized vibrational waves (**phonons**). Free conduction electrons collide inelastically with these phonons, drastically shortening the mean relaxation time $\tau_c$. Consequently, bulk electrical resistivity $\rho$ increases proportionally with temperature.

#### 2.2 Why Platinum (Pt) is the Metrological Standard
1. **Chemical Inertness & Corrosion Resistance:** Does not oxidize or corrode even at $850^\circ\text{C}$, preventing long-term drift.
2. **Superior Linearity:** Demonstrates the most linear and repeatable $R-T$ relationship among all common RTD metals (Cu, Ni, Balco) across $-200^\circ\text{C}$ to $+850^\circ\text{C}$.
3. **High Melting Point ($1768.3^\circ\text{C}$):** Ensures mechanical rigidity and immunity to thermal annealing.
4. **Convenient Bulk Resistivity ($\rho \approx 10.6\,\mu\Omega\cdot\text{cm}$ at $0^\circ\text{C}$):** Allows compact fabrication of $100\,\Omega$ sensors without impractically long microscopic wires.

---

### 3. PT100 Specifications & DIN Alpha ($\alpha$) Formulation
- **Pt:** Platinum metallurgy of the sensing element.
- **100:** Nominal base resistance of exactly $R_0 = 100.00\,\Omega$ at the ice point ($0.00^\circ\text{C}$).

Under **IEC 60751 / DIN EN 60751**, the fundamental temperature coefficient of resistance (DIN Alpha) is defined between $0^\circ\text{C}$ (ice point) and $100^\circ\text{C}$ (steam point):

$$\alpha = \frac{R_{100} - R_0}{100 \cdot R_0} = \frac{138.51\,\Omega - 100.00\,\Omega}{100 \times 100.00\,\Omega} = 0.00385055\,\Omega/\Omega/^\circ\text{C} \approx 0.00385\,\text{K}^{-1}$$

The nominal sensitivity is $\frac{dR}{dT} \approx 0.385\,\Omega/^\circ\text{C}$ near $0^\circ\text{C}$.

---

# [SHEET 2 / PAGE 2]: CVD Equations, Construction & Tolerances

### 4. Callendar-Van Dusen (CVD) Mathematical Model
For precision wide-span industrial thermometry, non-linearities are corrected using the Callendar-Van Dusen formulation:

- **For $0^\circ\text{C} \le T \le +850^\circ\text{C}$ (Positive Span):**
  $$R(T) = R_0 \cdot \left[ 1 + A \cdot T + B \cdot T^2 \right]$$

- **For $-200^\circ\text{C} \le T < 0^\circ\text{C}$ (Sub-Zero Span):**
  $$R(T) = R_0 \cdot \left[ 1 + A \cdot T + B \cdot T^2 + C \cdot (T - 100) \cdot T^3 \right]$$

**IEC 60751 Numerical Constants:**
- $A = 3.9083 \times 10^{-3}\,^\circ\text{C}^{-1}$
- $B = -5.7750 \times 10^{-7}\,^\circ\text{C}^{-2}$ *(Negative sign accounts for slight downward curvature of platinum resistivity at high temperatures)*
- $C = -4.1830 \times 10^{-12}\,^\circ\text{C}^{-4}$

---

### 5. Physical Construction: Wire-Wound vs. Thin-Film

> ✏️ **Pencil Sketch Tip:** On the left side of your sheet, sketch a cylindrical tube with an internal zigzag coil (Wire-Wound); on the right side, sketch a 2mm × 2mm square with a serpentine meander line connecting two lead pads (Thin-Film). Reference: `pt100_handwritten_construction.png`.

| Feature | Wire-Wound RTD | Thin-Film RTD |
|:---|:---|:---|
| **Element Geometry** | Fine Pt wire ($20\,\mu\text{m}$) wound bifilar on alumina mandrel | Sub-micron Pt film ($0.1\,\mu\text{m}$) sputtered on ceramic substrate |
| **Encapsulation** | Compacted MgO powder inside stainless steel sheath | Laser-trimmed meander path with glass passivation glaze |
| **Operating Range** | $-200^\circ\text{C}$ to $+850^\circ\text{C}$ (Widest Span) | $-50^\circ\text{C}$ to $+500^\circ\text{C}$ (Compact Span) |
| **Long-Term Drift** | $< 0.01^\circ\text{C} / \text{year}$ (Metrology Standard) | $< 0.05^\circ\text{C} / \text{year}$ |
| **Vibration Tolerance** | Moderate (vulnerable to high shock) | Exceptional (withstands up to 30g vibration) |
| **Thermal Response ($\tau$)** | Slower ($\tau \approx 1.5 - 5.0\,\text{s}$) | Ultra-Fast ($\tau < 0.2 - 0.5\,\text{s}$) |

---

### 6. IEC 60751 Accuracy / Tolerance Classes
The standard defines four precision tolerance tiers based on Maximum Permissible Error (MPE):

| Tolerance Class | Temperature Span | Maximum Permissible Error Formula | Tolerance at $100^\circ\text{C}$ |
|:---:|:---:|:---|:---:|
| **Class AA (1/3 DIN)** | $0^\circ\text{C}$ to $+150^\circ\text{C}$ | $\pm (0.10 + 0.0017 \cdot \|t\|)\,^\circ\text{C}$ | $\pm 0.27^\circ\text{C}$ ($\pm 0.10\,\Omega$) |
| **Class A** | $-30^\circ\text{C}$ to $+300^\circ\text{C}$ | $\pm (0.15 + 0.0020 \cdot \|t\|)\,^\circ\text{C}$ | $\pm 0.35^\circ\text{C}$ ($\pm 0.13\,\Omega$) |
| **Class B (Standard)** | $-50^\circ\text{C}$ to $+500^\circ\text{C}$ | $\pm (0.30 + 0.0050 \cdot \|t\|)\,^\circ\text{C}$ | $\pm 0.80^\circ\text{C}$ ($\pm 0.30\,\Omega$) |
| **Class C** | $-50^\circ\text{C}$ to $+600^\circ\text{C}$ | $\pm (0.60 + 0.0100 \cdot \|t\|)\,^\circ\text{C}$ | $\pm 1.60^\circ\text{C}$ ($\pm 0.60\,\Omega$) |

---

# [SHEET 3 / PAGE 3]: Lead Wire Topologies & Mathematical Derivations

> ✏️ **Pencil Sketch Tip:** Draw the 3 circuit diagrams cleanly across the page width:
> 1. **2-Wire:** Digital meter connected to $R_T$ through two leads with series resistance $R_{L1}, R_{L2}$.
> 2. **3-Wire:** 4-arm diamond bridge with $R_1, R_2$ on top, $R_3$ on bottom-left, and $R_T$ on bottom-right, with 3 leads marked $r$.
> 3. **4-Wire:** Constant current loop $I_{ex}$ on outer terminals, high-impedance voltmeter $V$ on inner terminals. Reference: `pt100_handwritten_topologies.png`.

### 7. Lead Wire Error & Circuit Topologies

#### 7.1 2-Wire Topology (Uncompensated)
The readout instrument measures the total series loop:
$$R_{meas} = R_T + R_{L1} + R_{L2} = R_T + 2 R_L$$

Induced temperature error:
$$\Delta T_{error} = \frac{2 R_L}{\alpha \cdot R_0} = \frac{2 R_L}{0.385}\,^\circ\text{C}$$

*Example:* A $50\,\text{m}$ copper extension wire ($R_L = 2.0\,\Omega$) produces:
$$\Delta T = \frac{2 \times 2.0}{0.385} = +10.39^\circ\text{C}$$
*Conclusion:* Unacceptable for industrial automation due to heavy positive bias and ambient temperature cable drift.

---

#### 7.2 3-Wire Configuration (Siemens Bridge Industrial Standard)
Lead 1 is in series with bridge balance arm $R_3$, Lead 2 is in series with RTD $R_T$, and Lead 3 connects to the high-input-impedance detector:

$$\frac{R_1}{R_2} = \frac{R_3 + r_1}{R_T + r_2}$$

For symmetrical ratio arms ($R_1 = R_2$):
$$R_3 + r_1 = R_T + r_2$$

Because conductors 1 and 2 share identical length, diameter, and temperature inside the same cable sheath ($r_1 = r_2 = r$):
$$R_3 + r = R_T + r \implies R_T = R_3$$

**Mathematical Proof of Cancellation:** The lead wire resistances cancel out identically at null balance! Detector lead $r_3$ carries zero current ($I_{sense} \approx 0$), producing zero voltage drop.

---

#### 7.3 4-Wire Configuration (Kelvin 4-Terminal Sensing)
Two outer excitation leads drive a constant excitation current $I_{ex}$. Two inner sense leads route directly to a high-impedance instrumentation voltmeter ($Z_{in} > 10^{12}\,\Omega$):

1. High input impedance condition: $Z_{in} \to \infty \implies I_{sense} \approx 0\,\text{A}$.
2. Voltage drop across sense lead resistance: $V_{drop} = I_{sense} \cdot R_L = 0\,\text{V}$.
3. Measured terminal voltage: $V_{meas} = I_{ex} \cdot R_T$.
4. True RTD resistance determination:
   $$R_T = \frac{V_{meas}}{I_{ex}}$$

**Result:** Absolute 100% immunity to lead wire resistances, contact corrosion, and temperature gradients along cables.

---

# [SHEET 4 / PAGE 4]: Signal Conditioning & Sensor Comparison Matrix

### 8. Signal Conditioning & Self-Heating Thermal Limits

#### 8.1 Joule Self-Heating & Dissipation Constant
Passing excitation current $I_{ex}$ dissipates electrical power inside the sensor:
$$P_D = I_{ex}^2 \cdot R_T$$

This causes an internal temperature rise above ambient:
$$\Delta T_{self} = \frac{P_D}{\delta} = \frac{I_{ex}^2 \cdot R_T}{\delta}$$

- $\delta$: Thermal dissipation constant ($\text{mW}/^\circ\text{C}$).
- In stagnant air: $\delta_{air} \approx 2 - 5\,\text{mW}/^\circ\text{C}$
- In stirred fluid: $\delta_{fluid} \approx 50 - 100\,\text{mW}/^\circ\text{C}$

> **Golden Design Rule:** Maintain excitation current $I_{ex} \le 1.0\,\text{mA}$ (typically $100\,\mu\text{A}$ to $500\,\mu\text{A}$) to restrict self-heating error to $\Delta T_{self} < 0.02^\circ\text{C}$.

---

#### 8.2 Complete Signal Conditioning Stage (0 to 5 V Output)

> ✏️ **Pencil Sketch Tip:** Draw a Wheatstone bridge excited by $V_{ex} = 2.50\,\text{V}$ with upper resistors $R_1=R_2=2.4\,\text{k}\Omega$, lower resistors $R_3=100\,\Omega$ and $R_T$. Connect bridge nodes A and B to an OP07 op-amp differential amplifier ($R_{in}=10\,\text{k}\Omega, R_f=562\,\text{k}\Omega$). Reference: `pt100_handwritten_signal_conditioning.png`.

1. **Differential Bridge Unbalance:**
   $$\Delta V_{br} = V_B - V_A = V_{ex} \cdot \left[ \frac{R_T}{R_2 + R_T} - \frac{R_3}{R_1 + R_3} \right]$$

2. **Differential Op-Amp Output:**
   $$V_o = A_v \cdot \Delta V_{br} = \left(\frac{R_f}{R_{in}}\right) \cdot \Delta V_{br}$$

---

### 9. Comprehensive Temperature Sensor Comparison Matrix

| Feature / Metric | PT100 RTD | NTC Thermistor | Thermocouple (Type K) | Semiconductor (LM35) |
|:---|:---|:---|:---|:---|
| **Operating Range** | $-200^\circ\text{C}$ to $+850^\circ\text{C}$ | $-50^\circ\text{C}$ to $+150^\circ\text{C}$ | $-200^\circ\text{C}$ to $+1250^\circ\text{C}$ | $-55^\circ\text{C}$ to $+150^\circ\text{C}$ |
| **Linearity** | Exceptionally High | Extremely Non-Linear (Exp) | Moderate (S-curve) | Perfectly Linear |
| **Sensitivity** | $\approx 0.385\,\Omega/^\circ\text{C}$ (Low) | $\approx -4\,\% / ^\circ\text{C}$ (Very High) | $\approx 41\,\mu\text{V}/^\circ\text{C}$ (Very Low) | $10.0\,\text{mV}/^\circ\text{C}$ (High) |
| **Long-Term Drift** | $< 0.01^\circ\text{C} / \text{year}$ (Best) | Moderate ($0.2^\circ\text{C}/\text{yr}$) | High ($0.5 - 1.5^\circ\text{C}/\text{yr}$) | $< 0.1^\circ\text{C} / \text{year}$ |
| **Cold Junction Comp.** | Not Required | Not Required | **Strictly Mandatory** | Not Required |
| **System Cost** | Moderate to High | Low | Low | Very Low |

---

# [SHEET 5 / PAGE 5]: Solved Numerical Problems 1, 2, and 3

### 10. Solved Industrial Numerical Problems (Part I)

#### PROBLEM 1: 3-Wire vs. 2-Wire Lead Resistance Error Analysis
**Statement:** A 3-wire RTD installation monitors a process pipeline. RTD model: $R_T = 100(1 + 0.00385\cdot T)\,\Omega$. Connecting cable resistance: $R_{lead} = 2.0\,\Omega$ per line. Operating temperature: $T = 100^\circ\text{C}$.
Find: (1) Actual RTD resistance; (2) Measured resistance in 2-wire topology; (3) Apparent indicated temperature; (4) Absolute and percentage measurement error; (5) Prove 3-wire Siemens bridge compensation.

**Step-by-Step Solution:**
1. **Actual RTD Resistance at $100^\circ\text{C}$:**
   $$R_T(100^\circ\text{C}) = 100 \cdot [1 + 0.00385 \times 100] = 100 \cdot [1 + 0.385] = 138.50\,\Omega$$
2. **2-Wire Measured Resistance:**
   $$R_{meas, 2wire} = R_T + 2 R_{lead} = 138.50 + 2(2.0) = 142.50\,\Omega$$
3. **Apparent Indicated Temperature:**
   $$142.50 = 100 \cdot (1 + 0.00385 \cdot T_{ind}) \implies T_{ind} = \frac{1.4250 - 1}{0.00385} = \frac{0.4250}{0.00385} = 110.39^\circ\text{C}$$
4. **Error Determination:**
   $$\Delta T = T_{ind} - T_{actual} = 110.39^\circ\text{C} - 100.00^\circ\text{C} = +10.39^\circ\text{C}$$
   $$\%\ \text{Error} = \frac{+10.39}{100.00} \times 100\% = +10.39\%$$
5. **3-Wire Siemens Bridge Compensation:**
   In a symmetrical bridge with $R_1 = R_2$:
   $$R_3 + R_{lead1} = R_T + R_{lead2} \implies R_3 + 2.0\,\Omega = R_T + 2.0\,\Omega \implies R_T = R_3 = 138.50\,\Omega$$
   $$T_{measured} = 100.00^\circ\text{C}, \quad \text{Net Error} = 0.00^\circ\text{C} \quad \text{(Exact Compensation)}$$

> 📦 **FINAL RESULT (PROBLEM 1):**
> - Actual RTD Resistance: $R_T = 138.50\,\Omega$
> - 2-Wire Measured Resistance: $R_{meas} = 142.50\,\Omega$
> - Apparent Indicated Temperature: $T_{ind} = 110.39^\circ\text{C}$
> - 2-Wire Error: $+10.39^\circ\text{C}$ ($+10.39\%$)
> - 3-Wire Bridge Balance: $R_T = R_3 = 138.50\,\Omega \implies \text{Net Error} = 0.00^\circ\text{C}$

---

#### PROBLEM 2: Callendar-Van Dusen Non-Linearity Correction at $200^\circ\text{C}$
**Statement:** A PT100 sensor is calibrated at $T = 200^\circ\text{C}$ with $R_0 = 100.00\,\Omega, A = 3.9083 \times 10^{-3}\,^\circ\text{C}^{-1}, B = -5.775 \times 10^{-7}\,^\circ\text{C}^{-2}$.
Calculate: (1) Exact resistance via CVD equation; (2) Linear model prediction $R_{lin} = R_0(1 + \alpha T)$; (3) Resistance error $\Delta R$ and equivalent temperature error $\Delta T$.

**Step-by-Step Solution:**
1. **Exact Resistance via Callendar-Van Dusen Equation:**
   $$R_{CVD} = 100 \cdot [1 + (3.9083 \times 10^{-3} \times 200) + (-5.775 \times 10^{-7} \times 200^2)]$$
   $$A T = 0.78166, \quad B T^2 = -5.775 \times 10^{-7} \times 40000 = -0.02310$$
   $$R_{CVD} = 100 \cdot [1 + 0.78166 - 0.02310] = 100 \cdot [1.75856] = 175.856\,\Omega$$
2. **Resistance via First-Order Linear Model ($\alpha = 0.00385\,\text{K}^{-1}$):**
   $$R_{lin} = 100 \cdot [1 + 0.00385 \times 200] = 100 \cdot [1 + 0.7700] = 177.000\,\Omega$$
3. **Resistance Error & Local Sensitivity:**
   $$\Delta R = R_{lin} - R_{CVD} = 177.000\,\Omega - 175.856\,\Omega = +1.144\,\Omega$$
   Local slope at $200^\circ\text{C}$:
   $$\frac{dR}{dT} = 100 \cdot [A + 2 B T] = 100 \cdot [0.0039083 - 2(5.775 \times 10^{-7})(200)] = 0.3677\,\Omega/^\circ\text{C}$$
   $$\Delta T = \frac{\Delta R}{dR/dT} = \frac{1.144\,\Omega}{0.3677\,\Omega/^\circ\text{C}} = +3.11^\circ\text{C}$$

> 📦 **FINAL RESULT (PROBLEM 2):**
> - Exact CVD Resistance: $R_{CVD} = 175.856\,\Omega$
> - Linear Approximated Resistance: $R_{lin} = 177.000\,\Omega$
> - Resistance Deviation: $\Delta R = +1.144\,\Omega$  |  Local Slope: $\frac{dR}{dT} = 0.3677\,\Omega/^\circ\text{C}$
> - Equivalent Temperature Error: $\Delta T = +3.11^\circ\text{C}$ *(Demonstrates necessity of CVD software correction)*

---

#### PROBLEM 3: Self-Heating Dissipation Analysis & Max Safe Current
**Statement:** A PT100 sensor ($R_0 = 100\,\Omega$) operates at $T = 100^\circ\text{C}$ ($R_T = 138.50\,\Omega$). Dissipation constant: $\delta_{air} = 25\,\text{mW}/^\circ\text{C}$ in still air; $\delta_{fluid} = 100\,\text{mW}/^\circ\text{C}$ in stirred water. An excitation current $I_{ex} = 5.0\,\text{mA}$ is applied.
Find: (1) Self-heating rise in air and water; (2) Maximum allowable excitation current in air to restrict self-heating to $\Delta T_{self} \le 0.02^\circ\text{C}$.

**Step-by-Step Solution:**
1. **Power Dissipated at $5.0\,\text{mA}$:**
   $$P_D = I_{ex}^2 \cdot R_T = (5.0 \times 10^{-3}\,\text{A})^2 \times 138.50\,\Omega = 25.0 \times 10^{-6} \times 138.50 = 3.4625\,\text{mW}$$
2. **Self-Heating Temperature Rise:**
   - In Stagnant Air: $\Delta T_{air} = \frac{P_D}{\delta_{air}} = \frac{3.4625\,\text{mW}}{25\,\text{mW}/^\circ\text{C}} = +0.1385^\circ\text{C}$
   - In Stirred Water: $\Delta T_{fluid} = \frac{P_D}{\delta_{fluid}} = \frac{3.4625\,\text{mW}}{100\,\text{mW}/^\circ\text{C}} = +0.0346^\circ\text{C}$
3. **Maximum Current for $\Delta T_{self} \le 0.02^\circ\text{C}$ in Air:**
   $$P_{D,max} = \delta_{air} \cdot \Delta T_{max} = 25\,\text{mW}/^\circ\text{C} \times 0.02^\circ\text{C} = 0.50\,\text{mW} = 0.50 \times 10^{-3}\,\text{W}$$
   $$I_{ex,max} = \sqrt{\frac{P_{D,max}}{R_T}} = \sqrt{\frac{0.50 \times 10^{-3}\,\text{W}}{138.50\,\Omega}} = \sqrt{3.61 \times 10^{-6}} = 1.90\,\text{mA}$$
   *(Worst-case at $200^\circ\text{C}, R_T = 175.86\,\Omega \implies I_{ex,max} = 1.68\,\text{mA}$)*.

> 📦 **FINAL RESULT (PROBLEM 3):**
> - Power Dissipation at $5.0\,\text{mA}$: $P_D = 3.4625\,\text{mW}$
> - Temperature Rise in Air: $\Delta T_{air} = +0.1385^\circ\text{C}$  |  In Water: $\Delta T_{fluid} = +0.0346^\circ\text{C}$
> - Maximum Safe Current in Air: $I_{ex,max} = 1.90\,\text{mA}$ *(Standard Recommendation: Choose $I_{ex} \le 1.0\,\text{mA}$)*

---

# [SHEET 6 / PAGE 6]: Solved Numericals 4 & 5, Applications & Sign-Off

### 11. Solved Industrial Numerical Problems (Part II)

#### PROBLEM 4: Complete Signal Conditioning Circuit Design ($0 - 5\,\text{V}$ for $0 - 250^\circ\text{C}$)
**Statement:** Design a Wheatstone bridge and differential op-amp stage: $V_o = 0.0\,\text{V}$ at $0^\circ\text{C}$, $V_o = 5.0\,\text{V}$ at $250^\circ\text{C}$, $V_{ex} = 2.50\,\text{V}$ DC, and sensor current $I_{RTD} \le 1.0\,\text{mA}$.
Determine: (1) Bridge resistors; (2) Unbalance voltage $\Delta V_{br}$ at $250^\circ\text{C}$; (3) Differential amplifier gain $A_v$; (4) Resistors $R_{in}$ and $R_f$.

**Step-by-Step Solution:**
1. **Bridge Sizing for $I_{RTD} \le 1.0\,\text{mA}$ at $0^\circ\text{C}$ Null:**
   At $0^\circ\text{C}$, $R_T(0) = 100.00\,\Omega$. For null balance, set $R_3 = 100.00\,\Omega$ (0.1%).
   $$I_{RTD} = \frac{V_{ex}}{R_2 + R_T(0)} \le 1.0\,\text{mA} \implies R_2 = \frac{2.50\,\text{V}}{1.0\,\text{mA}} - 100\,\Omega = 2500 - 100 = 2400\,\Omega = 2.40\,\text{k}\Omega$$
   Set upper arms $R_1 = R_2 = 2.40\,\text{k}\Omega$ (0.1% metal film).
2. **Bridge Unbalance Voltage at $250^\circ\text{C}$:**
   $$R_T(250^\circ\text{C}) = 100 \cdot [1 + 0.00385 \times 250] = 100 \cdot [1 + 0.9625] = 196.25\,\Omega$$
   $$V_A = 2.50 \cdot \left[ \frac{100}{2400 + 100} \right] = 2.50 \cdot \frac{100}{2500} = 0.1000\,\text{V} = 100.00\,\text{mV}$$
   $$V_B = 2.50 \cdot \left[ \frac{196.25}{2400 + 196.25} \right] = 2.50 \cdot \frac{196.25}{2596.25} = 0.18897\,\text{V} = 188.97\,\text{mV}$$
   $$\Delta V_{br} = V_B - V_A = 188.97\,\text{mV} - 100.00\,\text{mV} = 88.97\,\text{mV} = 0.08897\,\text{V}$$
3. **Differential Amplifier Gain & Resistor Sizing:**
   $$A_v = \frac{V_{o,max}}{\Delta V_{br}} = \frac{5.000\,\text{V}}{0.08897\,\text{V}} = 56.198 \approx 56.2$$
   Choosing standard input precision resistor $R_{in} = 10.0\,\text{k}\Omega$ (0.1%):
   $$R_f = A_v \cdot R_{in} = 56.2 \times 10.0\,\text{k}\Omega = 562\,\text{k}\Omega$$
   *(Implemented using standard $560\,\text{k}\Omega$ precision metal film resistor in series with a $5\,\text{k}\Omega$ cermet trim pot)*.

> 📦 **FINAL RESULT (PROBLEM 4):**
> - Bridge Resistors: $R_1 = R_2 = 2.40\,\text{k}\Omega$ (0.1%), $R_3 = 100.0\,\Omega$ (0.1%)
> - Sensor Current: $I_{RTD} = 1.00\,\text{mA}$ *(Guarantees self-heating $< 0.01^\circ\text{C}$)*
> - Bridge Unbalance at $250^\circ\text{C}$: $\Delta V_{br} = 88.97\,\text{mV} = 0.08897\,\text{V}$
> - Differential Amplifier Gain: $A_v = 56.2$  |  $R_{in} = 10.0\,\text{k}\Omega$, $R_f = 562\,\text{k}\Omega$

---

#### PROBLEM 5: Mismatched Lead Resistance Imbalance in 3-Wire Systems
**Statement:** In an industrial 3-wire RTD installation operating at actual temperature $T = 50.0^\circ\text{C}$ ($R_T = 119.25\,\Omega$), terminal corrosion causes lead mismatch: $R_{lead1} = 2.40\,\Omega$ and $R_{lead2} = 1.90\,\Omega$.
Calculate: (1) Inferred resistance; (2) Apparent indicated temperature; (3) Net measurement error in $^\circ\text{C}$.

**Step-by-Step Solution:**
1. **Bridge Null Balance Condition:**
   $$R_3 + R_{lead1} = R_{inferred} + R_{lead2}$$
   $$R_{inferred} = R_T + (R_{lead2} - R_{lead1}) = 119.25\,\Omega + (1.90\,\Omega - 2.40\,\Omega) = 119.25 - 0.50 = 118.75\,\Omega$$
2. **Apparent Indicated Temperature:**
   $$118.75 = 100 \cdot [1 + 0.00385 \cdot T_{app}] \implies 0.385 \cdot T_{app} = 18.75$$
   $$T_{app} = \frac{18.75}{0.385} = 48.70^\circ\text{C}$$
3. **Net Error:**
   $$\text{Error} = T_{app} - T_{actual} = 48.70^\circ\text{C} - 50.00^\circ\text{C} = -1.30^\circ\text{C}$$

> 📦 **FINAL RESULT (PROBLEM 5):**
> - Lead Resistance Imbalance: $\Delta R_{lead} = -0.50\,\Omega$
> - Inferred Resistance: $R_{inferred} = 118.75\,\Omega$  |  Apparent Temperature: $T_{app} = 48.70^\circ\text{C}$
> - Net Measurement Error: $\Delta T = -1.30^\circ\text{C}$ *(Demonstrates that 4-wire Kelvin sensing must be mandated for high precision)*

---

### 12. Industrial Applications & Practical Notes
- **Biopharmaceutical Autoclave Validation (FDA 21 CFR Part 11):** Class AA sensors verify saturated steam sterilization at $121.1^\circ\text{C}$ with zero drift.
- **Petrochemical & Cryogenic Pipelines:** Installed inside thermowells rated to 400 bar for continuous process safety.
- **ITS-90 International Metrology:** Standard Platinum Resistance Thermometers (SPRT) are the defining interpolation instruments from $13.8033\,\text{K}$ to $1234.93\,\text{K}$.

---

### 13. Student Sign-Off Block
| STUDENT SIGNATURE | SUBMISSION DATE | EVALUATION / MARKS |
|:---:|:---:|:---:|
| <br><br>____________________________<br>**[Candidate Signature]** | <br><br>Date: _____ / _____ / 2026 | <br><br>**Score:** ________ / 20 Marks<br>**Faculty Sign:** ________________ |
