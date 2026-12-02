---
tags: [course/mni, summary]
aliases: [MNI summary, MNI cold sheet]
---

# Measurements & Instrumentation — cold summary

Wed 25 Nov, 2–5 pm. The mid was 4/30, so this sheet starts from the words. The only real past paper is `resources/pyqs/MI_PYQs.pdf` (ECL204 re-exam, Dec 2022). The files named `PYQ_W2*_End_MNI_EEL201.pdf` are Network Theory. Bridge derivations: [[sem3/06-mni/notes/ac-bridges|AC bridges]]. Capacitive sensors: [[sem3/06-mni/notes/capacitive-transducers|capacitive transducers]].

## The whole subject

You want a number for a physical quantity: temperature, force, pressure, level, voltage. A **transducer** turns that quantity into an electrical one. A **bridge** or an amplifier turns the small change into a reading. The reading is never the true value. Part of the course is the vocabulary of “how wrong,” and part of it is the algebra of combining those wrongs. The rest is a catalogue: which sensor, which bridge, which meter.

Static means the quantity has settled. Dynamic means the instrument is still catching up.

## 1. The words

Say these in one line each. Mixing them is the standard lost mark.

| Word | Meaning |
|---|---|
| Accuracy | closeness to the **true** value |
| Precision | agreement among **repeats** |
| Resolution | smallest change in the input that moves the reading |
| Threshold | smallest input, starting from zero, that produces any reading |
| Sensitivity | slope, $\Delta$ output / $\Delta$ input |
| Bias | a constant offset; calibration removes it |
| Range | from the smallest measurable input to the largest |
| Span | range max minus range min |
| Hysteresis | the up-scale curve and the down-scale curve disagree |
| Linearity | the worst departure from a stated straight line, as a percent of full scale |
| Drift | the output wanders while the input stays still |
| Repeatability | same observer, same conditions, short time |
| Reproducibility | a different time, place, or instrument |

Absolute error is measured minus true. Correction is the negative of that. Relative error divides by the true value.

A percent-of-**full-scale** specification is the trap. $\pm 1\%$ of a $150\,\mathrm{V}$ full scale is $\pm 1.5\,\mathrm{V}$ at every reading. At $75\,\mathrm{V}$ that is $2\%$ of the reading. At $37.5\,\mathrm{V}$ it is $4\%$. Measure near full scale when you can.

Three kinds of error. **Gross:** a human mistake (wrong range, a misread, arithmetic). It is not a statistical object. **Systematic:** a repeatable bias from the instrument, the environment, or parallax. Calibration, shielding, and a digital display attack it. **Random:** the scatter that remains. Average it.

For random scatter, the mean is the usual estimate. Use $\sigma=\sqrt{\sum d_i^2/n}$ when $n$ is large (about 20 or more) and $s=\sqrt{\sum d_i^2/(n-1)}$ when $n$ is small. About $68\%$ of a Gaussian sits inside one standard deviation of the mean, $95\%$ inside two, $99\%$ inside three. Strip the systematic error off before you compute $\sigma$.

A straight-line fit $y=ax+b$ through noisy points is least squares, the same normal equation as in Linear Algebra. For a line, the slope and intercept are

$$
a=\frac{n\sum xy-(\sum x)(\sum y)}{n\sum x^2-(\sum x)^2},
\qquad
b=\frac{(\sum y)(\sum x^2)-(\sum xy)(\sum x)}{n\sum x^2-(\sum x)^2}.
$$

An exponential $y=ae^{bx}$ is a straight line after you fit $\ln y$. A power $y=ax^b$ is a straight line after you fit $\ln y$ against $\ln x$.

## 2. Limiting error, the algebra that scores

The maker guarantees $A_s\pm\delta A$. The relative limiting error is $\varepsilon=\delta A/A_s$. When a result is a product of powers, the worst-case relative errors **add**, each multiplied by the absolute value of its exponent:

| Formula | Relative limiting error |
|---|---|
| $y=u\pm v$ | $(\|u\|/\|y\|)\varepsilon_u+(\|v\|/\|y\|)\varepsilon_v$ |
| product or quotient | $\varepsilon_u+\varepsilon_v$ |
| $y=u^n$ | $\|n\|\varepsilon_u$ |
| $P=I^2 R$ | $2\varepsilon_I+\varepsilon_R$ |
| $R=P/I^2$ | $\varepsilon_P+2\varepsilon_I$ |
| Wheatstone $R=(P/Q)S$ | $\varepsilon_P+\varepsilon_Q+\varepsilon_S$ |

Equal resistors in series, each at the same percent, give that same percent on the total. A root-sum-square combination is milder than this worst case; use it only when the question says the errors are independent and states the odds.

Worked shape. $P$ is known to $1\%$ and $I$ to $2\%$. Then $R=P/I^2$ is known to $1\%+2\times 2\%=5\%$.

## 3. The instrument is slow

**Zero order:** output is $K$ times input, right now. A potentiometer, if you ignore inductance and loading.

