# Module 06: Continuous-Time Fourier Transform (CTFT)

> **Aligned Lectures:** Lecture 12 (Continuous-Time Fourier Transform & Properties)  
> **Primary Textbook:** Oppenheim & Willsky, Chapter 4  
> **Key Exam Focus:** Evaluating $X(j\Omega)$ via properties without raw integration, Eigenfunction responses to impulse-train spectra, Solving LTI differential equations in frequency domain, Parseval's energy theorem, Duality tricks.

---

## 1. Quick Formula & Concept Reference

### 1.1 CTFT Definition
- **Analysis Equation (Forward CTFT):**
  $$X(j\Omega) = \mathcal{F}\{x(t)\} = \int_{-\infty}^{\infty} x(t) e^{-j\Omega t} \, dt$$
- **Synthesis Equation (Inverse CTFT):**
  $$x(t) = \mathcal{F}^{-1}\{X(j\Omega)\} = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(j\Omega) e^{j\Omega t} \, d\Omega$$

### 1.2 Table of Foundational Transform Pairs
| Time Domain $x(t)$ | Frequency Domain $X(j\Omega)$ | Notes |
|:---|:---|:---|
| $\delta(t)$ | $1$ | All frequencies present equally |
| $\delta(t - t_0)$ | $e^{-j\Omega t_0}$ | Pure phase shift |
| $1$ (constant DC) | $2\pi \delta(\Omega)$ | Single line at $\Omega = 0$ |
| $e^{j\Omega_0 t}$ | $2\pi \delta(\Omega - \Omega_0)$ | Frequency shift of DC |
| $\cos(\Omega_0 t)$ | $\pi \left[\delta(\Omega - \Omega_0) + \delta(\Omega + \Omega_0)\right]$ | Symmetric pair |
| $\sin(\Omega_0 t)$ | $\frac{\pi}{j} \left[\delta(\Omega - \Omega_0) - \delta(\Omega + \Omega_0)\right]$ | Antisymmetric pair |
| $\text{sgn}(t) = \begin{cases} +1, & t > 0 \\ -1, & t < 0 \end{cases}$ | $\frac{2}{j\Omega}$ | Odd function |
| $u(t) = \frac{1}{2} + \frac{1}{2}\text{sgn}(t)$ | $\frac{1}{j\Omega} + \pi \delta(\Omega)$ | Contains DC + odd part |
| $e^{-at} u(t) \quad (a > 0)$ | $\frac{1}{a + j\Omega}$ | One-sided exponential |
| $t e^{-at} u(t) \quad (a > 0)$ | $\frac{1}{(a + j\Omega)^2}$ | Via $j \frac{d}{d\Omega}$ property |
| $e^{-a |t|} \quad (a > 0)$ | $\frac{2a}{a^2 + \Omega^2}$ | Real & even Lorentzian |
| $\text{rect}\left(\frac{t}{2T_1}\right) = \begin{cases} 1, & |t| < T_1 \\ 0, & |t| > T_1 \end{cases}$ | $\frac{2\sin(\Omega T_1)}{\Omega} = 2T_1 \text{sinc}\left(\frac{\Omega T_1}{\pi}\right)$ | First zero at $\Omega = \frac{\pi}{T_1}$ |
| $\frac{W}{\pi} \text{sinc}\left(\frac{W t}{\pi}\right) = \frac{\sin(W t)}{\pi t}$ | $\begin{cases} 1, & |\Omega| < W \\ 0, & |\Omega| > W \end{cases}$ | Ideal brick-wall lowpass |

### 1.3 Essential CTFT Properties
- **Duality:** If $x(t) \longleftrightarrow X(j\Omega)$, then $X(jt) \longleftrightarrow 2\pi x(-\Omega)$.
- **Time Differentiation:** $\frac{d^n x(t)}{dt^n} \longleftrightarrow (j\Omega)^n X(j\Omega)$.
- **Convolution in Time:** $x(t) * h(t) \longleftrightarrow X(j\Omega) \cdot H(j\Omega)$.
- **Multiplication in Time (Modulation):** $x(t) \cdot y(t) \longleftrightarrow \frac{1}{2\pi} \left[X(j\Omega) * Y(j\Omega)\right]$.
- **Parseval's Relation:**
  $$E = \int_{-\infty}^{\infty} |x(t)|^2 \, dt = \frac{1}{2\pi} \int_{-\infty}^{\infty} |X(j\Omega)|^2 \, d\Omega$$

---

