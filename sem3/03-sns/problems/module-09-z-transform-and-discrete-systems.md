# Module 09: The Z-Transform and Discrete LTI Systems

> **Aligned Textbook:** Oppenheim & Willsky, Chapter 10  
> **Key Exam Focus:** Annular Region of Convergence (ROC) in the $z$-plane, Inverse Z-transform under Causal vs Stable conditions, Power series expansions ($e^z$), Final Value Theorem applicability traps, Direct Form block diagram realizations.

---

## 1. Quick Formula & Concept Reference

### 1.1 Bilateral Z-Transform
$$X(z) = \mathcal{Z}\{x[n]\} = \sum_{n=-\infty}^{\infty} x[n] z^{-n}, \qquad z = r e^{j\omega}$$
- Evaluated on the unit circle ($r = |z| = 1$), the Z-transform reduces to the Discrete-Time Fourier Transform (DTFT):
  $$X\left(e^{j\omega}\right) = \left. X(z) \right|_{z = e^{j\omega}}$$

### 1.2 The Eight Rules of the Z-Domain Region of Convergence (ROC)
1. **Geometry:** The ROC is an annulus (ring) centered at the origin in the complex $z$-plane: $r_{\text{in}} < |z| < r_{\text{out}}$.
2. **Poles:** The ROC contains **no poles**.
3. **Finite-Duration Sequence:** The ROC is the **entire $z$-plane**, except possibly $z = 0$ (if $x[n]$ has non-zero positive-time values) or $z = \infty$ (if $x[n]$ has non-zero negative-time values).
4. **Right-Sided Sequence ($x[n] = 0$ for $n < N_1$):** ROC is exterior to the circle passing through the outermost pole: $|z| > r_{\max}$.
5. **Left-Sided Sequence ($x[n] = 0$ for $n > N_2$):** ROC is interior to the circle passing through the innermost pole: $|z| < r_{\min}$.
6. **Two-Sided Sequence:** ROC is an open ring bounded by pole circles: $r_1 < |z| < r_2$.
7. **LTI Causality:** An LTI system is **causal** iff the ROC of $H(z)$ is outside the outermost pole circle, extending to include $\infty$.
8. **LTI BIBO Stability:** An LTI system is **stable** iff the ROC of $H(z)$ **includes the unit circle** ($|z| = 1$).
   - **Simultaneously Causal and Stable:** All poles of $H(z)$ must lie **strictly inside the unit circle**: $|p_k| < 1$.

### 1.3 Key Properties
| Operation | Time Domain $x[n]$ | Z-Domain $X(z)$ | ROC |
|:---|:---|:---|:---|
| Linearity | $a x_1[n] + b x_2[n]$ | $a X_1(z) + b X_2(z)$ | At least $\text{ROC}_1 \cap \text{ROC}_2$ |
| Time Shift | $x[n - n_0]$ | $z^{-n_0} X(z)$ | Same as $\text{ROC}$, except $0$ or $\infty$ |
| $z$-Scaling | $z_0^n x[n]$ | $X(z / z_0)$ | $|z_0| \cdot \text{ROC}$ |
| Time Reversal | $x[-n]$ | $X(1/z)$ | Inverted ROC ($1/r$) |
| $z$-Differentiation | $n x[n]$ | $-z \frac{dX(z)}{dz}$ | Same as $\text{ROC}$ |
| Convolution | $x_1[n] * x_2[n]$ | $X_1(z) \cdot X_2(z)$ | At least $\text{ROC}_1 \cap \text{ROC}_2$ |
| Initial Value Thm | $x[0] = \lim_{z \to \infty} X(z)$ | (for causal signals) | |
| Final Value Thm | $\lim_{n \to \infty} x[n] = \lim_{z \to 1} (1 - z^{-1}) X(z)$ | Valid only if $(1 - z^{-1})X(z)$ has all poles strictly inside unit circle | |

---

