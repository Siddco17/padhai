---
tags: [course/emft, endsem]
---
    
# Whole syllabus, topic by topic

Memorise the first move. Reflection, SWR, and Brewster are off the 10 Nov list. They are the last section here, in case a 2-mark leftover appears.

$$
\varepsilon_0=\frac{10^{-9}}{36\pi},\quad
\frac{1}{4\pi\varepsilon_0}=9\times 10^{9},\quad
\mu_0=4\pi\times 10^{-7},\quad
c=3\times 10^{8},\quad
\eta_0=120\pi
$$

$$
\mathbf{D}=\varepsilon\mathbf{E},\qquad\mathbf{B}=\mu\mathbf{H},\qquad\mathbf{J}=\sigma\mathbf{E}
$$

$\mathrm{mWb/m^2}=\mathrm{mT}=10^{-3}\,\mathrm{T}$.

## 1. Vectors

$$
|\mathbf{A}|=\sqrt{A_x^2+A_y^2+A_z^2},\qquad
\hat{\mathbf{A}}=\mathbf{A}/|\mathbf{A}|
$$

$$
\mathbf{A}\cdot\mathbf{B}=|\mathbf{A}||\mathbf{B}|\cos\theta=A_xB_x+A_yB_y+A_zB_z
$$

$$
\mathbf{A}\times\mathbf{B}=\begin{vmatrix}
\mathbf{a}_x&\mathbf{a}_y&\mathbf{a}_z\\
A_x&A_y&A_z\\
B_x&B_y&B_z
\end{vmatrix}
$$

Cartesian:

$$
\nabla V=\frac{\partial V}{\partial x}\mathbf{a}_x+\frac{\partial V}{\partial y}\mathbf{a}_y+\frac{\partial V}{\partial z}\mathbf{a}_z,\qquad
\mathbf{E}=-\nabla V
$$

$$
\nabla\cdot\mathbf{A}=\frac{\partial A_x}{\partial x}+\frac{\partial A_y}{\partial y}+\frac{\partial A_z}{\partial z}
$$

$$
(\nabla\times\mathbf{A})_x=\frac{\partial A_z}{\partial y}-\frac{\partial A_y}{\partial z},\quad
(\nabla\times\mathbf{A})_y=\frac{\partial A_x}{\partial z}-\frac{\partial A_z}{\partial x},\quad
(\nabla\times\mathbf{A})_z=\frac{\partial A_y}{\partial x}-\frac{\partial A_x}{\partial y}
$$

Closed flux $=\int(\nabla\cdot\mathbf{A})\,dV$. One face: integrate only the outward component. Flat loop: circulation $=\int(\nabla\times\mathbf{A})\cdot d\mathbf{S}$.

Cylindrical divergence, the one a $\rho,\phi,z$ charge question needs:

$$
\nabla\cdot\mathbf{D}=\frac{1}{\rho}\frac{\partial}{\partial\rho}(\rho D_\rho)+\frac{1}{\rho}\frac{\partial D_\phi}{\partial\phi}+\frac{\partial D_z}{\partial z}
$$

Cylindrical curl, $z$ component, for a loop in the $xy$-plane:

$$
(\nabla\times\mathbf{A})_z=\frac{1}{\rho}\left(\frac{\partial(\rho A_\phi)}{\partial\rho}-\frac{\partial A_\rho}{\partial\phi}\right).
$$

Area element in that plane: $\rho\,d\rho\,d\phi\,\mathbf{a}_z$.

## 2. Electrostatics

$$
\mathbf{E}=\frac{Q}{4\pi\varepsilon_0 r^2}\mathbf{a}_r,\qquad
V=\frac{Q}{4\pi\varepsilon_0 r}\quad(V(\infty)=0)
$$

$$
\oint\mathbf{D}\cdot d\mathbf{S}=Q_{\mathrm{enc}}
$$

| Source | $\mathbf{D}$ |
|---|---|
| Point, or outside a ball of total $Q$ | $Q/(4\pi r^2)\,\mathbf{a}_r$ |
| Uniform ball, inside | $\rho_v r/3\,\mathbf{a}_r$ |
| Infinite line | $\rho_L/(2\pi\rho)\,\mathbf{a}_\rho$ |
| Infinite sheet | $\rho_S/2$ each side |

$$
V_A-V_B=-\int_B^A\mathbf{E}\cdot d\mathbf{l}
$$

External work moving $Q$ slowly from $A$ to $B$ is $Q(V_B-V_A)$.

Dipole $\mathbf{p}=Q\mathbf{d}$, from the negative charge to the positive:

$$
V=\frac{\mathbf{p}\cdot\mathbf{a}_R}{4\pi\varepsilon_0 R^2}
$$

Energy $W_E=\frac{\varepsilon}{2}\int E^2\,dv$. Outside a spherical shell of charge $Q$, between $r_1$ and $r_A$:

$$
W=\frac{Q^2}{8\pi\varepsilon_0}\left(\frac{1}{r_1}-\frac{1}{r_A}\right)
$$

Uniform ball of radius $b$, total charge $Q$, all space:

$$
W=\frac{3}{5}\frac{Q^2}{4\pi\varepsilon_0 b}
$$

On the axis of a ring, every element is the same distance $R$ away, so $V=Q/(4\pi\varepsilon_0 R)$ and the surviving field is the axial piece.

## 3. Magnetostatics

$$
d\mathbf{H}=\frac{I\,d\mathbf{l}\times\mathbf{R}}{4\pi R^3},\qquad
d\mathbf{F}=I\,d\mathbf{l}\times\mathbf{B}
$$

$$
\oint\mathbf{H}\cdot d\mathbf{l}=I_{\mathrm{enc}}
$$

