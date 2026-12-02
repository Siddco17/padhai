---
tags: [course/mni, endsem]
aliases: [MNI bridges, endsem topic 1]
---

# Endsem topic 1 — Bridges

Wed 25 Nov, 2–5 pm. Theory total is mid 30 + internals 15 + endsem 55. With mid **4/30** and internals **10/15**, **26/55** on the endsem brings the total to 40.

Real papers used for the order: Dec 2020 endsem, Nov 2021 endsem, Nov 2022 endsem, Dec 2022 re-exam, Sept and Oct 2022 sessionals, Sept 2026 mid. The files named `PYQ_W2*_EEL201` are Network Theory.

| Order | Topic | Why it is this high |
|---|---|---|
| 1 | **Bridges** (this note) | Dec 2022 re-exam: quarter/half/full + loading + Schering + thermistor quarter = **14**, plus the thermistor design = **5**. That is 19 of 60. |
| 2 | First- and second-order dynamics | On every paper, including the three mid questions that were lost. |
| 3 | Regression (line, quadratic, exponential) | 6 and 6.5 on the two 2022 endsems, plus the 2026 mid. |
| 4 | Capacitive sensors and the level bridge | 11 marks on that same re-exam. |
| 5 | Loading, PMMC, Ayrton shunt | 6 marks on the re-exam, and two questions on the 2026 mid. |
| 6 | RTD and thermocouple | RTD alone was 10 marks on the re-exam. |
| 7 | ADC (SAR, dual-slope, word size) | 10 marks on the November 2022 endsem. |
| 8 | Reluctance and magnetic circuits | A numerical on most endsems. |
| 9 | Flow (pitot, orifice, electromagnetic) | 2020 and 2021 endsems. |
| 10 | CRO, Q-meter, and the one-line instruments | Short theory, about 3 to 8 marks when it appears. |
| 11 | Static words and limiting error | Small, and fast. Do them the night before. |

Clean sketches: [[sem3/06-mni/notes/figures/wheatstone-bridge.svg|Wheatstone]], [[sem3/06-mni/notes/figures/bridge-qhf.svg|quarter / half / full]], [[sem3/06-mni/notes/figures/schering-bridge.svg|Schering]]. The photographs under each section are the real pages: Sawhney in `Wheatstone_Bridge.pdf`, the class sheets `Bridge_and_Loading_Effect.pdf` and `AC_Bridges.pdf`, and the notebook photos in `resources/notes/ac-bridges/`. Derivations: [[sem3/06-mni/notes/ac-bridges|AC bridges]].

---

## What a bridge is

A bridge is four arms in a diamond. A source sits across one diagonal. A detector sits across the other. You use it in two ways.

**Null.** You adjust an arm until the detector reads zero. The reading does not depend on the source voltage, so a drifting battery does not move the answer.

**Deflection.** You leave it slightly unbalanced on purpose. The small voltage is the measurement. Strain gauges, thermistors, and the capacitive level probe are used this way.

![Wheatstone bridge with the class-sheet corners.|682](figures/wheatstone-bridge.svg)

Use the corners on `Bridge_and_Loading_Effect.pdf` page 1, not a second naming. Top-left is $R_4$, top-right is $R_1$, bottom-right is $R_2$, bottom-left is $R_3$. The top rail is their node A, the bottom rail is node C. $E_o$ is the right midpoint minus the left midpoint, which is their $E_{BA}-E_{DA}$.

Sawhney, `Wheatstone_Bridge.pdf` page 1. Figure 14.11 is the bridge itself: battery across one diagonal, galvanometer across the other, unknown in arm BC.

![Sawhney Wheatstone bridge, Figure 14.11](figures/source/sawhney-wheatstone-fig-14-11.jpg)

Same notes, page 2. Post-office box, slide-wire bridge, and the unbalanced Wheatstone used for the Thevenin voltage.

![Sawhney post-office box, slide-wire, and unbalanced Wheatstone](figures/source/sawhney-wheatstone-figs-14-12-14.jpg)

## The one voltage equation

Each vertical branch is a divider.

