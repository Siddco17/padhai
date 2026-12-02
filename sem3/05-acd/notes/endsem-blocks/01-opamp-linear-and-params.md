---
tags: [course/acd, endsem]
---

# Block 1 — Op-amp linear apps and parameters

About 28 marks across April 2021 and May 2026, and almost every mid. Sit this first. Ideal gains first, then the 741 stops being ideal: slew, gain–bandwidth, CMRR, offset. May 2026 Q1 is this block plus one integrator sketch.

Back to [[sem3/05-acd/notes/endsem-blocks/00-one-day|the order]].

## Summary

An ideal op-amp with negative feedback forces $v_+=v_-$ and takes no input current. The closed-loop gain becomes a resistor ratio. The 741 ruins that picture in three ways the paper likes: the output cannot swing faster than the slew rate, the open-loop gain falls with frequency so closed-loop bandwidth is about $\mathrm{UGB}/G$, and a common-mode voltage still leaks a little into the output through $A_{cm}$.

Before any formula: is the feedback negative, and is the output off the rails? If either fails, virtual short is illegal.

![[sem3/05-acd/notes/endsem-blocks/figures/inverting-noninv.svg]]

![[sem3/05-acd/notes/endsem-blocks/figures/integrator-slew.svg]]

![[sem3/05-acd/notes/endsem-blocks/figures/cmrr.svg]]

## Formulas

Inverting. Input through $R_1$ into $-$, feedback $R_F$, $+$ grounded.

$$
v_o=-\frac{R_F}{R_1}v_{\mathrm{in}},\qquad R_{\mathrm{in}}=R_1
$$

- $R_F$ is the feedback resistor. $R_1$ is the input resistor.
- The minus is the phase flip. Magnitude is $R_F/R_1$.

Non-inverting. Signal into $+$. Divider $R_1$ to ground and $R_F$ from the output sets $-$.

$$
v_o=\left(1+\frac{R_F}{R_1}\right)v_{\mathrm{in}}
$$

- Input resistance is ideal-infinite. Follower is the special case $R_F=0$ (output tied to $-$), gain 1.

Difference (matched ratios $R_F/R_1$ on both legs):

$$
v_o=\frac{R_F}{R_1}(v_2-v_1)
$$

Instrumentation amplifier (three op-amps, shared $R_G$):

$$
v_o=\frac{R_2}{R_1}\left(1+\frac{2R_f}{R_G}\right)(v_2-v_1)
$$

- Tune $R_G$. The front pair buffers so the source is not loaded.

Ideal integrator. $R$ in, $C$ in feedback:

$$
v_o=-\frac{1}{RC}\int v_{\mathrm{in}}\,dt
$$

Practical integrator. Resistor $R_f$ across $C$:

$$
\text{DC gain}=-\frac{R_f}{R},\qquad
f_a=\frac{1}{2\pi R_f C}
$$

- Above $f_a$ the capacitor carries the feedback and the circuit integrates. DC gain is finite, so a tiny offset does not walk to the rail.
- Magnitude well above $f_a$: $|v_o/v_{\mathrm{in}}|=1/(2\pi f R C)$.

Slew rate.

$$
t=\frac{\Delta V}{\mathrm{SR}},\qquad
\mathrm{SR}\ge 2\pi f V_p
$$

- $\Delta V$ is how far the output must move, in volts. From $-15$ to $+15$ is $30\,\mathrm{V}$, not 15.
- $V_p$ is the **output** peak of the sine, unless you have already divided by the gain.
- 741 typical: $0.5\,\mathrm{V/\mu s}$.

Gain–bandwidth.

$$
\mathrm{UGB}=A_0 f_c,\qquad
f_{3\mathrm{dB}}\approx\frac{\mathrm{UGB}}{G},\qquad
|A(f)|\approx\frac{\mathrm{UGB}}{f}
$$

- $G$ is the closed-loop non-inverting gain $1+R_F/R_1$.
- Product of closed-loop gain and closed-loop bandwidth is roughly fixed. Raise bandwidth, lose gain.

CMRR.

$$
\mathrm{CMRR}=\frac{A_d}{A_{cm}},\qquad
\mathrm{CMRR}_{\mathrm{dB}}=20\log_{10}\mathrm{CMRR},\qquad
v_o=A_d v_d+A_{cm}v_{cm}
$$

- $v_d=v_1-v_2$, $v_{cm}=(v_1+v_2)/2$.
- $100\,\mathrm{dB}$ means ratio $10^5$. $60\,\mathrm{dB}$ means $10^3$.

## Solved PYQs

### April 2021 Q2a — slew from −15 to +15 (2 marks)

$\mathrm{SR}=0.5\,\mathrm{V/\mu s}$. Step is $30\,\mathrm{V}$.

$$
t=\frac{30}{0.5}=60\,\mu\mathrm{s}.
$$

### April 2021 Q2b — gain–bandwidth trade (2 marks)

Non-inverting gain 50, $f_{3\mathrm{dB}}=10\,\mathrm{kHz}$.

$$
\mathrm{UGB}=50\times 10\,\mathrm{kHz}=500\,\mathrm{kHz}.
$$

Need bandwidth $20\,\mathrm{kHz}$:

$$
G_{\max}=\frac{500\,\mathrm{kHz}}{20\,\mathrm{kHz}}=25.
$$

### September 2026 Q4 — same shape (2 marks)

