---
tags: [course/emft, endsem]
---

# Group 2 — formulas for the questions you can try

Use a line only when the printed question matches it. If the first line is not obvious, skip to a group-1 question.

May 2025 in this sheet: Q2a, Q2c, Q3b (first field only), Q3c, Q4a, Q4c.

Skip on that paper: Q1a (slice of the ball), Q1b (hanging charges), Q2b (one side of the triangle, point off the plane), Q3b (the cylindrical field), Q4b (reflection, off the list).

## $\mathbf{E}$ from $V$

May 2026 Q1B.

$$
\mathbf{E}=-\nabla V
=-\frac{\partial V}{\partial x}\mathbf{a}_x
-\frac{\partial V}{\partial y}\mathbf{a}_y
-\frac{\partial V}{\partial z}\mathbf{a}_z.
$$

For $V=V_0 e^{-x}\sin(\pi y/4)$ at $(1,1,0)$:

$$
\mathbf{E}=0.260\,V_0\,\mathbf{a}_x-0.204\,V_0\,\mathbf{a}_y.
$$

## Loop, centre and axis

May 2026 Q2B. Radius $r$, current $I$.

$$
\mathbf{H}(0)=\frac{I}{2r}\mathbf{a}_z,\qquad
\mathbf{B}(0)=\frac{\mu_0 I}{2r}\mathbf{a}_z,
$$

$$
\mathbf{B}(z)=\frac{\mu_0 I r^2}{2(r^2+z^2)^{3/2}}\mathbf{a}_z.
$$

Thumb of the right hand points along the axis when the fingers follow $I$.

## Curl of $\mathbf{A}$, then one face

May 2026 Q2C and Summer 2024 Q4a. $\mathbf{B}=\nabla\times\mathbf{A}$.

$$
B_x=\frac{\partial A_z}{\partial y}-\frac{\partial A_y}{\partial z},\quad
B_y=\frac{\partial A_x}{\partial z}-\frac{\partial A_z}{\partial x},\quad
B_z=\frac{\partial A_y}{\partial x}-\frac{\partial A_x}{\partial y}.
$$

On the face $x=1$, integrate only $B_x\,dy\,dz$. For the printed $\mathbf{A}$, that flux is $8\,\mathrm{Wb}$.

$$
\nabla\cdot\mathbf{A}=\frac{\partial A_x}{\partial x}+\frac{\partial A_y}{\partial y}+\frac{\partial A_z}{\partial z}.
$$

On this $\mathbf{A}$ the three terms are $4xy+2xy-6xy=0$.

## $\mathbf{J}$ from $\mathbf{H}$

May 2023 Q2. For $\mathbf{H}=H_\phi(\rho)\,\mathbf{a}_\phi$,

$$
J_z=\frac{1}{\rho}\frac{d}{d\rho}(\rho H_\phi).
$$

A filament on the axis is $\lim_{\rho\to 0}2\pi\rho H_\phi$ amperes. A $z$-component of $\mathbf{H}$ that does not depend on the coordinates has curl zero.

## Cylindrical divergence

May 2023 Q10 and Summer 2024 Q4b. Same $\mathbf{D}$.

$$
\nabla\cdot\mathbf{D}
=\frac{1}{\rho}\frac{\partial(\rho D_\rho)}{\partial\rho}
+\frac{1}{\rho}\frac{\partial D_\phi}{\partial\phi}
+\frac{\partial D_z}{\partial z}.
$$

That divergence is $\rho_v=3(z+1)\cos\phi$. Charge in a volume is $\int\rho_v\,\rho\,d\rho\,d\phi\,dz$. For the printed limits it is $72\,\mu\mathrm{C}$. The outward flux through the closed surface equals the same charge.

## Rotating loop

Summer 2024 Q2a.

$$
\Psi=BA\cos\omega t,\qquad v=BA\omega\sin\omega t.
$$

$B$ in tesla. $\mathrm{mWb/m^2}$ means multiply by $10^{-3}$. $\omega=2\pi f$. Area in m$^2$. Current is $v/R$.

## Sliding bar when $B$ and the area both change

May 2023 Q4. Write $\Psi=B(t)\,A(t)$ in weber, then

$$
v=-\frac{d\Psi}{dt}.
$$

Convert $\mathrm{mWb/m^2}$ to tesla before multiplying. Differentiate the product. Do not drop either term.

## Capacitor displacement current

Summer 2024 Q1(iii).

