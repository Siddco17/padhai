# Module 08: Laplace Transform and Continuous-Time LTI Systems

> **Aligned Lectures:** Lecture 16 (Laplace Transform and ROC), Lecture 17 (Properties of Laplace Transform & Stability), Lecture 18 (Inverse Laplace Transform)  
> **Primary Textbook:** Oppenheim & Willsky, Chapter 9  
> **Key Exam Focus:** Region of Convergence (ROC) properties, Determining $h(t)$ under distinct ROC conditions (Causal vs Stable), Partial Fraction Expansion, Initial and Final Value Theorems, Inverse system transfer function design.

---

## 1. Quick Formula & Concept Reference

### 1.1 Bilateral Laplace Transform
$$X(s) = \mathcal{L}\{x(t)\} = \int_{-\infty}^{\infty} x(t) e^{-s t} \, dt, \qquad s = \sigma + j\Omega$$
- The Laplace transform reduces to the Fourier transform when evaluated on the imaginary axis: $X(j\Omega) = \left. X(s) \right|_{s = j\Omega} = \left. X(s) \right|_{\sigma = 0}$.

### 1.2 The Eight Rules of the Region of Convergence (ROC)
1. **Strip Geometry:** The ROC of $X(s)$ consists of strips parallel to the $j\Omega$-axis in the $s$-plane: $\sigma_1 < \text{Re}\{s\} < \sigma_2$.
2. **Poles:** The ROC **never** contains any poles.
3. **Finite Duration:** If $x(t)$ is finite duration and absolutely integrable, the ROC is the **entire $s$-plane**.
4. **Right-Sided Signals ($x(t) = 0$ for $t < T_1$):** If $X(s)$ is rational, the ROC is to the **right** of the rightmost pole: $\text{Re}\{s\} > \sigma_{\max}$.
5. **Left-Sided Signals ($x(t) = 0$ for $t > T_2$):** If $X(s)$ is rational, the ROC is to the **left** of the leftmost pole: $\text{Re}\{s\} < \sigma_{\min}$.
6. **Two-Sided Signals:** If $X(s)$ is rational, the ROC is an interior strip bounded by poles on both sides: $\sigma_{\text{left}} < \text{Re}\{s\} < \sigma_{\text{right}}$.
7. **Causality Criterion for LTI Systems:**
   An LTI system is **causal** if and only if $h(t)$ is right-sided $\implies$ ROC of $H(s)$ is to the **right of the rightmost pole**.
8. **BIBO Stability Criterion for LTI Systems:**
   An LTI system is **BIBO stable** if and only if $\int |h(t)| dt < \infty \implies$ ROC of $H(s)$ **contains the $j\Omega$-axis** ($\text{Re}\{s\} = 0$).
   - **Simultaneously Causal and Stable:** All poles of $H(s)$ must lie strictly in the open left-half $s$-plane: $\text{Re}\{p_k\} < 0$.

### 1.3 Key Properties & Value Theorems
- **Convolution:** $x_1(t) * x_2(t) \longleftrightarrow X_1(s) X_2(s)$, with $\text{ROC} \supseteq \text{ROC}_1 \cap \text{ROC}_2$.
- **Time Shift:** $x(t - t_0) \longleftrightarrow e^{-s t_0} X(s)$, ROC unchanged.
- **Initial Value Theorem (for strictly causal signals without impulses at $t=0$):**
  $$x(0^+) = \lim_{s \to \infty} s X(s)$$
- **Final Value Theorem (valid if and only if all poles of $sX(s)$ lie strictly in the open LHP):**
  $$x(\infty) = \lim_{s \to 0} s X(s)$$

---

## 2. Section A: Actual Previous Year Questions (PYQs)

### Problem 8.1 (Nov 2022 Endsem, Q1 — 6 Marks)
**Statement:**  
The transfer function of an LTI system is given by:
$$H(s) = \frac{s + 5}{s^2 + 5s + 6}$$
1. Find the poles and zeros of $H(s)$.
2. Determine the impulse response $h(t)$ if the system is **stable**.
3. Determine the impulse response $h(t)$ if the system is **causal**.
4. State whether the system can be stable and causal simultaneously, justifying your answer using the pole locations.

**Step-by-Step Solution:**