**First order:** one energy storage. Thermometer, thermocouple, $RC$ lag.

$$
\tau\dot q_o+q_o=K q_i.
$$

| Input | What the output does | The error you quote |
|---|---|---|
| Step to $Q_s$ | $Q_s(1-e^{-t/\tau})$ | still $Q_s e^{-t/\tau}$ short; $63\%$ of the way at $t=\tau$; $5\%$ left at $3\tau$ |
| Ramp $mt$ | lags, and the lag settles at $m\tau$ | steady error $= \tau\times$ (slope) |
| Sine of frequency $\omega$ | amplitude multiplied by $1/\sqrt{1+(\omega\tau)^2}$, phase $-\tan^{-1}(\omega\tau)$ | keep $\omega\tau$ small |

The Dec 2022 thermometer has $\tau=0.75\,\mathrm{min}$ on a ramp of $1^\circ\mathrm{C}$ per minute. The steady lag is $0.75^\circ\mathrm{C}$. The thermometer reads low on the way up, by that amount, once the exponential has died.

**Second order:** mass and spring, or two energy stores. Natural frequency $\omega_n$, damping ratio $\zeta$. The amplitude of a sine at $u=\omega/\omega_n$ is

$$
M=\frac{1}{\sqrt{(1-u^2)^2+(2\zeta u)^2}}.
$$

$\zeta<1$ rings, $\zeta=1$ is critical, $\zeta>1$ is sluggish. $\zeta\approx 0.7$ is the usual “don’t peak” choice. The Dec 2022 sensor with $\omega_n=40$ and $\zeta=0.1$ is lightly damped: plug each tone of the force into $M$ separately and add the responses. A small $\zeta$ makes $M$ large near $\omega_n$.

## 4. Bridges

Four arms, a source across one diagonal, a detector across the other. At **balance** the detector reads zero and

$$
Z_1 Z_4=Z_2 Z_3.
$$

For resistors, $R_1/R_2=R_3/R_4$. The balance condition does not depend on the source voltage. Close the battery before the galvanometer. For AC arms, magnitude and phase must both balance, so you get two equations.

**Wheatstone** measures medium resistance, roughly $1\,\Omega$ to $100\,\mathrm{k}\Omega$. Below that, lead and contact resistance are part of the unknown. The **Kelvin** double bridge adds a second ratio pair so that, when the two ratios match, the lead term cancels and $R_x=(P/Q)S$.

A bridge that is **almost** balanced produces a small voltage. For equal arms and a small fractional change $\delta=\Delta R/R$,

| Active gauges | Open-circuit $E_o/E$ |
|---|---|
| Quarter (one) | $\delta/4$ |
| Half (two adjacent, opposite sign) | $\delta/2$ |
| Full (four) | $\delta$ |

Strain gauges live here. The gauge factor is $(\Delta R/R)$ divided by $(\Delta \ell/\ell)$. One active gauge in a quarter bridge gives $E_o/E=\mathrm{GF}\cdot\varepsilon/4$.

AC bridges, which unknown they serve:

| Bridge | Measures | Balance you write |
|---|---|---|
| Maxwell ($C$ parallel with $R$) | medium-$Q$ inductor, $1<Q<10$ | $L_x=R_2 R_3 C_4$, $R_x=R_2 R_3/R_4$, $Q=\omega C_4 R_4$ |
| Hay ($C$ series with $R$) | high-$Q$ inductor, $Q>10$ | $L_x\approx R_2 R_3 C_4$, $Q=1/(\omega C_4 R_4)$ |
| De Sauty | two capacitors | $C_1/C_2=R_4/R_3$ |
| Schering | capacitance and dielectric loss | $C_x=C_2(R_4/R_3)$, $r_x=R_3(C_4/C_2)$, $D=\omega C_4 R_4$ |
| Wien | frequency, or a capacitance | $f=1/(2\pi RC)$ when the arms match, and $R_4=2R_3$ |

Schering is the one to be able to draw: unknown $C_x$ with its loss resistance, a standard capacitor, a resistor, and a parallel $RC$. Dissipation factor $D=\tan\delta=\omega C_4 R_4$ comes out independent of the unknown, which is why the bridge is used.

## 5. Loading, and extending a meter

An ideal voltmeter draws no current. A real one has a finite resistance in parallel with whatever it measures, so the voltage falls. Source $E_o$ with resistance $R_o$, meter $R_m$:

$$
V_L=E_o\frac{R_m}{R_m+R_o}.
$$

You want $R_m\gg R_o$. A sensitivity quoted in $\mathrm{k}\Omega/\mathrm{V}$, times the voltage range, **is** $R_m$. An ammeter wants the opposite: its resistance much smaller than the loop it sits in.

A PMMC movement (the coil galvanometer) deflects in proportion to current, and it is DC only. To read a larger current, put a **shunt** across it so the extra current bypasses the coil:

$$
R_{sh}=\frac{R_m}{m-1},\qquad m=\frac{I}{I_m}.
$$

To read a larger voltage, put a **multiplier** in series:

