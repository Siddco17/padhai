---
tags: [course/sns, summary]
aliases: [SnS summary, SnS cold sheet]
---

# Signals and Systems — cold summary

Sat 28 Nov, 2–5 pm. Read this once if the symbols are still a pile. Worked papers are [[sem3/03-sns/problems/INDEX|the problem sheets]]. The early blocks are also in [[sem3/03-sns/notes/crash-course|the crash course]].

## The whole subject

A **signal** is a number that changes with time, $x(t)$ if time is continuous, $x[n]$ if time is an integer. A **system** turns a signal into another signal.

The course keeps one promise. If the system is linear and time-invariant (an **LTI** system), then one special input — the impulse — determines the response to every input. The output is the **convolution** of the input with that impulse response. Fourier, Laplace, and Z are three ways to look at the same impulse response: as frequencies, or as poles and zeros. Sampling is how a continuous signal becomes a sequence without losing the frequencies you care about.

Continuous-time formulas use integrals, $t$, and $\Omega$. Discrete-time formulas use sums, $n$, and $\omega$. They are cousins. They are not interchangeable.

## 1. Signals, energy, power

**Energy** is the area under the square of the signal. **Power** is that energy averaged over a window that grows without bound.

$$
E=\int_{-\infty}^{\infty}|x(t)|^2\,dt
\qquad
P=\lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}|x(t)|^2\,dt
$$

Discrete time replaces the integral by a sum, and the window $2T$ by $2N+1$.

| Signal | Energy | Power | Class |
|---|---|---|---|
| Pulse of height 1 on $(0,2)$ | $2$ | $0$ | energy |
| Unit step $u(t)$ | $\infty$ | $1/2$ | power |
| Ramp $t$ | $\infty$ | $\infty$ | neither |
| Eternal sinusoid | $\infty$ | finite | power |
| $a^n u[n]$ with $|a|<1$ | $1/(1-|a|^2)$ | $0$ | energy |

A finite-support pulse is an energy signal. Anything that stays large forever and repeats is a power signal. The step’s average power is $1/2$ when the window runs from $-T$ to $T$, because the step is zero on half of it. A one-sided window gives $1$. Write which limit you used.

**Transformations.** For $x(at-b)$, factor $a(t-b/a)$. Scale by $a$ first, then shift by $b/a$. $|a|>1$ compresses. $a<0$ also reverses. Negative amplitude flips the picture upside down. Label every corner of the sketch. The marks are the picture.

**Even and odd.** $x_e=(x(t)+x(-t))/2$, $x_o=(x(t)-x(-t))/2$.

**Period.** A continuous cosine $\cos(\Omega t)$ always repeats, with period $T=2\pi/|\Omega|$. A discrete cosine $\cos(\omega n)$ repeats only when $\omega/(2\pi)$ is a rational number. Then the smallest integer $N$ with $\omega N=2\pi m$ for some integer $m$ is the period. $\cos(2n)$ is not periodic, because $2/(2\pi)$ is irrational. $\cos(0.2\pi n)$ has period $10$.

**Euler.** $e^{j\theta}=\cos\theta+j\sin\theta$. A complex exponential $e^{j\Omega t}$ is a helix; the real part is cosine and the imaginary part is sine. You need it the moment Fourier starts, and you need the finite geometric sum the moment a discrete convolution starts:

$$
\sum_{k=0}^{n}a^k=\frac{1-a^{n+1}}{1-a}\ (a\neq 1),
\qquad
\sum_{k=0}^{\infty}a^k=\frac{1}{1-a}\ (|a|<1).
$$

## 2. Impulse and step

The continuous step $u(t)$ is 0 for $t<0$ and 1 for $t>0$. The discrete step $u[n]$ is 1 for every $n\ge 0$, including 0.

The impulse $\delta(t)$ is a spike of **area 1** at the origin, and 0 everywhere else. It is the derivative of the step. The useful property is sifting: the integral of $x(t)\delta(t-t_0)$ equals $x(t_0)$, provided the impulse sits inside the limits. $\delta[n]$ is simply the sequence that is 1 at $n=0$ and 0 elsewhere, and $\delta[n]=u[n]-u[n-1]$.

Any signal is a stack of scaled, shifted impulses. That is why the response to one impulse determines an LTI system.

## 3. What kind of system is this?

For each property, write two expressions and compare them.