## 2. Section A: Actual Previous Year Questions (PYQs)

### Problem 6.1 (Oct 2022 Second Sessional, Q1 — 6 Marks)
**Statement:**  
An input signal has the continuous-time Fourier transform:
$$X(\omega) = \delta(\omega) + \delta(\omega - \pi) + \delta(\omega - 5)$$
This signal is passed through an LTI system with impulse response:
$$h(t) = u(t) - u(t - 2)$$
1. Determine the closed-form time-domain expression for the output $y(t)$.
2. Determine whether $y(t)$ is periodic or not. If periodic, compute its fundamental period.

**Step-by-Step Solution:**

1. **Find Frequency Response $H(j\omega)$ of the LTI System:**
   $$h(t) = u(t) - u(t - 2) = \begin{cases} 1, & 0 \le t \le 2 \\ 0, & \text{otherwise} \end{cases}$$
   Compute $H(j\omega)$ directly from definition:
   $$H(j\omega) = \int_{0}^{2} (1) e^{-j\omega t} \, dt = \left[ \frac{e^{-j\omega t}}{-j\omega} \right]_0^2 = \frac{1 - e^{-j 2\omega}}{j\omega}$$
   Factor out half-delay $e^{-j\omega}$:
   $$H(j\omega) = e^{-j\omega} \frac{e^{j\omega} - e^{-j\omega}}{j\omega} = e^{-j\omega} \frac{2j\sin\omega}{j\omega} = \mathbf{2 e^{-j\omega} \frac{\sin\omega}{\omega}}$$
   - At $\omega = 0$: $H(j0) = \int_{0}^{2} 1 \, dt = \mathbf{2}$.

2. **Evaluate Output Spectrum $Y(j\omega) = X(j\omega) H(j\omega)$:**
   Using sifting with delta functions $f(\omega)\delta(\omega - \omega_0) = f(\omega_0)\delta(\omega - \omega_0)$:
   $$Y(j\omega) = H(j0)\delta(\omega) + H(j\pi)\delta(\omega - \pi) + H(j 5)\delta(\omega - 5)$$
   Evaluate $H(j\omega)$ at each specific delta location:
   - At $\omega = 0$: $H(j0) = 2$.
   - At $\omega = \pi$: $H(j\pi) = 2 e^{-j\pi} \frac{\sin(\pi)}{\pi} = 2(-1) \cdot (0) = \mathbf{0}$.
     *(The system has a transmission zero at $\omega = \pi$, completely eliminating this spectral component!)*
   - At $\omega = 5$:
     $$H(j 5) = \frac{1 - e^{-j 10}}{j 5} = 2 e^{-j 5} \frac{\sin(5)}{5}$$
   Therefore:
   $$Y(j\omega) = 2 \delta(\omega) + 0 + \left(\frac{1 - e^{-j 10}}{j 5}\right) \delta(\omega - 5)$$

3. **Take Inverse CTFT to Find $y(t)$:**
   Recall $\mathcal{F}^{-1}\{2\pi \delta(\omega - \omega_0)\} = e^{j\omega_0 t} \implies \mathcal{F}^{-1}\{\delta(\omega - \omega_0)\} = \frac{1}{2\pi} e^{j\omega_0 t}$:
   $$y(t) = 2 \cdot \left(\frac{1}{2\pi}\right) + \left(\frac{1 - e^{-j 10}}{j 5}\right) \cdot \frac{1}{2\pi} e^{j 5 t}$$
   $$y(t) = \mathbf{\frac{1}{\pi} + \frac{\sin(5)}{5\pi} e^{j 5(t - 1)}}$$

4. **Periodicity of $y(t)$:**
   - The output consists of a DC offset $\frac{1}{\pi}$ plus a single complex sinusoidal tone at angular frequency $\omega_1 = 5 \text{ rad/s}$.
   - A single non-zero sinusoid is **always periodic** in continuous time.
   - Fundamental period:
     $$T_0 = \frac{2\pi}{\omega_1} = \mathbf{\frac{2\pi}{5} \text{ seconds}}$$

---

### Problem 6.2 (Oct 2022 Second Sessional, Q2 — 6 Marks)
**Statement:**  
A causal and stable LTI system $S$ has frequency response:
$$H(\omega) = \frac{4 + j\omega}{6 - \omega^2 + 5j\omega}$$
1. Determine the differential equation relating input $x(t)$ and output $y(t)$.
2. Determine the impulse response $h(t)$.
3. Determine the output $y(t)$ if the input is $x(t) = e^{-t} u(t) - t e^{-t} u(t)$.

