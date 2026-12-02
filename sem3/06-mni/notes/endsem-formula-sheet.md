---
tags: [course/mni, endsem]
aliases: [MNI formula sheet]
---

# MNI formula sheet

Blocks 0–7, the ones worked in the crash. Class corners: top-left $R_4$, top-right $R_1$, bottom-right $R_2$, bottom-left $R_3$.

$$
\frac{E_o}{E}=\frac{R_1}{R_1+R_2}-\frac{R_4}{R_4+R_3}
$$

Balance: $R_1/R_2=R_4/R_3$, or $R_1 R_3=R_2 R_4$.

## 0 — Errors

| Word | Line |
|---|---|
| Accuracy | close to the true value |
| Precision | repeats agree |
| Absolute | $\delta A=A_m-A_\mathrm{true}$ |
| Relative | $\varepsilon=\delta A/A_\mathrm{true}$ |
| Gross / systematic / random | blunder / same bias every time / leftover scatter |

Percent of full scale is a fixed number of units. A $0$–$150\,\mathrm{V}$ meter at $\pm 1\%$ FS is $\pm 1.5\,\mathrm{V}$ at every reading.

| How $y$ is built | Limiting relative error |
|---|---|
| $uv$ or $u/v$ | $\varepsilon_u+\varepsilon_v$ |
| $u^n$ | $\|n\|\varepsilon_u$ |
| $k\,u^n v^m$ | $\|n\|\varepsilon_u+\|m\|\varepsilon_v$ |
| $R=P/I^2$ | $\varepsilon_P+2\varepsilon_I$ |
| series $R_s=\sum R_k$ | add absolute errors, then $/R_s$ |
| Wheatstone $R=(P/Q)S$ | $\varepsilon_P+\varepsilon_Q+\varepsilon_S$ |

Do not cancel signs. For $Z=\sqrt{R^2+X^2}$,

$$
\frac{\delta Z}{Z}=\frac{R^2}{Z^2}\varepsilon_R+\frac{X^2}{Z^2}\varepsilon_X.
$$

## 1 — Bridges

$\delta=\Delta R/R$. All arms start at $R$.

| Bridge | Active arms | $E_o/E$ |
|---|---|---|
| Quarter | $R_1=R(1+\delta)$ | $\delta/(4+2\delta)\approx\delta/4$ |
| Half | $R_1=R(1+\delta)$, $R_2=R(1-\delta)$ | $\delta/2$ (exact) |
| Full | $R_1,R_3=R(1+\delta)$; $R_4,R_2=R(1-\delta)$ | $\delta$ (exact) |

Gauge factor: $\mathrm{GF}=(\Delta R/R)/\varepsilon$, so $\delta=\mathrm{GF}\cdot\varepsilon$ and a quarter bridge gives $E_o/E\approx\mathrm{GF}\cdot\varepsilon/4$.

**Thermistor.** $R_T=K\exp(\beta/\theta)$, $\theta$ in kelvin.

$$
\frac{\Delta R_T}{R_T}\approx-\frac{\beta}{\theta^2}\Delta\theta
$$

Small change, thermistor in $R_1$: $E_o/E\approx(1/4)(\Delta R_T/R_T)$. Large change: use $\delta/(4+2\delta)$.

**Deflection design.** Thermistor in $R_4$. Cold balance $R_1/R_2=R_L/R_3$.

$$
\frac{E_o}{E}=\frac{R_L}{R_L+R_3}-\frac{R_T}{R_T+R_3}
$$

$$
R_3=\frac{R_M(R_L+R_H)-2 R_L R_H}{R_L+R_H-2 R_M}
$$

December 2022, $R=0.0585\,e^{3260/\theta}$, $0$–$50^\circ\mathrm{C}$, $0$–$1\,\mathrm{V}$: $R_L=8979$, $R_M=3297$, $R_H=1414$. **Box** $E=2.40\,\mathrm{V}$, $R_3=2337\,\Omega$, $R_1/R_2=3.84$.

**Schering.** $C_x$ series $r_x$. Standard $C_2$. $R_4\parallel C_4$.

$$
C_x=C_2\frac{R_4}{R_3},\qquad r_x=R_3\frac{C_4}{C_2},\qquad D=\omega C_4 R_4
$$

**Maxwell** (parallel $C_4 R_4$, $1<Q<10$): $L_x=R_2 R_3 C_4$, $R_x=R_2 R_3/R_4$, $Q=\omega C_4 R_4$.

**Hay** (series $C_4 R_4$, $Q>10$): $L_x\approx R_2 R_3 C_4$, $Q=1/(\omega C_4 R_4)$.

**Wien**, matched $R$ and $C$: $f=1/(2\pi RC)$ and $R_4=2 R_3$.

**De Sauty:** $C_1/C_2=R_4/R_3$.

**Pot loading.** Tap $k$, pot $R_p$, meter $R_L$ on the lower segment.

$$
\frac{E_o}{E_i}=\frac{k}{1+(R_p/R_L)\,k(1-k)}
$$

Worst at $k=1/2$: $\%_\max=100/(1+4 R_L/R_p)$. $R_L=R_p$ gives 20%. $R_L=10 R_p$ gives 2.4%.

## 2 — Dynamics

First order: $\tau\dot q_o+q_o=K q_i$. Thermometer $\tau=Mc/(hA)$.

| Input | What you quote |
|---|---|
| Step $Q_s$ | $q_o=K Q_s(1-e^{-t/\tau})$. Error $\to 0$. $1\tau$ is 63%, $3\tau$ is ~5% left, $4\tau$ is ~2% left |
| Ramp slope $m$, $K=1$ | steady lag $m\tau$. At finite $t$: $m\tau(1-e^{-t/\tau})$ |
| Sine $\omega$ | $M=1/\sqrt{1+(\omega\tau)^2}$, phase $-\tan^{-1}(\omega\tau)$ |

