# Module 04: Continuous-Time Fourier Series (CTFS)

> **Aligned Lectures:** Lecture 07 (Complex Numbers & Euler Equation), Lecture 08 (Harmonically Related Complex Exponentials), Lecture 09 (CTFS Representation), Lecture 10 (Properties of Fourier Series & Parseval's Theorem)  
> **Primary Textbook:** Oppenheim & Willsky, Chapter 3  
> **Key Exam Focus:** Synthesis by inspection (Euler without integrals), Analysis of periodic $\delta$-trains and rectangular waves, Line spectra sketches (magnitude and phase), Parseval's power identity, Frequency-domain filtering of periodic signals.

---

## 1. Quick Formula & Concept Reference

### 1.1 CTFS Equations
For any periodic signal $x(t)$ with fundamental period $T_0$ and fundamental frequency $\Omega_0 = \frac{2\pi}{T_0}$:
- **Synthesis Equation:**
  $$x(t) = \sum_{k=-\infty}^{\infty} a_k e^{j k \Omega_0 t}$$
- **Analysis Equation:**
  $$a_k = \frac{1}{T_0} \int_{\langle T_0 \rangle} x(t) e^{-j k \Omega_0 t} \, dt$$
  *(The integral can be computed over any convenient interval of length $T_0$, e.g., $[0, T_0]$ or $[-T_0/2, T_0/2]$.)*

### 1.2 Inspection Method via Euler's Formulas
When $x(t)$ is a finite sum of sinusoids, **never integrate**. Expand using Euler:
$$\cos(\Omega t) = \frac{e^{j\Omega t} + e^{-j\Omega t}}{2}, \qquad \sin(\Omega t) = \frac{e^{j\Omega t} - e^{-j\Omega t}}{2j} = -\frac{j}{2}e^{j\Omega t} + \frac{j}{2}e^{-j\Omega t}$$
Match frequencies to $k\Omega_0$ to read off the coefficients $a_k$.

### 1.3 Key CTFS Properties
- **Linearity:** $A x(t) + B y(t) \longleftrightarrow A a_k + B b_k$.
- **Time Shifting:** $x(t - t_0) \longleftrightarrow a_k e^{-j k \Omega_0 t_0}$ (magnitudes unchanged, phase linear in $k$).
- **Differentiation:** $\frac{dx(t)}{dt} \longleftrightarrow j k \Omega_0 a_k$.
  *(Great shortcut for piecewise linear/triangular waves: differentiate until impulses appear, find their coefficients, then divide by $(jk\Omega_0)^n$ for $k \neq 0$!)*
- **Conjugate Symmetry (Real $x(t)$):**
  $$a_{-k} = a_k^* \implies |a_{-k}| = |a_k| \quad (\text{even}), \qquad \angle a_{-k} = -\angle a_k \quad (\text{odd})$$
  - If $x(t)$ is real and even $\implies a_k$ is purely real and even.
  - If $x(t)$ is real and odd $\implies a_k$ is purely imaginary and odd.
- **Parseval's Relation for Power:**
  $$P_{\text{avg}} = \frac{1}{T_0} \int_{\langle T_0 \rangle} |x(t)|^2 \, dt = \sum_{k=-\infty}^{\infty} |a_k|^2$$

### 1.4 Response of LTI Systems to Periodic Signals
If $x(t) = \sum_k a_k e^{jk\Omega_0 t}$ is applied to an LTI system with impulse response $h(t)$ and frequency response $H(j\Omega) = \int h(t) e^{-j\Omega t} dt$:
$$y(t) = \sum_{k=-\infty}^{\infty} \left(a_k H(j k \Omega_0)\right) e^{jk\Omega_0 t}$$
The output is also periodic with the same period, with new coefficients $b_k = a_k H(jk\Omega_0)$.

---

## 2. Section A: Actual Previous Year Questions (PYQs)

### Problem 4.1 (W24 Midsem, Q5 & Q6 — 6 Marks)
**Statement:**  
1. A continuous-time even periodic impulse train has a period $T = 4$ and is centered symmetrically at $t=0$:
   $$x(t) = \sum_{m=-\infty}^{\infty} \delta(t - 4m)$$
   Determine the Fourier series coefficients $a_k$. Plot the magnitude spectrum $|a_k|$ and phase spectrum $\angle a_k$.
2. An LTI system produces a periodic output with fundamental period $T = 2$. Its Fourier series coefficients $a_k$ are given by:
   $$a_k = -j \delta[k - 2] + j \delta[k + 2] + 2 \delta[k - 3] + 2 \delta[k + 3]$$
   Find the real time-domain expression of $x(t)$ in terms of cosines and sines.

**Step-by-Step Solution:**

1. **Part 1: Periodic Impulse Train:**
   - Period $T_0 = 4 \implies \Omega_0 = \frac{2\pi}{4} = \frac{\pi}{2} \text{ rad/s}$.
   - Choose integration interval centered at origin: $\left[-\frac{T_0}{2}, \frac{T_0}{2}\right] = [-2, 2]$.
   - Inside $[-2, 2]$, only the single impulse at $t = 0$ is enclosed:
     $$a_k = \frac{1}{T_0} \int_{-2}^{2} \delta(t) e^{-j k (\pi/2) t} \, dt$$
   - Applying sifting property at $t = 0$:
     $$a_k = \frac{1}{4} \cdot e^{-j k (\pi/2) \cdot 0} = \mathbf{\frac{1}{4}} \quad \forall k \in \mathbb{Z}$$
   - **Spectra:**
     - **Magnitude Spectrum $|a_k|$:** A discrete flat line spectrum of constant height $1/4$ for all $k \in \{0, \pm 1, \pm 2, \dots\}$.
     - **Phase Spectrum $\angle a_k$:** Since $a_k = +1/4$ is purely real and positive, $\angle a_k = \mathbf{0}$ for all $k$.

2. **Part 2: Inverse Synthesis from Discrete Spectrum:**
   - Fundamental period $T_0 = 2 \implies \Omega_0 = \frac{2\pi}{2} = \pi \text{ rad/s}$.
   - The non-zero coefficients from $a_k$ are:
     - For $k = +2$: $a_2 = -j$
     - For $k = -2$: $a_{-2} = +j$
     - For $k = +3$: $a_3 = 2$
     - For $k = -3$: $a_{-3} = 2$
     - All other $a_k = 0$.
   - Apply the synthesis equation:
     $$x(t) = \sum_{k} a_k e^{j k \Omega_0 t} = a_2 e^{j 2\pi t} + a_{-2} e^{-j 2\pi t} + a_3 e^{j 3\pi t} + a_{-3} e^{-j 3\pi t}$$
     $$x(t) = -j e^{j 2\pi t} + j e^{-j 2\pi t} + 2 e^{j 3\pi t} + 2 e^{-j 3\pi t}$$
   - Regroup into conjugate pairs using Euler's identities:
     $$-j e^{j 2\pi t} + j e^{-j 2\pi t} = 2 \left(\frac{e^{j 2\pi t} - e^{-j 2\pi t}}{2j}\right) = 2 \sin(2\pi t)$$
     $$2 e^{j 3\pi t} + 2 e^{-j 3\pi t} = 4 \left(\frac{e^{j 3\pi t} + e^{-j 3\pi t}}{2}\right) = 4 \cos(3\pi t)$$
   - Combining:
     $$x(t) = \mathbf{2\sin(2\pi t) + 4\cos(3\pi t)}$$

---

### Problem 4.2 (Sept 2022 First Sessional, Q1 — 3 Marks)
**Statement:**  
Determine the Fourier series representation and sketch the line spectra for:
1. $x_1(t) = \sin(\omega_0 t)$
2. $x_2(t) = \cos(4t) + \cos(6t)$

**Step-by-Step Solution:**

1. **For $x_1(t) = \sin(\omega_0 t)$:**
   - Expand: $x_1(t) = \frac{e^{j\omega_0 t} - e^{-j\omega_0 t}}{2j} = -\frac{j}{2} e^{j(1)\omega_0 t} + \frac{j}{2} e^{j(-1)\omega_0 t}$.
   - Non-zero coefficients:
     $$a_1 = -\frac{j}{2} = \frac{1}{2} e^{-j\pi/2}, \qquad a_{-1} = \frac{j}{2} = \frac{1}{2} e^{j\pi/2}$$
   - **Magnitude Spectrum:** Two impulses at $k = \pm 1$ of height $1/2$.
   - **Phase Spectrum:** $\angle a_1 = -\pi/2$ (or $-90^\circ$) at $k = 1$; $\angle a_{-1} = +\pi/2$ (or $+90^\circ$) at $k = -1$.

2. **For $x_2(t) = \cos(4t) + \cos(6t)$:**
   - Find fundamental frequency: $\Omega_1 = 4$, $\Omega_2 = 6$.
   - Greatest Common Divisor (GCD): $\Omega_0 = \gcd(4, 6) = 2 \text{ rad/s}$.
   - Then:
     $$4t = 2 \cdot (2t) = 2\Omega_0 t \implies k = \pm 2$$
     $$6t = 3 \cdot (2t) = 3\Omega_0 t \implies k = \pm 3$$
   - Expanding both cosines:
     $$x_2(t) = \frac{e^{j 2\Omega_0 t} + e^{-j 2\Omega_0 t}}{2} + \frac{e^{j 3\Omega_0 t} + e^{-j 3\Omega_0 t}}{2}$$
   - Coefficients:
     $$a_2 = a_{-2} = \mathbf{\frac{1}{2}}, \qquad a_3 = a_{-3} = \mathbf{\frac{1}{2}}, \qquad a_k = 0 \text{ otherwise}$$
   - **Magnitude Spectrum:** Four equal spectral lines of height $1/2$ at $k = \pm 2$ and $k = \pm 3$.
   - **Phase Spectrum:** Purely real positive values $\implies \angle a_k = 0$ everywhere.

---

### Problem 4.3 (2020-2021 Midsem, Q2 — 5 Marks)
**Statement:**  
Compute the Fourier Series coefficients and verify Parseval's theorem for the following periodic signal ($T = 1$):
$$x(t) = \cos\left[4\pi\left(t + 0.5\right)\right] + \sin\left[8\pi\left(t + 0.5\right)\right] + \cos\left[16\pi\left(t + 0.5\right)\right]$$

**Step-by-Step Solution:**

1. **Determine Fundamental Frequency & Expansion:**
   - Period $T_0 = 1 \implies \Omega_0 = \frac{2\pi}{1} = 2\pi \text{ rad/s}$.
   - Rewrite components in terms of $k\Omega_0 = k(2\pi)$:
     - Term 1: $\cos(4\pi t + 2\pi) = \cos(4\pi t) \implies k = \pm 2$.
     - Term 2: $\sin(8\pi t + 4\pi) = \sin(8\pi t) \implies k = \pm 4$.
     - Term 3: $\cos(16\pi t + 8\pi) = \cos(16\pi t) \implies k = \pm 8$.
   - Using Euler's formulas:
     $$x(t) = \frac{e^{j 4\pi t} + e^{-j 4\pi t}}{2} + \frac{e^{j 8\pi t} - e^{-j 8\pi t}}{2j} + \frac{e^{j 16\pi t} + e^{-j 16\pi t}}{2}$$
   - The non-zero coefficients are:
     $$a_2 = a_{-2} = \frac{1}{2}$$
     $$a_4 = -\frac{j}{2}, \quad a_{-4} = \frac{j}{2}$$
     $$a_8 = a_{-8} = \frac{1}{2}$$

2. **Compute Total Power via Fourier Coefficients (Right Side of Parseval):**
   $$P_{\text{FS}} = \sum_{k=-\infty}^{\infty} |a_k|^2 = |a_2|^2 + |a_{-2}|^2 + |a_4|^2 + |a_{-4}|^2 + |a_8|^2 + |a_{-8}|^2$$
   $$|a_{\pm 2}|^2 = \left(\frac{1}{2}\right)^2 = \frac{1}{4}$$
   $$|a_{\pm 4}|^2 = \left|\pm \frac{j}{2}\right|^2 = \frac{1}{4}$$
   $$|a_{\pm 8}|^2 = \left(\frac{1}{2}\right)^2 = \frac{1}{4}$$
   $$P_{\text{FS}} = \frac{1}{4} + \frac{1}{4} + \frac{1}{4} + \frac{1}{4} + \frac{1}{4} + \frac{1}{4} = \mathbf{\frac{6}{4} = 1.5 \text{ W}}$$

3. **Compute Total Power via Time-Domain Integral (Left Side of Parseval):**
   $$P_{\text{time}} = \frac{1}{T_0} \int_{0}^{1} x^2(t) \, dt$$
   Since the cross-terms between different harmonic sinusoids integrate to zero over the period $T = 1$:
   $$P_{\text{time}} = \int_{0}^{1} \cos^2(4\pi t) \, dt + \int_{0}^{1} \sin^2(8\pi t) \, dt + \int_{0}^{1} \cos^2(16\pi t) \, dt$$
   The average power of any pure sinusoid of amplitude $1$ over an integer number of periods is $\frac{1}{2}$:
   $$P_{\text{time}} = \frac{1}{2} + \frac{1}{2} + \frac{1}{2} = \mathbf{1.5 \text{ W}}$$
   Since $P_{\text{time}} = P_{\text{FS}} = 1.5\text{ W}$, **Parseval's theorem is verified**.

---

### Problem 4.4 (2020-2021 Endsem, Q3b — 8 Marks)
**Statement:**  
A continuous-time periodic signal $x(t)$ with period $T_0$ has Fourier series coefficients $a_k$. It is passed through an ideal lowpass filter with impulse response $h(t) = \frac{\sin(W t)}{\pi t}$.
Explain how the filter cutoff frequency $W$ should be chosen so that the output contains at least $75\%$ of the total average power of $x(t)$.

**Step-by-Step Solution:**
1. **LTI Frequency Response of $h(t)$:**
   - The Fourier transform of $h(t) = \frac{\sin(W t)}{\pi t}$ is an ideal rect filter:
     $$H(j\Omega) = \begin{cases} 1, & |\Omega| \le W \\ 0, & |\Omega| > W \end{cases}$$
2. **Output Fourier Coefficients:**
   - The output coefficients are $b_k = a_k H(j k \Omega_0)$.
   - Harmonics with $|k\Omega_0| \le W$ pass unchanged ($b_k = a_k$).
   - Harmonics with $|k\Omega_0| > W$ are completely eliminated ($b_k = 0$).
3. **Power Requirement:**
   - Total input power: $P_{\text{in}} = \sum_{k=-\infty}^{\infty} |a_k|^2$.
   - Output power: $P_{\text{out}} = \sum_{|k| \le K_{\text{cut}}} |a_k|^2$ where $K_{\text{cut}} = \lfloor W / \Omega_0 \rfloor$.
   - The specification requires:
     $$\frac{P_{\text{out}}}{P_{\text{in}}} = \frac{\sum_{|k| \le K_{\text{cut}}} |a_k|^2}{\sum_{k=-\infty}^{\infty} |a_k|^2} \ge 0.75$$
   - One computes the cumulative partial sums of $|a_k|^2$ until $75\%$ of total power is reached, and sets the cutoff frequency $W \ge K_{\text{cut}} \Omega_0$.

---

## 3. Section B: Exam-Style Similar Practice Problems

### Problem 4.5 (Rectangular Pulse Train Fourier Series)
**Statement:**  
A periodic square wave $x(t)$ with period $T$ and amplitude $A$ is symmetric about $t=0$:
$$x(t) = \begin{cases} A, & |t| < T_1 \\ 0, & T_1 < |t| < T/2 \end{cases}$$
Compute $a_k$ and find the fraction of total power contained in the DC and first harmonic for $T_1 = T/4$ (50% duty cycle).

**Solution:**
1. DC component ($k=0$):
   $$a_0 = \frac{1}{T} \int_{-T_1}^{T_1} A \, dt = \frac{2A T_1}{T}$$
   For $T_1 = T/4 \implies a_0 = \frac{2A(T/4)}{T} = \mathbf{\frac{A}{2}}$.
2. For $k \neq 0$:
   $$a_k = \frac{1}{T} \int_{-T_1}^{T_1} A e^{-jk\Omega_0 t} \, dt = \frac{A}{-jk\Omega_0 T} \left[ e^{-jk\Omega_0 T_1} - e^{jk\Omega_0 T_1} \right] = \frac{2A \sin(k\Omega_0 T_1)}{k \Omega_0 T} = \mathbf{\frac{A \sin(k\pi/2)}{k\pi}}$$
   - For $k = \pm 1$: $a_1 = a_{-1} = \frac{A \sin(\pi/2)}{\pi} = \mathbf{\frac{A}{\pi}}$.
   - For even $k \ge 2$: $\sin(k\pi/2) = 0 \implies a_k = 0$.
3. Total Power: $P_{\text{total}} = \frac{1}{T} \int_{-T/4}^{T/4} A^2 dt = \frac{A^2 (T/2)}{T} = \mathbf{\frac{A^2}{2}}$.
4. Power in DC + fundamental ($k = 0, \pm 1$):
   $$P_{0, \pm 1} = |a_0|^2 + |a_1|^2 + |a_{-1}|^2 = \left(\frac{A}{2}\right)^2 + 2\left(\frac{A}{\pi}\right)^2 = A^2\left(\frac{1}{4} + \frac{2}{\pi^2}\right) \approx A^2(0.25 + 0.2026) = 0.4526 A^2$$
   - Fraction of total power: $\frac{0.4526 A^2}{0.5 A^2} = \mathbf{90.5\%}$.

---

## 4. Section C: Rapid Self-Assessment Drill

| # | Question | Answer |
|---|---|---|
| **D4.1** | What are the Dirichlet conditions for FS convergence? | Absolutely integrable over period, finite extrema, finite finite-discontinuities. |
| **D4.2** | If $x(t)$ is real and odd, what is true about $a_k$? | $a_k$ is **purely imaginary and odd** ($a_{-k} = -a_k$). |
| **D4.3** | What is $a_k$ for a DC signal $x(t) = C$? | $a_0 = C$, and $a_k = 0$ for all $k \neq 0$. |
| **D4.4** | What happens to $a_k$ when $x(t)$ is time-reversed to $x(-t)$? | Coefficients become $\mathbf{a_{-k}}$. |
| **D4.5** | If $x(t) \leftrightarrow a_k$, what are the coefficients of $y(t) = \frac{d^2 x}{dt^2}$? | $\mathbf{(jk\Omega_0)^2 a_k = -k^2\Omega_0^2 a_k}$. |
