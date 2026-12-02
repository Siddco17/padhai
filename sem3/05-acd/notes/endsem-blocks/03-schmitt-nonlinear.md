---
tags: [course/acd, endsem]
---

# Block 3 — Schmitt trigger and nonlinear apps

About 16 marks on May 2026 Q2 (identify circuits, sketch outputs, design hysteresis). Comparators, Schmitt, clippers, precision rectifiers, and log/antilog sit here. Linear virtual short is gone: the output is meant to slam or to bend.

[[sem3/05-acd/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/05-acd/notes/endsem-blocks/02-diff-pair-and-mirror|diff pair]] · next [[sem3/05-acd/notes/endsem-blocks/04-oscillators-and-555|oscillators]].

## Summary

A comparator is an open-loop op-amp: one threshold, output at a rail. Noise near the threshold chatters. A Schmitt trigger adds positive feedback so the threshold depends on the state you are already in. Clippers and limiters flatten the waveform past a set voltage. A precision rectifier puts the diode inside the loop so small signals still rectify. Log and antilog use the exponential $V_{BE}$–$I_C$ law; together they multiply.

![[sem3/05-acd/notes/endsem-blocks/figures/schmitt.svg]]

## Formulas

Comparator (signal on $+$, reference on $-$):

$$
v_o=+V_{\mathrm{sat}}\ \text{when}\ v_+>v_-,\qquad
v_o=-V_{\mathrm{sat}}\ \text{otherwise}
$$

Inverting Schmitt. Signal on $-$. Divider from output to $+$: $R_2$ to output, $R_1$ to ground.

$$
\beta=\frac{R_1}{R_1+R_2},\qquad
V_{UT}=+\beta V_{\mathrm{sat}},\qquad
V_{LT}=-\beta V_{\mathrm{sat}},\qquad
V_H=2\beta V_{\mathrm{sat}}
$$

- Draw the circuit before naming resistors. $R_1$ is to ground. $R_2$ is to the output.
- Rising input on $-$ flips $+V_{\mathrm{sat}}\to -V_{\mathrm{sat}}$ when it crosses $V_{UT}$.

Non-inverting Schmitt puts the signal through a divider onto $+$, feedback to $+$, reference often on $-$. Thresholds become

$$
V_{UT}=\frac{R_1}{R_2}V_{\mathrm{sat}}+V_{\mathrm{ref}}\left(1+\frac{R_1}{R_2}\right)
$$

(form depends on the exact drawing — derive from $v_+=v_-$ at the trip).

Zener limiter in feedback: output stops near $\pm(V_Z+V_D)$.

Log amp (transistor in feedback of inverting stage):

$$
v_o=-V_T\ln\frac{v_{\mathrm{in}}}{R I_s}
$$

Antilog swaps the transistor to the input. Product of two inputs = antilog of (log $V_a$ + log $V_b$).

## Solved PYQs

### Chip-club Schmitt numbers

$R_1=10\,\mathrm{k}\Omega$, $R_2=40\,\mathrm{k}\Omega$, rails $\pm 10\,\mathrm{V}$.

$$
\beta=\frac{10}{50}=0.2,\qquad
V_{UT}=+2\,\mathrm{V},\qquad
V_{LT}=-2\,\mathrm{V},\qquad
V_H=4\,\mathrm{V}.
$$

### May 2026 Q2e — Schmitt design

Hysteresis $V_H=0.1\,\mathrm{V}$, $V_{UT}=V_{\mathrm{ref}}$, $A_{oL}=100000$, loop gain $=1000$, $R_2=1\,\mathrm{k}\Omega$. Find $V_{\mathrm{ref}}$, $V_{\mathrm{sat}}$, $R_1$.

Loop gain $A_{oL}\beta=1000$ with $A_{oL}=10^5$ $\Rightarrow$ $\beta=0.01$.

For the usual inverting Schmitt, $V_H=2\beta V_{\mathrm{sat}}=0.1$ $\Rightarrow$

$$
V_{\mathrm{sat}}=\frac{0.1}{2\times 0.01}=5\,\mathrm{V}.
$$

If $V_{UT}=V_{\mathrm{ref}}=\beta V_{\mathrm{sat}}=0.05\,\mathrm{V}$ (when the reference shift is arranged that way), use the printed relation on the figure. With $\beta=R_1/(R_1+R_2)=0.01$ and $R_2=1\,\mathrm{k}\Omega$:

$$
\frac{R_1}{R_1+1000}=0.01\implies R_1\approx 10.1\,\Omega.
$$

(If their $\beta$ definition swaps $R_1$/$R_2$, invert the ratio — match the figure.)

### Comparator duty example

$v_{\mathrm{in}}=5\sin\omega t$ on $+$, $V_{\mathrm{ref}}=2\,\mathrm{V}$ on $-$. High while $\sin\theta>0.4$, i.e. $23.6^\circ$ to $156.4^\circ$. Duty $=132.8/360=36.9\%$.

### April 2021 Q3a — product of two inputs (2 marks)

Block answer: log($V_a$) + log($V_b$) into an antilog. Output $\propto V_a V_b$. Sketch the three op-amp (or two log + one antilog) cascade; no Ebers–Moll derivation needed.

## Practice

### P1

$R_1=R_2=10\,\mathrm{k}\Omega$, rails $\pm 13\,\mathrm{V}$. Thresholds and hysteresis? Ramp from $-15$ to $+15$, output starts $+13\,\mathrm{V}$. When does it flip?

**Answer.** $\beta=0.5$, thresholds $\pm 6.5\,\mathrm{V}$, $V_H=13\,\mathrm{V}$. Flips at $+6.5\,\mathrm{V}$.

### P2

Back-to-back $6.2\,\mathrm{V}$ zeners in the feedback. Where does $|v_o|$ stop?

**Answer.** $\pm(6.2+0.7)=\pm 6.9\,\mathrm{V}$.

Next: [[sem3/05-acd/notes/endsem-blocks/04-oscillators-and-555|oscillators and 555]].
