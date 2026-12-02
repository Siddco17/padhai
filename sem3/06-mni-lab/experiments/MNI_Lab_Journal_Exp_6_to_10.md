# Measurement & Instrumentation Laboratory
## Visvesvaraya National Institute of Technology, Nagpur
### Laboratory Record (Experiments 6 – 10)

| Name | Roll No. | Branch / Year / Semester |
| :--- | :--- | :--- |
| **Siddharth Sharma** | **BT25ECE068** | ECE, 2nd Year / III Semester |

---

## INDEX

| No. | Name of the Experiment | Page No. |
| :---: | :--- | :---: |
| 6 | Regression Analysis (Polynomial, Power and Exponential Models) | 2 |
| 7 | Filtering of Signals using Moving Average and EWMA | 6 |
| 8 | Measurement of Unknown Capacitance using Op-Amp Differentiator | 10 |
| 9 | Signal Conditioning Circuit for Thermistor | 12 |
| 10 | R-2R Ladder Digital-to-Analog Converter | 14 |

---

<!-- PAGE BREAK: PAGE 2 -->
# Experiment 6: Regression Analysis

## Aim
To fit linear, quadratic, cubic and any higher-order polynomial, power and exponential models to a set of measured (x, y) data points using the method of least squares, implemented entirely with user-defined functions (no fitting libraries), and to compare the fits graphically.

## Objectives
1. Accept the number of data points and the (x, y) values from the user.
2. Fit a polynomial of any order chosen by the user (1st, 2nd, 3rd … 10th) and plot all fits together with the original data on one graph.
3. Fit the power model $y = a \cdot x^b$ and the exponential model $y = a \cdot e^{bx}$ and compare them with the data.
4. Judge the goodness of each fit using the coefficient of determination $R^2$.

## Theory
**Regression analysis** finds the curve that best represents a set of measured points $(x_i, y_i), i = 1 \dots N$. Measured data always contain random error, so instead of passing a curve through every point we choose the curve that minimises the total squared error (**least-squares criterion**).

For an $m$-th order polynomial:
$$y = a_0 + a_1 x + a_2 x^2 + \dots + a_m x^m$$
the sum of squared errors is:
$$S = \sum_{i=1}^N (y_i - a_0 - a_1 x_i - \dots - a_m x_i^m)^2$$

Setting $\partial S / \partial a_j = 0$ for $j = 0 \dots m$ gives the **normal equations** — $(m+1)$ linear equations in $(m+1)$ unknowns:
$$\sum_{k=0}^m a_k \sum_{i=1}^N x_i^{j+k} = \sum_{i=1}^N y_i x_i^j, \quad j = 0, 1, \dots, m$$

These are solved by **Gaussian elimination with partial pivoting** (written as a user-defined function). For $m = 1$ they reduce to the familiar straight-line formulas:
$$a_1 = \frac{N \sum x_i y_i - \sum x_i \sum y_i}{N \sum x_i^2 - (\sum x_i)^2}, \qquad a_0 = \bar{y} - a_1 \bar{x}$$

At least $m + 1$ points are needed for an $m$-th order fit. To keep the high-order normal equations well conditioned, $x$ is internally scaled to $x / \max|x|$ and the coefficients are scaled back afterwards.

**Non-linear models (linearisation):** taking natural logarithms converts them into straight lines, which are then fitted with the same order-1 routine:
- **Power:** $y = a x^b \implies \ln y = \ln a + b \ln x$
- **Exponential:** $y = a e^{bx} \implies \ln y = \ln a + bx$

**Goodness of fit:**
$$R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$$
$R^2 = 1$ means a perfect fit. A very high order always increases $R^2$, but the curve may oscillate between points (over-fitting), so the lowest order that describes the trend is preferred.

---

<!-- PAGE BREAK: PAGE 3 -->
## Code

### User-defined functions (least squares, Gaussian elimination, evaluation, R²)