**Step-by-Step Solution:**

1. **Differential Equation:**
   - Express $H(j\omega)$ by replacing $-\omega^2$ with $(j\omega)^2$:
     $$H(j\omega) = \frac{Y(j\omega)}{X(j\omega)} = \frac{4 + j\omega}{(j\omega)^2 + 5(j\omega) + 6}$$
   - Cross-multiply:
     $$Y(j\omega) \left[(j\omega)^2 + 5(j\omega) + 6\right] = X(j\omega) \left[j\omega + 4\right]$$
   - Take the inverse Fourier transform using $(j\omega)^n \longleftrightarrow \frac{d^n}{dt^n}$:
     $$\mathbf{\frac{d^2 y(t)}{dt^2} + 5\frac{dy(t)}{dt} + 6y(t) = \frac{dx(t)}{dt} + 4x(t)}$$

2. **Impulse Response $h(t)$:**
   - Factor the denominator: $(j\omega)^2 + 5(j\omega) + 6 = (j\omega + 2)(j\omega + 3)$.
   - Partial Fraction Expansion:
     $$H(j\omega) = \frac{j\omega + 4}{(j\omega + 2)(j\omega + 3)} = \frac{A}{j\omega + 2} + \frac{B}{j\omega + 3}$$
     $$A = \left. \frac{j\omega + 4}{j\omega + 3} \right|_{j\omega = -2} = \frac{-2 + 4}{-2 + 3} = \frac{2}{1} = \mathbf{2}$$
     $$B = \left. \frac{j\omega + 4}{j\omega + 2} \right|_{j\omega = -3} = \frac{-3 + 4}{-3 + 2} = \frac{1}{-1} = \mathbf{-1}$$
   - Since the system is causal and stable (poles at $s = -2, -3$ in left-half plane):
     $$h(t) = \left(2 e^{-2t} - e^{-3t}\right) u(t)$$

3. **Output for $x(t) = e^{-t}u(t) - t e^{-t}u(t)$:**
   - Find $X(j\omega)$:
     $$\mathcal{F}\{e^{-t}u(t)\} = \frac{1}{1 + j\omega}, \qquad \mathcal{F}\{t e^{-t}u(t)\} = \frac{1}{(1 + j\omega)^2}$$
     $$X(j\omega) = \frac{1}{1 + j\omega} - \frac{1}{(1 + j\omega)^2} = \frac{1 + j\omega - 1}{(1 + j\omega)^2} = \frac{j\omega}{(1 + j\omega)^2}$$
   - Form $Y(j\omega) = X(j\omega) H(j\omega)$:
     $$Y(j\omega) = \frac{j\omega (j\omega + 4)}{(1 + j\omega)^2 (j\omega + 2)(j\omega + 3)}$$
   - Let $s = j\omega$:
     $$Y(s) = \frac{s(s + 4)}{(s + 1)^2 (s + 2)(s + 3)} = \frac{C_1}{s + 1} + \frac{C_2}{(s + 1)^2} + \frac{D}{s + 2} + \frac{E}{s + 3}$$
     - $C_2 = \left. \frac{s(s+4)}{(s+2)(s+3)} \right|_{s=-1} = \frac{-1(3)}{(1)(2)} = \mathbf{-\frac{3}{2}}$
     - $D = \left. \frac{s(s+4)}{(s+1)^2(s+3)} \right|_{s=-2} = \frac{-2(2)}{(-1)^2(1)} = \mathbf{-4}$
     - $E = \left. \frac{s(s+4)}{(s+1)^2(s+2)} \right|_{s=-3} = \frac{-3(1)}{(-2)^2(-1)} = \frac{-3}{-4} = \mathbf{\frac{3}{4}}$
     - To find $C_1$: Multiply by $s$ and let $s \to \infty$:
       $$0 = C_1 + D + E \implies C_1 = -(D + E) = -\left(-4 + \frac{3}{4}\right) = \mathbf{\frac{13}{4}}$$
   - Invert to time domain:
     $$y(t) = \mathbf{\left[\frac{13}{4} e^{-t} - \frac{3}{2} t e^{-t} - 4 e^{-2t} + \frac{3}{4} e^{-3t}\right] u(t)}$$

---