1. **Poles, Zeros, and Partial Fraction Expansion:**
   $$H(s) = \frac{s + 5}{(s + 2)(s + 3)}$$
   - **Zero:** $s = -5$.
   - **Poles:** $s = -2$ and $s = -3$.
   - Partial fractions:
     $$H(s) = \frac{A}{s + 2} + \frac{B}{s + 3}$$
     $$A = \left. \frac{s + 5}{s + 3} \right|_{s = -2} = \frac{-2 + 5}{-2 + 3} = \frac{3}{1} = \mathbf{3}$$
     $$B = \left. \frac{s + 5}{s + 2} \right|_{s = -3} = \frac{-3 + 5}{-3 + 2} = \frac{2}{-1} = \mathbf{-2}$$
     $$H(s) = \frac{3}{s + 2} - \frac{2}{s + 3}$$

2. **Case (a): System is Stable:**
   - Stability requires that the ROC contains the $j\Omega$-axis ($\text{Re}\{s\} = 0$).
   - The poles are at $\sigma = -2$ and $\sigma = -3$.
   - For the strip to include $\sigma = 0$, the ROC must extend to the right of both poles:
     $$\text{ROC}: \text{Re}\{s\} > -2$$
   - Since the ROC is to the right of both poles, both terms correspond to causal (right-sided) exponentials:
     $$\mathbf{h(t) = \left(3 e^{-2t} - 2 e^{-3t}\right) u(t)}$$

3. **Case (b): System is Causal:**
   - Causality requires the ROC to be to the right of the rightmost pole.
   - The rightmost pole is at $s = -2$.
   - Thus, the causality condition gives:
     $$\text{ROC}: \text{Re}\{s\} > -2$$
   - This is the exact same ROC as in part (a):
     $$\mathbf{h(t) = \left(3 e^{-2t} - 2 e^{-3t}\right) u(t)}$$

4. **Can the system be Stable and Causal simultaneously?**
   - **YES**.
   - Both poles ($s = -2$ and $s = -3$) lie strictly in the open left-half of the $s$-plane ($\text{Re}\{p_k\} < 0$).
   - Therefore, the causal ROC ($\text{Re}\{s\} > -2$) automatically includes the $j\Omega$-axis ($\text{Re}\{s\} = 0$), satisfying both stability and causality concurrently.

---

### Problem 8.2 (Nov 2022 Endsem, Q5 — 6 Marks)
**Statement:**  
Consider a signal $y(t)$ which is related to two signals $x_1(t) = e^{-2t} u(t)$ and $x_2(t) = e^{-3t} u(t)$ as:
$$y(t) = x_1(t - 2) * x_2(-t + 3)$$
Using the properties of the Laplace transform, determine the Laplace transform $Y(s)$ and its Region of Convergence.

**Step-by-Step Solution:**

1. **Find Laplace Transforms of Components:**
   - For $x_1(t) = e^{-2t} u(t)$:
     $$X_1(s) = \frac{1}{s + 2}, \qquad \text{ROC}_1: \text{Re}\{s\} > -2$$
   - For $w_1(t) = x_1(t - 2)$:
     By the time-shift property ($x(t - t_0) \leftrightarrow e^{-s t_0} X(s)$):
     $$W_1(s) = e^{-2s} X_1(s) = \frac{e^{-2s}}{s + 2}, \qquad \text{ROC}_{w1}: \text{Re}\{s\} > -2$$

2. **Transform of $w_2(t) = x_2(-t + 3)$:**
   - Start with $x_2(t) = e^{-3t} u(t)$:
     $$X_2(s) = \frac{1}{s + 3}, \qquad \text{ROC}_2: \text{Re}\{s\} > -3$$
   - Apply time-reversal property ($x(-t) \leftrightarrow X(-s)$, ROC reflected across imaginary axis):
     $$v(t) = x_2(-t) \longleftrightarrow V(s) = X_2(-s) = \frac{1}{-s + 3} = \frac{-1}{s - 3}$$
     $$\text{ROC}_v: \text{Re}\{-s\} > -3 \implies \text{Re}\{s\} < 3$$
   - Now apply time-shift: $w_2(t) = v(t - 3) = x_2(-(t - 3)) = x_2(-t + 3)$:
     $$W_2(s) = e^{-3s} V(s) = \frac{-e^{-3s}}{s - 3}, \qquad \text{ROC}_{w2}: \text{Re}\{s\} < 3$$

