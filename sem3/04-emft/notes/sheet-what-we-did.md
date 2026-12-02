---
tags: [course/emft, endsem]
---

# What we have done

Constants used everywhere:

$$
c=3\times 10^{8}\,\mathrm{m/s},\quad
\eta_0=120\pi\approx 377\,\Omega,\quad
\mu_0=4\pi\times 10^{-7},\quad
\varepsilon_0=\frac{10^{-9}}{36\pi},\quad
\frac{1}{4\pi\varepsilon_0}=9\times 10^{9}
$$

$\mathbf{D}=\varepsilon\mathbf{E}$, $\mathbf{B}=\mu\mathbf{H}$, $\mathbf{J}=\sigma\mathbf{E}$. $E_0$ is the peak of $\mathbf{E}$ in V/m. $\eta$ is in ohms. $\beta$ is the number in front of $z$, in rad/m. The letter $B$ on its own is the magnetic field in tesla, not $\beta$.

## Lossless wave

$$
v=\frac{c}{\sqrt{\mu_r\varepsilon_r}},\qquad
\beta=\frac{\omega}{v},\qquad
\eta=120\pi\sqrt{\frac{\mu_r}{\varepsilon_r}},\qquad
|\mathbf{H}|=\frac{E_0}{\eta}
$$

$$
\mathbf{S}_{\mathrm{av}}=\frac{E_0^2}{2\eta}\,\mathbf{a}_k
$$

$\omega t-\beta z$ travels in $+z$. $\mathbf{a}_E\times\mathbf{a}_H=\mathbf{a}_k$. Travel $+z$ and $\mathbf{E}$ along $x$ puts $\mathbf{H}$ along $+y$. Travel $+z$ and $\mathbf{E}$ along $y$ puts $\mathbf{H}$ along $-x$.

## One current element, and the force on it

$\mathbf{R}$ is drawn from the wire to the point.

$$
d\mathbf{H}=\frac{I\,d\mathbf{l}\times\mathbf{R}}{4\pi R^3}\quad(\mathrm{A/m})
$$

$$
d\mathbf{F}=I\,d\mathbf{l}\times\mathbf{B}\quad(\mathrm{N})
$$

$\mathrm{Wb/m^2}$ means tesla. If $I\,d\mathbf{l}$ is parallel to $\mathbf{R}$, then $d\mathbf{H}=\mathbf{0}$.

## Closed box, one face, flat loop

$$
\nabla\cdot\mathbf{A}=\frac{\partial A_x}{\partial x}+\frac{\partial A_y}{\partial y}+\frac{\partial A_z}{\partial z}
$$

Flux out of a closed box $=\int(\nabla\cdot\mathbf{A})\,dV$. If the divergence is constant, multiply it by the volume.

One face: keep only the component that sticks out of that face. On $z=\mathrm{constant}$ with normal $+\mathbf{a}_z$, integrate $A_z\,dx\,dy$. On $x=\mathrm{constant}$ with normal $+\mathbf{a}_x$, integrate $A_x\,dy\,dz$.

A flat loop in the $xy$-plane:

$$
(\nabla\times\mathbf{A})_z=\frac{\partial A_y}{\partial x}-\frac{\partial A_x}{\partial y},\qquad
\text{circulation}=\int(\nabla\times\mathbf{A})_z\,dx\,dy
$$

## Gauss, three pictures

$$
\oint\mathbf{D}\cdot d\mathbf{S}=Q_{\mathrm{enc}},\qquad\mathbf{E}=\mathbf{D}/\varepsilon
$$

| Charge | $\mathbf{D}$ |
|---|---|
| Point, or outside a sphere of total charge $Q$ | $Q/(4\pi r^2)\,\mathbf{a}_r$ |
| Infinite line, $\rho_L$ | $\rho_L/(2\pi\rho)\,\mathbf{a}_\rho$ |
| Infinite sheet, $\rho_S$ | $\rho_S/2$, away from the sheet |

For a line, $E=\rho_L/(2\pi\varepsilon_0\rho)$ and $1/(2\pi\varepsilon_0)=1.8\times 10^{10}$.

## Boundary at $z=0$

Normal is $z$. Tangential pieces are $x$ and $y$. No free surface charge and no free surface current:

$$
E_{1t}=E_{2t},\qquad \varepsilon_1 E_{1n}=\varepsilon_2 E_{2n}
$$

$$
H_{1t}=H_{2t},\qquad B_{1n}=B_{2n}
$$

Angle with the interface: $\sin\alpha=|E_n|/|\mathbf{E}|$.

## Faraday

$$
v=-\frac{d\Psi}{dt}
$$

mWb in, mV out, until you choose to convert. $|v|=B\ell u$ for a bar. A loop of area $A$ rotating from face-on: $v=BA\omega\sin\omega t$. Capacitor gap: $C=\varepsilon A/d$ and $I_d=C\,dv/dt$.

## Good conductor

Use these only when $\sigma/(\omega\varepsilon)$ is huge (a metal).

