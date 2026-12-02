# AC Bridges — Derivations, Balance Equations & Formulas

Course: **ECL204 Measurements & Instrumentation**  
Reference: Class notes & Bentley / Sawhney

---

## 1. General AC Bridge Balance Condition

For four impedance arms $Z_1, Z_2, Z_3, Z_4$ powered by an AC source with a null detector (headphones / vibration galvanometer):

$$
Z_1 Z_4 = Z_2 Z_3
$$

In polar form ($Z = |Z|e^{j\theta}$):

$$
|Z_1||Z_4| = |Z_2||Z_3| \qquad \text{and} \qquad \angle \theta_1 + \angle \theta_4 = \angle \theta_2 + \angle \theta_3
$$

Two independent conditions must be satisfied simultaneously:
1. Real part balance (resistive / magnitude)
2. Imaginary part balance (reactive / phase angle)

---

## 2. Maxwell's Inductance-Capacitance Bridge

Used for measuring medium-$Q$ inductors ($1 < Q < 10$).
- Arm 1: Unknown inductor ($R_x$ in series with $L_x$), $Z_1 = R_x + j\omega L_x$
- Arm 2: Known non-inductive resistor $R_2$
- Arm 3: Known non-inductive resistor $R_3$
- Arm 4: Standard capacitor $C_4$ in parallel with variable resistor $R_4$, $Y_4 = \frac{1}{R_4} + j\omega C_4$

**Balance Equation:**
$$
Z_1 = Z_2 Z_3 Y_4 \implies R_x + j\omega L_x = R_2 R_3 \left(\frac{1}{R_4} + j\omega C_4\right)
$$

Equating real and imaginary parts:
$$
R_x = \frac{R_2 R_3}{R_4}
$$
$$
L_x = R_2 R_3 C_4
$$

**Quality Factor ($Q$):**
$$
Q = \frac{\omega L_x}{R_x} = \omega C_4 R_4
$$

> **Limitation:** Unsuitable for very low $Q$ ($Q < 1$, sliding balance) and high $Q$ ($Q > 10$, requires impractical large $R_4$).

---

## 3. Hay's Bridge

Specifically designed for measuring high-$Q$ coils ($Q > 10$).
- Arm 4: Standard capacitor $C_4$ in **series** with non-inductive resistor $R_4$, $Z_4 = R_4 - \frac{j}{\omega C_4} = \frac{1 + j\omega C_4 R_4}{j\omega C_4}$

**Balance Equation:**
$$
(R_x + j\omega L_x)\left(R_4 - \frac{j}{\omega C_4}\right) = R_2 R_3
$$

Expanding and equating real and imaginary parts:
$$
R_x R_4 + \frac{L_x}{C_4} = R_2 R_3 \qquad \text{and} \qquad \omega L_x R_4 - \frac{R_x}{\omega C_4} = 0 \implies \frac{R_x}{L_x} = \omega^2 C_4 R_4
$$

Solving for $L_x$ and $R_x$:
$$
L_x = \frac{R_2 R_3 C_4}{1 + \omega^2 C_4^2 R_4^2}
$$
$$
R_x = \frac{\omega^2 C_4^2 R_2 R_3 R_4}{1 + \omega^2 C_4^2 R_4^2}
$$

**Quality Factor ($Q$):**
$$
Q = \frac{\omega L_x}{R_x} = \frac{1}{\omega C_4 R_4}
$$

For $Q > 10$, $Q^2 > 100 \implies \frac{1}{Q^2} < 0.01$. The denominator $1 + \omega^2 C_4^2 R_4^2 = 1 + \frac{1}{Q^2} \approx 1$:
$$
L_x \approx R_2 R_3 C_4
$$

---

## 4. De Sauty's Bridge

Simple bridge for comparing two capacitors.
- Arm 1: Capacitor $C_1$
- Arm 2: Standard capacitor $C_2$
- Arm 3: Resistor $R_3$
- Arm 4: Resistor $R_4$