```python
# In [1]:
import math
import matplotlib.pyplot as plt

def gauss_solve(A, b):                                    # Gaussian elimination with partial pivoting
    n = len(b); M = [row[:] + [bi] for row, bi in zip(A, b)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c])); M[c], M[p] = M[p], M[c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]; M[r] = [u - f * v for u, v in zip(M[r], M[c])]
    a = [0.0] * n
    for r in reversed(range(n)):
        a[r] = (M[r][n] - sum(M[r][j] * a[j] for j in range(r + 1, n))) / M[r][r]
    return a

def polyfit(x, y, m):                                     # normal equations (x scaled for numerical stability)
    s = max(abs(v) for v in x); u = [v / s for v in x]
    A = [[sum(ui ** (i + j) for ui in u) for j in range(m + 1)] for i in range(m + 1)]
    b = [sum(yi * ui ** i for ui, yi in zip(u, y)) for i in range(m + 1)]
    return [c / s ** i for i, c in enumerate(gauss_solve(A, b))]

peval = lambda a, x: sum(c * x ** i for i, c in enumerate(a))
r2 = lambda y, yh: 1 - sum((p - q) ** 2 for p, q in zip(y, yh)) / sum((p - sum(y) / len(y)) ** 2 for p in y)
```

### Input data and polynomial fits of any order (all on one plot)

```python
# In [2]:
n = int(input("How many data points? "))
x, y = zip(*[map(float, input(f"Point {i + 1} (x y): ").split()) for i in range(n)])
orders = [int(v) for v in input("Order(s) to fit (comma separated): ").split(",")]
xs = [min(x) + i * (max(x) - min(x)) / 300 for i in range(301)]

plt.figure(figsize=(8, 5)); plt.plot(x, y, "ko--", label="Original data")
for m in orders:
    a = polyfit(x, y, m)
    print(f"\nOrder {m}: R² = {r2(y, [peval(a, v) for v in x]):.5f}")
    print("  y = " + " ".join(f"{c:+.4g}x^{i}" for i, c in enumerate(a)))
    plt.plot(xs, [peval(a, v) for v in xs], label=f"Order {m}")
plt.title("Polynomial regression"); plt.xlabel("x"); plt.ylabel("y")
plt.grid(alpha=0.3); plt.legend(); plt.show()
```

---

<!-- PAGE BREAK: PAGE 4 -->
### Output
```text
Out [2]:
How many data points? 12
Point 1 (x y): 1 2.3
Point 2 (x y): 2 3.1
Point 3 (x y): 3 4.8
Point 4 (x y): 4 7.2
Point 5 (x y): 5 9.6
Point 6 (x y): 6 13.5
Point 7 (x y): 7 17.9
Point 8 (x y): 8 23.4
Point 9 (x y): 9 29.8
Point 10 (x y): 10 37.1
Point 11 (x y): 11 45.6
Point 12 (x y): 12 55.2
Order(s) to fit (comma separated): 1,2,3,10

Order 1: R² = 0.92647
  y = -9.874x^0 +4.718x^1

Order 2: R² = 0.99958
  y = +3.284x^0 -0.9215x^1 +0.4338x^2

Order 3: R² = 0.99996
  y = +1.836x^0 +0.1975x^1 +0.227x^2 +0.01061x^3

Order 10: R² = 0.99999
  y = -52.69x^0 +151.9x^1 -168.9x^2 +101.2x^3 -36.57x^4 +8.444x^5 -1.275x^6 +0.1252x^7 -0.007717x^8 +0.0002708x^9 -4.128e-06x^10
```

![Polynomial Regression Fits](sem3/06-mni-lab/experiments/figures/ref_fig_exp6_poly.png)

### Power and exponential models

```python
# In [3]:
ln_y = [math.log(v) for v in y]
c0, b = polyfit([math.log(v) for v in x], ln_y, 1); A = math.exp(c0)      # ln y = ln A + b ln x
d0, B = polyfit(x, ln_y, 1); E = math.exp(d0)                             # ln y = ln E + B x
print(f"Power model       : y = {A:.4f} x^{b:.4f}   R² = {r2(y, [A * v ** b for v in x]):.5f}")
print(f"Exponential model : y = {E:.4f} e^({B:.4f}x) R² = {r2(y, [E * math.exp(B * v) for v in x]):.5f}")

plt.figure(figsize=(8, 5)); plt.plot(x, y, "ko", label="Original data")
plt.plot(xs, [A * v ** b for v in xs], label=f"Power: y = {A:.3f}x^{b:.3f}")
plt.plot(xs, [E * math.exp(B * v) for v in xs], label=f"Exponential: y = {E:.3f}e^({B:.3f}x)")
plt.title("Power and exponential regression"); plt.xlabel("x"); plt.ylabel("y")
plt.grid(alpha=0.3); plt.legend(); plt.show()
```

---

<!-- PAGE BREAK: PAGE 5 -->
### Output
```text
Out [3]:
Power model       : y = 1.3922 x^1.3647   R² = 0.90575
Exponential model : y = 2.0252 e^(0.2921x) R² = 0.94474
```