$$
\frac{E_o}{E} = \frac{R_1}{R_1+R_2} - \frac{R_4}{R_4+R_3}
$$

| Symbol | Meaning |
|---|---|
| $E$ | supply voltage, their battery |
| $E_o$ | open-circuit detector voltage, $E_{BA}-E_{DA}$ |
| $R_1$ | top-right arm. This is the arm in the quarter-bridge line $\Delta R_1/R_1$ |
| $R_2$ | bottom-right arm, under $R_1$ |
| $R_4$ | top-left arm |
| $R_3$ | bottom-left arm, under $R_4$ |

At balance, $E_o = 0$, so the two fractions are equal:

$$
\frac{R_1}{R_2} = \frac{R_4}{R_3}
$$

Same statement as “product of opposite arms are equal”: $R_1 R_3 = R_2 R_4$. Opposite corners are $R_1$ with $R_3$, and $R_4$ with $R_2$.

Class notes, `Bridge_and_Loading_Effect.pdf` page 1. On that diamond, $R_4$ is top-left, $R_1$ is top-right, $R_2$ is bottom-right, and $R_3$ is bottom-left. The quarter-bridge line at the bottom is $E_o = (E/4)(\Delta R_1/R_1)$.

![Class Wheatstone circuit and quarter-bridge result](figures/source/class-wheatstone-quarter.jpg)

Sawhney page 3. Figure 14.14(b) and (c) are the Thevenin circuit that produces $E_o = E\,\Delta R/(4R)$ when the arms are equal.

![Sawhney Thevenin equivalent of the Wheatstone bridge](figures/source/sawhney-wheatstone-thevenin-14-14.jpg)

## Quarter, half, full

December 2022 re-exam Q2(a), about 3.5 marks. All four arms start equal to $R$. One gauge changes by a fraction

$$
\delta = \frac{\Delta R}{R}
$$

![Which arms are active in a quarter, half, and full bridge.|700](figures/bridge-qhf.svg)

**Quarter.** Only $R_1$, the top-right arm, becomes $R(1+\delta)$. The other three stay $R$.

$$
\frac{E_o}{E} = \frac{1+\delta}{2+\delta} - \frac{1}{2} = \frac{\delta}{4+2\delta}
$$

For a strain gauge, $\delta$ is a few thousandths, so $2\delta$ is negligible next to 4:

$$
\frac{E_o}{E} \approx \frac{\delta}{4}
$$

The class page writes that as $E_o=(E/4)(\Delta R_1/R_1)$.

**Half.** The right-hand branch moves in opposite ways: $R_1=R(1+\delta)$, $R_2=R(1-\delta)$. Left arms $R_4$ and $R_3$ stay $R$.

$$
\frac{E_o}{E} = \frac{1+\delta}{2} - \frac{1}{2} = \frac{\delta}{2}
$$

This one is exact. The class page writes $E_o=(E/2)(\Delta R_1/R_1)$.

**Full.** Opposite corners get the same sign. $R_1$ and $R_3$ are $R(1+\delta)$. $R_4$ and $R_2$ are $R(1-\delta)$.

$$
\frac{E_o}{E} = \frac{1+\delta}{2} - \frac{1-\delta}{2} = \delta
$$

Also exact, and four times the quarter-bridge result.

| Bridge | Active arms | $E_o / V_s$ |
|---|---|---|
| Quarter | 1 | $\delta/(4+2\delta) \approx \delta/4$ |
| Half | 2, adjacent, opposite sign | $\delta/2$ |
| Full | 4, opposite corners the same sign | $\delta$ |

Class notes, `Bridge_and_Loading_Effect.pdf` page 2. Half bridge is $E_o = (E/2)(\Delta R_1/R_1)$. Full bridge is $E_o = E(\Delta R_1/R_1)$.

![Class half-bridge and full-bridge results](figures/source/class-half-full-bridge.jpg)

A temperature change multiplies every metal gauge by the same factor. In the full bridge that factor sits in every arm and cancels, so a temperature rise does not look like strain.

Gauge factor, if they also ask what $\delta$ is for a strain gauge:

