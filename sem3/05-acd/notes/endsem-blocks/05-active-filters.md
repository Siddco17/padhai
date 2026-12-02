---
tags: [course/acd, endsem]
---

# Block 5 — Active filters

About 12 marks. April 2021 Q4b and May 2026 Q3b are the same Butterworth low-pass: $-3\,\mathrm{dB}$ by 1 kHz, at least $35\,\mathrm{dB}$ down by 4 kHz, table of normalised capacitors, final $C_1=0.047\,\mu\mathrm{F}$. May 2026 also asks roll-off from two voltage points and an FM stereo filter split.

[[sem3/05-acd/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/05-acd/notes/endsem-blocks/04-oscillators-and-555|oscillators]] · next [[sem3/05-acd/notes/endsem-blocks/06-regulator-dac-pll|regulator / DAC / PLL]].

## Summary

A capacitor’s impedance falls with frequency, so an $RC$ network already filters. An op-amp sets gain and lets you cascade without loading. Butterworth is the flattest passband. Order $n$ is how many poles you need for the stopband drop. First order: $-20\,\mathrm{dB/decade}$. Each extra pole adds another 20.

![[sem3/05-acd/notes/endsem-blocks/figures/butterworth.svg]]

## Formulas

First-order cutoff:

$$
f_c=\frac{1}{2\pi RC}
$$

Butterworth low-pass magnitude attenuation in dB:

$$
A_{\mathrm{dB}}=10\log_{10}\bigl(1+(f/f_c)^{2n}\bigr)
$$

- At $f=f_c$ this is always $3\,\mathrm{dB}$, any $n$.
- Well above $f_c$: about $20n\log_{10}(f/f_c)$ dB.

Roll-off from two measurements:

$$
\text{slope (dB/decade)}=\frac{20\log_{10}(V_1/V_2)}{\log_{10}(f_2/f_1)}
$$

Sallen–Key equal-component low-pass, follower ($K=1$): $f_c=1/(2\pi RC)$. With gain $K$, $Q=1/(3-K)$.

Band-pass from cascaded HPF then LPF:

$$
f_0\approx\sqrt{f_L f_H},\qquad\mathrm{BW}=f_H-f_L,\qquad Q=f_0/\mathrm{BW}
$$

Multiple-feedback band-pass (recognise): centre gain $-R_3/(2R_1)$ with equal capacitors.

## Solved PYQs

### April 2021 Q4b / May 2026 Q3b — Butterworth design (5 marks)

Specs: attenuation $<3\,\mathrm{dB}$ for $f<1\,\mathrm{kHz}$ $\Rightarrow$ $f_c=1\,\mathrm{kHz}$. Attenuation $>35\,\mathrm{dB}$ for $f>4\,\mathrm{kHz}$. Ratio $f/f_c=4$.

$$
10\log_{10}(1+4^{2n})>35\implies 4^{2n}>3162\implies n>2.91.
$$

Take $n=3$. Table row: $C_1=3.546$, $C_2=1.392$, $C_3=0.202$ (normalised, $R=1\,\Omega$, $\omega=1$). Final $C_1=0.047\,\mu\mathrm{F}$.

$$
R=\frac{3.546}{2\pi\times 1000\times 0.047\times 10^{-6}}=12.0\,\mathrm{k}\Omega.
$$

$$
C_2=\frac{1.392}{3.546}\times 0.047\,\mu\mathrm{F}=0.0185\,\mu\mathrm{F},\qquad
C_3=\frac{0.202}{3.546}\times 0.047\,\mu\mathrm{F}=2.68\,\mathrm{nF}.
$$

Cascade: first-order section (small $C$) + second-order Sallen–Key (two larger $C$), equal resistors $12\,\mathrm{k}\Omega$, unity gain.

### May 2026 Q3c — roll-off

$V_o=0.1\,\mathrm{V}$ at $10\,\mathrm{kHz}$, $0.001\,\mathrm{V}$ at $100\,\mathrm{kHz}$. One decade, voltage ratio 100.

$$
20\log_{10}100=40\,\mathrm{dB/decade}.
$$

Second-order roll-off.

### May 2026 Q3d — FM stereo bands

$L+R$: $30\,\mathrm{Hz}$–$15\,\mathrm{kHz}$ $\Rightarrow$ low-pass (or band-pass) covering audio.
$L-R$: $23\,\mathrm{kHz}$–$53\,\mathrm{kHz}$ $\Rightarrow$ band-pass centred near $\sqrt{23\times 53}\approx 35\,\mathrm{kHz}$.
Sketch: HPF at ~23 kHz cascaded with LPF at ~53 kHz for the subcarrier channel; LPF at 15 kHz for the baseband channel.

### First-order check

$f_c=1\,\mathrm{kHz}$, $C=10\,\mathrm{nF}$ $\Rightarrow$ $R=15.9\,\mathrm{k}\Omega$. At $10\,\mathrm{kHz}$: $10\log_{10}(1+100)\approx 20\,\mathrm{dB}$ down.

## Practice

### P1

Same 1 kHz / 4 kHz / 35 dB spec. Show $n=2$ fails.

**Answer.** $10\log_{10}(1+4^4)=10\log_{10}(1+256)=24.1\,\mathrm{dB}<35$. Need $n=3$.

### P2

Pass $100\,\mathrm{Hz}$–$1\,\mathrm{kHz}$. Both $C=10\,\mathrm{nF}$. Find the two $R$, centre, $Q$.

**Answer.** $R_{\mathrm{HP}}=159\,\mathrm{k}\Omega$, $R_{\mathrm{LP}}=15.9\,\mathrm{k}\Omega$. $f_0=316\,\mathrm{Hz}$, $\mathrm{BW}=900\,\mathrm{Hz}$, $Q=0.35$.

Next: [[sem3/05-acd/notes/endsem-blocks/06-regulator-dac-pll|regulator, DAC, PLL]].
