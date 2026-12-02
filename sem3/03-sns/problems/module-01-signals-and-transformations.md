# Module 01: Signals, Transformations, and Classifications

> **Aligned Lectures:** Lecture 01 (Signals & Functions), Lecture 02 (Types of Signals), Lecture 04 (Unit Impulse & Unit Step)  
> **Primary Textbook:** Oppenheim & Willsky, Chapter 1  
> **Key Exam Focus:** Scale/Shift/Reverse sketches, Periodicity ($N = \frac{2\pi m}{\omega_0}$), Energy vs Power evaluation, Sifting integrals, Even/Odd decomposition.

---

## 1. Quick Formula & Concept Reference

### 1.1 Transformations of Independent Variable: $y(t) = x(at - b)$
1. Factor out $a$: $x(at - b) = x\left(a\left(t - \frac{b}{a}\right)\right)$.
2. **Order of operations:**
   - **Scale by $a$:** $|a| > 1$ compresses by $|a|$; $|a| < 1$ expands by $1/|a|$.
   - **Reflect:** If $a < 0$, reflect across the vertical axis ($t \to -t$).
   - **Shift by $\frac{b}{a}$:** Shift right by $b/a$ if $b/a > 0$; shift left if $b/a < 0$.
3. **Point-Mapping Check:** For each key feature (kink/breakpoint) at original coordinate $t_{\text{orig}}$, the new coordinate satisfies:
   $$at_{\text{new}} - b = t_{\text{orig}} \implies t_{\text{new}} = \frac{t_{\text{orig}} + b}{a}$$

### 1.2 Energy and Power
- **Total Energy:**
  $$E = \int_{-\infty}^{\infty} |x(t)|^2 \, dt \quad \text{(CT)}, \qquad E = \sum_{n=-\infty}^{\infty} |x[n]|^2 \quad \text{(DT)}$$
- **Average Power:**
  $$P = \lim_{T \to \infty} \frac{1}{2T} \int_{-T}^{T} |x(t)|^2 \, dt \quad \text{(CT)}, \qquad P = \lim_{N \to \infty} \frac{1}{2N+1} \sum_{n=-N}^{N} |x[n]|^2 \quad \text{(DT)}$$
  - For periodic signal with period $T_0$: $P = \frac{1}{T_0} \int_{0}^{T_0} |x(t)|^2 \, dt$.
  - **Energy Signal:** $0 < E < \infty \implies P = 0$.
  - **Power Signal:** $0 < P < \infty \implies E = \infty$.
  - **Neither:** $E = \infty$ and $P = 0$ or $P = \infty$ (e.g., ramps, exponentials $e^t$).

### 1.3 Periodicity
- **CT Sinusoid / Exponential:** $x(t) = \cos(\Omega_0 t)$ is **always** periodic with fundamental period $T_0 = \frac{2\pi}{|\Omega_0|}$.
- **DT Sinusoid / Exponential:** $x[n] = \cos(\omega_0 n)$ is periodic **if and only if** $\frac{\omega_0}{2\pi}$ is rational:
  $$\frac{\omega_0}{2\pi} = \frac{m}{N} \implies N = \frac{2\pi m}{\omega_0} \in \mathbb{Z}^+ \quad (\text{smallest coprime } m, N)$$
- **Sum of Periodic Signals:**
  - CT: $x(t) = x_1(t) + x_2(t)$ is periodic iff $T_1/T_2 \in \mathbb{Q}$. Then $T_0 = \text{LCM}(T_1, T_2)$.
  - DT: $x[n] = x_1[n] + x_2[n]$ is always periodic if individual pieces are periodic. $N_0 = \text{LCM}(N_1, N_2)$.

### 1.4 Singularity Functions & Sifting
- **Dirac Delta scaling:** $\delta(at - b) = \frac{1}{|a|} \delta\left(t - \frac{b}{a}\right)$.
- **Sifting Property:**
  $$\int_{a}^{b} f(t) \delta(t - t_0) \, dt = \begin{cases} f(t_0), & \text{if } a < t_0 < b \\ 0, & \text{if } t_0 < a \text{ or } t_0 > b \end{cases}$$
- **Even & Odd Decomposition:**
  $$x_e(t) = \frac{x(t) + x(-t)}{2}, \qquad x_o(t) = \frac{x(t) - x(-t)}{2}$$

