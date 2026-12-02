# Signals & Systems (ECL211) — Master Problem Sheet Index

> **Course:** ECL211 Signals & Systems Analysis (VNIT Nagpur)  
> **Source Material:** Official VNIT Examination Papers (Midsem W24, Midsem 2023, Midsem 2020–2021, Sessionals 2022, Endsem 2023, Endsem 2022, Endsem 2020–2021, and EEL202 Papers)  
> **Accompanying Lectures:** 18 Video Modules in `/Users/sidd/Desktop/Signals_and_Systems` (Transcripts, SRT, and VTT included).

---

## Module Overview & Problem Sheet Map

| Module # | Problem Sheet File | Lecture Modules Aligned | Core Topics | Key PYQ Highlights |
|:---:|:---|:---|:---|:---|
| **01** | [`module-01-signals-and-transformations.md`](module-01-signals-and-transformations.md) | Lectures 01, 02, 04 | Scaling/Shifting $x(at-b)$, Piecewise synthesis, Energy vs Power, DT/CT Periodicity, Even/Odd, Sifting $\delta(t)$ | **W24 Mid Q1** (sketches), **2023 Mid Q1.1–1.6** ($E/P$, $\cos^2$, $\cos 0.2n$), **2023 Mid Q4** (sifting), **2022 End Q3 & Q4** |
| **02** | [`module-02-system-properties.md`](module-02-system-properties.md) | Lecture 03 | Homogeneity, Additivity, Linearity, Time-Invariance, Causality, Memory, BIBO Stability | **2023 Mid Q2** ($x[n]x[n-1]+\cos$), **2023 Mid Q3** / **2022 S1 Q3** (fails all 5 properties), **2022 End Q11** (sinusoids & unstable systems) |
| **03** | [`module-03-lti-systems-and-convolution.md`](module-03-lti-systems-and-convolution.md) | Lectures 05, 06, 08 | Graphical CT convolution, DT convolution sum, Step response $s(t)$, First-order RC circuits, Interconnections | **W24 Mid Q3** (DT LTI table), **W24 Mid Q4a/b** (RC step/impulse & pulse), **2023 Mid Q5 & Q6** (accumulator & RL/RC DE), **2022 S1 Q4 & Q5** (graphical $x*h$), **2020 Mid Q4** |
| **04** | [`module-04-continuous-time-fourier-series.md`](module-04-continuous-time-fourier-series.md) | Lectures 07, 08, 09, 10 | CTFS analysis/synthesis, Euler inspection, Line spectra, Periodic $\delta$-trains, Rectangular waves, Parseval's power | **W24 Mid Q5** ($\delta$-train flat spectrum), **W24 Mid Q6** (inverse synthesis), **2022 S1 Q1** (sines/cosines spectra), **2020 Mid Q2** (Parseval verification), **2020 End Q3b** (75% power filter) |
| **05** | [`module-05-discrete-time-fourier-series-and-dtft.md`](module-05-discrete-time-fourier-series-and-dtft.md) | Lectures 11, 13 | DTFS periodicity in $k$, Inherent $2\pi$-periodicity of DTFT, Standard pairs ($a^n u[n]$), Frequency differentiation, Difference equations | **W24 Mid Q2** (DT periodicity), **2023 End Q5a/c** (DTFT & upsampling), **2020 End Q2b** (difference equation) |
| **06** | [`module-06-continuous-time-fourier-transform.md`](module-06-continuous-time-fourier-transform.md) | Lecture 12 | CTFT analysis/synthesis, Pairs (rect, sinc, $e^{-a|t|}$, $u(t)$), Modulation, Duality, Frequency response $H(j\Omega)$ | **2022 S2 Q1** ($X(\omega)$ delta inputs), **2022 S2 Q2** ($H(\omega)$ DE & output), **2022 End Q2** (real positive-sided signal reconstruction) |
| **07** | [`module-07-sampling-and-aliasing.md`](module-07-sampling-and-aliasing.md) | Lectures 14, 15 | Impulse-train sampling, Nyquist rate/interval, Reconstruction filter, Sinc products, Aliasing foldback frequency, Decimation/Interpolation | **2022 End Q8** ($\sin, \cos^2$), **2020 End Q5a** ($\text{sinc} + \text{sinc}^2$, products), **2020 End Q5b** (aliased cosine ghost frequencies), **2023 End Q3b/Q5c** |
| **08** | [`module-08-laplace-transform.md`](module-08-laplace-transform.md) | Lectures 16, 17, 18 | Bilateral Laplace, ROC strips, Poles/Zeros, Causality & Stability conditions, Partial fractions, Initial/Final value theorems, Inverse system design | **2022 End Q1** ($H(s) = \frac{s+5}{(s+2)(s+3)}$ causal vs stable), **2022 End Q5** ($x_1(t-2)*x_2(-t+3)$), **2022 End Q12** (Initial/Final value), **2020 End Q1a** (inverse system) |
| **09** | [`module-09-z-transform-and-discrete-systems.md`](module-09-z-transform-and-discrete-systems.md) | Endsem Focus | Bilateral Z-transform, Annular ROC, Causality & Stability on unit circle, Power series ($e^z$), Final Value theorem traps, Direct Form I & II | **2022 End Q9** ($H(z)$ causal vs DTFT exist), **2022 End Q7** ($e^z$), **2022 End Q6** (even sample oscillation trap), **2022 End Q10** (finite rect), **2020 End Q2b** (Direct Form block diagram) |

---

## Recommended Exam Attack Strategy

### 1. Mid-Semester Exam (MST / Sessional Focus)
- **Primary Modules:** Modules 01, 02, 03, 04 (and DT periodicity from Module 05).
- **Golden Rules:**
  1. *Transformations:* Always factor $a(t - b/a)$ and map endpoints before sketching. Label all vertices.
  2. *Periodicity:* $\cos(\omega_0 n)$ requires $\omega_0 / 2\pi = m / N$. If $\pi$ does not cancel, write **non-periodic** immediately.
  3. *Graphical Convolution:* Write the overlap integration limits down explicitly before computing integrals. Check boundary values at transition points.
  4. *Fourier Series:* Expand sinusoids using Euler ($e^{\pm j\Omega t}$); do not integrate. Periodic impulses have flat spectra $1/T_0$.

### 2. End-Semester Exam Focus
- **All Modules 01–09:** Comprehensive coverage.
- **High-Yield Areas:**
  - *Sampling:* Bandwidths add for multiplied signals ($W_1 + W_2$); Nyquist rate is $2 \times f_{\max}$.
  - *Laplace & Z-Transform ROC:* Causal $\implies$ right-sided (outside outermost pole); Stable $\implies$ contains $j\Omega$-axis / unit circle. If poles lie in RHP or outside unit circle, a causal system **cannot** be stable.
  - *Block Diagrams:* Direct Form II uses only $\max(M, N)$ delays by sharing the intermediate state delay line.
