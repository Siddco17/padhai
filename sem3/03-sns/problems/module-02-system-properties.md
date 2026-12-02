# Module 02: System Classifications and Properties

> **Aligned Lectures:** Lecture 03 (Systems Memory and Stability, Additivity, Homogeneity, Linearity)  
> **Primary Textbook:** Oppenheim & Willsky, Section 1.6  
> **Key Exam Focus:** Two-expression test for Linearity and Time-Invariance, Causality checks on negative time, BIBO stability bounded-input proofs, Constructing "fails-all" counterexamples.

---

## 1. Quick Formula & Testing Protocol Reference

For any system $y = \mathcal{T}\{x\}$, write **two separate expressions** for every property test. Do not assume or skip intermediate algebraic steps.

| Property | Condition for Passing | Counterexample Signature |
|:---|:---|:---|
| **Homogeneity** | $\mathcal{T}\{a \cdot x(t)\} = a \cdot \mathcal{T}\{x(t)\}$ for any scalar $a \in \mathbb{C}$ | Offset constants ($+C$), absolute values ($|x|$), powers ($x^2$) |
| **Additivity** | $\mathcal{T}\{x_1(t) + x_2(t)\} = \mathcal{T}\{x_1(t)\} + \mathcal{T}\{x_2(t)\}$ | Cross-terms (e.g., $x[n]x[n-1]$), nonlinear functions ($\sin(x)$) |
| **Linearity** | Satisfies **both** Homogeneity and Additivity (Superposition) | Any system failing either H or A is **Nonlinear** |
| **Time-Invariance** | $\mathcal{T}\{x(t - t_0)\} = y(t - t_0)$ for all $t_0$ | Time coefficients ($t \cdot x(t)$), time reversal ($x(-t)$), time scaling ($x(2t)$) |
| **Causality** | Output $y(t_0)$ depends only on inputs $x(t)$ for $t \le t_0$ | Future dependence: $x(t + 1)$, $x(2t)$ for $t > 0$, $x(-t)$ for $t < 0$ |
| **Memoryless (Static)**| Output $y(t_0)$ depends **only** on input $x(t_0)$ at current instant | Any delay/advance: $x(t - 1)$, accumulation/integral: $\int_{-\infty}^t x(\tau)d\tau$ |
| **BIBO Stability** | $|x(t)| \le M_x < \infty \implies |y(t)| \le M_y < \infty$ | Unbounded multipliers: $y(t) = t x(t)$, ideal integrators: $\int x$ with DC input |
| **Invertibility** | Unique input produces unique output ($x_1 \neq x_2 \implies y_1 \neq y_2$) | Many-to-one mappings: $y(t) = x^2(t)$, $y(t) = \cos(x(t))$, $y(t) = 0$ |

---

## 2. Section A: Actual Previous Year Questions (PYQs)

### Problem 2.1 (Sept 2023 Midsem, Q2 — 7.5 Marks)
**Statement:**  
The input and output of a discrete-time system are related as:
$$y[n] = x[n]x[n-1] + \cos\left(3n - \frac{\pi}{4}\right)$$
Determine whether the system is:
1. Linear
2. Time-invariant
3. Bounded-Input Bounded-Output (BIBO) stable
4. Memoryless
5. Causal

**Step-by-Step Solution:**