---

## 2. Section A: Actual Previous Year Questions (PYQs)

### Problem 1.1 (W24 Midsem, Q1 — 6 Marks)
**Statement:**  
Let $x(t)$ be a triangular pulse centered at $t=0$ defined by:
$$x(t) = \begin{cases} 1 - |t|, & |t| \le 1 \\ 0, & \text{otherwise} \end{cases}$$
Neatly sketch and clearly label all critical breakpoints for:
1. $y_1(t) = x(3t)$
2. $y_2(t) = x(3t + 2)$
3. $y_3(t) = x(-2t - 1)$

**Step-by-Step Solution:**
1. **For $y_1(t) = x(3t)$:**
   - Operation: Horizontal compression by factor of 3.
   - Point mapping: $3t = t_{\text{orig}} \implies t = t_{\text{orig}} / 3$.
   - Original breakpoints: $t = -1, 0, 1$ with amplitudes $0, 1, 0$.
   - New breakpoints:
     - Left edge: $t = -1/3$ (amplitude $0$).
     - Peak: $t = 0$ (amplitude $1$).
     - Right edge: $t = +1/3$ (amplitude $0$).
   - Height remains $1$. Support is $\left[-\frac{1}{3}, \frac{1}{3}\right]$.

2. **For $y_2(t) = x(3t + 2) = x\left(3\left(t + \frac{2}{3}\right)\right)$:**
   - Operation: Compress by 3, then shift **left** by $2/3$.
   - Point mapping: $3t + 2 = t_{\text{orig}} \implies t = \frac{t_{\text{orig}} - 2}{3}$.
   - Evaluating breakpoints:
     - Left edge: $t_{\text{orig}} = -1 \implies t = \frac{-1 - 2}{3} = -1$ (amplitude $0$).
     - Peak: $t_{\text{orig}} = 0 \implies t = \frac{0 - 2}{3} = -\frac{2}{3}$ (amplitude $1$).
     - Right edge: $t_{\text{orig}} = 1 \implies t = \frac{1 - 2}{3} = -\frac{1}{3}$ (amplitude $0$).
   - Support is $\left[-1, -\frac{1}{3}\right]$, peak at $t = -2/3$.

3. **For $y_3(t) = x(-2t - 1) = x\left(-2\left(t + \frac{1}{2}\right)\right)$:**
   - Point mapping: $-2t - 1 = t_{\text{orig}} \implies t = \frac{-1 - t_{\text{orig}}}{2}$.
   - Evaluating breakpoints:
     - Left edge ($t_{\text{orig}} = -1$): $t = \frac{-1 - (-1)}{2} = 0$ (amplitude $0$).
     - Peak ($t_{\text{orig}} = 0$): $t = \frac{-1 - 0}{2} = -\frac{1}{2}$ (amplitude $1$).
     - Right edge ($t_{\text{orig}} = 1$): $t = \frac{-1 - 1}{2} = -1$ (amplitude $0$).
   - Support is $[-1, 0]$, with the peak at $t = -1/2$.

---

### Problem 1.2 (Sept 2023 Midsem, Q1 — 12 Marks)
**Statement:**  
Determine whether the following signals satisfy the characteristic mentioned against them:
1. $x(t) = \cos^2(2\pi t)$, Periodicity? Find period.
2. $x(t) = \pi t$, Periodicity? Find period.
3. $x[n] = \cos(0.2 n)$, Periodicity? Find period.
4. $x(t) = 10\cos(5t)\cos(10t)$, Energy or power? Calculate values.
5. $x(t) = t e^{-t} u(t)$, Energy or power? Calculate values.
6. $x(t) = e^t u(t)$, Even or odd? Find even and odd components.

**Step-by-Step Solution:**
1. **$x(t) = \cos^2(2\pi t)$:**
   - Using trigonometric identity: $\cos^2(\theta) = \frac{1 + \cos(2\theta)}{2}$.
   - $x(t) = \frac{1}{2} + \frac{1}{2}\cos(4\pi t)$.
   - The DC component $\frac{1}{2}$ has any period. The AC component has angular frequency $\Omega = 4\pi \text{ rad/s}$.
   - Fundamental period:
     $$T_0 = \frac{2\pi}{\Omega} = \frac{2\pi}{4\pi} = \mathbf{0.5 \text{ s}}$$
   - **Conclusion:** Periodic with fundamental period $T_0 = 0.5\text{ s}$ (or $1/2$).