3. **Convolution Property:**
   - Since $y(t) = w_1(t) * w_2(t)$, by convolution in time:
     $$Y(s) = W_1(s) \cdot W_2(s) = \left(\frac{e^{-2s}}{s + 2}\right) \cdot \left(\frac{-e^{-3s}}{s - 3}\right)$$
     $$Y(s) = \mathbf{-\frac{e^{-5s}}{(s + 2)(s - 3)} = \frac{e^{-5s}}{(s + 2)(3 - s)}}$$

4. **Region of Convergence:**
   - The ROC of the convolution includes the intersection of the component ROCs:
     $$\text{ROC}_Y = \text{ROC}_{w1} \cap \text{ROC}_{w2} = \{\text{Re}\{s\} > -2\} \cap \{\text{Re}\{s\} < 3\}$$
     $$\mathbf{\text{ROC}_Y: -2 < \text{Re}\{s\} < 3}$$
   - *(This is an interior strip between the two poles $\sigma = -2$ and $\sigma = 3$, indicating that $y(t)$ is a two-sided signal.)*

---

### Problem 8.3 (Nov 2022 Endsem, Q12 — 4 Marks)
**Statement:**  
Using the Initial and Final Value Theorems, determine $x(0^+)$ and $x(\infty)$ if:
$$X(s) = \frac{10(2s + 3)}{s(s^2 + 2s + 5)}$$

**Step-by-Step Solution:**

1. **Initial Value Theorem:**
   - Check if $X(s)$ is strictly proper: degree of numerator $= 1$, degree of denominator $= 3$. Strictly proper $\implies$ no impulse at $t = 0$.
   $$x(0^+) = \lim_{s \to \infty} s X(s) = \lim_{s \to \infty} s \cdot \frac{10(2s + 3)}{s(s^2 + 2s + 5)} = \lim_{s \to \infty} \frac{20s + 30}{s^2 + 2s + 5}$$
   Divide numerator and denominator by $s^2$:
   $$x(0^+) = \lim_{s \to \infty} \frac{20/s + 30/s^2}{1 + 2/s + 5/s^2} = \frac{0 + 0}{1 + 0 + 0} = \mathbf{0}$$

2. **Final Value Theorem:**
   - **Condition Check:** The theorem is valid only if all poles of $sX(s)$ lie strictly in the open left-half plane ($\text{Re}\{p_k\} < 0$).
   - Form $s X(s)$:
     $$s X(s) = \frac{10(2s + 3)}{s^2 + 2s + 5}$$
   - Poles of $sX(s)$ satisfy $s^2 + 2s + 5 = 0$:
     $$s = \frac{-2 \pm \sqrt{4 - 20}}{2} = -1 \pm j 2$$
   - The real part of both poles is $\sigma = -1 < 0$ (strictly in LHP).
   - The pole at $s = 0$ in $X(s)$ was canceled by the multiplying factor $s$.
   - Hence, the Final Value Theorem is **valid**:
     $$x(\infty) = \lim_{s \to 0} s X(s) = \lim_{s \to 0} \frac{10(2s + 3)}{s^2 + 2s + 5} = \frac{10(0 + 3)}{0 + 0 + 5} = \frac{30}{5} = \mathbf{6}$$

---

### Problem 8.4 (2020-2021 Endsem, Q1a — 4 Marks)
**Statement:**  
Let $H(s) = \frac{N(s)}{(s + 2)(s + 3)}$ represent the system function of a stable and causal LTI system.
Find one possible expression for the impulse response $h_{\text{inv}}(t)$ of its inverse system, such that the inverse system is also a stable and causal LTI system.
Here $N(s)$ is a polynomial in $s$ of degree at least 2.

**Step-by-Step Solution:**

1. **System Function of the Inverse System:**
   - By definition, an inverse system $H_{\text{inv}}(s)$ satisfies:
     $$H(s) \cdot H_{\text{inv}}(s) = 1 \implies H_{\text{inv}}(s) = \frac{1}{H(s)} = \frac{(s + 2)(s + 3)}{N(s)}$$
2. **Requirements for $H_{\text{inv}}(s)$:**
   - The inverse system must be **causal and stable**.
   - This requires:
     1. All poles of $H_{\text{inv}}(s)$ (which are the zeros of $N(s)$) must lie strictly in the open left-half plane: $\text{Re}\{z_k\} < 0$.
     2. For proper causality without requiring anticipatory derivatives, the degree of $N(s)$ must be at least the degree of $(s+2)(s+3)$ (i.e., degree $\ge 2$).
