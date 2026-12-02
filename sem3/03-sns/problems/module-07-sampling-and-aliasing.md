# Module 07: Sampling and Aliasing

> **Aligned Lectures:** Lecture 14 (Sampling of Continuous-Time Signals), Lecture 15 (Sampling of Discrete-Time Signals)  
> **Primary Textbook:** Oppenheim & Willsky, Chapter 7  
> **Key Exam Focus:** Nyquist sampling rate for products and powers of sinc/sinusoidal signals, Frequency spectrum replication sketches ($X_p(j\Omega)$), Aliasing foldback frequency calculations, Downsampling and upsampling in discrete time.

---

## 1. Quick Formula & Concept Reference

### 1.1 Impulse-Train Sampling
- **Time Domain:**
  $$x_p(t) = x(t) \cdot p(t) = x(t) \sum_{n=-\infty}^{\infty} \delta(t - n T_s) = \sum_{n=-\infty}^{\infty} x(n T_s) \delta(t - n T_s)$$
- **Frequency Domain (Replication):**
  $$X_p(j\Omega) = \frac{1}{T_s} \sum_{k=-\infty}^{\infty} X\left(j\left(\Omega - k \Omega_s\right)\right), \qquad \Omega_s = \frac{2\pi}{T_s} = 2\pi f_s$$

### 1.2 Nyquist Sampling Criterion
- For a signal bandlimited to maximum frequency $\Omega_m$ ($f_m$):
  - **No Aliasing condition:**
    $$\Omega_s > 2 \Omega_m \quad \Longleftrightarrow \quad f_s > 2 f_m$$
  - **Nyquist Rate:** $f_{\text{Nyquist}} = \mathbf{2 f_m}$ (minimum theoretical rate for aliasing-free sampling).
  - **Nyquist Interval:** $T_{\text{Nyquist}} = \mathbf{\frac{1}{2 f_m}}$ (maximum spacing between samples).

### 1.3 Ideal Reconstruction
- An ideal low-pass filter (reconstruction filter) with gain $T_s$ and cutoff $\Omega_c = \frac{\Omega_s}{2}$ recovers $x(t)$ perfectly:
  $$H_r(j\Omega) = \begin{cases} T_s, & |\Omega| < \Omega_s/2 \\ 0, & |\Omega| > \Omega_s/2 \end{cases} \implies h_r(t) = \text{sinc}\left(\frac{t}{T_s}\right)$$
- **Whittaker-Shannon Interpolation Formula:**
  $$x(t) = \sum_{n=-\infty}^{\infty} x(n T_s) \text{sinc}\left(\frac{t - n T_s}{T_s}\right)$$

### 1.4 Bandwidth Rules for Composite Signals
| Signal Operation | Bandwidth of Output $W_{\text{out}}$ |
|:---|:---|
| Linear Combination: $a x_1(t) + b x_2(t)$ | $\max(W_1, W_2)$ |
| Multiplication: $x_1(t) \cdot x_2(t)$ | $W_1 + W_2$ (frequency convolution) |
| Power: $x^n(t)$ | $n \cdot W$ |
| Sinc function $\text{sinc}(2B t) = \frac{\sin(2\pi B t)}{2\pi B t}$ | Maximum frequency $f_m = B \text{ Hz}$ ($\Omega_m = 2\pi B \text{ rad/s}$) |
| Note on VNIT notation: $\text{sinc}(a t) = \frac{\sin(\pi a t)}{\pi a t}$ | $f_m = \frac{a}{2} \text{ Hz}$, Nyquist rate $= a \text{ Hz}$ |

---

## 2. Section A: Actual Previous Year Questions (PYQs)

### Problem 7.1 (Nov 2022 Endsem, Q8 — 3 Marks)
**Statement:**  
Find the minimum sampling rate required to sample the following signals to avoid aliasing:
1. $x_1(t) = \sin(200\pi t)$
2. $x_2(t) = \cos^2(200\pi t)$

**Step-by-Step Solution:**

1. **For $x_1(t) = \sin(200\pi t)$:**
   - Angular frequency: $\Omega_1 = 200\pi \text{ rad/s}$.
   - Cyclic frequency: $f_1 = \frac{\Omega_1}{2\pi} = \frac{200\pi}{2\pi} = 100 \text{ Hz}$.
   - The maximum frequency is $f_m = 100 \text{ Hz}$.
   - Nyquist sampling rate:
     $$f_s \ge 2 f_m = 2 \times 100 = \mathbf{200 \text{ Hz}} \quad (\text{or } \Omega_s \ge 400\pi \text{ rad/s})$$

2. **For $x_2(t) = \cos^2(200\pi t)$:**
   - Using trigonometric identity:
     $$\cos^2(200\pi t) = \frac{1 + \cos(400\pi t)}{2} = \frac{1}{2} + \frac{1}{2}\cos(400\pi t)$$
   - The DC component has frequency $0 \text{ Hz}$.
   - The AC component has angular frequency $\Omega = 400\pi \text{ rad/s} \implies f = \frac{400\pi}{2\pi} = 200 \text{ Hz}$.
   - The maximum frequency present in $x_2(t)$ is $f_m = 200 \text{ Hz}$.
   - Nyquist sampling rate:
     $$f_s \ge 2 f_m = 2 \times 200 = \mathbf{400 \text{ Hz}} \quad (\text{or } \Omega_s \ge 800\pi \text{ rad/s})$$