2. **$x(t) = \pi t$:**
   - For periodicity, $x(t + T) = x(t) \implies \pi(t + T) = \pi t \implies \pi T = 0 \implies T = 0$.
   - No non-zero constant $T$ exists.
   - **Conclusion:** **Non-periodic**.

3. **$x[n] = \cos(0.2 n)$:**
   - DT frequency is $\omega_0 = 0.2 \text{ rad/sample}$.
   - Ratio: $\frac{\omega_0}{2\pi} = \frac{0.2}{2\pi} = \frac{1}{10\pi}$.
   - Since $\pi$ is transcendental, $\frac{1}{10\pi}$ is **irrational**.
   - No integers $m, N$ can satisfy $N = \frac{2\pi m}{0.2} = 10\pi m$.
   - **Conclusion:** **Non-periodic**. *(Classic exam trap!)*

4. **$x(t) = 10\cos(5t)\cos(10t)$:**
   - Using product-to-sum identity:
     $$x(t) = 10 \cdot \frac{1}{2}\left[\cos(15t) + \cos(5t)\right] = 5\cos(15t) + 5\cos(5t)$$
   - Both frequencies $\Omega_1 = 15$ and $\Omega_2 = 5$ have periods $T_1 = \frac{2\pi}{15}$ and $T_2 = \frac{2\pi}{5}$.
   - Ratio $T_1/T_2 = 1/3 \in \mathbb{Q}$, so $x(t)$ is periodic $\implies$ it is a **Power Signal**.
   - Power of a sum of sinusoids of distinct non-zero frequencies:
     $$P = \sum \frac{A_k^2}{2} = \frac{5^2}{2} + \frac{5^2}{2} = \frac{25}{2} + \frac{25}{2} = \mathbf{25 \text{ W}}$$
   - Total Energy $E = \int_{-\infty}^{\infty} |x(t)|^2 \, dt = \mathbf{\infty}$.
   - **Conclusion:** **Power signal**, $P = 25\text{ W}$, $E = \infty$.

5. **$x(t) = t e^{-t} u(t)$:**
   - Total Energy:
     $$E = \int_{0}^{\infty} (t e^{-t})^2 \, dt = \int_{0}^{\infty} t^2 e^{-2t} \, dt$$
   - Using the gamma/integral identity $\int_{0}^{\infty} t^n e^{-at} \, dt = \frac{n!}{a^{n+1}}$:
     $$E = \frac{2!}{2^{2+1}} = \frac{2}{8} = \mathbf{\frac{1}{4} \text{ J}} = 0.25\text{ J}$$
   - Since $0 < E < \infty$, the average power $P = 0$.
   - **Conclusion:** **Energy signal**, $E = 0.25\text{ J}$, $P = 0$.

6. **$x(t) = e^t u(t)$:**
   - Check even symmetry: $x(-t) = e^{-t} u(-t) \neq x(t)$.
   - Check odd symmetry: $x(-t) \neq -x(t)$.
   - Signal is **neither even nor odd**.
   - **Even part:**
     $$x_e(t) = \frac{x(t) + x(-t)}{2} = \frac{1}{2}\left[e^t u(t) + e^{-t} u(-t)\right]$$
   - **Odd part:**
     $$x_o(t) = \frac{x(t) - x(-t)}{2} = \frac{1}{2}\left[e^t u(t) - e^{-t} u(-t)\right]$$

---

### Problem 1.3 (Sept 2023 Midsem, Q4 — 2 Marks)
**Statement:**  
Find the value of $I = \int_{a}^{b} e^{-t} \delta(5t - 10) \, dt$ when:
1. $a = 3, b = 6$
2. $a = -3, b = 1$
3. $a = -3, b = 3$
4. $a = -\infty, b = \infty$

**Step-by-Step Solution:**
1. **Simplify the argument of the Dirac delta:**
   $$\delta(5t - 10) = \delta(5(t - 2)) = \frac{1}{|5|} \delta(t - 2) = \frac{1}{5}\delta(t - 2)$$
2. Therefore:
   $$I = \frac{1}{5} \int_{a}^{b} e^{-t} \delta(t - 2) \, dt$$
   The impulse is located at $t_0 = 2$.
   - If $2 \in (a, b)$, the integral evaluates to $\frac{1}{5} e^{-2}$.
   - If $2 \notin [a, b]$, the integral evaluates to $0$.
