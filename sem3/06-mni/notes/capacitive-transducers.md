# Capacitive Transducers & Signal Conditioning

Course: **ECL204 Measurements & Instrumentation**  
Reference: Bentley Ch. 9 & Class notes

---

## 1. Operating Principle

The capacitance of a parallel plate capacitor is given by:

$$
C = \frac{\varepsilon_0 \varepsilon_r A}{d}
$$

Where:
- $\varepsilon_0 = 8.854 \times 10^{-12}\,\mathrm{F/m}$ (permittivity of free space)
- $\varepsilon_r$ = relative permittivity (dielectric constant) of the medium
- $A$ = overlapping plate area ($m^2$)
- $d$ = distance between plates ($m$)

Capacitive sensing measures physical parameters by changing:
1. **Distance between plates ($d$)** $\implies$ displacement
2. **Overlapping area ($A$)** $\implies$ large linear or angular displacement
3. **Dielectric constant ($\varepsilon_r$)** $\implies$ liquid level, humidity, material thickness

---

## 2. Variable Plate Separation (Displacement)

For an initial separation $d_0$ and displacement $x$:

$$
C = \frac{\varepsilon_0 \varepsilon_r A}{d_0 - x} = \frac{C_0}{1 - x/d_0} = C_0 \left(1 + \frac{x}{d_0} + \left(\frac{x}{d_0}\right)^2 + \dots\right)
$$

Sensitivity:
$$
S = \frac{\partial C}{\partial x} = \frac{\varepsilon_0 \varepsilon_r A}{(d_0 - x)^2}
$$

> **Characteristics:** Non-linear response for large $x/d_0$. Used for small displacements ($x \ll d_0$, e.g. $< 1\,\mathrm{mm}$).

---

## 3. Differential Capacitive Sensors (Push-Pull)

To linearize the response and double sensitivity, two fixed outer plates with a central movable plate are used:

- Top capacitance:
$$
C_1 = \frac{\varepsilon A}{d_0 - x}
$$
- Bottom capacitance:
$$
C_2 = \frac{\varepsilon A}{d_0 + x}
$$

Difference:
$$
\Delta C = C_1 - C_2 = \varepsilon A \left(\frac{1}{d_0 - x} - \frac{1}{d_0 + x}\right) = \frac{2\varepsilon A x}{d_0^2 - x^2} \approx \frac{2 C_0}{d_0} x \quad (\text{for } x \ll d_0)
$$

In a bridge circuit with AC excitation $V_s$:
$$
V_{\text{out}} = V_s \left(\frac{C_1 - C_2}{C_1 + C_2}\right) = V_s \left(\frac{x}{d_0}\right)
$$
- Linear with displacement $x$.
- Independent of variations in $\varepsilon_r$ or supply frequency $\omega$.

---

## 4. Capacitive Liquid Level Measurement

### (a) Coaxial Cylindrical Level Sensor
Two concentric conductive cylinders of inner radius $r_1$, outer radius $r_2$, length $L$, immersed in liquid of height $h$:
- Submerged portion (height $h$, dielectric liquid $\varepsilon_r$):
$$
C_{\text{liquid}} = \frac{2\pi \varepsilon_0 \varepsilon_r h}{\ln(r_2 / r_1)}
$$
- Exposed portion (height $L - h$, air $\varepsilon_r \approx 1$):
$$
C_{\text{air}} = \frac{2\pi \varepsilon_0 (L - h)}{\ln(r_2 / r_1)}
$$
- Total capacitance:
$$
C_{\text{total}} = C_{\text{liquid}} + C_{\text{air}} = \frac{2\pi \varepsilon_0}{\ln(r_2 / r_1)} \Big[ L + (\varepsilon_r - 1)h \Big]
$$

Sensitivity is linear with level $h$:
$$
\frac{dC_{\text{total}}}{dh} = \frac{2\pi \varepsilon_0 (\varepsilon_r - 1)}{\ln(r_2 / r_1)}
$$

---

## 5. Signal Conditioning — Charge Amplifier

Capacitive sensors have high source impedance ($Z_s = \frac{1}{j\omega C_s}$), making them susceptible to loading by cable capacitance $C_c$ and input impedance of measurement circuits.

### Circuit:
- Inverting op-amp configuration with sensor capacitance $C_s$ excited by $V_s \sin(\omega t)$ at the input.
- Feedback path has standard capacitor $C_f$ and parallel high-value discharge resistor $R_f$ (to avoid DC drift/saturation).

**Output Voltage:**
Because the inverting input is at virtual ground:
- Cable capacitance to ground carries no voltage drop ($V_- = 0$), completely eliminating cable capacitance loading errors!
- Current from sensor: $I_{\text{in}} = j\omega C_s V_s$
- Current through feedback: $I_f = -j\omega C_f V_o$

Equating currents:
$$
V_o = -\left(\frac{C_s}{C_f}\right) V_s
$$

If $C_s = \frac{\varepsilon A}{d}$:
$$
V_o = -\frac{\varepsilon A V_s}{C_f} \cdot \frac{1}{d}
$$
The output voltage is directly proportional to $C_s$ and inversely proportional to gap $d$, completely shielded from cable stray capacitance.
