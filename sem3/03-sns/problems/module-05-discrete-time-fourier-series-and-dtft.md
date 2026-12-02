# Module 05: Discrete-Time Fourier Series (DTFS) and DTFT

> **Aligned Lectures:** Lecture 11 (Discrete-Time Fourier Series), Lecture 13 (Discrete-Time Fourier Transform & Examples)  
> **Primary Textbook:** Oppenheim & Willsky, Chapters 3 & 5  
> **Key Exam Focus:** Inherent $2\pi$-periodicity of DT frequency, DTFS finite-sum equations, Standard DTFT pairs ($a^n u[n]$), Frequency differentiation shortcut ($n x[n]$), Solving difference equations via DTFT.

---

## 1. Quick Formula & Concept Reference

### 1.1 Discrete-Time Fourier Series (DTFS)
For a periodic sequence $x[n]$ with fundamental period $N$ and frequency $\omega_0 = \frac{2\pi}{N}$:
- **Synthesis:**
  $$x[n] = \sum_{k=\langle N \rangle} a_k e^{j k \omega_0 n}$$
- **Analysis:**
  $$a_k = \frac{1}{N} \sum_{n=\langle N \rangle} x[n] e^{-j k \omega_0 n}$$
- **Crucial Distinction from CTFS:**
  Because $e^{j(k + N)\omega_0 n} = e^{jk\omega_0 n} e^{j 2\pi n} = e^{jk\omega_0 n}$, the coefficients $a_k$ are **themselves periodic with period $N$**:
  $$a_{k + N} = a_k$$
  There are only $N$ distinct harmonic components in discrete time.

### 1.2 Discrete-Time Fourier Transform (DTFT)
For an aperiodic sequence $x[n]$:
- **Analysis Equation:**
  $$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n] e^{-j\omega n}$$
- **Synthesis Equation (Inverse DTFT):**
  $$x[n] = \frac{1}{2\pi} \int_{2\pi} X(e^{j\omega}) e^{j\omega n} \, d\omega = \frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{j\omega}) e^{j\omega n} \, d\omega$$
- **Inherent Periodicity:** $X(e^{j(\omega + 2\pi)}) = X(e^{j\omega})$ always. The unique frequency range is $\omega \in (-\pi, \pi]$ or $[0, 2\pi)$.

### 1.3 Essential DTFT Pairs & Properties
| Time Domain $x[n]$ | Frequency Domain $X(e^{j\omega})$ |
|:---|:---|
| $\delta[n]$ | $1$ |
| $\delta[n - n_0]$ | $e^{-j\omega n_0}$ |
| $a^n u[n] \quad (|a| < 1)$ | $\frac{1}{1 - a e^{-j\omega}}$ |
| $-a^n u[-n - 1] \quad (|a| > 1)$ | $\frac{1}{1 - a e^{-j\omega}}$ |
| $(n + 1)a^n u[n] \quad (|a| < 1)$ | $\frac{1}{(1 - a e^{-j\omega})^2}$ |
| $n x[n]$ | $j \frac{d X(e^{j\omega})}{d\omega}$ |
| $x[n - n_0]$ | $e^{-j\omega n_0} X(e^{j\omega})$ |
| $e^{j\omega_0 n} x[n]$ | $X(e^{j(\omega - \omega_0)})$ |
| $x_1[n] * x_2[n]$ | $X_1(e^{j\omega}) \cdot X_2(e^{j\omega})$ |

---

## 2. Section A: Actual Previous Year Questions (PYQs)

### Problem 5.1 (W24 Midsem, Q2 — 6 Marks)
**Statement:**  
Determine whether each of the following discrete-time sinusoids is periodic. If periodic, compute the fundamental period $N$:
1. $x_1[n] = \cos(2n)$
2. $x_2[n] = \cos(0.2\pi n)$
3. $x_3[n] = \cos\left(\frac{6\pi}{35} n\right)$

