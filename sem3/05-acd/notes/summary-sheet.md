---
tags: [course/acd, summary]
aliases: [ACD summary, ACD cold sheet]
---

# Analog Circuit Design — cold summary

Fri 27 Nov, 2–5 pm. The mid died on KVL and the ideal op-amp, so section 1 is the whole subject’s entrance. Practice is [[sem3/05-acd/notes/crash-course|the crash course]] for the linear half, then the April 2021 paper for slew, bandwidth, and the oscillator.

## The whole subject

An **op-amp** is a differential amplifier with a very large gain: the output wants to be $A(v_+-v_-)$, and $A$ is $10^5$ or more. Used open-loop, the output slams into the supply rails whenever the two inputs differ by a fraction of a millivolt. That slam is useful (comparators). Almost every other circuit puts a wire from the output back to the input so the amplifier cannot slam.

**Negative feedback** (output brought back in a way that opposes the input) forces the two input pins to nearly the same voltage, and the gain becomes a ratio of resistors you choose. **Positive feedback** (output brought back so that it reinforces the difference) makes the output snap and stay snapped. Linear circuits are the first kind. Schmitt triggers, oscillators, and the 555 are the second kind, often with a capacitor that slowly walks the input until the snap happens again.

Two circuit laws, used constantly. **KCL:** the currents into a node sum to zero. **KVL:** the voltages around a closed loop sum to zero. A resistor drops $IR$. A capacitor’s current is $C\,dv/dt$.

## 1. The ideal op-amp, and the two gains

While the output is not stuck at a rail, and the feedback is negative:

- The current into each input pin is zero.
- $v_+=v_-$. This is the **virtual short**. If the $+$ pin is grounded, the $-$ pin is a **virtual ground**: it sits at 0 V, and it is not connected to ground.

**Inverting.** Input through $R_1$ into the $-$ pin, feedback resistor $R_F$ from the output back to that pin, $+$ pin grounded. The current through $R_1$ has nowhere to go except through $R_F$, and the $-$ pin is at 0 V:

$$
v_o= -\frac{R_F}{R_1}v_{\mathrm{in}}.
$$

The input resistance the source sees is $R_1$.

**Non-inverting.** Signal into the $+$ pin. A divider $R_1$ to ground and $R_F$ from the output sets the $-$ pin at $v_o\cdot R_1/(R_1+R_F)$. Virtual short makes that equal to $v_{\mathrm{in}}$:

$$
v_o=\left(1+\frac{R_F}{R_1}\right)v_{\mathrm{in}}.
$$

The ideal input resistance is infinite.

**Follower.** Non-inverting with the output tied straight to the $-$ pin. Gain is 1. It copies a voltage and isolates a weak source from a heavy load.

**Summer.** Several input resistors into the same inverting node: $v_o=-R_F(v_1/R_1+v_2/R_2+\cdots)$.

**Difference.** One op-amp, matched ratios $R_F/R_1$ on both sides: $v_o=(R_F/R_1)(v_2-v_1)$.

**Instrumentation amplifier.** Two followers (or two non-inverting stages sharing a gain resistor $R_G$) in front of that difference stage, so the gain can be large and the two inputs stay symmetric:

$$
v_o=\frac{R_2}{R_1}\left(1+\frac{2R_f}{R_G}\right)(v_2-v_1).
$$

Tune $R_G$. This is also the amplifier that sits after a [[Wheatstone bridge]] in MNI.

**Integrator.** Swap the feedback resistor for a capacitor. The virtual ground still pushes the input current $v_{\mathrm{in}}/R$ into the capacitor, and capacitor voltage is the accumulated charge:

$$
v_o=-\frac{1}{RC}\int v_{\mathrm{in}}\,dt.
$$

A real integrator puts a large resistor across the capacitor. Without it, any tiny DC input current charges the capacitor until the output sits on the rail. **Differentiator** swaps the positions: input capacitor, feedback resistor, $v_o=-RC\,dv_{\mathrm{in}}/dt$. It amplifies high-frequency noise, which is why the integrator is the one you trust.

## 2. The 741 is not ideal

Memorise the shape of these, and the 741’s typical slew $0.5\,\mathrm{V/\mu s}$.

**Slew rate** is the fastest the output voltage can move, in volts per microsecond. Time to swing $\Delta V$ is $\Delta V/\mathrm{SR}$. A sine $V_p\sin(2\pi ft)$ has maximum slope $2\pi f V_p$. If that slope exceeds the slew rate, the sine comes out bent. The largest clean frequency is $\mathrm{SR}/(2\pi V_p)$. From $-15$ to $+15$ at $0.5\,\mathrm{V/\mu s}$ takes $60\,\mu\mathrm{s}$.