$$
\mathrm{GF} = \frac{\Delta R / R}{\Delta \ell / \ell}, \qquad \delta = \mathrm{GF}\cdot\varepsilon
$$

$\varepsilon = \Delta\ell/\ell$ is the strain. A quarter bridge, with the gauge as $R_1$, then gives $E_o/E = \mathrm{GF}\cdot\varepsilon/4$.

## Thermistor in a quarter bridge

December 2022 Q2(d) and the October 2022 sessional both say: derive $E_o/E_{in}$ and $\Delta R_T/R_T$.

$$
R_T = K \exp(\beta / \theta)
$$

| Symbol | Meaning |
|---|---|
| $R_T$ | resistance at temperature $\theta$ |
| $K$ | a constant, in ohms, fixed for that bead |
| $\beta$ | material constant, in kelvin |
| $\theta$ | absolute temperature, in kelvin. $0^\circ\mathrm{C} = 273\,\mathrm{K}$ |

Take logs and differentiate:

$$
\frac{1}{R_T}\frac{dR_T}{d\theta} = -\frac{\beta}{\theta^2}
\qquad\Rightarrow\qquad
\frac{\Delta R_T}{R_T} \approx -\frac{\beta}{\theta^2}\,\Delta\theta
$$

The minus sign is the NTC behaviour: hotter means lower resistance.

Put the thermistor in $R_1$, the top-right arm, which is the arm their quarter-bridge line differentiates. At the balance point, with $E_{in}=E$,

$$
\frac{E_o}{E_{in}} \approx \frac{1}{4}\frac{\Delta R_1}{R_1} = -\frac{\beta}{4\theta^2}\,\Delta\theta
$$

If $\Delta R_T/R_T$ is not small, use the exact quarter expression $\delta/(4+2\delta)$ with $\delta = \Delta R_T/R_T$. A thermistor over tens of degrees is not small. That is why the design question exists.

## Designing the thermistor deflection bridge

December 2022 Q4, 5 marks, and the same question with different numbers in December 2020. “Approximately linear” means: make the bridge’s own curve bend the opposite way to the thermistor, and pin the output at three points.

Spec on the December 2022 paper:

$$
R(\theta) = 0.0585 \exp(3260/\theta)
$$

Input $0$ to $50^\circ\mathrm{C}$. Output $0$ to $1\,\mathrm{V}$. Approximately linear.

**Step 1.** Convert the three temperatures and compute $R$.

| Point | $T$ | $\theta$ (K) | $3260/\theta$ | $R$ |
|---|---|---|---|---|
| Low, balance | $0^\circ\mathrm{C}$ | 273 | 11.941 | $R_L = 8979\,\Omega$ |
| Middle | $25^\circ\mathrm{C}$ | 298 | 10.940 | $R_M = 3297\,\Omega$ |
| High | $50^\circ\mathrm{C}$ | 323 | 10.093 | $R_H = 1414\,\Omega$ |

$R = 0.0585\,e^{3260/\theta}$. Check one on the calculator before you trust the rest: $e^{11.941} \approx 1.535\times 10^5$, times $0.0585$ is $8979\,\Omega$.

**Step 2.** Force three outputs.

- $E_o = 0$ at $0^\circ\mathrm{C}$
- $E_o = 0.5\,\mathrm{V}$ at $25^\circ\mathrm{C}$
- $E_o = 1\,\mathrm{V}$ at $50^\circ\mathrm{C}$

The thermistor is $R_4$, top-left, so it sits in the subtracted term and $E_o$ rises as an NTC heats. $R_3$ is the resistor under it. Balance at the cold end is $R_1/R_2 = R_L/R_3$.

**Step 3.** $R_3$ comes from setting $E(25^\circ\mathrm{C}) = \tfrac12 E(50^\circ\mathrm{C})$:

$$
R_3 = \frac{R_M(R_L+R_H) - 2 R_L R_H}{R_L + R_H - 2 R_M}
$$

$$
R_3 = \frac{3297(8979+1414) - 2(8979)(1414)}{8979+1414-2(3297)} = \frac{8.877\times 10^6}{3798} = 2337\,\Omega
$$