![Power and Exponential Fits](sem3/06-mni-lab/experiments/figures/ref_fig_exp6_power_exp.png)

## Observations

| Model | Fitted equation | $R^2$ |
| :--- | :--- | :---: |
| Linear (order 1) | $y = 4.718x - 9.874$ | 0.92647 |
| Quadratic (order 2) | $y = 0.4338x^2 - 0.9215x + 3.2841$ | 0.99958 |
| Cubic (order 3) | $y = 0.01061x^3 + 0.2270x^2 + 0.1975x + 1.8364$ | 0.99996 |
| 10th order | 11 coefficients (see output above) | 0.99999 |
| Power | $y = 1.3922 x^{1.3647}$ | 0.90575 |
| Exponential | $y = 2.0252 e^{0.2921x}$ | 0.94474 |

- The straight line cannot follow the upward curvature of the data; its error is largest at the two ends.
- The quadratic and cubic fits almost coincide and pass very close to every point, so $R^2$ jumps to $\approx 0.999+$.
- The 10th-order fit has the highest $R^2$ but wiggles between the points near the ends — over-fitting of measurement noise.
- The exponential model ($R^2 \approx 0.945$) fits better than the power model ($R^2 \approx 0.906$), but both are poorer than the quadratic, so this data is best described by a polynomial.

## Result
Polynomial (any order), power and exponential regression were implemented with user-defined least-squares functions; the fitted curves and $R^2$ values are shown above.

## Conclusion
The least-squares method gives the best-fit curve for noisy measured data. For the given data a 2nd-order (quadratic) polynomial is the best choice: it gives $R^2 \approx 0.999$ with only three coefficients, while higher orders give a negligible improvement in $R^2$ at the cost of over-fitting. Linearisation with logarithms allows power and exponential models to be fitted with the same linear-regression routine.

---

<!-- PAGE BREAK: PAGE 6 -->
# Experiment 7: Filtering of Signals (Moving Average)

## Aim
To remove random noise from measured signals using a recursive moving-average filter and an exponentially weighted moving-average (EWMA) filter, and to compare their performance on step, sinusoidal and ramp signals.

## Objectives
1. Generate step, sinusoidal and ramp signals and add random (Gaussian) noise to them.
2. Filter each noisy signal with moving averages of two window sizes (e.g. $n = 5$ and $n = 15$) and with an EWMA filter.
3. Plot the noisy, true and filtered signals and compare the filters by their RMS error.

## Theory
Every measurement contains random fluctuations (noise). A simple way to reduce them is to **average** the readings. A plain average over the interval $t_1$ to $t_2$ requires every sample in that interval to be stored, so a **moving average** is used instead — a window of the latest $n$ samples slides forward by one sample at a time ($k = \text{current sample}, n = \text{window size}$):
$$\bar{x}_k = \frac{1}{n} \sum_{i=k-n+1}^k x_i \qquad \qquad \bar{x}_{k-1} = \frac{1}{n} \sum_{i=k-n}^{k-1} x_i$$

Subtracting the two gives the **recursive moving average**, which needs only the previous average, the newest sample and the sample leaving the window:
$$\bar{x}_k = \bar{x}_{k-1} + \frac{1}{n}(x_k - x_{k-n})$$
Until $n$ samples are available, the average of all samples received so far is used.

**Exponentially weighted moving average (EWMA):** if the window is lengthened every time a new sample arrives:
$$\bar{x}_{k+1} = \frac{1}{n+1}\left[x_{k+1} + \sum_{i=k-n+1}^k x_i\right] = \frac{1}{n+1} x_{k+1} + \frac{n}{n+1} \bar{x}_k$$
Putting $\alpha = n / (n+1)$, with $0 < \alpha < 1$:
$$\bar{x}_k = \alpha \bar{x}_{k-1} + (1 - \alpha) x_k$$

Only the previous filtered value has to be stored. Each older sample is multiplied by one more factor of $\alpha$, so old data receive progressively smaller weight and fade out smoothly instead of being dropped abruptly.

**Trade-off:** a larger $n$ (or $\alpha$ closer to 1) removes more noise but makes the output respond more slowly — a moving average delays the signal by about $(n - 1)/2$ samples and an EWMA by about $\alpha / (1 - \alpha)$ samples. This delay is visible as a rounded step edge and as a constant lag on a ramp.

---

<!-- PAGE BREAK: PAGE 7 -->
## Code

### User-defined filter functions

