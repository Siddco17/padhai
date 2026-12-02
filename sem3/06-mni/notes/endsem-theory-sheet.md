---
tags: [course/mni, endsem]
aliases: [MNI theory sheet]
---

# MNI theory sheet

What the crash actually covered, then the one-line topics that still show up on papers. Numbers and algebra are on [[sem3/06-mni/notes/endsem-formula-sheet|the formula sheet]].

A transducer turns a physical quantity into an electrical one. A bridge or an amplifier makes the small change readable. Static means the input has settled. Dynamic means the instrument is still catching up.

## 0 — Errors

Accuracy is closeness to the true value. Precision is agreement among repeats. You can be precise and wrong: a meter that always reads $2\,\mathrm{V}$ high is precise and inaccurate. That constant offset is a systematic error. Calibration removes bias.

| Word | Say this |
|---|---|
| Resolution | smallest input change that moves the reading |
| Threshold | smallest input, starting from zero, that produces any output |
| Sensitivity | $\Delta$ output / $\Delta$ input |
| Span | range max minus range min |
| Hysteresis | up-scale and down-scale curves disagree |
| Linearity | worst departure from a stated straight line, as a percent of full scale |
| Drift | output wanders while the input stays still |
| Repeatability | same observer, same conditions, short time |
| Reproducibility | different time, place, or instrument |

Gross error is a blunder (wrong range, misread). Systematic error is the same bias every time (calibration, temperature, loading, parallax). Random error is the scatter left after the bias is removed; average it. For a small sample use $n-1$ in the standard deviation. About 68% of a Gaussian sits inside one standard deviation, 95% inside two.

A percent of full scale is a fixed number of volts, not a fixed percent of the reading. Measure near full scale when you can.

Limiting error is the worst case. Add the magnitudes. Do not let signs cancel. A product or quotient adds the percents. A power multiplies the percent by the exponent. A sum adds absolute errors first, then divides by the total. Root-sum-square is milder; use it only when the question says the errors are independent.

## 1 — Bridges

Four arms. Source on one diagonal, detector on the other. At balance the detector reads zero, so the product of opposite arms is equal. The balance condition does not depend on the supply. Close the battery before the galvanometer. An AC bridge needs two balances, magnitude and phase.

Class corners: $R_4$ top-left, $R_1$ top-right, $R_2$ bottom-right, $R_3$ bottom-left. $E_o$ is the right midpoint minus the left midpoint.

**Deflection** means you leave the bridge slightly unbalanced on purpose. The small voltage is the measurement. Strain gauges, thermistors, and the level probe are used this way. **Null** means you adjust until the detector is zero; the reading is the adjustment, and the source voltage drops out.

Quarter, half, and full are about how many arms move.

- Quarter: only $R_1$ changes. Output is about $\delta/4$. The exact form $\delta/(4+2\delta)$ matters when $\delta$ is not tiny.
- Half: the two arms on the right move by opposite signs. Output is exactly $\delta/2$.
- Full: opposite corners get the same sign. Output is exactly $\delta$. A temperature change that hits every metal gauge the same way cancels in the full bridge, so it does not look like strain.

Gauge factor is fractional resistance change divided by strain. One active gauge in a quarter bridge gives $E_o/E\approx\mathrm{GF}\cdot\varepsilon/4$.

Wheatstone is for medium resistance, roughly $1\,\Omega$ to $100\,\mathrm{k}\Omega$. Below that, lead resistance is part of the unknown. The Kelvin double bridge adds a second ratio pair so the lead term cancels.

**Thermistor.** An NTC semiconductor. Resistance falls sharply as temperature rises, $R=K\exp(\beta/\theta)$ with $\theta$ in kelvin. Sensitive and nonlinear. Over a few degrees the quarter-bridge approximation is enough. Over tens of degrees it is not, which is why the design question exists: pin the output at three temperatures so the bridge bends the opposite way to the thermistor. Put the thermistor in $R_4$ so $E_o$ rises as it heats. Balance at the cold end. The mid-point condition fixes $R_3$. The hot-end voltage fixes the supply. An RTD is already nearly linear, so you do not bend the bridge; you keep the resistor ratio large.

**Schering** measures a capacitor and its dielectric loss at high voltage. Unknown is $C_x$ in series with loss $r_x$. Dissipation factor $D=\tan\delta$ equals $\omega C_4 R_4$, so you read it from the known arm. For a small loss angle, power factor $\approx D$.