---

### Problem 7.2 (2020-2021 Endsem, Q5a — 4 Marks)
**Statement:**  
For each of the following continuous-time signals, determine the minimum sampling frequency $f_s$ with which the signals need to be sampled for aliasing-free reconstruction:
1. $x_1(t) = \text{sinc}(200t) + 3\text{sinc}^2(120t)$
2. $x_2(t) = \text{sinc}(250t) \cdot \text{sinc}(500t)$
3. $x_3(t) = \text{sinc}^2(400t) \cdot \sin(200t)$

*(Note: In signal analysis, $\text{sinc}(a t) = \frac{\sin(\pi a t)}{\pi a t}$ has maximum frequency $f_m = \frac{a}{2} \text{ Hz}$.)*

**Step-by-Step Solution:**

1. **For $x_1(t) = \text{sinc}(200t) + 3\text{sinc}^2(120t)$:**
   - Component A: $\text{sinc}(200t) \implies f_{m1} = \frac{200}{2} = 100 \text{ Hz}$.
   - Component B: $\text{sinc}(120t)$ has $f = \frac{120}{2} = 60 \text{ Hz}$.
     - Squaring in time corresponds to convolution in frequency, which doubles the bandwidth:
       $$f_{m2} = 2 \times 60 = 120 \text{ Hz}$$
   - For an additive combination, the bandwidth is the maximum of the components:
     $$f_m = \max(f_{m1}, f_{m2}) = \max(100, 120) = \mathbf{120 \text{ Hz}}$$
   - Minimum sampling frequency:
     $$f_s \ge 2 f_m = 2 \times 120 = \mathbf{240 \text{ Hz}}$$

2. **For $x_2(t) = \text{sinc}(250t) \cdot \text{sinc}(500t)$:**
   - Component A: $\text{sinc}(250t) \implies f_{m1} = \frac{250}{2} = 125 \text{ Hz}$.
   - Component B: $\text{sinc}(500t) \implies f_{m2} = \frac{500}{2} = 250 \text{ Hz}$.
   - Multiplication in time causes convolution in frequency $\implies$ bandwidths add:
     $$f_m = f_{m1} + f_{m2} = 125 + 250 = \mathbf{375 \text{ Hz}}$$
   - Minimum sampling frequency:
     $$f_s \ge 2 f_m = 2 \times 375 = \mathbf{750 \text{ Hz}}$$

3. **For $x_3(t) = \text{sinc}^2(400t) \cdot \sin(200t)$:**
   - Component A: $\text{sinc}(400t) \implies f = \frac{400}{2} = 200 \text{ Hz}$.
     - $\text{sinc}^2(400t) \implies f_{mA} = 2 \times 200 = 400 \text{ Hz}$.
   - Component B: $\sin(200t)$ has angular frequency $\Omega = 200 \text{ rad/s} \implies f_{mB} = \frac{200}{2\pi} \approx 31.83 \text{ Hz}$.
   - Multiplying $\text{sinc}^2(400t)$ by $\sin(200t)$ modulates/shifts the spectrum by $\pm f_{mB}$:
     $$f_m = f_{mA} + f_{mB} = 400 + \frac{100}{\pi} \approx \mathbf{431.83 \text{ Hz}}$$
   - Minimum sampling frequency:
     $$f_s \ge 2 f_m = 2\left(400 + \frac{100}{\pi}\right) = \mathbf{800 + \frac{200}{\pi} \approx 863.66 \text{ Hz}}$$

---

### Problem 7.3 (2020-2021 Endsem, Q5b — 5 Marks)
**Statement:**  
Assume the continuous-time signal $f(t) = \text{sinc}(100t) + \cos(150\pi t)$ is sampled using two different sampling frequencies:
- Frequency 1: $f_{s1} = 200 \text{ Hz}$
- Frequency 2: $f_{s2} = 120 \text{ Hz}$
1. What is the maximum frequency present in $f(t)$?
2. Are you going to observe aliasing in either case?
3. What is the perceived frequency of the cosine component after reconstruction in the aliased case?

**Step-by-Step Solution:**

1. **Find Maximum Frequency of $f(t)$:**
   - Term 1: $\text{sinc}(100t) \implies f_1 = \frac{100}{2} = 50 \text{ Hz}$. (Band occupies $[-50, 50] \text{ Hz}$).
   - Term 2: $\cos(150\pi t) \implies \Omega_2 = 150\pi \implies f_2 = \frac{150\pi}{2\pi} = 75 \text{ Hz}$. (Spectral spikes at $\pm 75 \text{ Hz}$).
   - Maximum frequency present in $f(t)$:
     $$f_m = \max(50, 75) = \mathbf{75 \text{ Hz}}$$
   - True Nyquist rate: $f_{\text{Nyquist}} = 2 \times 75 = \mathbf{150 \text{ Hz}}$.

