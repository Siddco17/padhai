---
tags: [course/sns, endsem]
---

# Block 4 — Convolution and LTI differential/difference equations

About 12 marks standing alone on endsems; almost every mid’s numerical core. W24 mid Q4 (RC), Sept 2022 sessional graphical convolution, Nov 2025 Q3/Q4 (CT/DT transfer functions from DEs).

[[sem3/03-sns/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/03-sns/notes/endsem-blocks/03-sampling|sampling]] · next [[sem3/03-sns/notes/endsem-blocks/05-fourier|Fourier]].

## Summary

An LTI system is fixed by its impulse response $h$. Output is input convolved with $h$. Flip, slide, multiply, add. Mark breakpoints where the overlap pattern changes. A linear constant-coefficient DE gives $H(s)$ or $H(z)$ by replacing $d/dt\leftrightarrow s$ and shift $\leftrightarrow z^{-1}$.

![[sem3/03-sns/notes/endsem-blocks/figures/convolution.svg]]

## Formulas

$$
y(t)=\int_{-\infty}^{\infty}x(\tau)h(t-\tau)\,d\tau,\qquad
y[n]=\sum_{k=-\infty}^{\infty}x[k]h[n-k]
$$

$$
x*\delta(t-t_0)=x(t-t_0),\qquad
x*u=\text{running integral of }x
$$

Discrete geometric, $|a|<1$, $x[n]=a^n u[n]$, $h[n]=u[n]$:

$$
y[n]=\sum_{k=0}^{n}a^k=\frac{1-a^{n+1}}{1-a}\quad(n\ge 0),\quad y[n]=0\ (n<0)
$$

RC low-pass (output across $C$), at rest:

$$
s(t)=(1-e^{-t/RC})u(t),\qquad
h(t)=\frac{1}{RC}e^{-t/RC}u(t)
$$

Pulse of width $T$: $y=s(t)-s(t-T)$.

## Solved PYQs

### W24 Mid Q4 — RC step, impulse, pulse (6 marks)

Step response $s(t)=(1-e^{-t/RC})u(t)$. Impulse $h=ds/dt=(1/RC)e^{-t/RC}u(t)$.

Pulse height 1, width 2: $y(t)=s(t)-s(t-2)$.

- $t<0$: $0$
- $0\le t<2$: $1-e^{-t/RC}$
- $t\ge 2$: $(e^{2/RC}-1)e^{-t/RC}$

### Discrete geometric (standard endsem move)

$x[n]=(\tfrac12)^n u[n]$, $h[n]=u[n]$:

$$
y[n]=\bigl(2-(1/2)^n\bigr)u[n].
$$

### Sept 2023 Mid — DE with exponential input

$di/dt+2i=v$, $v=5e^{-t}u(t)$, at rest. $h(t)=e^{-2t}u(t)$.

$$
i(t)=5\int_0^t e^{-2(t-\tau)}e^{-\tau}\,d\tau=5e^{-2t}\int_0^t e^{\tau}\,d\tau=5(e^{-t}-e^{-2t})u(t).
$$

### Graphical habit (Sept 2022 S1)

Support of $y$ is sum of supports. Write a separate integral on each side of every breakpoint. Check $y$ at the breakpoints from both formulas.

## Practice

### P1

$x[n]=u[n]-u[n-3]$, $h[n]=u[n]-u[n-2]$. Find $y[0],y[1],y[2],y[3],y[4]$.

**Answer.** Convolution of length-3 and length-2 ones: $y=[1,2,2,1,0,\ldots]$ for $n=0,1,2,3,4$.

### P2

Ideal integrator as LTI: $h(t)=u(t)$. $x(t)=\delta(t)-\delta(t-1)$. $y(t)$?

**Answer.** $u(t)-u(t-1)$ (unit pulse on $[0,1]$).

Next: [[sem3/03-sns/notes/endsem-blocks/05-fourier|Fourier]].
