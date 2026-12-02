---
tags: [course/sns, endsem]
---

# Block 3 — Sampling and aliasing

About 14 marks across Nov 2022 Q8, 2020 endsem Q5, and Nov 2025 Q5/Q9. Fast marks if you remember bandwidth rules for products and powers.

[[sem3/03-sns/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/03-sns/notes/endsem-blocks/02-z-transform|Z]] · next [[sem3/03-sns/notes/endsem-blocks/04-convolution-lti|convolution]].

## Summary

A bandlimited signal is fixed by its samples if $f_s>2f_m$ (Nyquist rate $2f_m$). Sampling multiplies by an impulse train and copies the spectrum at every multiple of $f_s$. Overlap is aliasing. Reconstruction is an ideal LPF that keeps the baseband copy.

![[sem3/03-sns/notes/endsem-blocks/figures/sampling.svg]]

## Formulas

$$
x_p(t)=x(t)\sum_n\delta(t-nT_s),\qquad
X_p(j\Omega)=\frac{1}{T_s}\sum_k X\bigl(j(\Omega-k\Omega_s)\bigr)
$$

$$
f_{\mathrm{Nyquist}}=2f_m,\qquad T_{\mathrm{Nyquist}}=1/(2f_m)
$$

Bandwidth of composites:

| Operation | $f_m$ out |
|---|---|
| $a x_1+b x_2$ | $\max(f_{m1},f_{m2})$ |
| $x_1 x_2$ | $f_{m1}+f_{m2}$ |
| $x^n$ | $n\,f_m$ |

VNIT sinc: $\mathrm{sinc}(at)=\sin(\pi a t)/(\pi a t)$ has $f_m=a/2$, Nyquist rate $a$.

Aliased cosine after sampling at $f_s$: perceived frequency is the fold $|f-k f_s|$ into $[-f_s/2,f_s/2]$.

## Solved PYQs

### Nov 2022 Q8 (3 marks)

**(a)** $\sin(200\pi t)$: $f=100\,\mathrm{Hz}$, Nyquist rate $200\,\mathrm{Hz}$.

**(b)** $\cos^2(200\pi t)=\tfrac12+\tfrac12\cos(400\pi t)$: $f_m=200\,\mathrm{Hz}$, Nyquist rate $400\,\mathrm{Hz}$.

### 2020 End Q5a (4 marks)

$\mathrm{sinc}(200t)+3\mathrm{sinc}^2(120t)$: $f_m=\max(100,\,2\times 60)=120\,\mathrm{Hz}$, $f_s\ge 240\,\mathrm{Hz}$.

$\mathrm{sinc}(250t)\cdot\mathrm{sinc}(500t)$: $125+250=375\,\mathrm{Hz}$, $f_s\ge 750\,\mathrm{Hz}$.

$\mathrm{sinc}^2(400t)\cdot\sin(200t)$: $400+200/(2\pi)\approx 431.8\,\mathrm{Hz}$, $f_s\ge 863.7\,\mathrm{Hz}$.

### 2020 End Q5b — alias foldback (5 marks)

$f(t)=\mathrm{sinc}(100t)+\cos(150\pi t)$: $f_m=\max(50,75)=75\,\mathrm{Hz}$.

- $f_{s1}=200\,\mathrm{Hz}>150$: no aliasing.
- $f_{s2}=120\,\mathrm{Hz}<150$: cosine at 75 Hz aliases. Fold: $75-120=-45$ $\Rightarrow$ perceived $45\,\mathrm{Hz}$.

### Nov 2025 Q5 — identical sequences

$x_1=10\cos(100\pi t)$ ($f=50\,\mathrm{Hz}$), $x_2=10\cos(50\pi t)$ ($f=25\,\mathrm{Hz}$), $f_s=75\,\mathrm{Hz}$.

Samples: $x_1[n]=10\cos(100\pi n/75)=10\cos(4\pi n/3)$.
$x_2[n]=10\cos(50\pi n/75)=10\cos(2\pi n/3)$.

Note $\cos(4\pi n/3)=\cos(2\pi n-2\pi n/3)=\cos(2\pi n/3)$ when carefully reduced mod $2\pi$ with even/odd $n$ — show

$$
\cos\Bigl(\frac{4\pi n}{3}\Bigr)=\cos\Bigl(2\pi n-\frac{2\pi n}{3}\Bigr)=\cos\Bigl(\frac{2\pi n}{3}\Bigr)
$$

only if $2\pi n$ drops; actually $\cos(\theta)=\cos(2\pi n-\theta)$ so $\cos(4\pi n/3)=\cos(2\pi n-4\pi n/3)=\cos(2\pi n/3)$. Yes, identical sequences.

### Nov 2025 Q9 — impulse-train sampling block

Write $P(j\Omega)=(2\pi/T)\sum\delta(\Omega-k\Omega_s)$, $X_p=(1/(2\pi))X_c*P$, then $x_d[n]=x_c(nT)$ with $X_d(e^{j\omega})$ the $2\pi$-periodic DTFT related by $\omega=\Omega T$. Sketch replicas of $X_c$ spaced by $\Omega_s$.

## Practice

### P1

$x(t)=\cos^2(100\pi t)$. Nyquist rate?

**Answer.** $\tfrac12+\tfrac12\cos(200\pi t)$, $f_m=100\,\mathrm{Hz}$, rate $200\,\mathrm{Hz}$.

### P2

5 kHz sine sampled at 8 kHz. Perceived frequency after ideal reconstruction of the aliased copy?

**Answer.** Fold $|5-8|=3\,\mathrm{kHz}$.

Next: [[sem3/03-sns/notes/endsem-blocks/04-convolution-lti|convolution and LTI]].