**Step-by-Step Solution:**
A discrete-time sinusoid $x[n] = \cos(\omega_0 n)$ is periodic if and only if $\frac{\omega_0}{2\pi} = \frac{m}{N}$ with integers $m, N > 0$. The fundamental period is the smallest integer $N = \frac{2\pi m}{\omega_0}$.

1. **For $x_1[n] = \cos(2n)$:**
   - $\omega_0 = 2 \implies \frac{\omega_0}{2\pi} = \frac{2}{2\pi} = \frac{1}{\pi}$.
   - Since $\pi$ is an irrational number, $\frac{1}{\pi}$ is irrational.
   - No integers $m, N$ can satisfy $N = m\pi$.
   - **Conclusion:** **Non-periodic**.

2. **For $x_2[n] = \cos(0.2\pi n)$:**
   - $\omega_0 = 0.2\pi = \frac{\pi}{5} \implies \frac{\omega_0}{2\pi} = \frac{0.2\pi}{2\pi} = \frac{1}{10}$.
   - Here $m = 1$, $N = 10$.
   - **Conclusion:** **Periodic** with fundamental period $\mathbf{N = 10}$.

3. **For $x_3[n] = \cos\left(\frac{6\pi}{35} n\right)$:**
   - $\omega_0 = \frac{6\pi}{35} \implies \frac{\omega_0}{2\pi} = \frac{6\pi/35}{2\pi} = \frac{3}{35}$.
   - Since $\frac{3}{35}$ is in lowest terms (coprime $3$ and $35$), choose $m = 3$:
     $$N = \frac{35}{3} \cdot m = \frac{35}{3} \cdot 3 = 35$$
   - **Conclusion:** **Periodic** with fundamental period $\mathbf{N = 35}$.

---

### Problem 5.2 (Nov 2023 Endsem, Q5a & Q5c — 8 Marks)
**Statement:**  
1. A discrete-time signal is defined as $x[n] = a^n u[n]$ with $|a| < 1$. Obtain its DTFT $X(e^{j\omega})$ and sketch $|X(e^{j\omega})|$ for $a = 0.5$.
2. Compute the DTFT of $y[n] = (n + 1) a^n u[n]$ using properties of the DTFT.
3. If $x[n]$ is upsampled by a factor of $L = 2$ to produce $x_u[n] = \begin{cases} x[n/2], & n \text{ even} \\ 0, & n \text{ odd} \end{cases}$, express $X_u(e^{j\omega})$ in terms of $X(e^{j\omega})$.

**Step-by-Step Solution:**

1. **DTFT of $x[n] = a^n u[n]$:**
   $$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} a^n u[n] e^{-j\omega n} = \sum_{n=0}^{\infty} \left(a e^{-j\omega}\right)^n$$
   Since $|a e^{-j\omega}| = |a| < 1$, apply the infinite geometric sum formula:
   $$X(e^{j\omega}) = \mathbf{\frac{1}{1 - a e^{-j\omega}}}$$
   For $a = 0.5$:
   $$X(e^{j\omega}) = \frac{1}{1 - 0.5 e^{-j\omega}} = \frac{1}{1 - 0.5\cos\omega + j 0.5\sin\omega}$$
   $$|X(e^{j\omega})| = \frac{1}{\sqrt{(1 - 0.5\cos\omega)^2 + (0.5\sin\omega)^2}} = \frac{1}{\sqrt{1.25 - \cos\omega}}$$
   - At $\omega = 0$: $|X(e^{j0})| = \frac{1}{\sqrt{1.25 - 1}} = \frac{1}{0.5} = \mathbf{2}$ (peak).
   - At $\omega = \pm \pi$: $|X(e^{j\pi})| = \frac{1}{\sqrt{1.25 - (-1)}} = \frac{1}{\sqrt{2.25}} = \frac{1}{1.5} = \mathbf{\frac{2}{3}}$ (minimum).
   - The spectrum is low-pass, periodic in $2\pi$.

