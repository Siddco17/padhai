---
tags: [course/emft, endsem]
---

# Block 1 — Waves, skin depth, power

About 41 marks across May 2026, Summer 2024, and May 2023, and the largest numerical slice of an endsem. Sit this first. May 2026 Q3 (8 marks) and Q3B (5 marks) were derivations. If tomorrow is numerical, those marks are the formulas below. Write the four end results from a blank page; do not spend the morning re-deriving the wave equation.

Back to [[sem3/04-emft/notes/endsem-blocks/00-one-day|the order]].

## Summary

A uniform plane wave has $\mathbf{E}$ and $\mathbf{H}$ perpendicular to each other and to the direction of travel. In a lossless medium the shape is fixed and both fields share one phase. A nonzero conductivity adds a real decay $e^{-\alpha z}$. Skin depth is the distance where that envelope has fallen to $1/e$. Power flow is $\mathbf{E}\times\mathbf{H}$, in W/m², along the direction of travel.

Before any formula, compute $\sigma/(\omega\varepsilon)$.

- Ratio far above 1 (metals, and the Summer 2024 medium with ratio 314): good-conductor trio.
- Ratio far below 1: good dielectric. $\alpha$ is small, $\beta\approx\omega\sqrt{\mu\varepsilon}$, $\eta$ is almost real.
- Ratio near 1 (May 2023 distilled water, ratio 0.45): general square root. The 45° shortcut is the wrong answer there.

## Formulas

Lossless, $\sigma=0$. Travel in $+z$, fields in $x$ and $y$.

$$
v=\frac{1}{\sqrt{\mu\varepsilon}}=\frac{c}{\sqrt{\mu_r\varepsilon_r}},\qquad
\beta=\omega\sqrt{\mu\varepsilon}=\frac{\omega}{v},\qquad
\lambda=\frac{2\pi}{\beta},\qquad
\eta=\sqrt{\frac{\mu}{\varepsilon}}=\eta_0\sqrt{\frac{\mu_r}{\varepsilon_r}}
$$

- $v$ is phase speed, m/s. In free space it is $c$.
- $\beta$ is the phase constant, rad/m. It is the coefficient of $z$ in $\cos(\omega t-\beta z)$.
- $\omega=2\pi f$ is in rad/s. A printed “300 MHz” is $f$, so $\omega=2\pi\times 300\times 10^6$.
- $\eta$ is the intrinsic impedance, ohms. $|\mathbf{E}|/|\mathbf{H}|=\eta$ when $\mathbf{E}$ and $\mathbf{H}$ are the field amplitudes.
- $\mathbf{a}_E\times\mathbf{a}_H=\mathbf{a}_k$. Travel $+z$ and $\mathbf{E}$ along $x$ puts $\mathbf{H}$ along $y$. Travel $+z$ and $\mathbf{E}$ along $y$ puts $\mathbf{H}$ along $-x$.

Time-average power in a lossless medium, with $E_0$ the peak:

$$
\mathbf{S}_{\mathrm{av}}=\frac{E_0^2}{2\eta}\,\mathbf{a}_k
$$

- $\mathbf{S}=\mathbf{E}\times\mathbf{H}$ is instantaneous, W/m².
- The $1/2$ is the average of $\cos^2$. It stays even when the printed function is a sine.

Lossy medium. Do this whenever $\sigma$ is printed.

$$
\frac{\sigma}{\omega\varepsilon}\quad\text{first.}
$$

$$
\alpha=\omega\sqrt{\frac{\mu\varepsilon}{2}}\left[\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}-1\right]^{1/2}
$$

$$
\beta=\omega\sqrt{\frac{\mu\varepsilon}{2}}\left[\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}+1\right]^{1/2}
$$

$$
\eta_c=\sqrt{\frac{j\omega\mu}{\sigma+j\omega\varepsilon}}
$$

- $\alpha$ is attenuation, Np/m. The field amplitude goes as $e^{-\alpha z}$.
- $\beta$ is still rad/m, and it is no longer $\omega/v$ of the lossless line.
- $\gamma=\alpha+j\beta$ is the propagation constant.
- $\delta=1/\alpha$ is the skin depth, metres.
- $\eta_c$ is complex. $|\mathbf{E}|/|\mathbf{H}|=|\eta_c|$, and $\mathbf{H}$ lags $\mathbf{E}$ by the angle of $\eta_c$.
- On a basic calculator: write denominator $\sigma+j\omega\varepsilon$ as magnitude and angle, subtract that angle from $90^\circ$ (the angle of $j\omega\mu$), then halve the angle and take the square root of the magnitude.