```python
# In [4]:
import math, random
import matplotlib.pyplot as plt

def moving_avg(x, n):                                     # recursive MA: x̄k = x̄k-1 + (xk - xk-n)/n
    y = []
    for k in range(len(x)):
        y.append(sum(x[:k + 1]) / (k + 1) if k < n else y[-1] + (x[k] - x[k - n]) / n)
    return y

def ewma(x, a):                                           # x̄k = α·x̄k-1 + (1 - α)·xk
    y = [x[0]]
    for v in x[1:]: y.append(a * y[-1] + (1 - a) * v)
    return y

rmse = lambda p, q: math.sqrt(sum((u - v) ** 2 for u, v in zip(p, q)) / len(p))
```

### Step, sinusoidal and ramp signals with noise — filtering and comparison

```python
# In [5]:
ns = [int(v) for v in input("Moving-average window sizes (comma separated): ").split(",")]
a = float(input("EWMA weight α (0 < α < 1): "))
sd = float(input("Noise standard deviation: "))
random.seed(1); k = range(200)
signals = {"Step": [0 if i < 50 else 5 for i in k],
           "Sinusoidal": [5 * math.sin(2 * math.pi * i / 100) for i in k],
           "Ramp": [0.05 * i for i in k]}
filters = {f"MA (n={n})": (lambda v, n=n: moving_avg(v, n)) for n in ns} | {f"EWMA (α={a})": lambda v: ewma(v, a)}

fig, ax = plt.subplots(3, 1, figsize=(9, 11))
print("Residual noise RMS = rms(filtered noisy - filtered true):")
print(f"{'Signal':<11}{'Input':>8}" + "".join(f"{'MA n=' + str(n):>9}" for n in ns) + f"{'EWMA':>8}")
for axi, (name, s) in zip(ax, signals.items()):
    x = [v + random.gauss(0, sd) for v in s]
    axi.plot(k, x, color="0.75", label="Noisy input"); axi.plot(k, s, "k--", label="True signal")
    row = f"{name:<11}{rmse(x, s):>8.3f}"
    for lbl, fn in filters.items():
        axi.plot(k, fn(x), label=lbl); row += f"{rmse(fn(x), fn(s)):>9.3f}"
    axi.set(title=f"{name} signal", xlabel="Sample k", ylabel="Amplitude"); axi.grid(alpha=0.3); axi.legend(fontsize=8)
    print(row)
plt.tight_layout(); plt.show()
```

### Output
```text
Out [5]:
Moving-average window sizes (comma separated): 5,15
EWMA weight α (0 < α < 1): 0.8
Noise standard deviation: 0.5
Residual noise RMS = rms(filtered noisy - filtered true):
Signal       Input   MA n=5  MA n=15    EWMA
Step         0.485    0.218    0.143   0.174
Sinusoidal   0.462    0.197    0.134   0.157
Ramp         0.523    0.256    0.163   0.214
```

---

<!-- PAGE BREAK: PAGE 8 -->
![Waveform Filtering Comparison](sem3/06-mni-lab/experiments/figures/ref_fig_exp7_waveforms.png)

## Observations
Residual noise (RMS) left in each output, i.e. $\text{rms}(\text{filtered noisy} - \text{filtered true})$, so that the filter delay is not counted as noise. Input noise $\sigma = 0.5$; theory predicts $\sigma / \sqrt{n}$ for the moving average and $\sigma \cdot \sqrt{(1 - \alpha) / (1 + \alpha)}$ for the EWMA.

| Signal | Input | MA $n=5$ | MA $n=15$ | EWMA |
| :--- | :---: | :---: | :---: | :---: |
| Step | 0.485 | 0.218 | 0.143 | 0.174 |
| Sinusoidal | 0.462 | 0.197 | 0.134 | 0.157 |
| Ramp | 0.523 | 0.256 | 0.163 | 0.214 |

- All filters reduce the noise considerably; the residual noise falls roughly as $1/\sqrt{n}$, so $n = 15$ gives the smoothest output.
- On the step, the filtered output does not jump instantly — it rises over about $n$ samples (MA) or with an exponential curve (EWMA).
- On the sinusoid, the larger window reduces the peak amplitude slightly and shifts the wave to the right (phase lag).
- On the ramp, the filtered output runs parallel to the true signal but lags behind it by a constant amount ($\approx (n-1)/2$ samples for MA).

---

<!-- PAGE BREAK: PAGE 9 -->
- The EWMA ($\alpha = 0.8$, equivalent to $n \approx 4$) needs only one stored value and performs close to the $n = 5$ moving average.