2. **DTFT of $y[n] = (n + 1) a^n u[n]$:**
   - Use the frequency differentiation property:
     $$n x[n] \longleftrightarrow j \frac{d}{d\omega} X(e^{j\omega})$$
   - Here $y[n] = n x[n] + x[n]$:
     $$Y(e^{j\omega}) = j \frac{d}{d\omega}\left[\frac{1}{1 - a e^{-j\omega}}\right] + \frac{1}{1 - a e^{-j\omega}}$$
     $$\frac{d}{d\omega}(1 - a e^{-j\omega})^{-1} = -(1 - a e^{-j\omega})^{-2} \cdot (j a e^{-j\omega}) = \frac{-j a e^{-j\omega}}{(1 - a e^{-j\omega})^2}$$
     $$j \frac{d}{d\omega} X(e^{j\omega}) = \frac{a e^{-j\omega}}{(1 - a e^{-j\omega})^2}$$
   - Adding $X(e^{j\omega})$:
     $$Y(e^{j\omega}) = \frac{a e^{-j\omega}}{(1 - a e^{-j\omega})^2} + \frac{1 - a e^{-j\omega}}{(1 - a e^{-j\omega})^2} = \mathbf{\frac{1}{(1 - a e^{-j\omega})^2}}$$

3. **Upsampling Property:**
   $$X_u(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x_u[n] e^{-j\omega n} = \sum_{m=-\infty}^{\infty} x_u[2m] e^{-j\omega (2m)} = \sum_{m=-\infty}^{\infty} x[m] e^{-j(2\omega)m}$$
   $$X_u(e^{j\omega}) = \mathbf{X(e^{j 2\omega})}$$
   *(Upsampling by 2 in time compresses the frequency spectrum by 2, causing two spectral replicas to appear in the $[-\pi, \pi]$ interval!)*

---

### Problem 5.3 (2020-2021 Endsem, Q2b — 5 Marks)
**Statement:**  
An LTI discrete-time system is described by the difference equation:
$$y[n] - \frac{1}{6} y[n - 1] - \frac{1}{6} y[n - 2] = x[n] + 5x[n - 1]$$
1. Find the frequency response $H(e^{j\omega})$.
2. Determine the impulse response $h[n]$ assuming the system is stable and causal.

**Step-by-Step Solution:**

1. **Frequency Response $H(e^{j\omega})$:**
   - Take the DTFT of both sides using the time-shift property:
     $$Y(e^{j\omega})\left(1 - \frac{1}{6}e^{-j\omega} - \frac{1}{6}e^{-j2\omega}\right) = X(e^{j\omega})\left(1 + 5e^{-j\omega}\right)$$
     $$H(e^{j\omega}) = \frac{Y(e^{j\omega})}{X(e^{j\omega})} = \mathbf{\frac{1 + 5e^{-j\omega}}{1 - \frac{1}{6}e^{-j\omega} - \frac{1}{6}e^{-j2\omega}}}$$

2. **Partial Fraction Expansion:**
   - Factor the denominator polynomial in terms of $z^{-1} = e^{-j\omega}$:
     $$1 - \frac{1}{6}e^{-j\omega} - \frac{1}{6}e^{-j2\omega} = \left(1 - \frac{1}{2}e^{-j\omega}\right)\left(1 + \frac{1}{3}e^{-j\omega}\right)$$
   - Express via partial fractions:
     $$\frac{1 + 5e^{-j\omega}}{\left(1 - \frac{1}{2}e^{-j\omega}\right)\left(1 + \frac{1}{3}e^{-j\omega}\right)} = \frac{A}{1 - \frac{1}{2}e^{-j\omega}} + \frac{B}{1 + \frac{1}{3}e^{-j\omega}}$$
   - Find residues:
     $$A = \left. \frac{1 + 5e^{-j\omega}}{1 + \frac{1}{3}e^{-j\omega}} \right|_{e^{-j\omega} = 2} = \frac{1 + 10}{1 + 2/3} = \frac{11}{5/3} = \frac{33}{5} = \mathbf{6.6} \quad \left(\text{or } \frac{21/5}{...}\right)$$
     Let us check carefully: root of $1 - \frac{1}{2}v = 0 \implies v = 2$.
     $A = \frac{1 + 5(2)}{1 + (1/3)(2)} = \frac{11}{5/3} = \frac{33}{5}$.
     Root of $1 + \frac{1}{3}v = 0 \implies v = -3$.
     $B = \left. \frac{1 + 5e^{-j\omega}}{1 - \frac{1}{2}e^{-j\omega}} \right|_{e^{-j\omega} = -3} = \frac{1 + 5(-3)}{1 - (1/2)(-3)} = \frac{-14}{1 + 3/2} = \frac{-14}{5/2} = \mathbf{-\frac{28}{5}}$.
   - Check sum: $A + B = \frac{33 - 28}{5} = \frac{5}{5} = 1$ (matches numerator constant $1$). Correct!

3. **Inverse DTFT:**
   - Since the system is causal and stable (poles at $e^{-j\omega} = 2 \implies z = 1/2$ and $z = -1/3$ lie strictly inside unit circle):
     $$h[n] = A \left(\frac{1}{2}\right)^n u[n] + B \left(-\frac{1}{3}\right)^n u[n]$$
     $$h[n] = \mathbf{\left[\frac{33}{5}\left(\frac{1}{2}\right)^n - \frac{28}{5}\left(-\frac{1}{3}\right)^n\right] u[n]}$$

---

## 3. Section B: Exam-Style Similar Practice Problems

### Problem 5.4 (DTFT of Symmetrical Rectangular Pulse)
**Statement:**  
Find the DTFT of the discrete rectangular pulse of width $2M + 1$:
$$x[n] = \begin{cases} 1, & -M \le n \le M \\ 0, & \text{otherwise} \end{cases}$$

**Solution:**
$$X(e^{j\omega}) = \sum_{n=-M}^{M} e^{-j\omega n}$$
Substitute $k = n + M \implies n = k - M$:
$$X(e^{j\omega}) = e^{j\omega M} \sum_{k=0}^{2M} e^{-j\omega k} = e^{j\omega M} \frac{1 - e^{-j\omega(2M+1)}}{1 - e^{-j\omega}}$$
Factor half-angles from numerator and denominator:
$$X(e^{j\omega}) = e^{j\omega M} \frac{e^{-j\omega(2M+1)/2} \left(e^{j\omega(2M+1)/2} - e^{-j\omega(2M+1)/2}\right)}{e^{-j\omega/2} \left(e^{j\omega/2} - e^{-j\omega/2}\right)}$$
Notice the phase factors cancel: $e^{j\omega M} e^{-j\omega M} e^{-j\omega/2} / e^{-j\omega/2} = 1$.
$$X(e^{j\omega}) = \mathbf{\frac{\sin\left(\omega\left(M + \frac{1}{2}\right)\right)}{\sin\left(\frac{\omega}{2}\right)}}$$
*(This is the discrete sinc / Dirichlet kernel. It is $2\pi$-periodic with peak height $2M + 1$ at $\omega = 0$.)*

---

## 4. Section C: Rapid Self-Assessment Drill

| # | Question | Answer |
|---|---|---|
| **D5.1** | What is the fundamental period of DTFS coefficients $a_k$? | **$N$** (always equal to the signal period). |
| **D5.2** | What is the DTFT of $x[n] = \delta[n - 3]$? | $\mathbf{e^{-j 3\omega}}$ |
| **D5.3** | What is $X(e^{j0})$ for any sequence $x[n]$? | $\mathbf{\sum_{n=-\infty}^\infty x[n]}$ (sum of all samples). |
| **D5.4** | If $X(e^{j\omega})$ is real and even, what symmetry does $x[n]$ have? | $x[n]$ is **real and even**. |
| **D5.5** | What is Parseval's relation for DTFT? | $\sum_{n=-\infty}^\infty |x[n]|^2 = \mathbf{\frac{1}{2\pi}\int_{-\pi}^\pi |X(e^{j\omega})|^2 d\omega}$. |