**Gain–bandwidth.** Open-loop gain is huge at DC and falls with frequency. The product of open-loop gain and the frequency where you are looking is roughly the unity-gain bandwidth. Closing the loop with a gain $G$ buys a bandwidth of about $\mathrm{UGB}/G$. A non-inverting gain of 50 with a $1\,\mathrm{MHz}$ unity-gain bandwidth is flat only to about $20\,\mathrm{kHz}$. That is the April 2021 question: they ask what happens when you want that gain out to $20\,\mathrm{kHz}$.

**CMRR.** A differential amplifier should respond to $v_1-v_2$ and ignore the average $(v_1+v_2)/2$. $\mathrm{CMRR}=A_d/A_{cm}$, and in decibels $20\log_{10}(A_d/A_{cm})$.

**Offset.** With both inputs at zero the output is not exactly zero. $V_{os}$ is the small input difference that would cancel it. The closed-loop circuit amplifies $V_{os}$ by the noise gain $1+R_F/R_1$. Bias currents into the input pins drop voltage on the resistors; a compensating resistor on the unused input, equal to $R_1\parallel R_F$, balances that drop.

## 3. The differential pair, one picture

Two matched transistors share one current source in their emitters, the **tail**. The tail current is fixed by KVL:

$$
I_T=\frac{|V_{EE}|-0.7}{R_E},
$$

and a matched pair at rest splits it in half. Raise one base and that transistor takes more of the tail; the other takes less. The difference shows up across the two collector resistors. Raise both bases together and the split barely changes, so a common voltage is rejected. A stiffer tail (a current source rather than a resistor) rejects the common voltage better and raises CMRR. The differential gain, collector-to-collector, is about $R_C/r_e$ with $r_e=V_T/I_E$ and $V_T\approx 26\,\mathrm{mV}$.

A **current mirror** builds that tail. One transistor is diode-connected (base tied to collector) and sets $I_{\mathrm{ref}}=(V_{CC}-0.7)/R$. A matched transistor with the same base-emitter voltage copies the current. On the April 2021 paper the question is “what is $I_{C4}$?”, and the answer is that copied current.

## 4. Nonlinear: the output is meant to slam

A **comparator** is an open-loop op-amp. $v_o$ is $+V_{\mathrm{sat}}$ when $v_+>v_-$, and $-V_{\mathrm{sat}}$ otherwise. One threshold. Noise near the threshold chatters.

A **Schmitt trigger** adds positive feedback, so the threshold you are approaching depends on the state you are already in. Draw the circuit before you name the resistors. The usual inverting form puts the signal on the $-$ pin and a divider from the output onto the $+$ pin, $\beta=R_1/(R_1+R_2)$ with $R_1$ from the $+$ pin to ground. The thresholds are

$$
V_{UT}=\beta V_{\mathrm{sat}},\qquad V_{LT}=-\beta V_{\mathrm{sat}},\qquad V_H=V_{UT}-V_{LT}.
$$

The gap $V_H$ is the hysteresis. A noisy signal has to travel across the gap before the output flips back.

A **window detector** is two comparators. The output is active only while $V_L<v_{\mathrm{in}}<V_H$.

**Clippers and limiters** stop a waveform from going past a set voltage. A Zener in the feedback of an inverting stage conducts once the output reaches the Zener voltage, and the gain collapses, so the output flattens.

A **precision rectifier** puts the diode inside the feedback loop. The op-amp’s huge gain overcomes the diode’s $0.7\,\mathrm{V}$ drop, so a small signal still gets rectified. Half-wave passes one polarity. Full-wave (an absolute-value circuit) flips the other polarity and adds it, so both halves come out positive.

**Log and antilog.** The base-emitter junction is an exponential of voltage. Put a transistor in the feedback loop and the output is proportional to $\ln v_{\mathrm{in}}$. Swap the transistor into the input and the output is an exponential. The two together multiply: add the logs, then undo the log. That is the “output is a product of two inputs” circuit.

## 5. Oscillators

An oscillator is a Schmitt trigger, or an amplifier, plus a network that feeds a fraction of the output back in phase. **Barkhausen’s condition:** around the loop the gain is 1, and the phase shift is $0^\circ$ (or $360^\circ$), at exactly one frequency. Less than 1, and the oscillation dies. More than 1, and it grows until a nonlinearity (the rails, a lamp, a diode) brings the average loop gain back to 1.

**Wien bridge.** A series $RC$ and a parallel $RC$ in the positive-feedback path, equal components. The frequency where the phase is right is

$$
f=\frac{1}{2\pi RC},
$$

and the non-inverting amplifier must have gain at least 3, so $R_F/R_1\ge 2$.