$$
C=\frac{\varepsilon A}{d},\qquad I_d=C\frac{dv}{dt}.
$$

Lengths in metres. For the printed numbers, $I_d=1.66\times 10^{-8}\cos(100t)\,\mathrm{A}$.

## A given $J_d$

May 2023 Q5. $\mathbf{J}_d=\partial\mathbf{D}/\partial t$, so integrate in time: a cosine becomes a sine divided by $\omega$. Then $\mathbf{E}=\mathbf{D}/\varepsilon$.

$$
k=\omega\sqrt{\mu\varepsilon},\qquad
\eta=\sqrt{\mu/\varepsilon},\qquad
|\mathbf{H}|=|\mathbf{E}|/\eta.
$$

Travel $+z$ and $\mathbf{E}$ along $x$ puts $\mathbf{H}$ along $y$. $\mathbf{B}=\mu\mathbf{H}$.

## Good conductor

Summer 2024 Q3a, and the end of May 2026 Q3A. First check $\sigma/(\omega\varepsilon)$. If it is huge:

$$
\alpha=\beta=\sqrt{\frac{\omega\mu\sigma}{2}},\qquad
\delta=\sqrt{\frac{2}{\omega\mu\sigma}},\qquad
\eta_c=(1+j)\sqrt{\frac{\omega\mu}{2\sigma}}.
$$

$|\eta_c|=\sqrt{\omega\mu/\sigma}$ and the angle is $45^\circ$. $\mathbf{H}$ is smaller by $|\eta_c|$ and later by that angle. Aluminium at $6.4\,\mathrm{MHz}$, $\sigma=3.82\times 10^7$: $\delta=0.0322\,\mathrm{mm}$.

## General lossy medium

May 2023 Q7. Use this when $\sigma/(\omega\varepsilon)$ is near $1$, not the $45^\circ$ shortcut.

$$
\alpha=\omega\sqrt{\frac{\mu\varepsilon}{2}}
\left[\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}-1\right]^{1/2},
$$

$$
\beta=\omega\sqrt{\frac{\mu\varepsilon}{2}}
\left[\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}+1\right]^{1/2},
$$

$$
\eta_c=\sqrt{\frac{j\omega\mu}{\sigma+j\omega\varepsilon}},\qquad\delta=\frac{1}{\alpha}.
$$

For the printed distilled water: $\alpha=521\,\mathrm{Np/m}$, $\beta=2414\,\mathrm{rad/m}$, $\eta_c=50.9\angle 12^\circ\,\Omega$, $\delta=1.92\,\mathrm{mm}$.

Lossless is the $\sigma=0$ end of the same list: $\alpha=0$, $\beta=\omega\sqrt{\mu\varepsilon}$. A good dielectric is a small $\alpha$ and $\beta\approx\omega\sqrt{\mu\varepsilon}$.

## Power once $\alpha$ and $\eta$ are given

May 2023 Q8. Field amplitude at depth $z$ is the value at $z=0$ times $e^{-\alpha z}$. $\mathbf{H}$ lags $\mathbf{E}$ by the angle of $\eta$.

$$
S_{\mathrm{av}}=\frac{E_0(z)\,H_0(z)}{2}\cos\theta_\eta
=\frac{E_0(0)^2}{2|\eta|}\cos\theta_\eta\; e^{-2\alpha z}.
$$

The power exponent is $-2\alpha z$.

## Phasor to a cosine

May 2023 Q9. $|20+j50|=\sqrt{20^2+50^2}$ and the phase is $\tan^{-1}(50/20)$.

$$
\mathbf{E}=|E|\cos(\omega t-\beta z+\psi).
$$

Free space: $\lambda=c/f$, $\beta=2\pi/\lambda$, $\omega=2\pi f$. Same phase on both components means linear. $|\mathbf{H}|_{\max}=|\mathbf{E}|_{\max}/\eta_0$.

## Polarisation, the three names

May 2026 Q3B. Same phase: linear. Equal amplitudes and $90^\circ$ apart: circular. Anything else: elliptical.

## May 2025 — finite straight wire

Q2a. $r$ is the perpendicular distance from P to the wire. $\alpha_1$ and $\alpha_2$ are the angles drawn from that foot to the two ends.

$$
H=\frac{I}{4\pi r}(\sin\alpha_1+\sin\alpha_2).
$$

The direction is around the wire, by the right-hand rule.

## May 2025 — two cylindrical current sheets