Gain 100, $f_{3\mathrm{dB}}=10\,\mathrm{kHz}$, need $20\,\mathrm{kHz}$.

$$
\mathrm{UGB}=1\,\mathrm{MHz},\qquad G_{\max}=50.
$$

### September 2026 Q5 — CMRR output (3 marks)

$A_d=200000$, $\mathrm{CMRR}=100\,\mathrm{dB}=10^5$, so $A_{cm}=2$. Inputs $V_1=2.001\,\mathrm{V}$, $V_2=1.999\,\mathrm{V}$.

$$
v_d=0.002\,\mathrm{V},\qquad v_{cm}=2.000\,\mathrm{V},
$$

$$
v_o=200000\times 0.002+2\times 2=400+4=404\,\mathrm{V}.
$$

Op-amp does not saturate (paper says so). The 4 V is the common-mode leak; the 400 V is the differential piece.

### September 2026 Q9 — practical integrator (2 marks)

$R_1=120\,\mathrm{k}\Omega$, $R_f=1.2\,\mathrm{M}\Omega$, $C_f=10\,\mathrm{nF}$.

**(a)** Integration above

$$
f_a=\frac{1}{2\pi\times 1.2\times 10^6\times 10\times 10^{-9}}=13.3\,\mathrm{Hz}.
$$

**(b)** DC gain $=-R_f/R_1=-10$.

**(c)** 5 V peak sine at 10 kHz. Far above $f_a$, so

$$
\left|\frac{v_o}{v_{\mathrm{in}}}\right|=\frac{1}{2\pi f R_1 C_f}=\frac{1}{75.4}=0.0133,
\qquad
V_{o,\mathrm{peak}}=0.066\,\mathrm{V}.
$$

### May 2026 Q1d — CMRR with equal inputs

$A_d=10^5$, $\mathrm{CMRR}=10^3$, so $A_{cm}=100$. $V_1=V_2=2\,\mathrm{V}$ $\Rightarrow$ $v_d=0$, $v_{cm}=2\,\mathrm{V}$.

$$
v_o=100\times 2=200\,\mathrm{V}.
$$

That saturates any $\pm 15\,\mathrm{V}$ chip. Write 200 V as the linear prediction, then say the real output sits at $+V_{\mathrm{sat}}$.

### May 2026 Q1c — integrator, 4 Vpp square at 1 kHz

$R_1=10\,\mathrm{k}\Omega$, $C_F=0.01\,\mu\mathrm{F}$, so $RC=0.1\,\mathrm{ms}$. Square $\pm 2\,\mathrm{V}$ (4 Vpp), period $1\,\mathrm{ms}$, half-period $0.5\,\mathrm{ms}$.

Slope magnitude $=V_{\mathrm{in}}/(RC)=2/0.1\,\mathrm{ms}=20\,\mathrm{kV/s}$. In one half-period the output moves

$$
\Delta v_o=20\times 10^3\times 0.5\times 10^{-3}=10\,\mathrm{V}.
$$

Output is a triangle of $10\,\mathrm{V}$ peak-to-peak (sign flips each half). Sketch: flat input high $\Rightarrow$ linear ramp down; input low $\Rightarrow$ ramp up.

### April 2021 / May 2026 style — CMRR on an IA (May 2026 Q1a)

Microphone differential $v_d=12\,\mathrm{mV}$, common-mode hum $v_{cm}=10\,\mathrm{mV}$, $\mathrm{CMRR}=100\,\mathrm{dB}$. Read the differential gain $A_d$ off fig. 1 (or the $R_G$ design). Then

$$
A_{cm}=\frac{A_d}{10^5},\qquad
v_o=A_d\cdot 0.012+A_{cm}\cdot 0.010.
$$

The second term is $A_d\times 10^{-7}$. Relative CM error against the wanted signal is $10\,\mathrm{mV}/(12\,\mathrm{mV}\times 10^5)=8.3\times 10^{-6}$.

## Practice

### P1

Slew $0.5\,\mathrm{V/\mu s}$, closed-loop gain 100, $f=20\,\mathrm{kHz}$. Largest clean input peak?

**Answer.** Output peak max $=\mathrm{SR}/(2\pi f)=10^6/(2\pi\times 20\times 10^3)=7.96\,\mathrm{V}$. Input peak $=7.96/100=79.6\,\mathrm{mV}$.

### P2

Ideal integrator, $R=10\,\mathrm{k}\Omega$, $C=0.1\,\mu\mathrm{F}$, $\pm 1\,\mathrm{V}$ square, period $2\,\mathrm{ms}$. Peak-to-peak of the triangle?

**Answer.** Slope $=1\,\mathrm{V}/1\,\mathrm{ms}=1000\,\mathrm{V/s}$. Half-period $1\,\mathrm{ms}$ moves $1\,\mathrm{V}$. Triangle is $1\,\mathrm{V}$ peak-to-peak.

### P3

Non-inverting, $A_0=10^5$, $f_c=8\,\mathrm{Hz}$, closed-loop $G=80$. Closed-loop gain at 15 kHz?

**Answer.** $\mathrm{UGB}=800\,\mathrm{kHz}$. Open-loop at 15 kHz is $800/15=53.3$. $\beta=1/80$. $A_f=53.3/(1+53.3/80)=32$.

Next: [[sem3/05-acd/notes/endsem-blocks/02-diff-pair-and-mirror|diff pair and mirror]].