2. **Evaluate Case 1 ($f_{s1} = 200 \text{ Hz}$):**
   - Here $f_{s1} = 200 \text{ Hz} > 150 \text{ Hz}$ (oversampling).
   - The replicas are centered at $k \cdot 200 \text{ Hz}$.
   - The highest frequency of the baseband ($75 \text{ Hz}$) does not overlap with the lowest frequency of the first replica ($200 - 75 = 125 \text{ Hz}$).
   - **Conclusion:** **No aliasing occurs**. Perfect reconstruction is achieved.

3. **Evaluate Case 2 ($f_{s2} = 120 \text{ Hz}$):**
   - Here $f_{s2} = 120 \text{ Hz} < 150 \text{ Hz}$ (undersampling).
   - **Conclusion:** **Aliasing occurs!**
   - Sinc component: Bandwidth is $50 \text{ Hz}$. The first replica starts at $120 - 50 = 70 \text{ Hz} > 50 \text{ Hz}$, so the sinc component by itself would not alias with itself.
   - Cosine component: Located at $f = \pm 75 \text{ Hz}$.
     - When sampled at $f_s = 120 \text{ Hz}$, the apparent folded frequency in the fundamental interval $\left[-\frac{f_s}{2}, \frac{f_s}{2}\right] = [-60, 60] \text{ Hz}$ is:
       $$f_{\text{apparent}} = |75 - 120| = \mathbf{45 \text{ Hz}}$$
     - Notice that $45 \text{ Hz}$ falls strictly inside the sinc band $[-50, 50] \text{ Hz}$!
   - **Effect during reconstruction:**
     - When passed through the reconstruction lowpass filter with cutoff $60 \text{ Hz}$, the original $75 \text{ Hz}$ cosine tone is falsely reproduced as a **$45 \text{ Hz}$ ghost tone**, corrupting the sinc spectrum and producing audible distortion.

---

## 3. Section B: Exam-Style Similar Practice Problems

### Problem 7.4 (Aliasing of High-Frequency Sinusoid)
**Statement:**  
A continuous-time sinusoid $x(t) = \cos(2\pi \cdot 850 t)$ is sampled at $f_s = 500 \text{ Hz}$.
1. Find the discrete-time sequence $x[n]$.
2. If $x[n]$ is passed through an ideal digital-to-analog converter (cutoff $f_s/2 = 250 \text{ Hz}$), what is the reconstructed continuous-time signal $y(t)$?

**Solution:**
1. Substitute $t = n T_s = \frac{n}{f_s} = \frac{n}{500}$:
   $$x[n] = \cos\left(2\pi \cdot 850 \frac{n}{500}\right) = \cos\left(2\pi \cdot 1.7 n\right) = \cos(3.4\pi n)$$
2. Reduce the digital angular frequency to the principal range $(-\pi, \pi]$:
   $$\omega = 3.4\pi = 4\pi - 0.6\pi \equiv -0.6\pi \text{ (or } +0.6\pi \text{ by cosine evenness)}$$
   $$x[n] = \cos(0.6\pi n)$$
3. The apparent cyclic frequency is:
   $$f_{\text{apparent}} = \frac{0.6\pi}{2\pi} \times f_s = 0.3 \times 500 = \mathbf{150 \text{ Hz}}$$
   *(Alternatively: $850 - 2(500) = -150 \implies |-150| = 150 \text{ Hz}$.)*
4. Reconstructed signal:
   $$y(t) = \mathbf{\cos(2\pi \cdot 150 t) = \cos(300\pi t)}$$
   *(An $850 \text{ Hz}$ tone has completely aliased down to $150 \text{ Hz}$.)*

---

## 4. Section C: Rapid Self-Assessment Drill

| # | Question | Answer |
|---|---|---|
| **D7.1** | What is the Nyquist rate for $x(t) = \cos(100\pi t) + \sin(300\pi t)$? | $\mathbf{300 \text{ Hz}}$ ($f_m = 150 \text{ Hz} \implies 2 f_m = 300$). |
| **D7.2** | What is the cutoff frequency of the ideal reconstruction filter for sampling period $T_s$? | $\mathbf{\Omega_c = \frac{\pi}{T_s}}$ (or $f_c = \frac{f_s}{2}$). |
| **D7.3** | If a signal has bandwidth $W$, what is the Nyquist rate of $x^3(t)$? | $\mathbf{6W}$ (bandwidth triples to $3W$, rate is $2 \times 3W$). |
| **D7.4** | What happens in the frequency domain when a discrete-time signal is downsampled by $M$? | Spectrum is stretched by $M$ and $M$ shifted copies are summed: $\frac{1}{M}\sum X(e^{j(\omega-2\pi k)/M})$. |
| **D7.5** | Can aliasing be removed after sampling has already occurred? | **No**, overlapping spectra lose separability permanently. |