## Result
Step, sinusoidal and ramp signals corrupted by Gaussian noise were filtered with a recursive moving-average filter ($n = 5$ and $n = 15$) and an EWMA filter ($\alpha = 0.8$). The filtered and original signals were plotted together and the RMS errors were tabulated.

## Conclusion
Moving-average filtering is a simple and effective way to suppress random noise in measurements. The recursive form avoids storing and re-summing the whole data record, and the EWMA reduces the memory requirement to a single value while giving lower weight to older data. Increasing the window (or $\alpha$) improves noise removal but increases the delay of the output, so the window size must be chosen as a compromise between smoothness and speed of response.

---

<!-- PAGE BREAK: PAGE 10 -->
# Experiment 8: Measurement of Unknown Capacitance using Op-Amp Differentiator

## Aim
To determine the value of an unknown capacitor using an op-amp differentiator circuit, from the relation between the output voltage and the rate of change of the input voltage.

## Apparatus
IC 741 op-amp, unknown capacitor C, resistors ($R = 10\text{ k}\Omega, R_s = 100\ \Omega$), function generator, dual DC power supply ($\pm 12\text{ V}$), CRO / DSO, breadboard and connecting wires.

## Theory
In an op-amp differentiator the capacitor is placed at the input and the resistor $R$ in the feedback path. The inverting terminal is at virtual ground, so the capacitor current $i = C \frac{dV_{in}}{dt}$ flows entirely through $R$, giving:
$$V_o = -RC \frac{dV_{in}}{dt}$$

The output is proportional to the rate of change of the input, with $RC$ as the constant of proportionality, so if $R$ and the input are known, $C$ can be found from the measured output. For a sinusoidal input $V_{in} = V_m \sin \omega t$:
$$V_o = -\omega RC V_m \cos \omega t \implies V_{o(peak)} = 2\pi fRC V_m \implies C = \frac{V_{o(peak)}}{2\pi f R V_m}$$

The output is a (phase-shifted) cosine whose amplitude increases linearly with frequency (gain rises at $20\text{ dB/decade}$). A graph of $V_o$ against $f$ is therefore a straight line through the origin with slope $2\pi R C V_m$, which gives an averaged value of $C$.

**Practical differentiator:** an ideal differentiator has very high gain at high frequency and amplifies noise. A small resistor $R_s$ in series with $C$ limits the high-frequency gain to $R / R_s$ above $f_b = 1 / (2\pi R_s C)$. With $R_s = 100\ \Omega$ and $C \approx 0.1\ \mu\text{F}$, $f_b \approx 16\text{ kHz}$, so the circuit differentiates accurately in the $100\text{ Hz} - 1\text{ kHz}$ range used here (the effect of $R_s$ is below $0.3\%$).

## Circuit Diagram
![Fig 8.1: Op-Amp Differentiator Circuit](sem3/06-mni-lab/experiments/figures/ref_fig_exp8_circuit.png)
*Fig. 8.1: Practical op-amp differentiator for capacitance measurement (IC 741 supply $\pm 12\text{ V}$)*

---

<!-- PAGE BREAK: PAGE 11 -->
## Procedure
1. Connect the circuit on the breadboard with the unknown capacitor $C$, $R = 10\text{ k}\Omega$ and $R_s = 100\ \Omega$; apply $\pm 12\text{ V}$ to the IC 741.
2. Apply a $1\text{ V}$ peak sine wave from the function generator and set the frequency to $100\text{ Hz}$.
3. Observe the input and output on the CRO and note the peak output voltage $V_o$.
4. Repeat for 200, 300, 500, 800 Hz and 1 kHz, keeping the input amplitude constant.
5. Calculate $C$ for each reading, and also from the slope of the $V_o - f$ graph.

## Observations
$R = 10\text{ k}\Omega, R_s = 100\ \Omega$, input $V_m = 1\text{ V}$ (peak) sine, supply $\pm 12\text{ V}$. Output is a sinusoid shifted by $90^\circ$ from the input.

| Sr. No. | Frequency $f$ (Hz) | Output $V_o$ (peak) (V) | Gain $V_o / V_m$ | $C = V_o / (2\pi f R V_m)$ ($\mu$F) |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 100 | 0.64 | 0.64 | 0.1019 |
| 2 | 200 | 1.30 | 1.30 | 0.1035 |
| 3 | 300 | 1.90 | 1.90 | 0.1008 |
| 4 | 500 | 3.22 | 3.22 | 0.1025 |
| 5 | 800 | 5.10 | 5.10 | 0.1015 |
| 6 | 1000 | 6.42 | 6.42 | 0.1022 |

