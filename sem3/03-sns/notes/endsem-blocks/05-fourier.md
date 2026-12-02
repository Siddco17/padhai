---
tags: [course/sns, endsem]
---

# Block 5 — Fourier: CTFS, CTFT, DTFT

About 12 marks on endsems; W24 mid Q5–Q6 and Oct 2022 sessional are pure Fourier. Nov 2025 Q6 asks the CTFT of $u(t)$.

[[sem3/03-sns/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/03-sns/notes/endsem-blocks/04-convolution-lti|convolution]] · next [[sem3/03-sns/notes/endsem-blocks/06-signals-and-properties|signals]].

## Summary

Periodic $\Rightarrow$ Fourier **series** (lines at harmonics). Aperiodic energy signal $\Rightarrow$ Fourier **transform** (a density). Discrete-time cousins: DTFS and DTFT (always $2\pi$-periodic in $\omega$). Convolution in time $\leftrightarrow$ multiply in frequency. An LTI system becomes $Y=HX$.

![[sem3/03-sns/notes/endsem-blocks/figures/fourier.svg]]

## Formulas

CTFS, period $T$, $\omega_0=2\pi/T$:

$$
a_k=\frac{1}{T}\int_T x(t)e^{-jk\omega_0 t}\,dt,\qquad
x(t)=\sum_k a_k e^{jk\omega_0 t}
$$

- Pure sinusoids: expand with Euler, read $a_k$ by inspection. Do not integrate.

CTFT:

$$
X(j\Omega)=\int_{-\infty}^{\infty}x(t)e^{-j\Omega t}\,dt,\qquad
x(t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}X(j\Omega)e^{j\Omega t}\,d\Omega
$$

Standard pairs:

$$
e^{-at}u(t)\leftrightarrow\frac{1}{a+j\Omega}\ (a>0),\qquad
\mathrm{rect}\leftrightarrow\mathrm{sinc},\qquad
1\leftrightarrow 2\pi\delta(\Omega)
$$

Unit step (Nov 2025 Q6):

$$
u(t)\leftrightarrow \pi\delta(\Omega)+\frac{1}{j\Omega}
$$

DTFT:

$$
X(e^{j\omega})=\sum_n x[n]e^{-j\omega n},\qquad
a^n u[n]\leftrightarrow\frac{1}{1-ae^{-j\omega}}\ (|a|<1)
$$

Parseval (energy): $\int|x|^2\,dt=(1/2\pi)\int|X|^2\,d\Omega$.

Periodic impulse train period $T$: flat FS coefficients $1/T$.

## Solved PYQs

### W24 Mid — $\delta$-train FS

Periodic impulses spacing $T_0$: $a_k=1/T_0$ for all $k$ (flat line spectrum). Synthesis is $(1/T_0)\sum e^{jk\omega_0 t}$.

### Sept 2022 S1 Q1 — sines by Euler

$\cos 4t+\cos 6t$: lines at $\pm 4$, $\pm 6$ rad/s, each height $1/2$.

### Oct 2022 S2 — LTI through $H(j\Omega)$

If $X(j\Omega)$ is impulses and $h(t)=u(t)-u(t-2)$, then $H(j\Omega)=\int_0^2 e^{-j\Omega t}\,dt=(1-e^{-j2\Omega})/(j\Omega)$, and $Y=HX$; invert by recognising modulated sincs / finite-duration complex exponentials.

### Nov 2025 Q6 — FT of $u(t)$

Write $\pi\delta(\Omega)+1/(j\Omega)$. Mention the $\delta$ is required because $u$ is not an $L^1$ energy signal in the ordinary sense.

### 2020 End — 75% power through a filter

Compute total power from Parseval on FS coefficients; keep the harmonics whose $|a_k|^2$ sum to 75% of the total; that sets the LPF cutoff in harmonic index.

## Practice

### P1

CTFT of $e^{-2|t|}$.

**Answer.** $4/(4+\Omega^2)$.

### P2

DTFT of $\delta[n]+2\delta[n-1]+\delta[n-2]$.

**Answer.** $1+2e^{-j\omega}+e^{-j2\omega}=(e^{-j\omega/2}+e^{j\omega/2})^2 e^{-j\omega}=4\cos^2(\omega/2)\,e^{-j\omega}$ (up to algebra form).

Next: [[sem3/03-sns/notes/endsem-blocks/06-signals-and-properties|signals and properties]].