1. **Linearity Test:**
   - Let $y_1[n] = x_1[n]x_1[n-1] + \cos\left(3n - \frac{\pi}{4}\right)$ and $y_2[n] = x_2[n]x_2[n-1] + \cos\left(3n - \frac{\pi}{4}\right)$.
   - Apply input $x_3[n] = x_1[n] + x_2[n]$:
     $$y_3[n] = (x_1[n] + x_2[n])(x_1[n-1] + x_2[n-1]) + \cos\left(3n - \frac{\pi}{4}\right)$$
     $$y_3[n] = x_1[n]x_1[n-1] + x_2[n]x_2[n-1] + \mathbf{x_1[n]x_2[n-1] + x_2[n]x_1[n-1]} + \cos\left(3n - \frac{\pi}{4}\right)$$
   - Check against $y_1[n] + y_2[n]$:
     $$y_1[n] + y_2[n] = x_1[n]x_1[n-1] + x_2[n]x_2[n-1] + 2\cos\left(3n - \frac{\pi}{4}\right) \neq y_3[n]$$
   - Due to cross-terms and the non-zero additive cosine term, $y_3[n] \neq y_1[n] + y_2[n]$.
   - Alternatively, test zero input: $x[n] = 0 \implies y[n] = \cos\left(3n - \frac{\pi}{4}\right) \neq 0$. Any linear system must satisfy $\mathcal{T}\{0\} = 0$.
   - **Conclusion:** **Nonlinear**.

2. **Time-Invariance Test:**
   - **Step 1 (Shift the input):** Let $x_d[n] = x[n - n_0]$.
     $$y_d[n] = \mathcal{T}\{x[n - n_0]\} = x[n - n_0]x[n - n_0 - 1] + \cos\left(3n - \frac{\pi}{4}\right)$$
   - **Step 2 (Shift the output):**
     $$y[n - n_0] = x[n - n_0]x[n - n_0 - 1] + \cos\left(3(n - n_0) - \frac{\pi}{4}\right)$$
   - Comparing both:
     $$y_d[n] \neq y[n - n_0] \quad \text{because } \cos\left(3n - \frac{\pi}{4}\right) \neq \cos\left(3n - 3n_0 - \frac{\pi}{4}\right) \text{ for arbitrary } n_0$$
   - The explicit time dependence in $\cos(3n - \pi/4)$ introduces time variance.
   - **Conclusion:** **Time-Varying**.

3. **BIBO Stability Test:**
   - Assume input is bounded: $|x[n]| \le B_x < \infty$ for all $n$.
   - Evaluate magnitude of output:
     $$|y[n]| = \left|x[n]x[n-1] + \cos\left(3n - \frac{\pi}{4}\right)\right| \le |x[n]|\cdot|x[n-1]| + \left|\cos\left(3n - \frac{\pi}{4}\right)\right|$$
     $$|y[n]| \le B_x \cdot B_x + 1 = B_x^2 + 1$$
   - Since $B_x < \infty$, $B_y = B_x^2 + 1 < \infty$ is a finite upper bound for all $n$.
   - **Conclusion:** **BIBO Stable**.

4. **Memory Test:**
   - At instant $n$, the output $y[n]$ depends on $x[n-1]$ (past value).
   - For example, $y[0]$ requires knowledge of $x[-1]$.
   - **Conclusion:** **Has Memory (Dynamic)**.

5. **Causality Test:**
   - Output $y[n]$ depends on $x[n]$ (present) and $x[n-1]$ (past).
   - It does not depend on any future values $x[n+k]$ ($k > 0$).
   - **Conclusion:** **Causal**.

---

### Problem 2.2 (Sept 2023 Midsem Q3 & Sept 2022 Sessional Q3 — 2.5 Marks)
**Statement:**  
Give an explicit mathematical example of a system that does not satisfy **any** of the following properties:
1. Additivity
2. Homogeneity
3. Time-Invariance
4. Causality
5. Stability

**Step-by-Step Solution:**
To violate all five properties simultaneously, incorporate:
- Nonlinear power / cross term $\implies$ fails Additivity & Homogeneity.
- Future input argument (e.g., $t+1$) $\implies$ fails Causality.
- Time-dependent coefficient that grows without bound (e.g., $t$) $\implies$ fails Time-Invariance and Stability.

**Candidate System:**
$$y(t) = t \cdot [x(t + 1)]^2 + 1$$