3. **Choose a Valid $N(s)$:**
   - The problem states $N(s)$ has degree at least 2. Let degree $= 2$.
   - Choose roots strictly in the LHP, for example roots at $s = -4$ and $s = -5$:
     $$N(s) = (s + 4)(s + 5) = s^2 + 9s + 20$$
   - Then:
     $$H_{\text{inv}}(s) = \frac{(s + 2)(s + 3)}{(s + 4)(s + 5)} = \frac{s^2 + 5s + 6}{s^2 + 9s + 20}$$
4. **Determine $h_{\text{inv}}(t)$:**
   - Perform polynomial division:
     $$H_{\text{inv}}(s) = 1 + \frac{(s^2 + 5s + 6) - (s^2 + 9s + 20)}{(s + 4)(s + 5)} = 1 - \frac{4s + 14}{(s + 4)(s + 5)}$$
   - Partial fractions:
     $$\frac{4s + 14}{(s + 4)(s + 5)} = \frac{C}{s + 4} + \frac{D}{s + 5}$$
     $$C = \left. \frac{4s + 14}{s + 5} \right|_{s = -4} = \frac{-16 + 14}{1} = -2$$
     $$D = \left. \frac{4s + 14}{s + 4} \right|_{s = -5} = \frac{-20 + 14}{-1} = 6$$
     $$H_{\text{inv}}(s) = 1 - \left[\frac{-2}{s + 4} + \frac{6}{s + 5}\right] = 1 + \frac{2}{s + 4} - \frac{6}{s + 5}$$
   - Taking the inverse Laplace transform with causal ROC $\text{Re}\{s\} > -4$:
     $$\mathbf{h_{\text{inv}}(t) = \delta(t) + \left(2 e^{-4t} - 6 e^{-5t}\right) u(t)}$$

---

## 3. Section B: Exam-Style Similar Practice Problems

### Problem 8.5 (Multiple ROC Inversion)
**Statement:**  
Find all possible time-domain signals $x(t)$ associated with the Laplace transform:
$$X(s) = \frac{1}{(s + 1)(s - 2)}$$

**Solution:**
Poles are at $s = -1$ and $s = 2$. Partial fractions:
$$X(s) = \frac{-1/3}{s + 1} + \frac{1/3}{s - 2}$$
There are three possible regions of convergence:
1. **$\text{Re}\{s\} > 2$ (Right-sided / Causal):**
   $$x_1(t) = \mathbf{\left[-\frac{1}{3} e^{-t} + \frac{1}{3} e^{2t}\right] u(t)}$$
   *(Causal, but unstable because of the pole in RHP).*
2. **$\text{Re}\{s\} < -1$ (Left-sided / Anti-causal):**
   $$x_2(t) = \mathbf{\left[\frac{1}{3} e^{-t} - \frac{1}{3} e^{2t}\right] u(-t)}$$
3. **$-1 < \text{Re}\{s\} < 2$ (Two-sided / Stable):**
   - Pole at $-1$ is to the left of ROC $\implies$ right-sided.
   - Pole at $2$ is to the right of ROC $\implies$ left-sided.
   $$x_3(t) = \mathbf{-\frac{1}{3} e^{-t} u(t) - \frac{1}{3} e^{2t} u(-t)}$$
   *(Stable, because ROC includes the $j\Omega$-axis).*

---

## 4. Section C: Rapid Self-Assessment Drill

| # | Question | Answer |
|---|---|---|
| **D8.1** | What is the ROC of $e^{3t} u(-t)$? | $\mathbf{\text{Re}\{s\} < 3}$ |
| **D8.2** | If $X(s)$ has a pole at $s = +1$, can the causal system be stable? | **No**, causal ROC is $\text{Re}\{s\} > 1$, which never contains $\text{Re}\{s\} = 0$. |
| **D8.3** | What is the Laplace transform of $t^n u(t)$? | $\mathbf{\frac{n!}{s^{n+1}}}$ for $\text{Re}\{s\} > 0$. |
| **D8.4** | What is the ROC of $x(t) = e^{-2t}u(t) + e^{-4t}u(t)$? | $\mathbf{\text{Re}\{s\} > -2}$ (intersection of $\text{Re}\{s\} > -2$ and $\text{Re}\{s\} > -4$). |
| **D8.5** | If an LTI system has transfer function $H(s) = \frac{1}{s-1}$, what ROC makes it stable? | $\mathbf{\text{Re}\{s\} < 1}$ (making it left-sided / non-causal). |