## 2. Section A: Actual Previous Year Questions (PYQs)

### Problem 9.1 (Nov 2022 Endsem, Q9 — 6 Marks)
**Statement:**  
Find the impulse response $h[n]$ of the LTI system whose transfer function is:
$$H(z) = \frac{1}{3\left(1 - z^{-1}\right)\left(1 - \frac{1}{2}z^{-1}\right)}$$
assuming that:
1. The system is **causal**.
2. The signal possesses a Discrete-Time Fourier Transform (i.e., the system is **stable**).

**Step-by-Step Solution:**

1. **Poles and Partial Fraction Expansion:**
   - In terms of $z^{-1}$:
     $$H(z) = \frac{1/3}{\left(1 - z^{-1}\right)\left(1 - \frac{1}{2}z^{-1}\right)}$$
   - Partial fractions:
     $$\frac{1/3}{\left(1 - z^{-1}\right)\left(1 - \frac{1}{2}z^{-1}\right)} = \frac{A}{1 - z^{-1}} + \frac{B}{1 - \frac{1}{2}z^{-1}}$$
     $$A = \left. \frac{1/3}{1 - \frac{1}{2}z^{-1}} \right|_{z^{-1} = 1} = \frac{1/3}{1 - 1/2} = \frac{1/3}{1/2} = \mathbf{\frac{2}{3}}$$
     $$B = \left. \frac{1/3}{1 - z^{-1}} \right|_{z^{-1} = 2} = \frac{1/3}{1 - 2} = \frac{1/3}{-1} = \mathbf{-\frac{1}{3}}$$
   - Therefore:
     $$H(z) = \frac{2/3}{1 - z^{-1}} - \frac{1/3}{1 - \frac{1}{2}z^{-1}}$$
   - The poles in the $z$-plane are at:
     $$z = 1 \quad \text{and} \quad z = \frac{1}{2}$$

2. **Case (a): System is Causal:**
   - For a causal system, the ROC is exterior to the outermost pole circle.
   - The outermost pole is at $|z| = 1$.
   - Thus:
     $$\text{ROC}: |z| > 1$$
   - Since the ROC is outside both pole circles ($|z| > 1$ and $|z| > 1/2$), both terms invert into causal (right-sided) sequences:
     $$h[n] = \mathbf{\left[\frac{2}{3}(1)^n - \frac{1}{3}\left(\frac{1}{2}\right)^n\right] u[n] = \left[\frac{2}{3} - \frac{1}{3}\left(\frac{1}{2}\right)^n\right] u[n]}$$

3. **Case (b): Signal Possesses a DTFT (System is Stable):**
   - For the DTFT to exist, the ROC must contain the unit circle ($|z| = 1$).
   - However, $H(z)$ has a pole located **directly on the unit circle** at $z = 1$!
   - For a strictly stable LTI system with an absolutely summable impulse response ($\sum |h[n]| < \infty$), the ROC must include the unit circle in its interior (requiring no poles on $|z| = 1$).
   - Because of the pole on $|z| = 1$:
     - A strictly stable ordinary impulse response **does not exist** (the pole at $z=1$ produces an eternal step component $u[n]$, whose absolute sum $\sum 1 = \infty$).
     - In generalized Fourier theory, the Fourier transform of a unit step requires Dirac delta functions at $\omega = 0$:
       $$H(e^{j\omega}) = \frac{2/3}{1 - e^{-j\omega}} - \frac{1/3}{1 - \frac{1}{2}e^{-j\omega}} \implies \text{contains } \frac{2}{3}\pi \delta(\omega)$$

---

### Problem 9.2 (Nov 2022 Endsem, Q7 — 4 Marks)
**Statement:**  
Find the discrete-time sequence $x[n]$ whose Z-transform is:
$$X(z) = e^z$$