**Rigorous Verification of Failures:**
1. **Fails Homogeneity:** $\mathcal{T}\{2x(t)\} = t[2x(t+1)]^2 + 1 = 4t[x(t+1)]^2 + 1 \neq 2 y(t)$.
2. **Fails Additivity:** $[x_1 + x_2]^2 = x_1^2 + x_2^2 + 2x_1 x_2 \neq x_1^2 + x_2^2$, plus $1 + 1 \neq 1$.
3. **Fails Time-Invariance:** Shifting input gives $t[x(t - t_0 + 1)]^2 + 1$, whereas shifting output gives $(t - t_0)[x(t - t_0 + 1)]^2 + 1$. Unequal due to leading factor $t$.
4. **Fails Causality:** At $t = 0$, $y(0) = 0 \cdot [x(1)]^2 + 1$, which depends on future time $t = 1$. Even simpler: at $t = 1$, $y(1) = [x(2)]^2 + 1$ depends on future value $x(2)$.
5. **Fails Stability:** Let $x(t) = 1$ (bounded, $B_x = 1$). Then $y(t) = t(1)^2 + 1 = t + 1$. As $t \to \infty$, $y(t) \to \infty$ (unbounded).

*(Boxed Answer: $y(t) = t \cdot x^2(t+1) + 1$)*

---

### Problem 2.3 (Nov 2022 Endsem, Q11 — 2 Marks)
**Statement:**  
1. Why in electrical engineering are signals fundamentally considered as sinusoids (or complex exponentials)?
2. Give a practical example of a useful unstable system in engineering.

**Step-by-Step Solution:**
1. **Why Sinusoids / Complex Exponentials?**
   - **Eigenfunction Property of LTI Systems:** When a complex exponential $e^{s t}$ (or sinusoid) is applied to any Linear Time-Invariant (LTI) system, the output is the **exact same sinusoid**, scaled in amplitude by $|H(j\omega)|$ and shifted in phase by $\angle H(j\omega)$:
     $$e^{j\omega t} \xrightarrow{\text{LTI}} H(j\omega) e^{j\omega t}$$
     No other waveform possesses this property; applying non-sinusoids alters the shape entirely.
   - **Fourier Theorem:** Any arbitrary physical signal can be uniquely represented as a linear combination (sum or integral) of sinusoids.
   - **Mathematical Simplicity:** Differentiation and integration of $e^{st}$ simply scale the function ($d/dt \to s$), converting differential equations into algebraic equations.

2. **Useful Unstable System:**
   - **Electronic Oscillators (e.g., Wien Bridge, Colpitts, LC Tank):** Oscillators are designed with positive feedback to place closed-loop poles on or slightly outside the imaginary axis (Barkhausen Criterion). The instability allows initial thermal noise to grow until non-linear gain saturation stabilizes it into a sustained periodic oscillation (generating clock and carrier signals).
   - **Comparators / Schmitt Triggers:** Operate with regenerative positive feedback where the system is intentionally unstable around the threshold, driving the output rapidly into positive or negative saturation rails to clean up noisy digital edges.

---

## 3. Section B: Exam-Style Similar Practice Problems

### Problem 2.4 (Subtle Time-Invariance and Causality Traps)
**Statement:**  
Classify the following systems for Causality and Time-Invariance:
1. $y(t) = x(-t)$
2. $y(t) = x(t) \cos(100\pi t + \theta)$
3. $y(t) = \int_{-\infty}^{2t} x(\tau) \, d\tau$
4. $y[n] = x[n^2]$

**Solution:**
1. **$y(t) = x(-t)$:**
   - *Causality:* For $t = -2$, $y(-2) = x(2)$. Since $2 > -2$, it uses future input. $\implies$ **Non-causal**.
   - *Time-Invariance:* Shift input: $x(t - t_0) \to x(-t - t_0)$. Shift output: $y(t - t_0) = x(-(t - t_0)) = x(-t + t_0)$. Unequal $\implies$ **Time-varying**.