Good conductor, only after the ratio test:

$$
\alpha=\beta=\sqrt{\frac{\omega\mu\sigma}{2}},\qquad
\delta=\sqrt{\frac{2}{\omega\mu\sigma}},\qquad
\eta_c=(1+j)\sqrt{\frac{\omega\mu}{2\sigma}}
$$

- $(1+j)$ puts $\eta_c$ at $45^\circ$. $|\eta_c|=\sqrt{\omega\mu/\sigma}$.
- Power at depth $z$, with $E_0$ the peak at $z=0$ and $\theta_\eta$ the angle of $\eta_c$:

$$
S_{\mathrm{av}}(z)=\frac{E_0^2}{2|\eta_c|}\cos\theta_\eta\; e^{-2\alpha z}
$$

The exponent on the power is $-2\alpha z$. The field itself carries only one $\alpha$.

A field that also varies in $x$, as on May 2026 Q4A. In air,

$$
\beta=\sqrt{\left(\frac{\omega}{c}\right)^2-k_x^2}
$$

- $k_x$ is the coefficient inside $\sin(k_x x)$ or $\cos(k_x x)$.
- $\omega/c$ is the free-space wavenumber. Using $\beta=\omega/c$ drops the $x$ variation and is the wrong phase constant.

Polarisation, as a numerical check. Read the two transverse phasors.

- Same phase on both components: linear. May 2023 Q9 is this case, because $(20+j50)$ multiplies $(\mathbf{a}_x+2\mathbf{a}_y)$.
- Equal amplitudes and a $90^\circ$ phase gap: circular.
- Anything else: elliptical.

## Solved PYQs

### May 2023 Q3 — lossless, find $\varepsilon_r$ and $\mathbf{H}$ (2 marks)

$\sigma=0$, $\mu_r=1$,

$$
\mathbf{E}=800\sin(10^6 t-0.01z)\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

Read $\omega=10^6$ rad/s and $\beta=0.01$ rad/m off the sine.

$$
v=\frac{\omega}{\beta}=\frac{10^6}{0.01}=10^8\,\mathrm{m/s}.
$$

With $\mu_r=1$,

$$
\sqrt{\varepsilon_r}=\frac{c}{v}=3,\qquad\varepsilon_r=9.
$$

$$
\eta=\frac{\eta_0}{3}=\frac{120\pi}{3}=125.7\,\Omega.
$$

Travel is $+z$ and $\mathbf{E}$ is along $y$, so $\mathbf{H}$ is along $-x$:

$$
\mathbf{H}=-6.366\sin(10^6 t-0.01z)\,\mathbf{a}_x\quad\mathrm{A/m}.
$$

$800/125.7=6.366$. $\mathbf{B}=\mu_0\mathbf{H}$ if they ask for tesla. They asked for $\mathbf{H}$.

### May 2023 Q9 — 300 MHz free-space phasor (5 marks)

$$
\mathbf{E}_s=(20+j50)(\mathbf{a}_x+2\mathbf{a}_y)e^{-j\beta z}\quad\mathrm{V/m}.
$$

**(a)** Free space, $f=300\,\mathrm{MHz}$.

$$
\omega=2\pi\times 300\times 10^6=1.885\times 10^9\,\mathrm{rad/s},
$$

$$
v=c=3\times 10^8\,\mathrm{m/s},\qquad
\lambda=\frac{c}{f}=1\,\mathrm{m},\qquad
\beta=\frac{2\pi}{\lambda}=2\pi\,\mathrm{rad/m}.
$$

**(b)** $|20+j50|=\sqrt{2900}=53.85$, and $\psi=\tan^{-1}(50/20)=68.20^\circ$. Both components share $\psi$, so the wave is linearly polarised along $\mathbf{a}_x+2\mathbf{a}_y$.