- **Linear:** scaling the input scales the output, and the response to a sum is the sum of the responses. Both must hold. A constant added at the output breaks linearity, because $T(0)$ is no longer 0.
- **Time-invariant:** shift the input by $t_0$, and the output shifts by the same $t_0$. $y(t)=tx(t)$ is linear and time-varying: the $t$ outside treats a shifted input differently from a shifted output.
- **Causal:** the output at time $t$ depends only on the input at time $t$ and earlier. A term $x(t+1)$ is a peek into the future.
- **Memoryless:** the output at $t$ depends only on the input at the same $t$.
- **BIBO stable:** every bounded input produces a bounded output. The step in, a ramp out, is unstable.
- **Invertible:** some other system recovers $x$ from $y$.

On an LTI system the same facts move onto $h$, the impulse response. Causal means $h(t)=0$ for $t<0$ (and $h[n]=0$ for $n<0$). BIBO stable means $\int|h(t)|\,dt$ is finite, or $\sum|h[n]|$ is finite.

## 4. Convolution

The output of an LTI system is the input blended with $h$.

$$
y(t)=\int_{-\infty}^{\infty}x(\tau)\,h(t-\tau)\,d\tau,
\qquad
y[n]=\sum_{k=-\infty}^{\infty}x[k]\,h[n-k].
$$

The procedure is flip one signal, slide it, multiply, and add the overlap. Draw both. Mark where the overlap starts and stops as a function of $t$ or $n$, and write a separate expression on each side of those breakpoints.

Convolution is commutative. An impulse in the middle shifts the other signal: $x(t)*\delta(t-t_0)=x(t-t_0)$. The step is the running integral, so convolving with $u(t)$ integrates.

Tiny discrete case. $x[n]=a^n u[n]$ and $h[n]=u[n]$, with $|a|<1$. For $n<0$ the overlap is empty. For $n\ge 0$,

$$
y[n]=\sum_{k=0}^{n}a^k=\frac{1-a^{n+1}}{1-a}.
$$

## 5. Fourier

A **periodic** signal is a sum of harmonically related complex exponentials. That is a Fourier **series**, a line spectrum: energy only at $0,\pm\omega_0,\pm 2\omega_0,\ldots$

$$
a_k=\frac{1}{T}\int_{T}x(t)\,e^{-jk\omega_0 t}\,dt,
\qquad \omega_0=\frac{2\pi}{T}.
$$

An **aperiodic** signal that dies away has a Fourier **transform**, a density over every frequency:

$$
X(j\Omega)=\int_{-\infty}^{\infty}x(t)\,e^{-j\Omega t}\,dt,
\qquad
x(t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}X(j\Omega)\,e^{j\Omega t}\,d\Omega.
$$

Discrete time has the same pair of ideas. A periodic sequence has a discrete Fourier series (a finite set of coefficients). A general sequence has the DTFT,

$$
X(e^{j\omega})=\sum_{n=-\infty}^{\infty}x[n]\,e^{-j\omega n},
$$

which is always $2\pi$-periodic in $\omega$, because $e^{j(\omega+2\pi)n}=e^{j\omega n}$.

How they sit together: the series is the transform of a periodic signal, with impulses at the harmonic frequencies. The DFT is a finite, sampled DTFT, used when both time and frequency are finite lists. You need the relationship in words more than a new formula.

Properties that earn marks:

- Linearity: the transform of a sum is the sum of the transforms.
- A shift in time multiplies by a complex exponential ($e^{-j\Omega t_0}$ or $e^{-j\omega n_0}$). A shift in frequency modulates in time.
- Convolution in time is multiplication in frequency, and the reverse. This is why an LTI system becomes $Y=HX$: the frequency response $H$ is the transform of $h$.
- **Parseval:** energy in time equals energy in frequency. For a continuous energy signal, $\int|x|^2\,dt=(1/2\pi)\int|X(j\Omega)|^2\,d\Omega$.
- **Duality:** if you swap the roles of time and frequency in a known pair, you get another pair (with a $2\pi$ and a sign to watch).
- A narrow spike in time is wide in frequency. The Gaussian is the signal that is jointly as concentrated as possible. That is the time–frequency uncertainty fact; the paper wants the sentence, not a proof.

**Delay.** Phase delay at a frequency is $-\angle H/\omega$: how late that sinusoid appears. Group delay is $-d(\angle H)/d\omega$: how late the envelope of a narrow bundle of frequencies appears. A filter with constant group delay in the passband shifts the shape without warping it.

