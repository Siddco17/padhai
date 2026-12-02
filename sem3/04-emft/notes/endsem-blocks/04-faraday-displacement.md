---
tags: [course/emft, endsem]
---

# Block 4 — Faraday and displacement current

About 17 marks: the sliding bar (May 2023 Q4, 5), a rotating loop (Summer 2024 Q2a, 5), a flux given as a polynomial (Summer 2024 Q1(ii), 2), a parallel-plate displacement current (Q1(iii), 2), and the wave-shaped displacement current that also asks for $k$ (May 2023 Q5, 3).

[[sem3/04-emft/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/04-emft/notes/endsem-blocks/03-electrostatics|electrostatics]] · next [[sem3/04-emft/notes/endsem-blocks/05-boundaries|boundaries]].

## Summary

The voltage around a loop is minus the rate of change of the flux of $\mathbf{B}$ through that loop. One derivative of $\Psi(t)$ covers both a changing $\mathbf{B}$ and a moving bar, if the instantaneous area is inside $\Psi$. Displacement current is $\partial\mathbf{D}/\partial t$. It has the unit of a current density even where no charge is drifting. In a capacitor gap it equals the conduction current in the wire.

## Formulas

$$
v=\oint\mathbf{E}\cdot d\mathbf{l}=-\frac{d\Psi}{dt},\qquad
\Psi=\int\mathbf{B}\cdot d\mathbf{S}
$$

- $\Psi$ is in weber. $\mathbf{B}$ in tesla times area in m².
- $v$ here is volts. On the sliding-bar paper the same letter is also the speed. The unit is what tells them apart.
- The minus sign is Lenz: the induced current makes its own field opposing the change.
- A printed flux in mWb must be converted before differentiating. $\mathrm{mWb/m^2}=\mathrm{mT}=10^{-3}\,\mathrm{T}$.

Sliding bar, width $\ell$, speed $u$, uniform $B$ perpendicular to the loop, area changing only because of the motion:

$$
|v|=B\ell u
$$

If $B$ and the area both depend on time, differentiate the product. Do not drop one of the two terms.

A loop of area $A$ rotating in a uniform $B$, with the area vector along $B$ at $t=0$:

$$
\Psi=BA\cos\omega t,\qquad v=BA\omega\sin\omega t
$$

Current in a loop of resistance $R$ is $v/R$.

Displacement current.

$$
\mathbf{J}_d=\frac{\partial\mathbf{D}}{\partial t},\qquad
I_d=\int\mathbf{J}_d\cdot d\mathbf{S}
$$

- If they give $J_d=J_0\cos(\omega t-kz)$, then $\mathbf{D}=(J_0/\omega)\sin(\omega t-kz)$ along the same direction, and $\mathbf{E}=\mathbf{D}/\varepsilon$.
- Parallel plate, voltage $v(t)$, separation $d$, area $A$, permittivity $\varepsilon$:

$$
C=\frac{\varepsilon A}{d},\qquad I_d=C\frac{dv}{dt}
$$

In a lossless wave, Ampere with $\mathbf{J}=\mathbf{0}$ fixes the wavenumber:

$$
k=\omega\sqrt{\mu\varepsilon}
$$

$\mathbf{a}_E\times\mathbf{a}_H$ points along the travel, and $|\mathbf{H}|=|\mathbf{E}|/\eta$ with $\eta=\sqrt{\mu/\varepsilon}$.

## Solved PYQs

### May 2023 Q4 — sliding bar, $B$ and the area both changing (5 marks)

$$
\mathbf{B}=6\cos(10t)\,\mathbf{a}_x\ \mathrm{mWb/m^2}
=6\times 10^{-3}\cos(10t)\ \mathrm{T}.
$$

Speed $u=2\cos(10t)\,\mathrm{m/s}$ along $y$. The $z$-axis is equilibrium and the bar is there at $t=0$, so

$$
y(t)=0.2\sin(10t)\ \mathrm{m}.
$$

The loop is $5\,\mathrm{m}$ along $z$ and $10\,\mathrm{m}$ along $y$ at equilibrium. Instantaneous area:

$$
A=5(10+0.2\sin 10t).
$$

$$
\Psi=6\times 10^{-3}\cos(10t)\cdot 5\cdot(10+0.2\sin 10t)
$$

$$
=0.3\cos(10t)+0.006\sin(10t)\cos(10t)
=0.3\cos(10t)+0.003\sin(20t)\ \mathrm{Wb}.
$$

$$
v_{\mathrm{ind}}=-\frac{d\Psi}{dt}=3\sin(10t)-0.06\cos(20t)\ \mathrm{V}.
$$

The $3\sin(10t)$ is $B$ changing over the $50\,\mathrm{m^2}$. The second term is what the motion adds. Dropping the milli in $\mathrm{mWb/m^2}$ makes every term a thousand times too big.

### Summer 2024 Q1(ii) — flux given as a polynomial (2 marks)

$$
\phi=10t^2+5t+6\ \mathrm{mWb}.
$$

$$
v=-\frac{d\phi}{dt}=-(20t+5)\ \mathrm{mV}.
$$

At $t=15\,\mathrm{s}$,

$$
v=-305\,\mathrm{mV}.
$$

The constant $6$ dies. The milli stays until the last line: $-0.305\,\mathrm{V}$ is the same answer.

### Summer 2024 Q2a — loop rotating at $50\,\mathrm{Hz}$ (5 marks)