$$
\mathbf{E}=53.85\cos(\omega t-\beta z+\psi)\,(\mathbf{a}_x+2\mathbf{a}_y)\quad\mathrm{V/m}.
$$

At $t=1\,\mathrm{ns}$, $z=10\,\mathrm{cm}$:

$$
\omega t=108.0^\circ,\qquad\beta z=36.0^\circ,
$$

$$
\omega t-\beta z+\psi=140.20^\circ,\qquad\cos 140.20^\circ=-0.7683.
$$

$$
\mathbf{E}=-41.37\,\mathbf{a}_x-82.75\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

**(c)** The direction vector has length $\sqrt{5}$, so the peak field strength is

$$
|\mathbf{E}|_{\max}=53.85\sqrt{5}=120.4\,\mathrm{V/m},
$$

$$
|\mathbf{H}|_{\max}=\frac{120.4}{120\pi}=0.319\,\mathrm{A/m}.
$$

$\mathbf{H}$ points along $\mathbf{a}_z\times(\mathbf{a}_x+2\mathbf{a}_y)=-2\mathbf{a}_x+\mathbf{a}_y$.

### May 2023 Q7 — distilled water, general lossy formula (5 marks)

Printed values: $\mu_r=1$, $\varepsilon_r=50$, $\sigma=20\,\mathrm{S/m}$, $\omega=10^{11}\,\mathrm{rad/s}$. Use 20, even though ordinary distilled water is nowhere near that conductivity.

$$
\omega\varepsilon=10^{11}\times 50\times\frac{10^{-9}}{36\pi}=44.21,
\qquad
\frac{\sigma}{\omega\varepsilon}=\frac{20}{44.21}=0.452.
$$

The ratio is near 1. The good-conductor shortcut would give $\alpha=\sqrt{\omega\mu\sigma/2}=1121\,\mathrm{Np/m}$, about twice the real value.

General formula:

$$
\alpha=520.6\,\mathrm{Np/m},\qquad
\beta=2414\,\mathrm{rad/m},\qquad
\eta_c=50.89\angle 12.17^\circ\,\Omega.
$$

$$
\delta=\frac{1}{\alpha}=1.92\,\mathrm{mm}.
$$

Calculator path for $\eta_c$. Numerator $j\omega\mu$ has magnitude $1.257\times 10^5$ and angle $90^\circ$. Denominator $20+j44.21$ has magnitude $48.5$ and angle $65.7^\circ$. The ratio inside the square root has magnitude $2590$ and angle $24.3^\circ$. Square root: magnitude $50.9$, angle $12.2^\circ$.

The next question prints the rounded set $\alpha=520.3$, $\beta=2415$, $\eta=50.86\angle 12.16^\circ$. Use those once they are handed to you.

### May 2023 Q8 — power at $z=1\,\mathrm{mm}$ (5 marks)

Given $\alpha=520.3\,\mathrm{Np/m}$, $\beta=2415\,\mathrm{rad/m}$, $\eta=50.86\angle 12.16^\circ\,\Omega$, $E_{x0}=100\,\mathrm{V/m}$.

$$
\alpha z=0.5203,\qquad e^{-\alpha z}=0.5943,\qquad
\beta z=2.415\,\mathrm{rad}=138.4^\circ.
$$

$$
\mathbf{E}=59.43\cos(\omega t-138.4^\circ)\,\mathbf{a}_x\quad\mathrm{V/m}.
$$

Travel $+z$, $\mathbf{E}$ along $x$, so $\mathbf{H}$ is along $y$, smaller by $|\eta|$ and later by $12.16^\circ$:

$$
|\mathbf{H}|=\frac{59.43}{50.86}=1.169\,\mathrm{A/m},
$$

$$
\mathbf{H}=1.169\cos(\omega t-150.6^\circ)\,\mathbf{a}_y\quad\mathrm{A/m}.
$$

$$
S_{\mathrm{av}}=\frac12\times 59.43\times 1.169\times\cos 12.16^\circ=33.95\,\mathrm{W/m^2}
$$

along $+z$. The same number is $96.1\,e^{-2\alpha z}$ with $e^{-2\times 0.5203}=0.353$.

### Summer 2024 Q2b — free space, read $\beta$ and $\mathbf{H}$ (5 marks)