2. **$y(t) = x(t) \cos(100\pi t + \theta)$:**
   - *Causality:* Depends only on current $x(t)$. The cosine term is an external time-dependent gain coefficient, not a signal index advance. $\implies$ **Causal**.
   - *Time-Invariance:* $\cos(100\pi t)$ explicitly depends on $t$. Shift input $\to x(t - t_0)\cos(100\pi t + \theta) \neq x(t - t_0)\cos(100\pi(t - t_0) + \theta)$. $\implies$ **Time-varying**.
3. **$y(t) = \int_{-\infty}^{2t} x(\tau) \, d\tau$:**
   - *Causality:* For $t = 1$, upper limit is $2t = 2$. It integrates up to future time $\tau = 2$. $\implies$ **Non-causal**.
   - *Time-Invariance:* Let $x_1(t) = x(t - t_0)$. $y_1(t) = \int_{-\infty}^{2t} x(\tau - t_0) d\tau = \int_{-\infty}^{2t - t_0} x(u) du$. But $y(t - t_0) = \int_{-\infty}^{2(t - t_0)} x(u) du = \int_{-\infty}^{2t - 2t_0} x(u) du$. Since $2t - t_0 \neq 2t - 2t_0$, $\implies$ **Time-varying**.
4. **$y[n] = x[n^2]$:**
   - *Causality:* For $n = 2$, $y[2] = x[4]$ (future). $\implies$ **Non-causal**.
   - *Time-Invariance:* $\mathcal{T}\{x[n - n_0]\} = x[n^2 - n_0]$, but $y[n - n_0] = x[(n - n_0)^2]$. $\implies$ **Time-varying**.

---

### Problem 2.5 (Linearity via Additivity & Homogeneity Decomposition)
**Statement:**  
Prove whether the following system is linear:
$$y(t) = \frac{x^2(t)}{\frac{dx(t)}{dt}}$$

**Solution:**
- Test homogeneity: Let input be $a \cdot x(t)$:
  $$y_a(t) = \frac{[a x(t)]^2}{\frac{d}{dt}[a x(t)]} = \frac{a^2 x^2(t)}{a \frac{dx(t)}{dt}} = a \cdot \frac{x^2(t)}{\frac{dx(t)}{dt}} = a \cdot y(t)$$
  The system is **homogeneous** of degree 1!
- Test additivity: Let $x(t) = x_1(t) + x_2(t)$:
  $$y(t) = \frac{(x_1 + x_2)^2}{\dot{x}_1 + \dot{x}_2} = \frac{x_1^2 + 2x_1 x_2 + x_2^2}{\dot{x}_1 + \dot{x}_2} \neq \frac{x_1^2}{\dot{x}_1} + \frac{x_2^2}{\dot{x}_2}$$
- Fails additivity $\implies$ **Nonlinear**.
*(Shows that homogeneity alone does not imply linearity!)*

---

## 4. Section C: Rapid Self-Assessment Drill

| # | Question | Answer |
|---|---|---|
| **D2.1** | Is $y(t) = \text{Re}\{x(t)\}$ linear? | **No**, fails homogeneity for complex scalars ($a = j$). |
| **D2.2** | Is $y(t) = \text{Even}\{x(t)\}$ time-invariant? | **No**, reflection inside makes it time-varying. |
| **D2.3** | Is $y[n] = \sum_{k=-\infty}^{n} x[k]$ BIBO stable? | **No**, bounded input $x[n] = u[n]$ yields ramp $y[n] = (n+1)u[n] \to \infty$. |
| **D2.4** | Is an ideal differentiator $y(t) = \frac{dx(t)}{dt}$ BIBO stable? | **No**, bounded high-frequency input $\sin(\omega^2 t)$ gives unbounded output $\omega^2 \cos(\omega^2 t)$. |
| **D2.5** | Is $y(t) = x(t/2)$ causal? | **No**, for $t = -2$, $y(-2) = x(-1)$ (since $-1 > -2$, it uses future input). |