Second order, unity gain:

$$
\frac{Q_o}{Q_i}=\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}
$$

Sine, $u=\omega/\omega_n$:

$$
M=\frac{1}{\sqrt{(1-u^2)^2+(2\zeta u)^2}},\qquad\phi=-\tan^{-1}\!\left(\frac{2\zeta u}{1-u^2}\right)
$$

Phase goes past $-90^\circ$ for $u>1$. Each tone gets its own $M$ and $\phi$.

Underdamped step: $\omega_d=\omega_n\sqrt{1-\zeta^2}$,

$$
M_p=e^{-\pi\zeta/\sqrt{1-\zeta^2}},\qquad t_s\approx\frac{4}{\zeta\omega_n}\ \text{(2%)}.
$$

## 3 — Regression

Line $y=a_0+a_1 x$:

$$
a_1=\frac{n\sum xy-(\sum x)(\sum y)}{n\sum x^2-(\sum x)^2},\qquad
a_0=\bar y-a_1\bar x
$$

$\sum x^2$ is not $(\sum x)^2$.

Quadratic $y=a+bx+cx^2$:

$$
\begin{aligned}
na+b\sum x+c\sum x^2&=\sum y\\
a\sum x+b\sum x^2+c\sum x^3&=\sum xy\\
a\sum x^2+b\sum x^3+c\sum x^4&=\sum x^2 y
\end{aligned}
$$

Exponential $y=ae^{bx}$: fit $\ln y=\ln a+bx$, then $a=e^{\ln a}$.

## 4 — Capacitive

Parallel plate $C=\varepsilon_0\varepsilon_r A/d$. Gap from rest $d_0$, plate closer by $x$: $C=C_0/(1-x/d_0)$.

Coax level probe, length $\ell$, liquid height $h$, liquid $\varepsilon_r$:

$$
C_h=\frac{2\pi\varepsilon_0}{\ln(b/a)}\big[\ell+(\varepsilon_r-1)h\big]
=C_{h,\min}\left[1+(\varepsilon_r-1)\frac{h}{\ell}\right]
$$

$C_h$ is linear in $h$ and rises as the liquid rises. Empty balance of the deflection bridge:

$$
C_0=C_{h,\min}\frac{R_3}{R_2}
$$

$$
\frac{E_\mathrm{Th}}{V_s}=\frac{1}{1+C_0/C_h}-\frac{1}{1+R_3/R_2}
$$

The bridge fraction is the nonlinear part. Large $R_3/R_2$ makes $E_\mathrm{Th}\approx V_s(R_2/R_3)(C_h/C_{h,\min}-1)$.

Sliding dielectric, insertion $x$, plate length $L$:

$$
C=\frac{\varepsilon_0 w}{d}\big[L+(\varepsilon_r-1)x\big]
$$

## 5 — Meters

PMMC: $T_d=NBA\,I=GI$, $T_c=k\theta$, $\theta=GI/k$. DC only.

Shunt for multiplying factor $m=I/I_m$: $R_{sh}=R_m/(m-1)$.

Series multiplier for $m=V/V_m$: $R_{se}=(m-1)R_m$.

Ayrton string, sized on the **lowest** range:

$$
S=\frac{I_m R_m}{I_\mathrm{low}-I_m},\qquad R_\mathrm{shunt}(I)=\frac{I_m(R_m+S)}{I}
$$

Section between two taps $=$ difference of those two $R_\mathrm{shunt}$ values.

Voltmeter: $R_m=(\mathrm{k}\Omega/\mathrm{V})\times(\text{range})$. Loaded source: $V_L=E_o R_m/(R_m+R_o)$.

## 6 — RTD and thermocouple

RTD: $R=R_0(1+\alpha\Delta T)$. Sensitivity $\alpha R_0$.

Self-heating: $P=V^2/R$, $\tau=C\Delta T/P$. Offset is a first-order step of $\Delta T$. Within 5% at $3\tau$.

Thermocouple measures $\Delta T$, not absolute $T$ alone. Cold junction at $0^\circ\mathrm{C}$:

$$
E=xT+yT^2
$$

With a reference junction and a compensation voltage: $E(T,0)=E(T,T_\mathrm{ref})+E(T_\mathrm{ref},0)$.

## 7 — ADC and DAC

$$
\text{step}=\frac{V_\mathrm{ref}}{2^n}
$$

Word size: codes $=T_\mathrm{span}/\Delta T$, $n=\lceil\log_2(\text{codes})\rceil$. If you choose the reference, $V_\mathrm{ref}\ge k\,T_\mathrm{span}$.

**SAR.** Weights $V_\mathrm{ref}/2,\ V_\mathrm{ref}/4,\ \ldots$. Keep the bit only if the running total does not exceed $V_\mathrm{in}$.

**Dual slope.** $T_2=T_1 V_\mathrm{in}/V_\mathrm{ref}$, $T_\mathrm{conv}=T_1+T_2$. $RC$ cancels.

**Offset binary**, input from $-V_\mathrm{ref}$ to $+V_\mathrm{ref}$:

$$
\mathrm{code}=\frac{V_\mathrm{in}+V_\mathrm{ref}}{2V_\mathrm{ref}}\times 2^n
$$

Zero is $2^{n-1}$.

**Weighted DAC**, 3-bit, MSB on $R$. Output is negative:

$$
V_0=-\frac{R_f}{4R}V\,(4S_3+2S_2+S_1)
$$

**R–2R** uses only $R$ and $2R$. Output still tracks $4S_3+2S_2+S_1$. Flash: $2^n-1$ comparators.