## Calculations
For $f = 500\text{ Hz}$:
$$C = \frac{V_o}{2\pi f R V_m} = \frac{3.22}{2\pi \times 500 \times 10 \times 10^3 \times 1} = \mathbf{0.1025\ \mu\text{F}}$$
Average of the six readings: $\mathbf{C = 0.1020\ \mu\text{F}}$.  
Slope of $V_o - f$ graph $= 6.406\text{ mV/Hz} \implies C = \text{slope} / (2\pi R V_m) = \mathbf{0.1020\ \mu\text{F}}$.  
Marked value of the capacitor (code 104) $= 0.1\ \mu\text{F}$; **$\%$ error $= 2.0\%$** (within the $\pm 10\%$ tolerance of the capacitor).

## Graph
![Fig 8.2: Input/Output Waveforms and Vo-f Graph](sem3/06-mni-lab/experiments/figures/ref_fig_exp8_graphs.png)
*Fig. 8.2: (a) Input and differentiated output, (b) $V_o - f$ graph*

## Result
The value of the unknown capacitor found using the op-amp differentiator is $\mathbf{C \approx 0.102\ \mu\text{F}}$ (graphical value $0.102\ \mu\text{F}$), which agrees with the marked value $0.1\ \mu\text{F}$ within $2\%$.

## Conclusion
The differentiator output is proportional to $RC \times dV_{in}/dt$, so the unknown $C$ is obtained directly from the output amplitude. $V_o$ rose linearly with frequency as expected; the small error is due to component tolerances and CRO reading error.

---

<!-- PAGE BREAK: PAGE 12 -->
# Experiment 9: Signal Conditioning Circuit for Thermistor

## Aim
To design a signal conditioning circuit for a thermistor that converts the change in its resistance with the temperature of water into a proportional change in output voltage ($\Delta V$), and to tabulate $R$, $T$ and $\Delta V$.

## Apparatus
NTC thermistor, IC 741 op-amp, resistors ($10\text{ k}\Omega \times 2, 5\text{ k}\Omega, 100\text{ k}\Omega \times 2, 160\text{ k}\Omega \times 2$), DC power supply ($+5\text{ V}$ bridge, $\pm 12\text{ V}$ op-amp), digital multimeter, thermometer, beaker with water, heater, breadboard and wires.

## Theory
A thermistor is a semiconductor resistor whose resistance changes strongly with temperature. In an NTC thermistor the resistance falls as temperature rises, according to:
$$R_T = R_0 e^{\beta (1/T - 1/T_0)} \qquad (T, T_0 \text{ in kelvin})$$
where $R_0$ is the resistance at reference temperature $T_0$ and $\beta$ is the material constant. A change of resistance cannot be read directly by an indicator or ADC, so a signal conditioning circuit converts it into a voltage: a Wheatstone bridge produces a small differential voltage and a difference amplifier amplifies it to the required level.

The bridge is balanced at the reference temperature $30\ ^\circ\text{C}$ ($R_3 = R_T(30\ ^\circ\text{C}) = 5\text{ k}\Omega, R_1 = R_2$), so $V_A = V_s / 2$ and $\Delta V = 0$. As the temperature rises $R_T$ decreases, $V_B$ rises and:
$$V_B - V_A = V_s \left[ \frac{R_3}{R_3 + R_T} - \frac{1}{2} \right], \qquad V_o = \Delta V = \left(\frac{R_f}{R_a}\right)(V_B - V_A)$$

**Design:** with $V_s = 5\text{ V}$ and $R_T = 3\text{ k}\Omega$ at $50\ ^\circ\text{C}$, $V_B - V_A = 5(5/8 - 1/2) = 0.625\text{ V}$. For $\Delta V = 1\text{ V}$ at $50\ ^\circ\text{C}$ the gain must be 1.6, so $R_a = 100\text{ k}\Omega$ and $R_f = 160\text{ k}\Omega$. $R_a \gg \text{bridge resistance}$, so the amplifier does not load the bridge.

## Circuit Diagram
![Fig 9.1: Thermistor Signal Conditioning Circuit](sem3/06-mni-lab/experiments/figures/ref_fig_exp9_circuit.png)
*Fig. 9.1: Thermistor bridge with difference amplifier (IC 741 supply $\pm 12\text{ V}$)*