$\sigma=0$, $\mu=\mu_0$, $\varepsilon=\varepsilon_0$,

$$
\mathbf{E}=20\sin(10^8 t-\beta z)\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

$$
\beta=\frac{\omega}{c}=\frac{10^8}{3\times 10^8}=\frac13\,\mathrm{rad/m},\qquad\eta=120\pi\,\Omega.
$$

$$
\mathbf{H}=-0.05305\sin\!\left(10^8 t-\frac{z}{3}\right)\mathbf{a}_x\quad\mathrm{A/m}.
$$

$20/(120\pi)=0.05305$. The minus is $\mathbf{a}_y\times(-\mathbf{a}_x)=\mathbf{a}_z$.

### Summer 2024 Q3a — good conductor (5 marks)

$$
\mathbf{E}=8\,e^{-\alpha z}\sin(1.8\times 10^8 t-\beta z)\,\mathbf{a}_y\quad\mathrm{V/m},
$$

$\mu_r=20$, $\varepsilon_r=4$, $\sigma=2\,\mathrm{S/m}$. The printed $\omega$ is $18\times 10^7=1.8\times 10^8$.

$$
\omega\varepsilon=1.8\times 10^8\times 4\times\varepsilon_0=6.37\times 10^{-3},
\qquad
\frac{\sigma}{\omega\varepsilon}=314.
$$

Good conductor.

$$
\alpha=\beta=\sqrt{\frac{\omega\mu\sigma}{2}}=67.26\,\mathrm{m^{-1}},
\qquad
\delta=14.9\,\mathrm{mm}.
$$

$$
\eta_c=47.56\angle 44.9^\circ\,\Omega.
$$

(The pure $45^\circ$ shortcut is $47.5\angle 45^\circ$. The full square root moves it by a tenth of a degree. Either is acceptable once you have shown the ratio.)

$$
\mathbf{H}=-0.1682\,e^{-\alpha z}\sin(\omega t-\beta z-44.9^\circ)\,\mathbf{a}_x\quad\mathrm{A/m}.
$$

### Summer 2024 Q3b — power through a ring of area (5 marks)

Lossless line, $\mu=\mu_0$, $\varepsilon=4.5\varepsilon_0$,

$$
\mathbf{E}=\frac{40}{\rho}\sin(\omega t-2z)\,\mathbf{a}_\rho\quad\mathrm{V/m}.
$$

The $2$ in the sine is $\beta$.

$$
v=\frac{c}{\sqrt{4.5}}=1.414\times 10^8\,\mathrm{m/s},
\qquad
\omega=\beta v=2.828\times 10^8\,\mathrm{rad/s}.
$$

$$
\eta=\frac{120\pi}{\sqrt{4.5}}=177.7\,\Omega.
$$

$\mathbf{E}$ along $\rho$ and travel $+z$ put $\mathbf{H}$ along $\phi$, with amplitude $(40/\rho)/\eta$.

$$
S_{\mathrm{av}}=\frac{1}{2\eta}\left(\frac{40}{\rho}\right)^2\mathbf{a}_z.
$$

Surface $z=1$, $2\,\mathrm{mm}<\rho<3\,\mathrm{mm}$, $0<\phi<2\pi$. Lossless, so $z=1$ does not change the amplitude. $dS=\rho\,d\rho\,d\phi\,\mathbf{a}_z$, and one $\rho$ cancels:

$$
P=\int_0^{2\pi}\int_{0.002}^{0.003}\frac{800}{\eta}\,\frac{d\rho}{\rho}\,d\phi
=\frac{1600\pi}{\eta}\ln(1.5)=11.47\,\mathrm{W}.
$$

### Summer 2024 Q1(v) — skin depth in aluminium (2 marks)

$f=6.4\,\mathrm{MHz}$, $\sigma=38.2\,\mathrm{MS/m}=3.82\times 10^7\,\mathrm{S/m}$, $\mu_r=1$. Metal, so the good-conductor line is the one to use.

$$
\delta=\sqrt{\frac{2}{\omega\mu_0\sigma}}=0.0322\,\mathrm{mm}.
$$

### May 2026 Q4A — air, with an $x$ variation (7 marks)

$$
\mathbf{E}=0.1\sin(10\pi x)\cos(6\pi\times 10^9 t-\beta z)\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

