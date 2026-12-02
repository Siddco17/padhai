# Module 03: LTI Systems and Convolution

> **Aligned Lectures:** Lecture 05 (LTI Systems & Convolution), Lecture 06 (Properties of Convolution), Lecture 08 (Complex Exponentials & LTI Systems)  
> **Primary Textbook:** Oppenheim & Willsky, Chapter 2  
> **Key Exam Focus:** Step-by-step graphical CT convolution (overlap cases), DT convolution sum via flip-and-shift table, First-order RC circuit step and impulse response, Cascade/Parallel LTI combinations, Invertibility and Stability conditions from $h(t)$ / $h[n]$.

---

## 1. Quick Formula & Concept Reference

### 1.1 Convolution Definitions
- **Continuous-Time (Integral):**
  $$y(t) = x(t) * h(t) = \int_{-\infty}^{\infty} x(\tau) h(t - \tau) \, d\tau = \int_{-\infty}^{\infty} h(\tau) x(t - \tau) \, d\tau$$
- **Discrete-Time (Sum):**
  $$y[n] = x[n] * h[n] = \sum_{k=-\infty}^{\infty} x[k] h[n - k] = \sum_{k=-\infty}^{\infty} h[k] x[n - k]$$

### 1.2 Five Rules of Graphical Continuous-Time Convolution
1. **Change independent variable:** Replace $t$ with dummy variable $\tau \implies x(\tau)$ and $h(\tau)$.
2. **Reflect:** Flip $h(\tau)$ about the vertical axis to form $h(-\tau)$.
3. **Shift:** Shift the flipped signal by $t$ to form $h(t - \tau)$. The leading edge is at $(t + \text{offset})$.
4. **Identify non-overlapping and overlapping intervals:**
   - Look at the leading and trailing edges of $h(t - \tau)$ relative to the boundaries of $x(\tau)$.
   - Define exact boundaries where the mathematical functional form of the overlap changes.
5. **Integrate product over overlap interval only:**
   - For duration $T_1$ rect $*$ duration $T_2$ rect: total base length is $T_1 + T_2$.

### 1.3 Properties of LTI Systems in Terms of $h(t)$ / $h[n]$
- **Memoryless:** $h(t) = K \delta(t)$ (CT) or $h[n] = K \delta[n]$ (DT).
- **Causality:** $h(t) = 0$ for all $t < 0$, or $h[n] = 0$ for all $n < 0$.
- **BIBO Stability:**
  $$\int_{-\infty}^{\infty} |h(t)| \, dt < \infty \quad \text{(CT)}, \qquad \sum_{n=-\infty}^{\infty} |h[n]| < \infty \quad \text{(DT)}$$
- **Step Response $s(t)$ / $s[n]$:**
  $$s(t) = \int_{-\infty}^{t} h(\tau) \, d\tau \implies h(t) = \frac{ds(t)}{dt}$$
  $$s[n] = \sum_{k=-\infty}^{n} h[k] \implies h[n] = s[n] - s[n - 1]$$

---

## 2. Section A: Actual Previous Year Questions (PYQs)

### Problem 3.1 (W24 Midsem, Q4a & Q4b — 6 Marks)
**Statement:**  
1. An uncharged first-order RC low-pass filter (resistor $R$, capacitor $C$, output taken across the capacitor) is excited by an input voltage $x(t)$. Obtain the step response $s(t)$ and hence the impulse response $h(t)$ of the system.
2. If the input is a pulse of unit height and width $2$ defined by:
   $$x(t) = \begin{cases} 1, & 0 \le t \le 2 \\ 0, & \text{otherwise} \end{cases}$$
   Determine the analytical expression for the output voltage $y(t)$ and sketch it neatly.

**Step-by-Step Solution:**

1. **Step Response and Impulse Response:**
   - The circuit differential equation is:
     $$R C \frac{dy(t)}{dt} + y(t) = x(t) \implies \frac{dy(t)}{dt} + \frac{1}{RC}y(t) = \frac{1}{RC}x(t)$$
   - When input is a unit step $x(t) = u(t)$, solving with initial condition $y(0^-) = 0$:
     $$s(t) = (1 - e^{-t/RC}) u(t)$$
   - The impulse response is the time-derivative of the step response:
     $$h(t) = \frac{d}{dt} s(t) = \frac{d}{dt}\left[(1 - e^{-t/RC}) u(t)\right]$$
     $$h(t) = \frac{1}{RC} e^{-t/RC} u(t) + (1 - e^{-0})\delta(t) = \mathbf{\frac{1}{RC} e^{-t/RC} u(t)}$$