$$
R_{se}=(m-1)R_m,\qquad m=\frac{V}{V_m}.
$$

An Ayrton shunt is a chain of resistors that changes range without ever leaving the movement unshunted while you switch.

## 6. Sensors, each in one mechanism

**RTD.** A metal’s resistance rises almost linearly: $R=R_0(1+\alpha\Delta T)$. Pt100 means $100\,\Omega$ at $0^\circ\mathrm{C}$, and $\alpha$ is about $0.00385$ per degree. Stable, and not very sensitive.

**Thermistor.** A semiconductor whose resistance falls sharply as temperature rises (the usual NTC). $R=R_0\exp[\beta(1/T-1/T_0)]$ with $T$ in kelvin. Sensitive, nonlinear. In a deflection bridge it is the arm that unbalances as temperature changes. The 0–$50^\circ\mathrm{C}$ thermistor-bridge question is this: write $R(T)$ at the two ends, then the bridge equation.

**Thermocouple.** Two different metals joined at the hot junction. The voltage depends on the temperature **difference** between the hot junction and the cold junction. You either hold the cold junction at a known temperature or add cold-junction compensation. Several pairs (types) exist so that the voltage-versus-temperature curve is tabulated; the paper will name the pair or give the microvolts per degree.

**Strain gauge.** A foil whose resistance changes when it stretches. $\mathrm{GF}=(\Delta R/R)/(\Delta\ell/\ell)$. Read it in a quarter, half, or full bridge, section 4. A full bridge also cancels a temperature change that would have looked like strain.

**LVDT.** A transformer with a movable core. At the centre the two secondaries cancel and the output is zero. Displacement raises one secondary and lowers the other; the AC amplitude and the phase say how far and which way.

**Capacitive.** $C=\varepsilon A/d$. Move the gap, change the overlap, or change the dielectric. A single gap is nonlinear in displacement. A differential pair (one gap grows while the other shrinks) linearises it, and in a bridge $V_{\mathrm{out}}/V_s=x/d_0$. A coaxial level probe is two cylinders; the submerged length $h$ adds a capacitance $2\pi\varepsilon_0\varepsilon_r h/\ln(r_2/r_1)$ in parallel with the air-filled remainder. Liquid level is read as that change in $C$.

**Piezoelectric.** Force produces charge, $q=dF$. A charge amplifier holds the input at virtual ground and puts the charge on a feedback capacitor: $v_o=-q/C_f$. The mechanical side is $F=AE\,\Delta\ell/\ell$.

**Pressure, U-tube.** A height of liquid balances a pressure difference: $\Delta P=\rho g h$.

**Electromagnetic flow.** A conducting liquid moving at speed $v$ across a magnetic field $B$, in a pipe of diameter $\ell$, induces $E=B\ell v$ across the electrodes. The field is AC so that electrode polarisation does not sit on top of the reading.

**Radiation pyrometer.** Temperature from the radiation leaving a surface, with no contact. One diagram: optics, a detector, a calibration against a known emitter.

Names worth one sentence, because the 3 Nov notes contain them. A **CRO** draws voltage against time. A **Q-meter** reads the quality factor of a coil from a resonance. An **induction energy meter** spins a disc at a rate proportional to power; counted revolutions are energy. A **dynamometer power-factor meter** deflects according to the phase between voltage and current. **Instrument transformers** (CT, PT) scale a large current or voltage down into a meter’s range. **IEEE-488** is the parallel bus (GPIB) a controller uses to talk to rack instruments. A diagram question on any of these is a labelled copy, not a derivation.

## 7. ADC and DAC

A DAC turns a binary code into a voltage: weighted resistors, or an R–2R ladder (the lab version). An ADC turns a voltage into a code.

| Converter | Idea | Character |
|---|---|---|
| Flash | $2^n-1$ comparators at once | fastest, heaviest |
| Successive approximation | $n$ comparisons, binary search | the usual middle |
| Dual-slope | integrate the unknown for a fixed time, then de-integrate with a reference; the time is proportional to voltage | slow, rejects noise |
| Counting | a ramp and a counter until the ramp meets the input | simple, slow |

Resolution of an $n$-bit converter is full scale divided by $2^n$. A 4-bit counting ADC, which the ACD 2021 paper also asks, has 16 codes.

## Morning card

1. Accuracy, precision, resolution, sensitivity, hysteresis, in the words of the table.
2. Limiting error: exponents become coefficients. $R=P/I^2$ contributes $\varepsilon_P+2\varepsilon_I$.
3. Ramp lag of a first-order sensor $=\tau\times$ rate. The thermometer is $0.75^\circ\mathrm{C}$.
4. Schering, drawn, with $C_x=C_2 R_4/R_3$ and $D=\omega C_4 R_4$. Quarter bridge $\delta/4$.
5. Voltmeter loading: meter resistance in parallel, $V_L=E_o R_m/(R_m+R_o)$.
6. Shunt $R_m/(m-1)$. Multiplier $(m-1)R_m$. Charge amp $v_o=-q/C_f$.