**FIR and IIR.** An FIR system’s $h$ is a finite list, so the output is a finite weighted sum of recent inputs. An IIR system’s $h$ goes on forever, which is what feedback produces. FIR can be made to have exactly linear phase. IIR reaches a sharp cutoff with fewer coefficients, and stability has to be checked.

## 6. Laplace and Z

The Laplace transform lets the exponent have a real part, so signals that grow (and would not have a Fourier transform) still have a transform on part of the $s$-plane:

$$
X(s)=\int_{-\infty}^{\infty}x(t)\,e^{-st}\,dt.
$$

The **region of convergence** is the set of $s$ where that integral is finite. Two different signals can share the same algebraic $X(s)$ and be distinguished only by the ROC. Poles sit outside the ROC. For a right-sided signal the ROC is to the right of the rightmost pole.

The Fourier transform is $X(s)$ evaluated on the imaginary axis, and only when that axis lies inside the ROC.

For a causal LTI system, $h(t)=0$ for $t<0$, so the ROC is a right half-plane. The system is BIBO stable when the $j\Omega$ axis is inside the ROC, which means every pole is in the left half-plane. A pole in the right half-plane makes a causal system unstable. $H(s)=(s+5)/((s+2)(s+3))$ has poles at $-2$ and $-3$, ROC $\mathrm{Re}(s)>-2$ if it is causal, and it is stable.

**Initial value** (causal): $\lim_{t\to 0^+}x(t)=\lim_{s\to\infty}sX(s)$. **Final value**, when it exists: $\lim_{t\to\infty}x(t)=\lim_{s\to 0}sX(s)$. It exists when the poles of $sX(s)$ are in the left half-plane.

The **Z-transform** is the discrete-time cousin:

$$
X(z)=\sum_{n=-\infty}^{\infty}x[n]\,z^{-n}.
$$

The ROC is a ring (possibly infinite) between circles centred at the origin. Causal means the ROC is the outside of a circle, beyond the outermost pole. Stable means the **unit circle** lies in the ROC. The DTFT is $X(z)$ on the unit circle, when the unit circle is inside the ROC.

The algebraic trap: $a^n u[n]$ and $-a^n u[-n-1]$ both have transform $1/(1-az^{-1})$. The first converges for $|z|>|a|$. The second converges for $|z|<|a|$. The ROC is the answer to “which signal?”

Sampling maps a continuous frequency $\Omega$ onto the unit circle by $z=e^{sT}$ with $s=j\Omega$. The imaginary axis becomes the unit circle. The left half-plane becomes the inside of the unit circle.

## 7. Sampling

A continuous signal whose frequencies all lie below $f_{\max}$ is completely determined by its samples if the sampling rate is faster than $2f_{\max}$. That rate is the **Nyquist rate**. Sampling multiplies by an impulse train, which copies the spectrum at every multiple of the sampling frequency. If the copies overlap, high frequencies masquerade as low ones. That overlap is **aliasing**.

Reconstruction, in the ideal case, is a low-pass filter that keeps the centre copy and deletes the others. The impulse response of that ideal filter is a sinc.

A 5 kHz sinusoid has $f_{\max}=5\,\mathrm{kHz}$, so the Nyquist rate is $10\,\mathrm{kHz}$. Sampling at $8\,\mathrm{kHz}$ aliases it. The folded frequency is $|f-kf_s|$ for the integer $k$ that lands inside $[-f_s/2,f_s/2]$.

## Morning card

1. Pulse: energy. Step: power. Ramp: neither. Sketch $x(at-b)$ by factoring $a(t-b/a)$ first.
2. One system, five lines: linear, time-invariant, causal, memoryless, stable.
3. One convolution. Discrete geometric sum $\sum_{k=0}^{n}a^k=(1-a^{n+1})/(1-a)$.
4. Series = lines. Transform = a density. Convolution in time is multiplication in frequency.
5. Nyquist rate $=2f_{\max}$. Slower sampling folds the spectrum.
6. Laplace: causal $\Rightarrow$ ROC to the right of the rightmost pole. Stable $\Rightarrow$ the $j\Omega$ axis is inside the ROC.
7. Z: causal $\Rightarrow$ ROC outside the outermost pole. Stable $\Rightarrow$ the unit circle is inside the ROC. Same algebra, different ROC, different signal.