Rectangle $3\,\mathrm{cm}$ by $4\,\mathrm{cm}$, resistor $0.1\,\Omega$ on one side. $\mathbf{B}=50\,\mathbf{a}_x\,\mathrm{mWb/m^2}=0.05\,\mathrm{T}$. The loop lies in the $yz$-plane at $t=0$, so the area vector is along $\mathbf{B}$ then, and side $DC$ cuts the flux at $50\,\mathrm{Hz}$.

$$
A=0.03\times 0.04=1.2\times 10^{-3}\,\mathrm{m^2},
\qquad
\omega=100\pi\ \mathrm{rad/s}.
$$

$$
\Psi=0.05\times 1.2\times 10^{-3}\cos(100\pi t)=6\times 10^{-5}\cos(100\pi t)\ \mathrm{Wb}.
$$

$$
v=BA\omega\sin(100\pi t)=0.01885\sin(100\pi t)\ \mathrm{V}.
$$

At $t=1\,\mathrm{ms}$, $100\pi t=18^\circ$, $\sin 18^\circ=0.309$,

$$
v=5.82\,\mathrm{mV}.
$$

At $t=3\,\mathrm{ms}$, $100\pi t=54^\circ$, $\sin 54^\circ=0.809$,

$$
v=15.25\,\mathrm{mV},\qquad I=\frac{v}{0.1}=0.152\,\mathrm{A}.
$$

### Summer 2024 Q1(iii) — parallel-plate displacement current (2 marks)

Area $15\,\mathrm{cm^2}=1.5\times 10^{-3}\,\mathrm{m^2}$, separation $6\,\mathrm{mm}$, $\varepsilon=3\varepsilon_0$,

$$
v=25\sin(100t)\ \mathrm{V}.
$$

The printed $10^2$ is $100$.

$$
C=\frac{3\varepsilon_0 A}{d}=6.63\times 10^{-12}\,\mathrm{F}.
$$

$$
I_d=C\cdot 2500\cos(100t)=1.66\times 10^{-8}\cos(100t)\ \mathrm{A}.
$$

### May 2023 Q5 — $J_d$ of a wave, then $k$ from Ampere (3 marks)

$$
\mathbf{J}_d=5\cos(2\times 10^8 t-kz)\,\mathbf{a}_x\quad\mu\mathrm{A/m^2},
$$

$\sigma=0$, $\mu=4\mu_0$, $\varepsilon=5\varepsilon_0$.

Integrate in time. $\omega=2\times 10^8$,

$$
\mathbf{D}=2.5\times 10^{-14}\sin(\omega t-kz)\,\mathbf{a}_x\quad\mathrm{C/m^2},
$$

$$
\mathbf{E}=\frac{\mathbf{D}}{\varepsilon}=5.655\times 10^{-4}\sin(\omega t-kz)\,\mathbf{a}_x\quad\mathrm{V/m}.
$$

$$
\eta=\sqrt{\frac{\mu}{\varepsilon}}=\eta_0\sqrt{\frac{4}{5}}=337.2\,\Omega,
\qquad
k=\omega\sqrt{\mu\varepsilon}=2.981\,\mathrm{rad/m}.
$$

Travel $+z$ and $\mathbf{E}$ along $x$ put $\mathbf{H}$ along $y$:

$$
\mathbf{H}=1.677\times 10^{-6}\sin(\omega t-kz)\,\mathbf{a}_y\quad\mathrm{A/m},
$$

$$
\mathbf{B}=\mu\mathbf{H}=8.43\times 10^{-12}\sin(\omega t-kz)\,\mathbf{a}_y\quad\mathrm{T}.
$$

Ampere check: $(\nabla\times\mathbf{H})_x=-\partial H_y/\partial z$ returns $k H_0\cos(\omega t-kz)$, and $k H_0=5\times 10^{-6}$, which is the given $J_d$. That is how the paper asks you to recover $k$.

## Practice

### P1

$\phi=(4t+1)\,\mathrm{mWb}$. Find the induced emf at $t=2\,\mathrm{s}$.

**Answer.** $v=-4\,\mathrm{mV}$. The constant dies, and $t$ never enters.

### P2

Rails of width $0.5\,\mathrm{m}$, constant $B=0.2\,\mathrm{T}$ into the page, bar speed $3\,\mathrm{m/s}$. Find the induced voltage.

**Answer.** $|v|=B\ell u=0.30\,\mathrm{V}$. Only the motion is left, because $B$ is constant.

### P3

Same rails as May 2023 Q4, but $\mathbf{B}=6\,\mathbf{a}_x\,\mathrm{mWb/m^2}$ is constant and the bar still moves at $2\cos(10t)\,\mathrm{m/s}$ from the same equilibrium. Find the induced voltage.

**Answer.** $\Psi=0.3+0.006\sin(10t)$ Wb. $v=-0.06\cos(10t)$ V. The transformer piece is gone.

### P4

Parallel plates, area $10\,\mathrm{cm^2}$, gap $2\,\mathrm{mm}$, $\varepsilon_r=2$, $v=10\sin(1000t)\,\mathrm{V}$. Find $I_d$.

**Answer.** $C=\varepsilon_0=8.85\times 10^{-12}\,\mathrm{F}$. $I_d=8.85\times 10^{-8}\cos(1000t)\,\mathrm{A}$.