$$
\frac{R_1}{R_2} = \frac{R_L}{R_3} = \frac{8979}{2337} = 3.84
$$

If you choose $R_2 = 10\,\mathrm{k}\Omega$, then $R_1 = 38.4\,\mathrm{k}\Omega$.

**Step 4.** Supply, from the hot-end equation $E_o = 1\,\mathrm{V}$:

$$
\frac{E_o}{E} = \frac{R_L}{R_L+R_3} - \frac{R_H}{R_H+R_3} = \frac{8979}{11316} - \frac{1414}{3751} = 0.4165
$$

$$
E = \frac{1}{0.4165} = 2.40\,\mathrm{V}
$$

**Box:** $E = 2.40\,\mathrm{V}$, thermistor in $R_4$, $R_3 = 2337\,\Omega$, $R_1/R_2 = 3.84$.

That $r$ near $0.25$ is the usual thermistor answer. The bridge nonlinearity is then about 1% of full scale. For a metal RTD you pick $r$ very large, around 100, because the RTD is already nearly linear and the bridge must not bend it.

## Schering bridge

December 2022 Q2(c). Draw it, then write two balance results and $D$.

![Schering bridge. Unknown is Cx in series with rx.|700](figures/schering-bridge.svg)

An AC bridge needs two balances, magnitude and phase. The condition is still the product of opposite arms:

$$
Z_1 Z_4 = Z_2 Z_3
$$

| Arm | What is in it | Impedance |
|---|---|---|
| $Z_1$, top-left | unknown capacitor $C_x$ in series with its loss resistance $r_x$ | $r_x - j/(\omega C_x)$ |
| $Z_2$, top-right | standard lossless capacitor $C_2$ | $-j/(\omega C_2)$ |
| $Z_3$, bottom-left | non-inductive resistor $R_3$ | $R_3$ |
| $Z_4$, bottom-right | $R_4$ in parallel with $C_4$ | $R_4/(1+j\omega C_4 R_4)$ |

$\omega = 2\pi f$. Match real parts and imaginary parts of $Z_1 Z_4 = Z_2 Z_3$:

$$
C_x = C_2 \frac{R_4}{R_3}, \qquad r_x = R_3 \frac{C_4}{C_2}
$$

Dissipation factor:

$$
D = \tan\delta = \omega C_x r_x = \omega C_4 R_4
$$

$D$ is read from the known arm only. $C_x$ and $r_x$ cancel. For a small loss angle, power factor $\approx D$.

Class notes, `AC_Bridges.pdf` page 7. Their $C_1$ is the parallel capacitor (our $C_4$), $C_3$ is the standard (our $C_2$), and $D = \omega R_1 C_1$.

![Class Schering bridge](figures/source/class-schering.jpg)

Notebook photo `ac-bridges/03_Schering_Bridge_Derivation.jpg`. Same bridge, with $C_x = R_1 C_3 / R_2$ and $R_x = R_2 C_1 / C_3$.

![Schering derivation from the notebook](../resources/notes/ac-bridges/03_Schering_Bridge_Derivation.jpg)

Notebook photo `ac-bridges/04_Schering_Bridge_D_Q_PF.jpg`. Power factor and $D = \omega R_1 C_1$.

![Schering dissipation factor and power factor](../resources/notes/ac-bridges/04_Schering_Bridge_D_Q_PF.jpg)

## Loading of a zero-order instrument

December 2022 Q2(b). Zero order means the output is $K$ times the input right now, with no lag. A potentiometer is the standard example, until you connect a meter to the wiper.

Ideal, unloaded, wiper at a fraction $k$ up from the bottom ($k=0$ at the bottom, $k=1$ at the top):

$$
\frac{E_o}{E_i} = k
$$

A real meter has resistance $R_L$ from the wiper to the bottom. It sits in parallel with the bottom piece $k R_p$.

$$
\frac{E_o}{E_i} = \frac{k}{1 + (R_p/R_L)\,k(1-k)}
$$

