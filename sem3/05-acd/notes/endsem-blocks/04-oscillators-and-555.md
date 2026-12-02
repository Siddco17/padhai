---
tags: [course/acd, endsem]
---

# Block 4 — Oscillators and 555

About 18 marks: April 2021 Q4a (RC phase-shift), Q5b (square 5–20 kHz), Q5c (555); May 2026 Q3a (same square design) and Q4b (555 waveforms). Wien is on the 2026 list even when the printed 15 kHz question is the phase-shift ladder.

[[sem3/05-acd/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/05-acd/notes/endsem-blocks/03-schmitt-nonlinear|Schmitt]] · next [[sem3/05-acd/notes/endsem-blocks/05-active-filters|filters]].

## Summary

Barkhausen: loop gain 1 and phase $0^\circ$ (or $360^\circ$) at exactly one frequency. RC phase-shift: three sections give $180^\circ$, inverting amp gives the other $180^\circ$, gain 29. Wien: series-parallel $RC$ feeds back $1/3$ at $f=1/(2\pi RC)$, non-inverting gain at least 3. Square wave: Schmitt charging a capacitor. Triangle: that square into an integrator. 555 astable: thresholds at $\tfrac13 V_{CC}$ and $\tfrac23 V_{CC}$.

![[sem3/05-acd/notes/endsem-blocks/figures/oscillators.svg]]

![[sem3/05-acd/notes/endsem-blocks/figures/timer-555.svg]]

## Formulas

RC phase-shift (equal $R$, equal $C$ to ground, fourth $R$ into the inverting pin):

$$
f=\frac{1}{2\pi RC\sqrt{6}},\qquad
\left|\frac{R_f}{R}\right|=29,\qquad
\text{loop gain}=\frac{R_f/R}{29}
$$

- $\sqrt{6}\approx 2.45$, so $2\pi\sqrt{6}\approx 15.4$.

Wien bridge (matched $R$, $C$):

$$
f=\frac{1}{2\pi RC},\qquad
1+\frac{R_f}{R_g}\ge 3\ \Rightarrow\ R_f=2R_g
$$

Schmitt square (astable), $\beta=R_1/(R_1+R_2)$:

$$
f=\frac{1}{2RC\ln\frac{1+\beta}{1-\beta}}
$$

With $\beta=1/2$:

$$
f=\frac{1}{2RC\ln 3}\approx\frac{0.455}{RC}
$$

555 astable:

$$
f=\frac{1.44}{(R_A+2R_B)C},\qquad
t_H=0.693(R_A+R_B)C,\qquad
t_L=0.693 R_B C
$$

- Duty $=t_H/(t_H+t_L)$. Monostable pulse width $\approx 1.1 RC$.

## Solved PYQs

### April 2021 Q4a — phase-shift at 15 kHz (2 marks)

**(a)** Loop gain $=(R_f/R)/29$. Set to 1 for Barkhausen.

**(b)** $R=10\,\mathrm{k}\Omega$ $\Rightarrow$ $R_f=290\,\mathrm{k}\Omega$.

$$
C=\frac{1}{2\pi\times 15\times 10^3\times 10\times 10^3\times\sqrt{6}}=433\,\mathrm{pF}.
$$

### April 2021 Q5b / May 2026 Q3a — square 5–20 kHz (3 marks)

Take $\beta=1/2$ ($R_1=R_2=10\,\mathrm{k}\Omega$), $C=10\,\mathrm{nF}$.

$$
R=\frac{0.455}{fC}.
$$

At $20\,\mathrm{kHz}$: $R=2.28\,\mathrm{k}\Omega$. At $5\,\mathrm{kHz}$: $R=9.10\,\mathrm{k}\Omega$. Build $2.2\,\mathrm{k}\Omega$ fixed + $10\,\mathrm{k}\Omega$ pot in series.

### May 2026 Q4b — 555, $R=3.3\,\mathrm{k}\Omega$, $C=0.3\,\mu\mathrm{F}$, $V_{CC}=18\,\mathrm{V}$

If the figure is monostable (one $R$ from discharge/threshold to $V_{CC}$):

$$
t_w\approx 1.1 RC=1.1\times 3.3\times 10^3\times 0.3\times 10^{-6}=1.09\,\mathrm{ms}.
$$

Capacitor charges from 0 toward $V_{CC}$ and trips at $\tfrac23\times 18=12\,\mathrm{V}$; output is a single high pulse of width $t_w$. If the figure is astable with $R_A=R_B=R$, use the astable formulas and sketch the capacitor triangle between $6\,\mathrm{V}$ and $12\,\mathrm{V}$ with a square on the output pin.

### Wien check (not the 2021 ladder)

$C=10\,\mathrm{nF}$, want $1\,\mathrm{kHz}$: $R=15.9\,\mathrm{k}\Omega$ both arms. $R_g=10\,\mathrm{k}\Omega$, $R_f=20\,\mathrm{k}\Omega$.

## Practice

### P1

Phase-shift, $C=1\,\mathrm{nF}$, want $1\,\mathrm{kHz}$. Find $R$ and $R_f$.

**Answer.** $R=65.0\,\mathrm{k}\Omega$, $R_f=1.88\,\mathrm{M}\Omega$.

### P2

$\beta=0.5$, $R=10\,\mathrm{k}\Omega$, $C=10\,\mathrm{nF}$. Square frequency? Thresholds if rails $\pm 10\,\mathrm{V}$?

**Answer.** $f\approx 4.55\,\mathrm{kHz}$. Capacitor turns at $\pm 5\,\mathrm{V}$.

### P3

555 astable, $R_A=R_B=4.7\,\mathrm{k}\Omega$, $C=0.1\,\mu\mathrm{F}$. Frequency and duty?

**Answer.** $f=1.44/(4.7\mathrm{k}+2\times 4.7\mathrm{k})/0.1\mu=1.44/1.41\times 10^{-3}\approx 1.02\,\mathrm{kHz}$. Duty $=(R_A+R_B)/(R_A+2R_B)=2/3\approx 67\%$.

Next: [[sem3/05-acd/notes/endsem-blocks/05-active-filters|active filters]].