**RC phase shift.** Three equal $RC$ sections contribute $180^\circ$ at $f=1/(2\pi RC\sqrt{6})$, and an inverting amplifier contributes the other $180^\circ$. The amplifier gain has to be at least 29.

**Square wave.** A Schmitt trigger charges a capacitor through a resistor toward one rail. When the capacitor reaches the other threshold, the Schmitt flips, and the capacitor heads the other way.

$$
f=\frac{1}{2RC\ln\frac{1+\beta}{1-\beta}}.
$$

**Triangle.** Feed that square wave into an integrator. A constant input makes a linear ramp. Wire the ramp back as the Schmitt’s input, and the two blocks clock each other: square at the Schmitt output, triangle at the integrator output.

**555, astable.** Inside the chip, a divider holds thresholds at $\frac13 V_{CC}$ and $\frac23 V_{CC}$. The capacitor charges through $R_A+R_B$ until $\frac23$, then a discharge transistor dumps it through $R_B$ until $\frac13$.

$$
f=\frac{1.44}{(R_A+2R_B)C}.
$$

High time is $0.693(R_A+R_B)C$, low time is $0.693 R_B C$. Monostable (one shot): a trigger starts a single pulse of width about $1.1RC$.

## 6. Filters

A filter keeps some frequencies and reduces others. A capacitor’s impedance $1/(j\omega C)$ is large at low frequency and small at high frequency, so an $RC$ network already is a filter. An op-amp lets you set the gain and cascade sections without the next stage ruining the cutoff.

| Name | Keeps | First-order slope past cutoff |
|---|---|---|
| Low-pass | slow signals | $-20\,\mathrm{dB/decade}$ |
| High-pass | fast signals | $+20\,\mathrm{dB/decade}$ below cutoff, then flat |
| Band-pass | a window | rises, then falls |
| Band-stop | everything except a window | a notch |

First-order cutoff is $1/(2\pi RC)$. Second order falls twice as fast, $40\,\mathrm{dB/decade}$.

**Butterworth** is the flattest passband. Its magnitude is $1/\sqrt{1+(f/f_c)^{2n}}$ for an $n$th-order low-pass. At $f_c$ the response is $-3\,\mathrm{dB}$ for any order. Well above $f_c$, the attenuation in decibels is about $20n\log_{10}(f/f_c)$. The April 2021 spec ($-3\,\mathrm{dB}$ at $1\,\mathrm{kHz}$, at least $35\,\mathrm{dB}$ down at $4\,\mathrm{kHz}$) is this formula solved for $n$: $f/f_c=4$, so $10\log_{10}(1+16^n)\ge 35$, which first happens at $n=3$.

A **Sallen–Key** section is one op-amp and two resistors and two capacitors, the usual second-order block. Equal components and a follower give $f_c=1/(2\pi RC)$. Raising the op-amp gain peaks the response; the equal-component low-pass has $Q=1/(3-K)$ when $K$ is that gain. Read the topology on the paper before using that $Q$.

A **multiple-feedback** band-pass is an inverting one-op-amp circuit in which two paths feed back. It sets a centre frequency and a sharpness. Design steps for it are the part to skip if time is short; recognising the picture is enough.

## 7. The last chips, in one paragraph each

A **series regulator** puts a transistor between the raw supply and the load. An error amplifier compares a fraction of the output with a Zener reference and drives the transistor until they match, so $V_{\mathrm{out}}=V_{\mathrm{ref}}(1+R_2/R_1)$. The 723 is that circuit already on one die: reference, error amp, and pass transistor.

A **PLL** is a phase detector, a low-pass filter, and a voltage-controlled oscillator. The oscillator is steered until its frequency matches the input. For FM, the slow voltage that steers the oscillator **is** the recovered audio. Capture range and lock range are the two frequency windows; leave the formulas closed unless a number is printed next to a block diagram.

## Morning card

1. Inverting $-(R_F/R_1)$. Non-inverting $1+R_F/R_1$. Virtual short only while the feedback is negative and the output is off the rails.
2. Slew: $t=\Delta V/\mathrm{SR}$, and a sine needs $\mathrm{SR}\ge 2\pi f V_p$. Bandwidth $\approx\mathrm{UGB}/G$.
3. Schmitt: draw it, $\beta=R_1/(R_1+R_2)$, thresholds $\pm\beta V_{\mathrm{sat}}$.
4. Wien: $f=1/(2\pi RC)$, gain at least 3. 555 astable: $f=1.44/((R_A+2R_B)C)$.
5. Integrator with a resistor across the capacitor. First-order cutoff $1/(2\pi RC)$.
6. One tail: $I_T=(|V_{EE}|-0.7)/R_E$, split in half.