$$
\alpha=\beta=\sqrt{\frac{\omega\mu\sigma}{2}},\qquad
\delta=\sqrt{\frac{2}{\omega\mu\sigma}},\qquad
\eta_c=(1+j)\sqrt{\frac{\omega\mu}{2\sigma}}
$$

---

# Past questions we have already solved

## Lossless wave, find $\varepsilon_r$ and $\mathbf{H}$

A material has $\sigma=0$ and $\mu_r=1$. The electric field is

$$
\mathbf{E}=800\sin(10^6 t-0.01z)\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

Find $\varepsilon_r$ and $\mathbf{H}$.

The number on $t$ is $\omega=10^6$. The number on $z$ is $\beta=0.01$. The minus sign means travel in $+z$.

$$
v=\frac{\omega}{\beta}=\frac{10^6}{0.01}=10^8\,\mathrm{m/s}.
$$

$\mu_r=1$, so $v=c/\sqrt{\varepsilon_r}$.

$$
\sqrt{\varepsilon_r}=\frac{3\times 10^8}{10^8}=3,\qquad\varepsilon_r=9.
$$

$$
\eta=\frac{120\pi}{3}=125.7\,\Omega,\qquad\frac{800}{125.7}=6.366.
$$

$\mathbf{E}$ is along $y$ and travel is $+z$, so $\mathbf{H}$ is along $-x$.

$$
\mathbf{H}=-6.366\sin(10^6 t-0.01z)\,\mathbf{a}_x\quad\mathrm{A/m}.
$$

## Free-space wave, find $\beta$ and $\mathbf{H}$

In free space,

$$
\mathbf{E}=20\sin(10^8 t-\beta z)\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

Find $\beta$ and $\mathbf{H}$.

Free space means $v=c$ and $\eta=120\pi$.

$$
\beta=\frac{\omega}{c}=\frac{10^8}{3\times 10^8}=\frac13\,\mathrm{rad/m}.
$$

$$
\frac{20}{120\pi}=\frac{1}{6\pi}.
$$

$\mathbf{a}_y\times(-\mathbf{a}_x)=\mathbf{a}_z$, so the sign is minus.

$$
\mathbf{H}=-\frac{1}{6\pi}\sin\left(10^8 t-\frac{z}{3}\right)\mathbf{a}_x\quad\mathrm{A/m}.
$$

## Current element

A current element

$$
I\,d\mathbf{l}=10^{-3}(2\mathbf{a}_x+4\mathbf{a}_y-\mathbf{a}_z)\ \mathrm{A\cdot m}
$$

at $A(-5,3,-2)$ produces a field $d\mathbf{H}$ at $B(3,-4,3)$.

(a) Unit vector in the direction of $d\mathbf{H}$ at $B$. (b) $|d\mathbf{H}|$ at $B$. (c) What direction should $I\,d\mathbf{l}$ have at $A$ so that $d\mathbf{H}=\mathbf{0}$ at $B$?

$\mathbf{R}$ runs from $A$ to $B$.

$$
\mathbf{R}=8\mathbf{a}_x-7\mathbf{a}_y+5\mathbf{a}_z,\qquad R=\sqrt{138}=11.75\,\mathrm{m}.
$$

$$
(2,4,-1)\times(8,-7,5)=(13,-18,-46).
$$

$$
|(13,-18,-46)|=\sqrt{2609}=51.08.
$$

(a) Unit vector $0.255\mathbf{a}_x-0.352\mathbf{a}_y-0.901\mathbf{a}_z$.

(b)

$$
|d\mathbf{H}|=\frac{10^{-3}\times 51.08}{4\pi(11.75)^3}=2.51\times 10^{-6}\,\mathrm{A/m}.
$$

(c) $d\mathbf{H}=\mathbf{0}$ when the element is parallel to $\mathbf{R}$, so along $8\mathbf{a}_x-7\mathbf{a}_y+5\mathbf{a}_z$.

## Force on a given element

$$
\mathbf{B}=2\mathbf{a}_x+6\mathbf{a}_y\ \mathrm{Wb/m^2},\qquad
I\,d\mathbf{l}=0.3\times 10^{-3}\,\mathbf{a}_x\ \mathrm{A\cdot m}.
$$

Find the force on the element.

$\mathrm{Wb/m^2}$ is tesla. $\mathbf{a}_x\times\mathbf{a}_x=\mathbf{0}$ and $\mathbf{a}_x\times 6\mathbf{a}_y=6\mathbf{a}_z$.

$$
d\mathbf{F}=(0.3\times 10^{-3})(6)\,\mathbf{a}_z=1.8\times 10^{-3}\,\mathbf{a}_z\ \mathrm{N}.
$$

## Flux out of a unit cube, and circulation on its lid

$$
\mathbf{G}=(16xy-z)\,\mathbf{a}_x+8z^3\,\mathbf{a}_y-x\,\mathbf{a}_z.
$$

The cube is $0<x,y,z<1$. Find the flux out of the cube. Also find the circulation around the square $z=0$, $0<x<1$, $0<y<1$, anticlockwise.