### Problem 6.3 (Nov 2022 Endsem, Q2 — 6 Marks)
**Statement:**  
A signal $x(t)$ with Fourier transform $X(\omega)$ is real and positive-sided ($x(t) = 0$ for $t < 0$).
Moreover, we are given:
$$\int_{-\infty}^{\infty} \text{Re}\{X(\omega)\} e^{j\omega t} \, d\omega = \pi |t| e^{-|t|}$$
Based on the above information, find the exact expression for $x(t)$.

**Step-by-Step Solution:**
1. **Recall Symmetry of Real Signals:**
   - Any real signal $x(t)$ can be decomposed into even and odd parts:
     $$x(t) = x_e(t) + x_o(t)$$
   - By Fourier transform symmetry:
     $$\mathcal{F}\{x_e(t)\} = \text{Re}\{X(\omega)\}$$
2. **Relate the Given Integral to $x_e(t)$:**
   - The inverse Fourier transform of $\text{Re}\{X(\omega)\}$ is:
     $$x_e(t) = \frac{1}{2\pi} \int_{-\infty}^{\infty} \text{Re}\{X(\omega)\} e^{j\omega t} \, d\omega$$
   - From the problem statement:
     $$\int_{-\infty}^{\infty} \text{Re}\{X(\omega)\} e^{j\omega t} \, d\omega = \pi |t| e^{-|t|}$$
   - Multiplying by $\frac{1}{2\pi}$:
     $$x_e(t) = \frac{1}{2\pi} \left(\pi |t| e^{-|t|}\right) = \mathbf{\frac{1}{2} |t| e^{-|t|}}$$
3. **Reconstruct One-Sided Signal $x(t)$:**
   - We are given that $x(t)$ is causal / positive-sided ($x(t) = 0$ for $t < 0$).
   - For any causal signal, the even part for $t > 0$ is:
     $$x_e(t) = \frac{x(t) + x(-t)}{2} = \frac{x(t) + 0}{2} = \frac{1}{2} x(t) \quad (t > 0)$$
   - Therefore, for $t > 0$:
     $$x(t) = 2 x_e(t) = 2 \left(\frac{1}{2} t e^{-t}\right) = \mathbf{t e^{-t}}$$
   - For $t < 0$, $x(t) = 0$.
   - Combining into closed form:
     $$x(t) = \mathbf{t e^{-t} u(t)}$$

---

## 3. Section B: Exam-Style Similar Practice Problems

### Problem 6.4 (Energy Spectral Density and Duality)
**Statement:**  
Find the continuous-time Fourier transform of $y(t) = \frac{1}{4 + t^2}$ using the duality property.

**Solution:**
1. Recall the standard pair for $a = 2$:
   $$e^{-2|t|} \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{2(2)}{2^2 + \Omega^2} = \frac{4}{4 + \Omega^2}$$
2. Let $x(t) = e^{-2|t|}$ and $X(j\Omega) = \frac{4}{4 + \Omega^2}$.
3. Duality states:
   $$X(jt) \stackrel{\mathcal{F}}{\longleftrightarrow} 2\pi x(-\Omega)$$
   $$\frac{4}{4 + t^2} \stackrel{\mathcal{F}}{\longleftrightarrow} 2\pi e^{-2|-\Omega|} = 2\pi e^{-2|\Omega|}$$
4. Divide both sides by $4$:
   $$y(t) = \frac{1}{4 + t^2} \stackrel{\mathcal{F}}{\longleftrightarrow} \mathbf{\frac{\pi}{2} e^{-2|\Omega|}}$$

---

## 4. Section C: Rapid Self-Assessment Drill

| # | Question | Answer |
|---|---|---|
| **D6.1** | What is $\mathcal{F}\{\text{rect}(t/2)\}$? | $\mathbf{2\frac{\sin\Omega}{\Omega} = 2\text{sinc}(\Omega/\pi)}$ |
| **D6.2** | What is $X(j0)$ for any signal $x(t)$? | $\mathbf{\int_{-\infty}^\infty x(t) \, dt}$ (total area under the signal). |
| **D6.3** | What is $\mathcal{F}\{x(t) \cos(\Omega_0 t)\}$? | $\mathbf{\frac{1}{2}\left[X(j(\Omega - \Omega_0)) + X(j(\Omega + \Omega_0))\right]}$ |
| **D6.4** | What is the inverse CTFT of $j\Omega$? | $\mathbf{\delta'(t)}$ (first derivative of Dirac delta). |
| **D6.5** | If $x(t)$ is bandwidth-limited to $W$, what is the bandwidth of $x^2(t)$? | $\mathbf{2W}$ (frequency-domain self-convolution doubles bandwidth). |
