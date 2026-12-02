---
tags: [course/sns, endsem]
---

# Block 1 — Laplace: ROC, inverse, IVT/FVT

About 20 marks on Nov 2022 and Nov 2025. Largest numerical endsem slice. Sit this first. Nov 2025 Q2 is four ROC inversions of one rational function; Q3 is causal vs stable vs neither for a DE; Q8 is the same IVT/FVT as Nov 2022 Q12.

Back to [[sem3/03-sns/notes/endsem-blocks/00-one-day|the order]].

## Summary

Laplace lets the exponent have a real part, so growing signals still have a transform on part of the $s$-plane. The **ROC** is where the integral converges. Same $X(s)$, different ROC, different $x(t)$. Poles never sit inside the ROC. Causal LTI: ROC right of the rightmost pole. Stable LTI: $j\Omega$-axis inside the ROC. Both at once: every pole in the open left half-plane.

![[sem3/03-sns/notes/endsem-blocks/figures/laplace-roc.svg]]

## Formulas

$$
X(s)=\int_{-\infty}^{\infty}x(t)\,e^{-st}\,dt,\qquad s=\sigma+j\Omega
$$

Pairs you need cold:

$$
e^{-at}u(t)\leftrightarrow\frac{1}{s+a}\ (\mathrm{Re}\{s\}>-a),\qquad
-e^{-at}u(-t)\leftrightarrow\frac{1}{s+a}\ (\mathrm{Re}\{s\}<-a)
$$

Partial fractions: $X(s)=\sum A_k/(s-p_k)$. Then each term inverts by the ROC rule:

- Pole to the **left** of the ROC $\Rightarrow$ right-sided $A\,e^{pt}u(t)$.
- Pole to the **right** of the ROC $\Rightarrow$ left-sided $-A\,e^{pt}u(-t)$.

Properties: time shift $\leftrightarrow e^{-st_0}X(s)$; convolution $\leftrightarrow$ product; time reverse $\leftrightarrow X(-s)$ with ROC reflected.

Initial / final value (causal, no impulse at 0 for IVT):

$$
x(0^+)=\lim_{s\to\infty}sX(s),\qquad
x(\infty)=\lim_{s\to 0}sX(s)
$$

- FVT only if every pole of $sX(s)$ is in the open LHP.

## Solved PYQs

### Nov 2022 Q1 — causal vs stable (6 marks)

$$
H(s)=\frac{s+5}{(s+2)(s+3)}=\frac{3}{s+2}-\frac{2}{s+3}.
$$

Poles $-2$, $-3$. Zero $-5$.

**Stable:** ROC must contain $\mathrm{Re}\{s\}=0$ $\Rightarrow$ $\mathrm{Re}\{s\}>-2$. Both terms right-sided:

$$
h(t)=(3e^{-2t}-2e^{-3t})u(t).
$$

**Causal:** ROC right of rightmost pole $\Rightarrow$ same $\mathrm{Re}\{s\}>-2$, same $h(t)$.

**Both?** Yes — both poles in open LHP.

### Nov 2022 Q12 / Nov 2025 Q8 — IVT/FVT (4 marks)

$$
X(s)=\frac{10(2s+3)}{s(s^2+2s+5)}.
$$

$$
x(0^+)=\lim_{s\to\infty}sX(s)=\lim_{s\to\infty}\frac{20s+30}{s^2+2s+5}=0.
$$

$sX(s)=10(2s+3)/(s^2+2s+5)$ has poles $-1\pm j2$ (LHP). FVT legal:

$$
x(\infty)=\lim_{s\to 0}sX(s)=\frac{30}{5}=6.
$$

### Nov 2022 Q5 — Laplace of a convolution of shifted signals (6 marks)

$x_1(t)=e^{-2t}u(t)$, $x_2(t)=e^{-3t}u(t)$, $y=x_1(t-2)*x_2(-t+3)$.

$$
X_1=\frac{1}{s+2}\ (\mathrm{Re}> -2),\quad
x_1(t-2)\leftrightarrow\frac{e^{-2s}}{s+2}.
$$

$$
x_2(-t)\leftrightarrow\frac{1}{-s+3}=\frac{-1}{s-3}\ (\mathrm{Re}\{s\}<3),\quad
x_2(-t+3)\leftrightarrow\frac{-e^{-3s}}{s-3}.
$$

$$
Y(s)=\frac{-e^{-5s}}{(s+2)(s-3)},\qquad -2<\mathrm{Re}\{s\}<3.
$$

### Practice strip (module 8.5 shape) — three ROC inversions

$$
X(s)=\frac{1}{(s+1)(s-2)}=\frac{-1/3}{s+1}+\frac{1/3}{s-2}.
$$

1. $\mathrm{Re}\{s\}>2$: $\bigl(-\tfrac13 e^{-t}+\tfrac13 e^{2t}\bigr)u(t)$ (causal, unstable).
2. $\mathrm{Re}\{s\}<-1$: $\bigl(\tfrac13 e^{-t}-\tfrac13 e^{2t}\bigr)u(-t)$.
3. $-1<\mathrm{Re}\{s\}<2$: $-\tfrac13 e^{-t}u(t)-\tfrac13 e^{2t}u(-t)$ (stable).

### Nov 2025 Q3 — DE, three impulse responses

$$
\frac{d^2y}{dt^2}-\frac{dy}{dt}-2y=x(t)\implies
H(s)=\frac{1}{s^2-s-2}=\frac{1}{(s-2)(s+1)}.
$$

Poles $2$ and $-1$. Partial fractions $A/(s-2)+B/(s+1)$.

- **Stable:** ROC contains $j\Omega$-axis $\Rightarrow$ $-1<\mathrm{Re}\{s\}<2$ $\Rightarrow$ mixed-sided $h$.
- **Causal:** $\mathrm{Re}\{s\}>2$ $\Rightarrow$ both right-sided (unstable).
- **Neither:** e.g. $\mathrm{Re}\{s\}<-1$, both left-sided.

## Practice

### P1

$H(s)=1/(s-1)$. ROC for stability? For causality?

**Answer.** Stable: $\mathrm{Re}\{s\}<1$ (left-sided). Causal: $\mathrm{Re}\{s\}>1$. Cannot be both.

### P2

$x(t)=e^{3t}u(-t)$. ROC?

**Answer.** $\mathrm{Re}\{s\}<3$.

Next: [[sem3/03-sns/notes/endsem-blocks/02-z-transform|Z-transform]].