| Symbol | Meaning |
|---|---|
| $E_i$ | voltage across the whole potentiometer |
| $E_o$ | voltage at the wiper, with the meter connected |
| $k$ | fraction of the track below the wiper, from 0 to 1 |
| $R_p$ | total potentiometer resistance |
| $R_L$ | meter (load) resistance |

The reading is lower than $k E_i$. At mid-travel the error, as a percent of the ideal tap voltage, is

$$
100\cdot\frac{1}{1+4 R_L/R_p}\ \%
$$

If $R_L = R_p$, that is 20%. If $R_L = 10 R_p$, it is 2.4%. A voltage follower after the wiper removes the load.

A voltmeter on a source is the same idea with no wiper. Source $E_o$ with internal resistance $R_o$, meter resistance $R_m$:

$$
V_L = E_o \frac{R_m}{R_m+R_o}
$$

$R_m$ in $\mathrm{k}\Omega$ equals the sensitivity in $\mathrm{k}\Omega/\mathrm{V}$ times the voltage range you selected. The September 2026 mid Q1 was this formula.

Class notes, `Bridge_and_Loading_Effect.pdf` page 5. The pot, the loaded divider, and the error curves for $R_L/R_p = 1$, $2$, and $10$.

![Class loading of a zero-order potentiometer](figures/source/class-zero-order-loading.jpg)

## The other AC bridges

October 2022 asked only the disadvantage of Maxwell, for 1 mark. The derivations are the same product-of-opposites method as Schering. Full algebra is in [[sem3/06-mni/notes/ac-bridges|AC bridges]].

| Bridge | Job | What you write |
|---|---|---|
| Maxwell | medium-$Q$ inductor, $1<Q<10$. Unknown $R_x+j\omega L_x$. Opposite arm is $C_4$ **parallel** with $R_4$. | $L_x = R_2 R_3 C_4$, $R_x = R_2 R_3/R_4$, $Q = \omega C_4 R_4$ |
| Hay | high-$Q$ inductor, $Q>10$. Same, except $C_4$ is in **series** with $R_4$. | $L_x \approx R_2 R_3 C_4$, $Q = 1/(\omega C_4 R_4)$ |
| De Sauty | compare two capacitors | $C_1/C_2 = R_4/R_3$ |
| Wien | frequency, or a capacitance. Series $RC$ opposite a parallel $RC$. | When the two $R$s match and the two $C$s match: $f = 1/(2\pi RC)$ and $R_4 = 2 R_3$ |

Maxwell’s disadvantage: for a high-$Q$ coil, $R_4 = Q/(\omega C_4)$ becomes enormous and the balance is impractical. Use Hay above $Q = 10$.

Class notes, `AC_Bridges.pdf` page 2. General AC bridge and $Z_1 Z_4 = Z_2 Z_3$.

![Class general AC bridge balance](figures/source/class-ac-bridge-balance.jpg)

Same file, page 3. De Sauty’s bridge.

![Class De Sauty bridge](figures/source/class-desauty.jpg)

Same file, page 6. Top circuit is the general balance. The middle one is a capacitance bridge. The bottom one is Maxwell’s inductance bridge, $Z_1 = R_x + j\omega L_x$.

![Class Maxwell inductance bridge](figures/source/class-maxwell-and-series-c.jpg)

Same file, page 13. Wien bridge, with $f = 1/(2\pi RC)$ when the arms match.

![Class Wien bridge](figures/source/class-wien.jpg)

Notebook photo `ac-bridges/01_DeSauty_Schering_Wien_Formulas.jpg`. All three capacitance bridges on one page.

![Notebook De Sauty, Schering, and Wien](../resources/notes/ac-bridges/01_DeSauty_Schering_Wien_Formulas.jpg)

Notebook photo `ac-bridges/02_Maxwell_Hays_Bridge_Formulas.jpg`. Maxwell inductance, Maxwell inductance-capacitance, and Hay. The note on the page is the exam line: if $Q$ is high, Maxwell’s $R$ in parallel with $C$ becomes impractical, and Hay’s $L_x$ collapses to the Maxwell result.

![Notebook Maxwell and Hay](../resources/notes/ac-bridges/02_Maxwell_Hays_Bridge_Formulas.jpg)