2. **Output for Pulse Input of Width 2:**
   - Decompose pulse into two steps:
     $$x(t) = u(t) - u(t - 2)$$
   - By LTI linearity and time-invariance, the response to $x(t)$ is simply the superposition of shifted step responses:
     $$y(t) = s(t) - s(t - 2)$$
   - Substitute $s(t) = (1 - e^{-t/RC})u(t)$:
     $$y(t) = (1 - e^{-t/RC})u(t) - \left(1 - e^{-(t - 2)/RC}\right)u(t - 2)$$

3. **Piecewise Formulation:**
   - **Interval 1: $t < 0$:** Neither step has activated.
     $$y(t) = \mathbf{0}$$
   - **Interval 2: $0 \le t < 2$:** First step is active, second step is zero:
     $$y(t) = \mathbf{1 - e^{-t/RC}}$$
     *(Capacitor charges exponentially toward $1$, reaching peak value $1 - e^{-2/RC}$ at $t = 2$.)*
   - **Interval 3: $t \ge 2$:** Both steps are active:
     $$y(t) = (1 - e^{-t/RC}) - \left(1 - e^{-(t - 2)/RC}\right) = e^{-(t - 2)/RC} - e^{-t/RC}$$
     $$y(t) = \mathbf{\left(e^{2/RC} - 1\right) e^{-t/RC}}$$
     *(Capacitor discharges exponentially toward $0$ starting from its peak at $t = 2$.)*

---

### Problem 3.2 (Sept 2022 First Sessional, Q4 & Q5 — 8 Marks)
**Statement:**  
Perform step-by-step graphical convolution of the two signals $x(t)$ and $h(t)$ shown below, where $r$ is a positive constant (last digit of roll number + 1, e.g., take $r = 2$):
- $x(t)$: Rectangular pulse of height $1$ extending from $t = 0$ to $t = r$.
- $h(t)$: Symmetrical triangular pulse of height $1$ extending from $t = -r$ to $t = r$ (peak at $t = 0$).
Further, determine whether $z(t) = \delta(t + r) * x(t) + \delta(t - r) * h(t)$ is an energy or power signal and calculate its respective value.

**Step-by-Step Solution:**

1. **Analytical Expressions:**
   - $x(\tau) = 1$ for $0 \le \tau \le r$, and $0$ elsewhere.
   - $h(\tau) = \begin{cases} 1 + \frac{\tau}{r}, & -r \le \tau \le 0 \\ 1 - \frac{\tau}{r}, & 0 \le \tau \le r \\ 0, & \text{otherwise} \end{cases}$

2. **Graphical Cases for $y(t) = \int x(\tau) h(t - \tau) d\tau$:**
   - $h(t - \tau)$ has support $\tau \in [t - r, t + r]$.
   - The total support of $y(t)$ is $[0 - r, r + r] = [-r, 2r]$. Length is $3r$.

   - **Case 1: $t < -r$:** No overlap.
     $$y(t) = 0$$

   - **Case 2: $-r \le t < 0$:** Overlap is $\tau \in [0, t + r]$. In this region, $t - \tau \le 0$, so $h(t - \tau) = 1 + \frac{t - \tau}{r}$:
     $$y(t) = \int_{0}^{t + r} \left(1 + \frac{t - \tau}{r}\right) d\tau = \left[ \tau + \frac{t\tau}{r} - \frac{\tau^2}{2r} \right]_0^{t+r} = \mathbf{\frac{(t + r)^2}{2r}}$$
     *(At $t = -r \implies y = 0$. At $t = 0 \implies y = r/2$.)*

   - **Case 3: $0 \le t < r$:** Overlap spans across the peak of $h$ (at $\tau = t$):
     $$y(t) = \int_{0}^{t} \left(1 - \frac{t - \tau}{r}\right) d\tau + \int_{t}^{t + r} \left(1 + \frac{t - \tau}{r}\right) d\tau \quad (\text{with upper limit clamped at } r)$$
     $$y(t) = \int_{0}^{t} \left(1 - \frac{t - \tau}{r}\right) d\tau + \int_{t}^{r} \left(1 + \frac{t - \tau}{r}\right) d\tau = \mathbf{r - \frac{t^2}{r} + \frac{t}{2}} \implies \text{smooth concave transition}$$
     *(Peak value occurs inside this interval.)*

   - **Case 4: $r \le t < 2r$:** Overlap is $\tau \in [t - r, r]$. In this region, $t - \tau \ge 0$, so $h(t - \tau) = 1 - \frac{t - \tau}{r}$:
     $$y(t) = \int_{t - r}^{r} \left(1 - \frac{t - \tau}{r}\right) d\tau = \mathbf{\frac{(2r - t)^2}{2r}}$$
     *(At $t = r \implies y = r/2$. At $t = 2r \implies y = 0$.)*

   - **Case 5: $t \ge 2r$:** No overlap $\implies y(t) = 0$.