**Maxwell** measures a medium-$Q$ inductor ($1<Q<10$) with $C$ in parallel with $R$. **Hay** is the same job for $Q>10$, with $C$ in series with $R$. Hay exists because Maxwell’s parallel resistor becomes huge at high $Q$. At high $Q$, Hay’s inductance collapses to the Maxwell product $R_2 R_3 C_4$.

**Wien** measures frequency, or a capacitance. Series $RC$ opposite a parallel $RC$. When the resistances match and the capacitances match, $R_4=2R_3$ and $f=1/(2\pi RC)$.

**De Sauty** compares two capacitors.

**Pot loading.** A potentiometer is zero-order until a meter hangs on the wiper. The meter is in parallel with the lower segment, so the voltage sags. The sag is worst at mid-scale. A voltage follower after the wiper removes it. A voltmeter on a source is the same idea: $R_m$ must be much larger than the source resistance. An ammeter wants the opposite, a resistance much smaller than the loop it sits in. Sensitivity in $\mathrm{k}\Omega/\mathrm{V}$ times the selected range is the meter resistance.

## 2 — Dynamics

Zero order: output is $K$ times the input right now. A pot, if you ignore loading.

First order: one energy store. Thermometer, thermocouple bead, $RC$. The time constant of a temperature sensor is mass times specific heat, divided by $hA$.

A **step** jumps once and stays. The output climbs toward $K$ times the new value. The error goes to zero. One time constant is 63% of the way. Three is about 5% still missing. Four is about 2% still missing.

A **ramp** never stops. The output follows the same slope but sits a fixed distance behind. That steady lag is $m\tau$ (with $K=1$). A faster ramp or a slower sensor makes a bigger lag. The error does not go to zero.

On a sine, a first-order instrument shrinks the amplitude and lags the phase. Keep $\omega\tau$ small if you want the amplitude close to the true value.

Second order: two energy stores. $\omega_n$ is the natural frequency, $\zeta$ is damping. $\zeta<1$ rings, $\zeta=1$ is critical, $\zeta>1$ is sluggish. About $0.7$ is the usual choice when you do not want a peak. A small $\zeta$ makes the sine response large near $\omega_n$. Each tone of a sum gets its own magnitude and its own phase; add the outputs, not the magnitudes. Phase goes past $-90^\circ$ once the frequency is above $\omega_n$.

## 3 — Regression

You have noisy pairs and you want the curve that minimises the sum of squared vertical errors. Do not sketch a line by eye. Write the sums, write the normal equations, solve.

A line needs two equations. A quadratic needs three. An exponential $y=ae^{bx}$ is a straight line after you take $\ln y$. A power $y=ax^b$ is a straight line after you plot $\ln y$ against $\ln x$. Most of the marks are the sums and the equations. If the arithmetic dies, leave those written.

## 4 — Capacitive

Three ways to change $C$: gap, overlap, or dielectric. A single gap is nonlinear in displacement. A differential pair, one gap growing while the other shrinks, is linear in a bridge.

A level probe is two concentric cylinders. Liquid and air share the same electrodes, so their capacitances add. The result is linear in liquid height and rises as the liquid rises, because the liquid has a higher permittivity than air. The sliding-dielectric capacitor is the parallel-plate version of the same idea.

Put that probe in a deflection bridge and the voltage is not linear in $C$, even though $C$ is linear in height. That bend is what the question asks you to explain. A large resistor ratio makes the bend small. Balance the bridge on the empty tank.

## 5 — Meters

A PMMC is a coil in the radial field of a permanent magnet. Coil current produces a deflecting torque. Hair springs produce the restoring torque and also carry the current. At equilibrium, deflection is proportional to current, so the scale is linear. An aluminium former gives eddy-current damping. It is a DC instrument. On AC the mean torque is zero and the pointer stays at zero.

To read a larger current, shunt the extra current around the coil. The shunt carries $I-I_m$, so the factor in the denominator is $m-1$, not $m$. To read a larger voltage, put a multiplier in series with the coil.

An Ayrton shunt is a chain of resistors with taps. You design the whole string on the lowest current range, where the entire string is across the movement. On a higher range, part of the string moves into series with the coil. Changing range never leaves the movement unshunted while you switch.

## 6 — Temperature

| Sensor | Mechanism | Character |
|---|---|---|
| RTD | metal resistance rises almost linearly | stable, not very sensitive. Pt100 is $100\,\Omega$ at $0^\circ\mathrm{C}$ |
| Thermistor | semiconductor, usually NTC, exponential in $1/\theta$ | sensitive, nonlinear |
| Thermocouple | two dissimilar metals; voltage from the temperature **difference** | needs a known cold junction, or a compensation voltage that stands in for it |