3. **Evaluating each interval:**
   - **Case (i) $a=3, b=6$:** $t_0 = 2$ lies outside $[3, 6] \implies \mathbf{I = 0}$.
   - **Case (ii) $a=-3, b=1$:** $t_0 = 2$ lies outside $[-3, 1] \implies \mathbf{I = 0}$.
   - **Case (iii) $a=-3, b=3$:** $t_0 = 2$ lies strictly inside $(-3, 3)$:
     $$I = \frac{1}{5} e^{-2} = \mathbf{\frac{1}{5e^2}} \approx 0.02707$$
   - **Case (iv) $a=-\infty, b=\infty$:** $t_0 = 2 \in (-\infty, \infty)$:
     $$I = \frac{1}{5} e^{-2} = \mathbf{\frac{1}{5e^2}}$$

---

### Problem 1.4 (Nov 2022 Endsem, Q3 & Q4 — 5 Marks)
**Statement:**  
1. Let $x[n] = e^{j\pi n}$. Find and express in simplified form:
   - $x_1[n] = 2x[5n/3]$
   - $x_2[n] = x[2n]$
   - $x_3[n] = 2x[n^2]$
2. Find the even and odd parts of $x(t) = e^{-t} \cos(2t)$.

**Step-by-Step Solution:**
1. **Discrete Sequence Evaluations:**
   - Note that $e^{j\pi n} = (e^{j\pi})^n = (-1)^n$ for any integer $n$.
   - **For $x_1[n] = 2x[5n/3]$:**
     - In discrete-time, the index must be an integer. Thus $5n/3$ is defined only when $n$ is an integer multiple of $3$ (i.e., $n = 3k, k \in \mathbb{Z}$).
     - For $n = 3k$: $x_1[3k] = 2 e^{j\pi(5k)} = 2(-1)^{5k} = 2(-1)^k$.
     - For $n \notin 3\mathbb{Z}$: undefined / not an integer sequence unless decimation convention with zero-fill is specified.
   - **For $x_2[n] = x[2n]$:**
     $$x_2[n] = e^{j\pi(2n)} = e^{j 2\pi n} = (1)^n = \mathbf{1} \quad \forall n \in \mathbb{Z}$$
   - **For $x_3[n] = 2x[n^2]$:**
     - If $n$ is even, $n^2$ is even $\implies x[n^2] = (-1)^{\text{even}} = 1$.
     - If $n$ is odd, $n^2$ is odd $\implies x[n^2] = (-1)^{\text{odd}} = -1$.
     - Hence:
       $$x_3[n] = 2(-1)^{n^2} = 2(-1)^n$$

2. **Even/Odd parts of $x(t) = e^{-t}\cos(2t)$:**
   - $x(-t) = e^t \cos(-2t) = e^t \cos(2t)$.
   - **Even Part:**
     $$x_e(t) = \frac{e^{-t}\cos(2t) + e^t\cos(2t)}{2} = \left(\frac{e^t + e^{-t}}{2}\right)\cos(2t) = \mathbf{\cosh(t)\cos(2t)}$$
   - **Odd Part:**
     $$x_o(t) = \frac{e^{-t}\cos(2t) - e^t\cos(2t)}{2} = -\left(\frac{e^t - e^{-t}}{2}\right)\cos(2t) = \mathbf{-\sinh(t)\cos(2t)}$$

---

## 3. Section B: Exam-Style Similar Practice Problems

### Problem 1.5 (Periodicity of Combined Sinusoids)
**Statement:**  
Determine whether the following discrete-time signals are periodic. If periodic, compute the fundamental period $N_0$:
1. $x_1[n] = \sin\left(\frac{6\pi}{35} n\right)$
2. $x_2[n] = \cos\left(\frac{\pi}{8} n\right) + \sin\left(\frac{\pi}{12} n\right)$
3. $x_3[n] = \cos\left(\frac{3}{5} n\right)$

**Solution:**
1. $\omega_1 = \frac{6\pi}{35} \implies \frac{\omega_1}{2\pi} = \frac{3}{35}$.
   - Smallest integer $m=3$ yields $N_1 = \frac{35}{3} \times 3 = \mathbf{35}$. Periodic.