3. **Energy / Power of $z(t)$:**
   $$z(t) = \delta(t + r) * x(t) + \delta(t - r) * h(t) = x(t + r) + h(t - r)$$
   - $x(t + r)$ is supported on $[-r, 0]$.
   - $h(t - r)$ is supported on $[0, 2r]$.
   - The two pulses do not overlap (except at the single point $t = 0$, which has measure zero).
   - Both are finite-duration pulses $\implies z(t)$ has finite duration $[-r, 2r]$.
   - **Conclusion:** $z(t)$ is an **Energy Signal**, $P = 0$.
   - **Total Energy:**
     $$E_z = \int_{-r}^{0} |x(t+r)|^2 dt + \int_{0}^{2r} |h(t-r)|^2 dt = E_x + E_h$$
     $$E_x = \int_{0}^{r} (1)^2 dt = r$$
     $$E_h = 2 \int_{0}^{r} \left(1 - \frac{t}{r}\right)^2 dt = 2 \left[ -\frac{r}{3}\left(1 - \frac{t}{r}\right)^3 \right]_0^r = \frac{2r}{3}$$
     $$E_z = r + \frac{2r}{3} = \mathbf{\frac{5r}{3} \text{ J}}$$

---

### Problem 3.3 (Sept 2023 Midsem, Q6 — 3 Marks)
**Statement:**  
In an electrical engineering circuit, the applied voltage $v(t)$ results in a load current $i(t)$ governed by:
$$\frac{di(t)}{dt} + 2i(t) = v(t)$$
Assuming the system is initially at rest, find $i(t)$ when $v(t) = 5 e^{-t} u(t)$.

**Step-by-Step Solution:**
1. **Find Impulse Response $h(t)$:**
   $$\frac{dh}{dt} + 2h(t) = \delta(t)$$
   For $t > 0$, $\frac{dh}{dt} + 2h = 0 \implies h(t) = A e^{-2t}$.
   Integrating across $0^- \to 0^+$: $h(0^+) - h(0^-) = 1 \implies A = 1$.
   $$h(t) = e^{-2t} u(t)$$

2. **Compute Convolution $i(t) = v(t) * h(t)$:**
   $$i(t) = \int_{-\infty}^{\infty} v(\tau) h(t - \tau) \, d\tau = \int_{-\infty}^{\infty} 5 e^{-\tau} u(\tau) \cdot e^{-2(t - \tau)} u(t - \tau) \, d\tau$$
   For $t < 0$, $u(t - \tau) = 0$ for $\tau \ge 0 \implies i(t) = 0$.
   For $t \ge 0$:
   $$i(t) = 5 e^{-2t} \int_{0}^{t} e^{-\tau} e^{2\tau} \, d\tau = 5 e^{-2t} \int_{0}^{t} e^{\tau} \, d\tau = 5 e^{-2t} \left[ e^t - 1 \right]$$
   $$i(t) = 5 \left(e^{-t} - e^{-2t}\right) u(t)$$

---

### Problem 3.4 (2020-2021 Midsem, Q4 — 2 Marks)
**Statement:**  
Consider the cascade connection of two LTI systems $S_1$ and $S_2$ with impulse responses:
$$h_1[n] = \sin(8n), \qquad h_2[n] = a^n u[n] \quad (|a| < 1)$$
For the input sequence $x[n] = \delta[n] - a\delta[n - 1]$, determine the overall output sequence $y[n]$.

**Step-by-Step Solution:**
1. By the associative and commutative properties of LTI convolution:
   $$y[n] = x[n] * h_1[n] * h_2[n] = (x[n] * h_2[n]) * h_1[n]$$
2. Evaluate the intermediate convolution $w[n] = x[n] * h_2[n]$:
   $$w[n] = (\delta[n] - a\delta[n - 1]) * (a^n u[n]) = a^n u[n] - a \cdot a^{n-1} u[n - 1]$$
   $$w[n] = a^n u[n] - a^n u[n - 1] = a^n (u[n] - u[n - 1])$$
   Recall the unit impulse identity: $u[n] - u[n - 1] = \delta[n]$.
   $$w[n] = a^0 \delta[n] = \mathbf{\delta[n]}$$
   *(The input $x[n]$ is the exact inverse system of $h_2[n]$!)*
