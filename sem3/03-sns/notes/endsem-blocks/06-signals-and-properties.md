---
tags: [course/sns, endsem]
---

# Block 6 — Signals, transformations, system properties

About 10 marks alone on endsems (even/odd, energy/power, one “fails all five properties”); every mid’s opening page. Do this last on a long day, or first if transformations still fail you.

[[sem3/03-sns/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/03-sns/notes/endsem-blocks/05-fourier|Fourier]].

## Summary

Energy is the integral of $|x|^2$. Power is that energy averaged over an ever-growing window. Finite pulses are energy signals. Eternal sinusoids and the step are power signals. The ramp is neither. For $x(at-b)$, factor $a(t-b/a)$: scale first, then shift. System properties: write two expressions and compare. On an LTI system the same facts move onto $h$.

![[sem3/03-sns/notes/endsem-blocks/figures/signals.svg]]

## Formulas

$$
E=\int_{-\infty}^{\infty}|x(t)|^2\,dt,\qquad
P=\lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}|x(t)|^2\,dt
$$

| Signal | Class | Key number |
|---|---|---|
| Pulse height 1 on $(0,2)$ | energy | $E=2$ |
| $u(t)$ | power | $P=1/2$ (two-sided window) |
| Ramp $t$ | neither | — |
| Eternal sinusoid | power | $P=A^2/2$ for $A\cos$ |

Even/odd: $x_e=(x(t)+x(-t))/2$, $x_o=(x(t)-x(-t))/2$.

CT period of $\cos(\Omega t)$: $T=2\pi/|\Omega|$ always. DT $\cos(\omega n)$ periodic iff $\omega/(2\pi)$ rational; smallest $N$ with $\omega N=2\pi m$.

Sifting: $\int x(t)\delta(t-t_0)\,dt=x(t_0)$.

Properties checklist: linear, time-invariant, causal, memoryless, BIBO stable. LTI: causal $\Leftrightarrow h(t)=0$ for $t<0$; stable $\Leftrightarrow\int|h|<\infty$.

## Solved PYQs

### Sept 2023 Mid Q1 — energy/power pack

Typical set: $E$ of a finite pulse; $P$ of $\cos^2$; periodicity of $\cos(0.2 n)$ (not periodic — $0.2/(2\pi)$ irrational) vs $\cos(0.2\pi n)$ (period 10).

### Nov 2022 Q3–Q4

Even/odd of $e^{-t}\cos(2t)$: even part uses $\cosh$-style mix; odd uses $\sinh$-style. (Compute $x(t)\pm x(-t)$ over 2.)

Scaling: given $x[n]$, sketch $x[2n]$, $x[n/2]$ (insert zeros carefully for integer time), $x[n^2]$ if asked.

### Nov 2022 Q11 / Nov 2025 Q1

**(a)** Sinusoids: eigenfunctions of LTI; steady-state analysis; Fourier basis.

**(b)** Useful unstable system: ideal integrator, or an unstable oscillator / PLL in acquisition — any standard example from class.

### System that fails everything (2022 S1 / 2023 mid)

Example: $y(t)=x(t+1)\,x(t-1)+t$. Check each property in one line; none hold.

## Practice

### P1

$x(t)=u(t)-u(t-2)$. Energy? Power?

**Answer.** $E=2$, $P=0$ (energy signal).

### P2

Is $y[n]=nx[n]$ time-invariant?

**Answer.** No. Shifted input $\to (n)x[n-n_0]$; shifted output $\to (n-n_0)x[n-n_0]$.

### P3

$\cos(2n)$ periodic?

**Answer.** No. $2/(2\pi)=1/\pi$ irrational.

Back to [[sem3/03-sns/notes/endsem-blocks/00-one-day|the order]].