Notebook photo `ac-bridges/05_Hays_Bridge_Circuit_Derivation.jpg`. Hay’s circuit: $C_1$ in series with $R_1$.

![Notebook Hay bridge circuit](../resources/notes/ac-bridges/05_Hays_Bridge_Circuit_Derivation.jpg)

Notebook photo `ac-bridges/06_Hays_Bridge_Balance_Equation.jpg`. The balance algebra, with the small circuit in the corner.

![Notebook Hay balance equations](../resources/notes/ac-bridges/06_Hays_Bridge_Balance_Equation.jpg)

---

## Solved in the shape of the paper

**1. Quarter bridge.** Four arms of $120\,\Omega$, supply $10\,\mathrm{V}$, one gauge increases by $0.24\,\Omega$.

$$
\delta = 0.24/120 = 0.002
$$

$$
E_o = 10 \times \frac{0.002}{4+2(0.002)} = 4.995\,\mathrm{mV}
$$

The approximation $10\times 0.002/4 = 5.00\,\mathrm{mV}$ is the same at any marking precision. Use the approximation for strain. Use the three-point design for a thermistor.

**2. Schering.** Balance at $C_2 = 500\,\mathrm{pF}$, $R_3 = 1\,\mathrm{k}\Omega$, $R_4 = 2\,\mathrm{k}\Omega$, $C_4 = 0.1\,\mu\mathrm{F}$, $f = 50\,\mathrm{Hz}$.

$$
C_x = 500\,\mathrm{pF}\times\frac{2000}{1000} = 1000\,\mathrm{pF}
$$

$$
r_x = 1000 \times \frac{0.1\times 10^{-6}}{500\times 10^{-12}} = 200\,\mathrm{k}\Omega
$$

$$
\omega = 2\pi\times 50 = 314,\qquad D = 314 \times 0.1\times 10^{-6} \times 2000 = 0.0628
$$

**3. December 2022 design.** The boxed line is the whole answer: $E = 2.40\,\mathrm{V}$, thermistor in $R_4$, $R_3 = 2337\,\Omega$, $R_1/R_2 = 3.84$.

---

## Practice

Do these closed-book. Answers are at the bottom of this note.

1. A full bridge has $120\,\Omega$ gauges, $\mathrm{GF} = 2$, strain $\varepsilon = 500\times 10^{-6}$, supply $5\,\mathrm{V}$. Find $E_o$.
2. December 2020, 4 marks. $R_\theta = 0.0885\exp(3150/\theta)$. Design the deflection bridge for $0$ to $75^\circ\mathrm{C}$ and $0$ to $1\,\mathrm{V}$, approximately linear. Thermistor in $R_4$. Find $E$, $R_3$, and $R_1/R_2$. Use $\theta = T+273$ and the same $R_3$ formula at $0^\circ\mathrm{C}$, $37.5^\circ\mathrm{C}$, and $75^\circ\mathrm{C}$.
3. A $10\,\mathrm{k}\Omega$ potentiometer is set at $k = 0.5$ on a $20\,\mathrm{V}$ supply. A $10\,\mathrm{k}\Omega$ meter is connected from the wiper to the bottom. Find the reading, and the error as a percent of the ideal $10\,\mathrm{V}$.

### Answers

1. $\delta = \mathrm{GF}\cdot\varepsilon = 2\times 500\times 10^{-6} = 10^{-3}$. Full bridge: $E_o = 5\times 10^{-3} = 5\,\mathrm{mV}$.
2. $R(0^\circ\mathrm{C}) = 9079\,\Omega$, $R(37.5^\circ\mathrm{C}) = 2253\,\Omega$, $R(75^\circ\mathrm{C}) = 755\,\Omega$. Then $R_3 = 1586\,\Omega$, $R_1/R_2 = 5.72$, $E = 1.89\,\mathrm{V}$.
3. $E_o/E_i = 0.5 / [1+(1)(0.5)(0.5)] = 0.4$. Reading $8\,\mathrm{V}$. Error is $2\,\mathrm{V}$ low, which is 20% of the ideal $10\,\mathrm{V}$.