Infinite wire: $\mathbf{H}=I/(2\pi\rho)\,\mathbf{a}_\phi$. Solenoid inside: $H=nI$. Two parallel wires, force per metre $\mu_0 I_1 I_2/(2\pi s)$. Same direction attracts.

Loop of radius $a$, on the axis:

$$
\mathbf{H}(0)=\frac{I}{2a}\mathbf{a}_z,\qquad
\mathbf{B}(z)=\frac{\mu_0 I a^2}{2(a^2+z^2)^{3/2}}\mathbf{a}_z
$$

From a given $\mathbf{H}=H_\phi(\rho)\,\mathbf{a}_\phi$:

$$
J_z=\frac{1}{\rho}\frac{\partial}{\partial\rho}(\rho H_\phi)
$$

A filament on the axis is $\lim_{\rho\to 0}2\pi\rho H_\phi$ amperes.

$$
\mathbf{B}=\nabla\times\mathbf{A},\qquad\nabla\cdot\mathbf{B}=0
$$

Flux through a named face is $\int\mathbf{B}\cdot d\mathbf{S}$.

Equilateral loop of side $a$, base parallel to a long wire at distance $s$, both currents $I$, base current opposite the wire. Force away from the wire:

$$
F=\frac{\mu_0 I^2}{2\pi}\left[\frac{a}{s}-\frac{2}{\sqrt{3}}\ln\left(1+\frac{\sqrt{3}\,a}{2s}\right)\right]
$$

## 4. Faraday, displacement current, Maxwell

$$
v=-\frac{d\Psi}{dt},\qquad |v|=B\ell u,\qquad v=BA\omega\sin\omega t
$$

$$
C=\frac{\varepsilon A}{d},\qquad I_d=C\frac{dv}{dt},\qquad
\mathbf{J}_d=\frac{\partial\mathbf{D}}{\partial t}
$$

If both $B$ and the area change, write $\Psi=B(t)A(t)$ and differentiate the product.

$$
\nabla\cdot\mathbf{D}=\rho_v,\quad
\nabla\cdot\mathbf{B}=0,\quad
\nabla\times\mathbf{E}=-\frac{\partial\mathbf{B}}{\partial t},\quad
\nabla\times\mathbf{H}=\mathbf{J}+\frac{\partial\mathbf{D}}{\partial t}
$$

## 5. Boundaries

Plane $z=0$. Normal is $z$. No free surface charge, no free surface current:

$$
E_{1t}=E_{2t},\quad D_{1n}=D_{2n},\quad H_{1t}=H_{2t},\quad B_{1n}=B_{2n}
$$

$$
\varepsilon_1 E_{1n}=\varepsilon_2 E_{2n}
$$

If $\mu$ is the same on both sides, normal $H$ does not jump. Angle with the interface: $\sin\alpha=|E_n|/|\mathbf{E}|$. With $\theta$ measured from the normal and no free surface charge,

$$
\frac{\tan\theta_1}{\tan\theta_2}=\frac{\varepsilon_1}{\varepsilon_2}.
$$

## 6. Lossless and lossy waves

$$
v=\frac{c}{\sqrt{\mu_r\varepsilon_r}},\quad
\beta=\omega\sqrt{\mu\varepsilon}=\frac{\omega}{v},\quad
\lambda=\frac{2\pi}{\beta},\quad
\eta=\eta_0\sqrt{\frac{\mu_r}{\varepsilon_r}}
$$

$$
\mathbf{S}_{\mathrm{av}}=\frac{E_0^2}{2\eta}\,\mathbf{a}_k
$$

Do $\sigma/(\omega\varepsilon)$ first whenever $\sigma$ is printed.

General:

$$
\alpha=\omega\sqrt{\frac{\mu\varepsilon}{2}}\left[\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}-1\right]^{1/2}
$$

$$
\beta=\omega\sqrt{\frac{\mu\varepsilon}{2}}\left[\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}+1\right]^{1/2}
$$

$$
\eta_c=\sqrt{\frac{j\omega\mu}{\sigma+j\omega\varepsilon}},\qquad\delta=\frac{1}{\alpha}
$$

Good conductor, ratio far above 1:

$$
\alpha=\beta=\sqrt{\frac{\omega\mu\sigma}{2}},\quad
\delta=\sqrt{\frac{2}{\omega\mu\sigma}},\quad
\eta_c=(1+j)\sqrt{\frac{\omega\mu}{2\sigma}}
$$

Power at depth $z$, with $E_0$ the peak at $z=0$ and $\theta_\eta$ the angle of $\eta_c$:

$$
S_{\mathrm{av}}(z)=\frac{E_0^2}{2|\eta_c|}\cos\theta_\eta\; e^{-2\alpha z}
$$

The field carries one $\alpha$. The power carries $2\alpha$.

A field that also varies in $x$, in air:

$$
\beta=\sqrt{\left(\frac{\omega}{c}\right)^2-k_x^2}
$$

$k_x$ is the number inside $\sin(k_x x)$ or $\cos(k_x x)$.

Polarisation: same phase on both transverse components means linear. Equal amplitudes and $90^\circ$ apart means circular. Anything else is elliptical.

Phasor $E_s=|E|e^{j\psi}e^{-j\beta z}$ becomes $|E|\cos(\omega t-\beta z+\psi)$ under the real-part convention.

## 7. Normal reflection, off the list

$$
\Gamma=\frac{\eta_2-\eta_1}{\eta_2+\eta_1},\qquad
\eta=\eta_0\sqrt{\frac{\mu_r}{\varepsilon_r}}
$$

$\Gamma$ multiplies the incident $\mathbf{E}$ to give the reflected $\mathbf{E}$.