The current you use to measure an RTD heats it. That self-heating is a first-order temperature rise on top of the fluid temperature. Wait a few time constants before calling the reading valid. Lower the excite current, or improve the thermal contact, to shrink the offset.

A thermocouple does not know absolute temperature by itself. $E(T,0)=E(T,T_\mathrm{ref})+E(T_\mathrm{ref},0)$. The paper’s $x$ and $y$ in $E=xT+yT^2$ are calibration coefficients for that pair, not constants you derive.

## 7 — ADC and DAC

An ADC turns a voltage into a code. Resolution is full scale divided by $2^n$.

| Converter | Idea |
|---|---|
| Flash | $2^n-1$ comparators at once. Fastest, heaviest |
| SAR | $n$ comparisons, a binary search, MSB first. Keep a bit only if the running total does not exceed the input. One clock per bit |
| Dual slope | integrate the unknown for a fixed time, then de-integrate with a reference until the integrator returns to zero. The second time is proportional to the voltage. Slow, and it rejects noise because it averages. $R$ and $C$ cancel |
| Counting | a ramp and a counter until the ramp meets the input. Simple and slow |

Word size: count how many steps the temperature span needs, then take the next power of two. If the reference is fixed and larger than the sensor’s voltage span, those same bits are coarser in degrees, and you may need more of them.

Offset binary puts zero at mid-scale. The input runs from $-V_\mathrm{ref}$ to $+V_\mathrm{ref}$.

A DAC turns a code into a voltage. Both exam circuits end in an inverting op-amp, so the output is negative for a positive reference.

- **Binary weighted.** One resistor per bit, in the ratio $R$, $2R$, $4R$, … The MSB sits on the small resistor. The practical problem is the spread: an 8-bit converter needs $R$ and $128R$ both exact.
- **R–2R.** Only two values, however many bits you add.

A zero-order hold after the DAC keeps the voltage constant until the next code. It is not a third type of DAC. A low-pass filter then smooths the staircase.

## Traps from the drills

- Within 2% is $4\tau$, not $3\tau$. $3\tau$ is about 5% left.
- $\omega_d=\omega_n\sqrt{1-\zeta^2}$, not $\omega_n(1-\zeta^2)$.
- Schering: $r_x$ uses farads, not the printed micro/nano labels, and $D$ uses $C_4$ and $R_4$.
- $Q>10$ is Hay (series $RC$). Medium $Q$ is Maxwell (parallel $RC$).
- Shunt is $R_m/(m-1)$.
- Thermistor $R_3$ denominator is $R_L+R_H-2R_M$, a minus.
- The bridge output is a difference of two fractions. It cannot exceed the supply.
- SAR: after you drop a bit, the next trial starts from what you kept.
- $2^{10}=1024$ covers 1000 steps. That is 10 bits, not 11.

## If a short question is from outside blocks 0–7

Say the mechanism. Do not derive these unless the question asks.

| Name | The sentence |
|---|---|
| LVDT | Movable core. At the centre the two secondaries cancel. Displacement raises one and lowers the other; amplitude and phase say how far and which way |
| Piezoelectric | Force produces charge, $q=dF$. A charge amplifier gives $v_o=-q/C_f$ |
| U-tube | $\Delta P=\rho g h$ |
| Pitot | $v=\sqrt{2\Delta P/\rho}$. Volume flow is that speed times pipe area |
| Orifice | same idea, with a discharge coefficient and the orifice area |
| Electromagnetic flow | conducting liquid, $E=B\ell v$. The field is AC so electrode polarisation does not sit on the reading |
| Magnetic circuit | $\phi=NI/\mathcal{R}$, reluctances of iron and gap add. The gap often dominates because $\mu_r=1$ |
| CRO | cycles on the screen $=f_\mathrm{signal}/f_\mathrm{sweep}$. Grid sets brightness. Deflection is proportional to plate voltage |
| Q-meter | resonance. Two capacitor settings at two frequencies give the coil’s stray capacitance, then $L$. At resonance $Q=E_C/E$ |
| Induction energy meter | disc speed proportional to power. Counted revolutions are energy |
| CT / PT | scale a large current or voltage down into a meter’s range |
| IEEE-488 | the parallel bus (GPIB) a controller uses to talk to rack instruments |
| Radiation pyrometer | temperature from the radiation leaving a surface, no contact |