2. $\omega_a = \frac{\pi}{8} \implies \frac{\omega_a}{2\pi} = \frac{1}{16} \implies N_a = 16$.
   - $\omega_b = \frac{\pi}{12} \implies \frac{\omega_b}{2\pi} = \frac{1}{24} \implies N_b = 24$.
   - Overall period $N_0 = \text{LCM}(16, 24) = \mathbf{48}$. Periodic.
3. $\omega_3 = \frac{3}{5} \implies \frac{\omega_3}{2\pi} = \frac{3}{10\pi}$ (irrational due to $\pi$).
   - **Non-periodic**.

---

### Problem 1.6 (Energy, Power, and Scaling)
**Statement:**  
A signal is given by $x(t) = A e^{-\alpha t} u(t)$ with $\alpha > 0$.
1. Compute its total energy $E_x$.
2. If $y(t) = x(2t - 4)$, express the energy $E_y$ in terms of $E_x$.
3. Generalize: What is the energy of $z(t) = x(at - b)$ in terms of $E_x$?

**Solution:**
1. $E_x = \int_{0}^{\infty} |A e^{-\alpha t}|^2 \, dt = A^2 \int_{0}^{\infty} e^{-2\alpha t} \, dt = \frac{A^2}{2\alpha}$.
2. For $y(t) = x(2t - 4)$:
   $$E_y = \int_{-\infty}^{\infty} |x(2t - 4)|^2 \, dt$$
   Substitute $\tau = 2t - 4 \implies d\tau = 2 dt \implies dt = \frac{d\tau}{2}$:
   $$E_y = \int_{-\infty}^{\infty} |x(\tau)|^2 \frac{d\tau}{2} = \frac{1}{2} E_x = \mathbf{\frac{A^2}{4\alpha}}$$
3. **General Rule:** Time shifting by $b$ does not change energy; time scaling by $a$ scales energy by $\frac{1}{|a|}$:
   $$E_{x(at-b)} = \mathbf{\frac{E_x}{|a|}}$$

---

### Problem 1.7 (Piecewise Linear Signal Representation via Unit Steps and Ramps)
**Statement:**  
Express the continuous-time trapezoidal pulse shown below using standard singularity functions ($u(t)$ and $r(t) = t u(t)$):
- $x(t) = 0$ for $t < 0$
- $x(t)$ ramps linearly from $0$ at $t=0$ to $2$ at $t=1$
- $x(t) = 2$ for $1 \le t \le 3$
- $x(t)$ ramps down to $0$ at $t=4$
- $x(t) = 0$ for $t > 4$

**Solution:**
Analyze slope changes:
- At $t = 0$: slope changes from $0$ to $+2 \implies +2 r(t)$.
- At $t = 1$: slope changes from $+2$ to $0 \implies -2 r(t - 1)$.
- At $t = 3$: slope changes from $0$ to $-2 \implies -2 r(t - 3)$.
- At $t = 4$: slope changes from $-2$ to $0 \implies +2 r(t - 4)$.

Therefore:
$$x(t) = \mathbf{2r(t) - 2r(t - 1) - 2r(t - 3) + 2r(t - 4)}$$

---

## 4. Section C: Rapid Self-Assessment Drill

| # | Question | Answer |
|---|---|---|
| **D1.1** | What is $\int_{-5}^{5} \cos(3t) \delta(t - \pi) \, dt$? | $\cos(3\pi) = \mathbf{-1}$ (since $-\pi \le 3.14 \le 5$) |
| **D1.2** | Is $x[n] = e^{j 0.4\pi n}$ periodic? Fundamental period? | Yes, $\frac{0.4\pi}{2\pi} = \frac{1}{5} \implies \mathbf{N = 5}$ |
| **D1.3** | What is the total energy of $x[n] = (0.5)^n u[n]$? | $\sum_{n=0}^{\infty} (0.25)^n = \frac{1}{1 - 0.25} = \mathbf{\frac{4}{3}}$ |
| **D1.4** | What is the even part of $u(t)$? | $\frac{u(t) + u(-t)}{2} = \mathbf{\frac{1}{2}}$ for all $t \neq 0$ |
| **D1.5** | How is the impulse response $h(t)$ obtained from step response $s(t)$? | $h(t) = \mathbf{\frac{ds(t)}{dt}}$ |