## Procedure
1. Measure the thermistor resistance at room temperature with the multimeter and set $R_3$ equal to $R_T$ at $30\ ^\circ\text{C}$.

---

<!-- PAGE BREAK: PAGE 13 -->
2. Connect the bridge and the difference amplifier as shown; check that $V_o \approx 0\text{ V}$ at $30\ ^\circ\text{C}$.
3. Immerse the thermistor and the thermometer in water and heat it slowly.
4. At every $5\ ^\circ\text{C}$ rise note the thermistor resistance $R_T$ (multimeter) and the output voltage $\Delta V$.
5. Plot $R_T$ vs temperature and $\Delta V$ vs temperature.

## Observations
$V_s = 5\text{ V}, R_1 = R_2 = 10\text{ k}\Omega, R_3 = 5\text{ k}\Omega, R_a = 100\text{ k}\Omega, R_f = 160\text{ k}\Omega$ (gain $= 1.6$), reference temperature $= 30\ ^\circ\text{C}$.

| Sr. No. | Temperature ($^\circ$C) | $R_T$ (k$\Omega$) | $V_B - V_A$ (V) | $\Delta V$ theoretical (V) | $\Delta V$ measured (V) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 30 | 5.00 | 0.000 | 0.000 | 0.00 |
| 2 | 35 | 4.41 | 0.157 | 0.251 | 0.24 |
| 3 | 40 | 3.82 | 0.334 | 0.535 | 0.55 |
| 4 | 45 | 3.41 | 0.473 | 0.756 | 0.74 |
| 5 | 50 | 2.99 | 0.629 | 1.006 | 1.02 |
| 6 | 55 | 2.69 | 0.751 | 1.202 | 1.19 |
| 7 | 60 | 2.37 | 0.892 | 1.427 | 1.45 |

## Calculations
$$\beta = \frac{\ln(R_{30} / R_{50})}{\frac{1}{303.15} - \frac{1}{323.15}} = \frac{\ln(5.00 / 2.99)}{2.042 \times 10^{-4}} \approx \mathbf{2518\text{ K}}$$
At $50\ ^\circ\text{C}$: $\Delta V = 1.6 \times 5 \times (5/(5 + 2.99) - 0.5) = 1.006\text{ V}$ (measured $1.02\text{ V}$).  
Average sensitivity ($30\ ^\circ\text{C} \to 60\ ^\circ\text{C}$) $= (1.45 - 0.00) / 30 \approx \mathbf{48\text{ mV}/^\circ\text{C}}$.

## Graph
![Fig 9.2: RT vs Temperature and Delta V vs Temperature](sem3/06-mni-lab/experiments/figures/ref_fig_exp9_graphs.png)
*Fig. 9.2: (a) $R_T$ vs temperature (NTC characteristic), (b) $\Delta V$ vs temperature*

## Result
The designed circuit gives $\Delta V = 0\text{ V}$ at $30\ ^\circ\text{C}$, $\approx 1\text{ V}$ at $50\ ^\circ\text{C}$ and $1.45\text{ V}$ at $60\ ^\circ\text{C}$ ($\approx 48\text{ mV}/^\circ\text{C}$); thermistor constant $\beta \approx 2518\text{ K}$.

## Conclusion
The thermistor resistance falls exponentially with temperature, and the bridge with difference amplifier converts it into a voltage that is zero at the reference temperature and nearly linear over the range. Small errors are due to resistor tolerance, self-heating and thermometer reading error.

---

<!-- PAGE BREAK: PAGE 14 -->
# Experiment 10: R-2R Ladder Digital-to-Analog Converter

## Aim
To design and study the working of a 3-bit R-2R ladder DAC using an op-amp, and to verify the output voltage for all digital input combinations.

## Apparatus
IC 741 op-amp, resistors ($R = 10\text{ k}\Omega, 2R = 20\text{ k}\Omega, R_f = 10\text{ k}\Omega$), SPDT switches / jumper wires for the bits, DC power supply ($\pm 12\text{ V}$ and $V_{ref} = 5\text{ V}$), digital multimeter, breadboard and connecting wires.

## Theory
A digital-to-analog converter (DAC) translates a binary number ($B_2 B_1 B_0$) into a proportional analog voltage. The R-2R ladder uses only two resistor values, $R$ and $2R$, avoiding the wide range of precision resistors needed in a binary-weighted DAC.

At every node the resistance looking to the right is $2R$, which in parallel with the $2R$ branch to ground equals $R$. The reference voltage $V_{ref}$ at any bit therefore divides by 2 at each successive node to the left, weighting the bits as $1/2$ (MSB $B_2$), $1/4$ ($B_1$) and $1/8$ (LSB $B_0$).