**Step-by-Step Solution:**
1. **Recall the Definition of the Z-Transform:**
   $$X(z) = \sum_{n=-\infty}^{\infty} x[n] z^{-n} = \dots + x[-2] z^2 + x[-1] z^1 + x[0] z^0 + x[1] z^{-1} + x[2] z^{-2} + \dots$$
2. **Taylor Series Expansion of the Exponential Function:**
   $$e^w = \sum_{k=0}^{\infty} \frac{w^k}{k!} = 1 + w + \frac{w^2}{2!} + \frac{w^3}{3!} + \dots$$
   Substituting $w = z$:
   $$X(z) = e^z = \sum_{k=0}^{\infty} \frac{z^k}{k!} = 1 + z + \frac{z^2}{2!} + \frac{z^3}{3!} + \dots$$
3. **Equate Powers of $z$:**
   Notice that the expansion contains only **positive powers** of $z$ ($z^k$ for $k \ge 0$).
   In the Z-transform definition, positive powers $z^k$ correspond to **negative time indices**:
   $$z^k = z^{-(-k)} \implies n = -k$$
   Therefore:
   - For $n = 0$: $x[0] = \frac{1}{0!} = 1$.
   - For $n = -1$: $x[-1] = \frac{1}{1!} = 1$.
   - For $n = -2$: $x[-2] = \frac{1}{2!} = \frac{1}{2}$.
   - For any integer $n \le 0$:
     $$x[n] = \frac{1}{(-n)!}$$
   - For all $n > 0$: $x[n] = 0$.
4. **Closed-Form Representation:**
   $$x[n] = \mathbf{\frac{1}{(-n)!} u[-n]}$$
   *(This is a purely left-sided / anti-causal signal. The ROC is $|z| < \infty$, i.e., the entire complex plane except $z = \infty$.)*

---

### Problem 9.3 (Nov 2022 Endsem, Q6 — 5 Marks)
**Statement:**  
Consider the signal:
$$x[n] = \begin{cases} 1, & n \text{ is even} \\ 0, & n \text{ is odd} \end{cases} \quad \text{for } n \ge 0$$
1. Find $x[\infty] = \lim_{n \to \infty} x[n]$.
2. What happens if one blindly attempts to apply the Final Value Theorem to $X(z)$? Explain the contradiction.

**Step-by-Step Solution:**

1. **Direct Inspection of the Limit:**
   - The sequence values are:
     $$x[0] = 1, \quad x[1] = 0, \quad x[2] = 1, \quad x[3] = 0, \quad x[4] = 1, \dots$$
   - As $n \to \infty$, the sequence alternates indefinitely between $1$ and $0$.
   - It does not settle to any single constant limit:
     $$\mathbf{\lim_{n \to \infty} x[n] \quad \text{DOES NOT EXIST (oscillates)}}$$

2. **Compute $X(z)$:**
   $$X(z) = \sum_{n=0, 2, 4, \dots}^{\infty} (1) z^{-n} = \sum_{m=0}^{\infty} z^{-2m} = \sum_{m=0}^{\infty} \left(z^{-2}\right)^m = \frac{1}{1 - z^{-2}} = \frac{z^2}{z^2 - 1}$$
   - Poles are the roots of $z^2 - 1 = 0 \implies \mathbf{z = +1}$ and $\mathbf{z = -1}$.

3. **Blind Application of Final Value Theorem:**
   - The formula claims: $x[\infty] = \lim_{z \to 1} (1 - z^{-1}) X(z)$.
   $$(1 - z^{-1}) X(z) = \left(1 - \frac{1}{z}\right) \frac{z^2}{(z - 1)(z + 1)} = \left(\frac{z - 1}{z}\right) \frac{z^2}{(z - 1)(z + 1)} = \frac{z}{z + 1}$$
   - Evaluating the limit as $z \to 1$:
     $$\lim_{z \to 1} \frac{z}{z + 1} = \frac{1}{1 + 1} = \mathbf{\frac{1}{2}}$$