**Basic Balance Condition:**
$$
\left(\frac{1}{j\omega C_1}\right) R_4 = \left(\frac{1}{j\omega C_2}\right) R_3 \implies \frac{C_1}{C_2} = \frac{R_4}{R_3}
$$

**Modified De Sauty Bridge (for imperfect dielectric / leakage resistance):**
Adds series resistors $r_1$ and $r_2$ to balance phase angle:
$$
\frac{C_1}{C_2} = \frac{R_4}{R_3} = \frac{R_2 + r_2}{R_1 + r_1}
$$

---

## 5. Schering Bridge

The industry standard for precise measurement of capacitance, dielectric loss, dissipation factor ($D$), and relative permittivity ($\varepsilon_r$).
- Arm 1: Unknown capacitor ($C_x$ in series with loss resistor $r_x$)
- Arm 2: Standard lossless air/gas capacitor $C_2$
- Arm 3: Non-inductive resistor $R_3$
- Arm 4: Parallel combination of non-inductive resistor $R_4$ and standard capacitor $C_4$

**Balance Equation:**
$$
\left(r_x - \frac{j}{\omega C_x}\right) \left(\frac{R_4}{1 + j\omega C_4 R_4}\right) = \left(\frac{1}{j\omega C_2}\right) R_3
$$

Equating components:
$$
C_x = C_2 \left(\frac{R_4}{R_3}\right)
$$
$$
r_x = R_3 \left(\frac{C_4}{C_2}\right)
$$

**Dissipation Factor ($D$ / $\tan \delta$):**
$$
D = \tan \delta = \omega C_x r_x = \omega \left(C_2 \frac{R_4}{R_3}\right) \left(R_3 \frac{C_4}{C_2}\right) = \omega C_4 R_4
$$

**Power Factor ($\text{PF}$):**
$$
\text{PF} = \cos \theta = \sin \delta \approx \tan \delta = D \quad (\text{for small } \delta)
$$

---

## 6. Wien Bridge

Used for capacitance measurement and commonly as a frequency-determining bridge / audio frequency meter.
- Arm 1: Series combination $R_1, C_1$
- Arm 2: Parallel combination $R_2, C_2$
- Arm 3: Resistor $R_3$
- Arm 4: Resistor $R_4$

**Balance Conditions:**
$$
\frac{R_4}{R_3} = \frac{R_1}{R_2} + \frac{C_2}{C_1}
$$
$$
\omega^2 = \frac{1}{R_1 R_2 C_1 C_2} \implies f = \frac{1}{2\pi \sqrt{R_1 R_2 C_1 C_2}}
$$

If $R_1 = R_2 = R$ and $C_1 = C_2 = C$:
$$
\frac{R_4}{R_3} = 2 \implies R_4 = 2R_3
$$
$$
f = \frac{1}{2\pi RC}
$$

---

## Quick Reference Summary

| Bridge | Measured Quantity | Typical Range / $Q$ | Key Formula |
|:---|:---|:---|:---|
| **Maxwell** | Inductance $L_x, R_x$ | Medium $Q$ ($1 < Q < 10$) | $L_x = R_2 R_3 C_4$, $R_x = \frac{R_2 R_3}{R_4}$ |
| **Hay** | Inductance $L_x, R_x$ | High $Q$ ($Q > 10$) | $L_x \approx R_2 R_3 C_4$, $Q = \frac{1}{\omega C_4 R_4}$ |
| **De Sauty** | Capacitance $C_x$ | Pure / low-loss capacitors | $C_1 = C_2 \frac{R_4}{R_3}$ |
| **Schering** | Capacitance $C_x$, Loss $D$ | High voltage / dielectric loss | $C_x = C_2 \frac{R_4}{R_3}$, $D = \omega C_4 R_4$ |
| **Wien** | Frequency $f$, Capacitance | Audio range ($100\,\text{Hz} \text{ to } 100\,\text{kHz}$) | $f = \frac{1}{2\pi RC}$ |