Divergence, one partial from each component:

$$
\frac{\partial G_x}{\partial x}=16y,\qquad
\frac{\partial G_y}{\partial y}=0,\qquad
\frac{\partial G_z}{\partial z}=0.
$$

$$
\int_0^1\int_0^1\int_0^1 16y\,dx\,dy\,dz=8.
$$

The flux out is $8$.

On the square, $(\nabla\times\mathbf{G})_z=-16x$.

$$
\int_0^1\int_0^1(-16x)\,dx\,dy=-8.
$$

The circulation is $-8$.

## Circulation around a $60^\circ$ wedge

$$
\mathbf{A}=\rho\cos\phi\,\mathbf{a}_\rho+z\sin\phi\,\mathbf{a}_z.
$$

The rim is $0\le\rho\le 2$, $0\le\phi\le 60^\circ$, $z=0$. Find the circulation of $\mathbf{A}$ around that rim.

On $z=0$ the $z$-component of the curl is $\sin\phi$. The flat area element inside the wedge is $\rho\,d\rho\,d\phi\,\mathbf{a}_z$.

$$
\int_0^{\pi/3}\int_0^2\sin\phi\cdot\rho\,d\rho\,d\phi
=\left(\int_0^2\rho\,d\rho\right)\left(\int_0^{\pi/3}\sin\phi\,d\phi\right)
=2\times\frac12=1.
$$

## One face of a box

$$
\mathbf{D}=2x(1+z^2)\,\mathbf{a}_x+2x^2 z\,\mathbf{a}_z\quad\mathrm{nC/m^2}.
$$

Find the flux through the rectangle $z=1$, $0<x<2$, $0<y<3$.

On $z=1$, $D_z=2x^2$. The normal is $+\mathbf{a}_z$, so $dS=dx\,dy$.

$$
\Psi=\int_0^3\int_0^2 2x^2\,dx\,dy=3\times\frac{16}{3}=16\,\mathrm{nC}.
$$

## Two dielectrics on $z=0$

Two dielectrics meet at $z=0$. For $z>0$, $\varepsilon_{r1}=4$. For $z<0$, $\varepsilon_{r2}=3$. For $z\ge 0$,

$$
\mathbf{E}_1=5\mathbf{a}_x-2\mathbf{a}_y+3\mathbf{a}_z\quad\mathrm{kV/m}.
$$

No free surface charge is mentioned. Find $\mathbf{E}$ for $z<0$, and the angles $\mathbf{E}_1$ and $\mathbf{E}_2$ make with the interface.

$x$ and $y$ are tangential, so they are copied: $5$ and $-2$. Normal $D$ matches:

$$
4\times 3=3\,E_{z2},\qquad E_{z2}=4.
$$

$$
\mathbf{E}_2=5\mathbf{a}_x-2\mathbf{a}_y+4\mathbf{a}_z\quad\mathrm{kV/m}.
$$

$$
\sin\alpha=\frac{|E_z|}{|\mathbf{E}|}.
$$

$$
|\mathbf{E}_1|=\sqrt{38},\quad\alpha_1=29.1^\circ,\qquad
|\mathbf{E}_2|=\sqrt{45},\quad\alpha_2=36.6^\circ.
$$

## Flux given as a polynomial

$$
\phi=10t^2+5t+6\ \mathrm{mWb}.
$$

Find the induced voltage at $t=15\,\mathrm{s}$.

$$
v=-(20t+5)\,\mathrm{mV}.
$$

At $t=15\,\mathrm{s}$, $v=-305\,\mathrm{mV}$. The constant $6$ disappears.

## Rotating loop

A rectangle $3\,\mathrm{cm}$ by $4\,\mathrm{cm}$ has a $0.1\,\Omega$ resistor on one side. $\mathbf{B}=50\,\mathbf{a}_x\,\mathrm{mWb/m^2}$. At $t=0$ the loop lies in the $yz$-plane, so the area vector starts along $\mathbf{B}$. It rotates at $50\,\mathrm{Hz}$. Find the induced voltage.

$$
A=0.03\times 0.04=1.2\times 10^{-3}\,\mathrm{m^2},\qquad
B=0.05\,\mathrm{T},\qquad\omega=100\pi.
$$

$$
v=BA\omega\sin(100\pi t)=0.01885\sin(100\pi t)\,\mathrm{V}.
$$

At $t=1\,\mathrm{ms}$, $100\pi t=18^\circ$, $\sin 18^\circ=0.309$, so $v=5.82\,\mathrm{mV}$.

## Skin depth in aluminium

$f=6.4\,\mathrm{MHz}$, $\sigma=38.2\,\mathrm{MS/m}=3.82\times 10^7\,\mathrm{S/m}$, $\mu_r=1$. Find the skin depth.

It is a metal, so

$$
\delta=\sqrt{\frac{2}{\omega\mu_0\sigma}}=0.0322\,\mathrm{mm},
$$

with $\omega=2\pi\times 6.4\times 10^6$.