4. **Why the Final Value Theorem Fails Here:**
   - **Crucial Condition of the Theorem:** The Final Value Theorem is valid **if and only if** all poles of $(1 - z^{-1})X(z)$ lie **strictly inside the unit circle** ($|p_k| < 1$).
   - Here, $(1 - z^{-1})X(z) = \frac{z}{z + 1}$ has a pole at $\mathbf{z = -1}$, which lies **directly on the unit circle** ($|z| = 1$)!
   - This pole at $z = -1$ corresponds to persistent $(-1)^n$ oscillation in the time domain, which prevents the signal from converging.
   - Therefore, the premise of the theorem is violated, and the result $1/2$ is merely the Cesàro average, **not** the true limit!

---

### Problem 9.4 (Nov 2022 Endsem, Q10 — 3 Marks)
**Statement:**  
Determine the Z-transform and Region of Convergence of:
$$x[n] = u[n] - u[n - 10]$$

**Step-by-Step Solution:**
1. **Time Domain Analysis:**
   - $x[n] = 1$ for $0 \le n \le 9$, and $0$ elsewhere.
   - This is a finite-duration rectangular pulse of length $N = 10$.
2. **Direct Computation:**
   $$X(z) = \sum_{n=0}^{9} (1) z^{-n} = \sum_{n=0}^{9} \left(z^{-1}\right)^n$$
   Using the finite geometric series formula $\sum_{n=0}^{N-1} r^n = \frac{1 - r^N}{1 - r}$:
   $$X(z) = \mathbf{\frac{1 - z^{-10}}{1 - z^{-1}} = \frac{z^{10} - 1}{z^9 (z - 1)}}$$
3. **Zeros and Pole Cancellation:**
   - The numerator roots are the 10th roots of unity: $z_k = e^{j 2\pi k / 10}$ ($k = 0, 1, \dots, 9$).
   - For $k = 0$, $z_0 = 1$. This zero at $z = 1$ **cancels** the apparent pole at $z = 1$ in the denominator!
   - The only true pole remaining is a pole of order 9 at the origin $z = 0$.
4. **Region of Convergence:**
   - Because $x[n]$ is finite-duration and causal ($n \ge 0$):
     $$\mathbf{\text{ROC}: |z| > 0 \quad (\text{entire complex plane except } z = 0)}$$

---

### Problem 9.5 (2020-2021 Endsem, Q2b — 5 Marks)
**Statement:**  
Draw the Direct Form I and Direct Form II block diagram realizations of the discrete-time system function $H[z]$ described by:
$$y[n] - y[n - 1] + \frac{3}{8}y[n - 2] - y[n - 3] - y[n - 4] = x[n] + 5x[n - 1] - x[n - 2]$$

**Step-by-Step Solution:**

1. **System Transfer Function $H(z)$:**
   Taking the Z-transform on both sides:
   $$Y(z)\left[1 - z^{-1} + \frac{3}{8}z^{-2} - z^{-3} - z^{-4}\right] = X(z)\left[1 + 5z^{-1} - z^{-2}\right]$$
   $$H(z) = \frac{Y(z)}{X(z)} = \frac{1 + 5z^{-1} - z^{-2}}{1 - z^{-1} + \frac{3}{8}z^{-2} - z^{-3} - z^{-4}}$$

2. **Difference Equation for Implementation:**
   Express current output $y[n]$:
   $$y[n] = x[n] + 5x[n - 1] - x[n - 2] + y[n - 1] - \frac{3}{8}y[n - 2] + y[n - 3] + y[n - 4]$$

3. **Direct Form I Realization:**
   - Requires two separate delay lines:
     - 2 delays for the feedforward input path ($x[n-1], x[n-2]$).
     - 4 delays for the feedback output path ($y[n-1], y[n-2], y[n-3], y[n-4]$).
   - Total delay elements: $2 + 4 = \mathbf{6 \text{ delay blocks } (z^{-1})}$.
   - Feedforward coefficients: $b_0 = 1$, $b_1 = +5$, $b_2 = -1$.
   - Feedback coefficients: $a_1 = +1$, $a_2 = -3/8$, $a_3 = +1$, $a_4 = +1$.