Q2c. $\rho=20\,\mathrm{mm}$ carries $\mathbf{K}=100\,\mathbf{a}_z\,\mathrm{A/m}$. $\rho=40\,\mathrm{mm}$ carries $\mathbf{K}=80\,\mathbf{a}_\phi\,\mathrm{A/m}$.

Axial $\mathbf{K}$ makes a looping $\mathbf{H}$: zero inside that cylinder, and $H_\phi=aK_z/\rho$ outside it. A $\phi$-directed $\mathbf{K}$ makes an axial field: $H_z=K_\phi$ inside that cylinder, and zero outside it.

$$
\rho=10\,\mathrm{mm}:\quad\mathbf{H}=80\,\mathbf{a}_z,
$$

$$
\rho=30\,\mathrm{mm}:\quad\mathbf{H}=66.7\,\mathbf{a}_\phi+80\,\mathbf{a}_z,
$$

$$
\rho=50\,\mathrm{mm}:\quad\mathbf{H}=40\,\mathbf{a}_\phi.
$$

All in A/m. $66.7=(0.02)(100)/0.03$ and $40=(0.02)(100)/0.05$.

## May 2025 — $\mathbf{A}=10\rho^2\mathbf{a}_z$

Q3c. In cylindrical coordinates this $\mathbf{A}$ has only a $z$ piece, so

$$
\mathbf{B}=-\frac{\partial A_z}{\partial\rho}\mathbf{a}_\phi=-20\rho\,\mathbf{a}_\phi,\qquad
\mathbf{H}=\frac{-20\rho}{\mu_0}\mathbf{a}_\phi.
$$

$$
J_z=\frac{1}{\rho}\frac{d}{d\rho}(\rho H_\phi)=-\frac{40}{\mu_0}.
$$

On the circle $\rho=1$, $\oint\mathbf{H}\cdot d\mathbf{l}=2\pi H_\phi=I$ through that circle. Both sides equal $-40\pi/\mu_0$.

## May 2025 — one cartesian Maxwell check

Q3b, first field only. $\mathbf{A}=40\sin(\omega t+10x)\,\mathbf{a}_z$ is an ordinary field, not the vector potential. In a charge-free region the divergence must be zero.

$$
\nabla\cdot\mathbf{A}=\frac{\partial A_z}{\partial z}=0.
$$

That part passes. Leave the second, cylindrical, field.

## May 2025 Q4a — distilled water

$\varepsilon_r=50$, $\mu_r=1$, $\sigma=20\,\mathrm{S/m}$, $\omega=10^{11}\,\mathrm{rad/s}$.

$$
\frac{\sigma}{\omega\varepsilon}=0.45.
$$

The ratio is near $1$. Use the general square roots in the section above, not the $45^\circ$ line.

$$
\alpha=521\,\mathrm{Np/m},\quad
\beta=2414\,\mathrm{rad/m},\quad
\eta_c=50.9\angle 12^\circ\,\Omega,\quad
\delta=1.92\,\mathrm{mm}.
$$

## May 2025 Q4c — 300 MHz phasor

$$
\mathbf{E}_s=(20+j50)(\mathbf{a}_x+2\mathbf{a}_y)e^{-j\beta z}\quad\mathrm{V/m}.
$$

$$
\omega=2\pi\times 300\times 10^6,\quad\lambda=\frac{c}{f}=1\,\mathrm{m},\quad\beta=2\pi,\quad v=c.
$$

$|20+j50|=\sqrt{2900}=53.85$ and the phase is $\tan^{-1}(50/20)=68.2^\circ$. Both pieces share that phase, so the wave is linear along $\mathbf{a}_x+2\mathbf{a}_y$.

At $t=1\,\mathrm{ns}$, $z=10\,\mathrm{cm}$ the cosine argument is $140.2^\circ$:

$$
\mathbf{E}=-41.4\,\mathbf{a}_x-82.8\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

$$
|\mathbf{E}|_{\max}=53.85\sqrt{5}=120.4\,\mathrm{V/m},\qquad
|\mathbf{H}|_{\max}=\frac{120.4}{120\pi}=0.319\,\mathrm{A/m}.
$$

## Angle at a dielectric boundary

Summer 2024 Q1(iv). If the incoming angle is missing, write only

$$
\frac{\tan\theta_1}{\tan\theta_2}=\frac{\varepsilon_1}{\varepsilon_2},
$$

with $\theta$ measured from the normal, and say the incoming angle was not given.