The exponent on the paper is $10^9$. Read $k_x=10\pi$ and $\omega=6\pi\times 10^9$.

In air, $\omega/c=20\pi$. The wave equation gives

$$
\beta=\sqrt{(20\pi)^2-(10\pi)^2}=10\pi\sqrt{3}=54.41\,\mathrm{rad/m}.
$$

$\beta=\omega/c$ is the trap. The $\sin(10\pi x)$ is real.

Faraday, $\nabla\times\mathbf{E}=-\mu_0\partial\mathbf{H}/\partial t$, on this one component:

$$
H_x=-(2.297\times 10^{-4})\sin(10\pi x)\cos(\omega t-\beta z),
$$

$$
H_z=-(1.326\times 10^{-4})\cos(10\pi x)\sin(\omega t-\beta z),
$$

in A/m. The coefficients are $0.1\beta/(\mu_0\omega)$ and $0.1\times 10\pi/(\mu_0\omega)$.

$H_z$ is in quadrature with $E_y$, so its time-average power is zero. The $z$ component of $\mathbf{E}\times\mathbf{H}$ averages to

$$
\mathbf{S}_{\mathrm{av}}=1.149\times 10^{-5}\sin^2(10\pi x)\,\mathbf{a}_z\quad\mathrm{W/m^2}.
$$

## Practice

Cover the answer line and do the question before you look.

### P1

A lossless medium has $\mu_r=1$, $\varepsilon_r=4$, $\sigma=0$, and

$$
\mathbf{E}=50\cos(10^8 t-\beta z)\,\mathbf{a}_x\quad\mathrm{V/m}.
$$

Find $\beta$, $\eta$, $\mathbf{H}$, and $\mathbf{S}_{\mathrm{av}}$.

**Answer.** $v=c/2=1.5\times 10^8$, so $\beta=2/3\,\mathrm{rad/m}$. $\eta=120\pi/2=188.5\,\Omega$. $\mathbf{H}=0.265\cos(10^8 t-2z/3)\,\mathbf{a}_y$ A/m. $\mathbf{S}_{\mathrm{av}}=6.63\,\mathbf{a}_z$ W/m².

### P2

Copper, $\sigma=5.8\times 10^7\,\mathrm{S/m}$, $\mu_r=1$, $f=1\,\mathrm{MHz}$. Find $\delta$, $\alpha$, $\beta$, and $\eta_c$.

**Answer.** Good conductor. $\delta=66.1\,\mu\mathrm{m}$, $\alpha=\beta=1.513\times 10^4\,\mathrm{m^{-1}}$, $\eta_c=3.69\times 10^{-4}\angle 45^\circ\,\Omega$.

### P3

$\alpha=0.5\,\mathrm{Np/m}$, $\beta=2\,\mathrm{rad/m}$, $\eta_c=40\angle 30^\circ\,\Omega$, and at $z=0$ the peak is $20\,\mathrm{V/m}$ along $x$, travelling in $+z$. Find $\mathbf{E}$, $\mathbf{H}$, and $S_{\mathrm{av}}$ at $z=10\,\mathrm{cm}$.

**Answer.** $e^{-0.05}=0.951$. $\mathbf{E}=19.02\cos(\omega t-0.2)\,\mathbf{a}_x$ V/m. $|\mathbf{H}|=0.476$ A/m along $y$, lagged $30^\circ$. $S_{\mathrm{av}}=3.92\,\mathbf{a}_z$ W/m².

### P4

Free space, $100\,\mathrm{MHz}$,

$$
\mathbf{E}_s=(3+j4)\,e^{-j\beta z}\,\mathbf{a}_x\quad\mathrm{V/m}.
$$

Find $\omega$, $\beta$, $\lambda$, $|\mathbf{H}|_{\max}$. At $t=0$, $z=0$, write the instantaneous $\mathbf{E}$ using the real-part convention.

**Answer.** $\omega=6.283\times 10^8$ rad/s, $\lambda=3$ m, $\beta=2.094$ rad/m. $|E|=5$, $|\mathbf{H}|_{\max}=0.01326$ A/m along $y$. At the origin at $t=0$, $\mathbf{E}=3\,\mathbf{a}_x$ V/m.