4. **Direct Form II (Canonic) Realization:**
   - Combines and shares the delay line by introducing intermediate variable $w[n]$:
     $$w[n] = x[n] + w[n - 1] - \frac{3}{8}w[n - 2] + w[n - 3] + w[n - 4]$$
     $$y[n] = w[n] + 5w[n - 1] - w[n - 2]$$
   - Total delay elements: $\max(M, N) = \max(2, 4) = \mathbf{4 \text{ delay blocks } (z^{-1})}$ (minimum required for order 4).

---

## 3. Section B: Exam-Style Similar Practice Problems

### Problem 9.6 (Symmetry of Zeros and Poles)
**Statement:**  
Prove that if a discrete-time sequence $x[n]$ is real and even, then if $z_0 = r e^{j\theta}$ is a pole or zero of $X(z)$, then $z_0^* = r e^{-j\theta}$, $\frac{1}{z_0} = \frac{1}{r} e^{-j\theta}$, and $\frac{1}{z_0^*} = \frac{1}{r} e^{j\theta}$ must also be poles or zeros of $X(z)$.

**Solution:**
1. **Real Signal Condition:**
   - If $x[n] \in \mathbb{R}$, then $X^*(z) = X(z^*)$.
   - If $X(z_0) = 0$, then $X(z_0^*) = X^*(z_0) = 0^* = 0$.
   - Hence, complex zeros and poles must occur in **complex conjugate pairs**: $z_0 = r e^{j\theta} \implies z_0^* = r e^{-j\theta}$.
2. **Even Symmetry Condition ($x[n] = x[-n]$):**
   - By time-reversal property: $\mathcal{Z}\{x[-n]\} = X(z^{-1})$.
   - Since $x[n] = x[-n]$, we have the symmetry identity:
     $$X(z) = X(z^{-1})$$
   - If $z_0$ is a root ($X(z_0) = 0$), then:
     $$X(1 / z_0) = X(z_0) = 0$$
   - Thus, $\frac{1}{z_0} = \frac{1}{r} e^{-j\theta}$ must also be a root!
3. **Combining Conjugate and Inversion Symmetries:**
   - Taking the conjugate of the inverted root gives:
     $$\left(\frac{1}{z_0}\right)^* = \frac{1}{r} e^{j\theta}$$
   - Therefore, for any real and even sequence, all poles and zeros occur in symmetric **quadruplets**:
     $$\mathbf{\left\{ r e^{j\theta}, \quad r e^{-j\theta}, \quad \frac{1}{r} e^{j\theta}, \quad \frac{1}{r} e^{-j\theta} \right\}}$$

---

## 4. Section C: Rapid Self-Assessment Drill

| # | Question | Answer |
|---|---|---|
| **D9.1** | What is the Z-transform of $\delta[n + 3]$? | $\mathbf{z^3}$ (ROC: entire plane except $z = \infty$). |
| **D9.2** | What is the ROC of an anti-causal stable sequence? | An interior disk containing the unit circle: **$r_1 < |z| < 1$ with pole circle outside $|z| = 1$**. |
| **D9.3** | If $X(z) = \frac{z}{z - 0.8}$, what is the steady-state value $x[\infty]$? | $\lim_{z \to 1}(1 - z^{-1})\frac{z}{z - 0.8} = \frac{1 - 1}{...} = \mathbf{0}$ (exponential $0.8^n \to 0$). |
| **D9.4** | What is $\mathcal{Z}\{n a^n u[n]\}$? | $\mathbf{\frac{a z^{-1}}{(1 - a z^{-1})^2}}$ for $|z| > |a|$. |
| **D9.5** | How many delays are needed for canonic Direct Form II realization of an order $N$ system? | Exactly **$N$ delays** ($\max(M, N)$). |