3. Now convolve with $h_1[n]$:
   $$y[n] = w[n] * h_1[n] = \delta[n] * \sin(8n) = \mathbf{\sin(8n)}$$
   *(Notice how recognizing the inverse system avoids doing an intractable summation with $\sin(8n)$!)*

---

## 3. Section B: Exam-Style Similar Practice Problems

### Problem 3.5 (Discrete-Time Flip-Shift Convolution)
**Statement:**  
Compute the convolution $y[n] = x[n] * h[n]$ where:
$$x[n] = \alpha^n u[n], \qquad h[n] = \beta^n u[n] \quad (\alpha \neq \beta)$$

**Solution:**
$$y[n] = \sum_{k=-\infty}^{\infty} x[k] h[n - k] = \sum_{k=-\infty}^{\infty} \alpha^k u[k] \beta^{n-k} u[n - k]$$
- Non-zero range requires $k \ge 0$ and $n - k \ge 0 \implies 0 \le k \le n$.
- If $n < 0$, the range is empty $\implies y[n] = 0$.
- For $n \ge 0$:
  $$y[n] = \beta^n \sum_{k=0}^{n} \left(\frac{\alpha}{\beta}\right)^k = \beta^n \frac{1 - (\alpha/\beta)^{n+1}}{1 - (\alpha/\beta)} = \mathbf{\frac{\beta^{n+1} - \alpha^{n+1}}{\beta - \alpha} u[n] = \frac{\alpha^{n+1} - \beta^{n+1}}{\alpha - \beta} u[n]}$$
- Special Case ($\alpha = \beta$):
  $$y[n] = \alpha^n \sum_{k=0}^{n} 1 = \mathbf{(n + 1)\alpha^n u[n]}$$

---

### Problem 3.6 (Causality and Stability Verification from $h(t)$)
**Statement:**  
For each impulse response below, determine if the LTI system is (i) Causal, (ii) BIBO Stable:
1. $h_1(t) = e^{-3t} u(t - 1)$
2. $h_2(t) = e^{2t} u(-t)$
3. $h_3(t) = u(t) - u(t - 10)$

**Solution:**
1. **$h_1(t) = e^{-3t} u(t - 1)$:**
   - *Causal:* $h_1(t) = 0$ for $t < 1$, which satisfies $h_1(t) = 0$ for $t < 0$. $\implies$ **Causal**.
   - *Stable:* $\int_{-\infty}^{\infty} |h_1(t)| dt = \int_{1}^{\infty} e^{-3t} dt = \frac{e^{-3}}{3} < \infty$. $\implies$ **BIBO Stable**.
2. **$h_2(t) = e^{2t} u(-t)$:**
   - *Causal:* Non-zero for $t < 0$ (e.g. at $t = -1$, $h_2(-1) = e^{-2} \neq 0$). $\implies$ **Non-causal**.
   - *Stable:* $\int_{-\infty}^{0} e^{2t} dt = \left[\frac{e^{2t}}{2}\right]_{-\infty}^0 = \frac{1}{2} < \infty$. $\implies$ **BIBO Stable**.
3. **$h_3(t) = u(t) - u(t - 10)$:**
   - *Causal:* Supported entirely on $[0, 10] \implies h(t) = 0$ for $t < 0$. $\implies$ **Causal**.
   - *Stable:* $\int_{0}^{10} 1 \, dt = 10 < \infty$. Any finite-duration bounded impulse response is **BIBO Stable**.

---

## 4. Section C: Rapid Self-Assessment Drill

| # | Question | Answer |
|---|---|---|
| **D3.1** | What is $x(t) * \delta(t - t_0)$? | $\mathbf{x(t - t_0)}$ (pure time delay) |
| **D3.2** | What is $u(t) * u(t)$? | $\int_0^t 1 \, d\tau = \mathbf{t \cdot u(t)}$ (unit ramp) |
| **D3.3** | What is the convolution of two rectangular pulses of width $T$? | A **triangular pulse of base width $2T$** |
| **D3.4** | Is an LTI system with $h[n] = u[n]$ BIBO stable? | **No**, $\sum_{n=0}^{\infty} 1 = \infty$ (unbounded). |
| **D3.5** | If two stable LTI systems are connected in cascade, is the overall system stable? | **Yes**, $\int |h_1 * h_2| \le \int |h_1| \cdot \int |h_2| < \infty$. |