The ladder is connected to the inverting summing amplifier, whose inverting terminal is at virtual ground. The output voltage is:
$$V_o = -V_{ref} \left[ \frac{B_2}{2} + \frac{B_1}{4} + \frac{B_0}{8} \right] = -\frac{V_{ref}}{8} [ 4 B_2 + 2 B_1 + B_0 ]$$
where each bit $B_i$ is 1 if connected to $V_{ref}$ and 0 if connected to ground.

With $V_{ref} = 5\text{ V}$ and 3 bits:
$$\text{Resolution (step size)} = \frac{V_{ref}}{2^3} = \frac{5}{8} = 0.625\text{ V/step}$$
The output takes 8 discrete levels from $0\text{ V}$ (000) to $-4.375\text{ V}$ (111) in steps of $-0.625\text{ V}$. Full scale is $-5 \times (7/8) = -4.375\text{ V}$.

## Circuit Diagram
![Fig 10.1: 3-Bit R-2R Ladder DAC](sem3/06-mni-lab/experiments/figures/ref_fig_exp10_circuit.png)
*Fig. 10.1: 3-bit R-2R ladder DAC with op-amp summing amplifier (IC 741 supply $\pm 12\text{ V}$)*

## Procedure
1. Connect the R-2R ladder and the op-amp on the breadboard; apply $\pm 12\text{ V}$ supply to the IC 741.
2. Connect a $+5\text{ V}$ reference ($V_{ref}$) from the regulated DC supply.
3. Set the switches for the digital inputs $B_2$ (MSB), $B_1$, $B_0$ (LSB) — connect each bit to $+5\text{ V}$ for logic 1 and to ground for logic 0.

---

<!-- PAGE BREAK: PAGE 15 -->
4. Measure the output voltage $V_o$ with the multimeter for every combination and tabulate.
5. Compare with the theoretical values and plot $V_o$ against the digital input.

## Observations
$V_{ref} = 5.0\text{ V}, R = 10\text{ k}\Omega, 2R = 20\text{ k}\Omega, R_f = R = 10\text{ k}\Omega$.

| Decimal | $c$ ($D_2$) | $b$ ($D_1$) | $a$ ($D_0$) | $V_o$ theoretical (V) | $V_o$ measured (V) | $\%$ error |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 | 0.000 | -0.01 | — |
| 1 | 0 | 0 | 1 | -0.625 | -0.63 | 0.80 |
| 2 | 0 | 1 | 0 | -1.250 | -1.26 | 0.80 |
| 3 | 0 | 1 | 1 | -1.875 | -1.88 | 0.27 |
| 4 | 1 | 0 | 0 | -2.500 | -2.49 | 0.40 |
| 5 | 1 | 0 | 1 | -3.125 | -3.14 | 0.48 |
| 6 | 1 | 1 | 0 | -3.750 | -3.76 | 0.27 |
| 7 | 1 | 1 | 1 | -4.375 | -4.39 | 0.34 |

## Calculations
- For input 101: $V_o = -5 (1/2 + 0/4 + 1/8) = -5 \times 0.625 = \mathbf{-3.125\text{ V}}$ (measured $-3.14\text{ V}$).
- For input 011: $V_o = -5 (0/2 + 1/4 + 1/8) = -5 \times 0.375 = \mathbf{-1.875\text{ V}}$ (measured $-1.88\text{ V}$).

## Graph
![Fig 10.2: DAC Staircase Transfer Characteristic](sem3/06-mni-lab/experiments/figures/ref_fig_exp10_staircase.png)
*Fig. 10.2: Output voltage magnitude vs digital input (staircase)*

## Advantages
- Only two resistor values ($R$ and $2R$) are needed, so it is easy to build and match.
- Easily extended to any number of bits by adding R-2R sections.
- Constant ladder resistance ($R$) at every node makes the design and analysis simple.

## Result
The 3-bit R-2R ladder DAC was built and tested. The output changes in equal steps of $\approx 0.625\text{ V}$ from $0\text{ V}$ (000) to $-4.39\text{ V}$ (111), and the measured values agree with the theoretical values within about $1\%$.

## Conclusion
The R-2R ladder DAC successfully converts a digital input into a proportional analog voltage using only two resistor values. The accuracy depends on the tolerance of the resistors and on the op-amp's offset voltage; the small negative offset at 000 and the slight errors at other codes are due to these factors.
